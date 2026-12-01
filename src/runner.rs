//! Batch runner. A batch is (graphs x subjects x transforms x
//! seeds) from a manifest. Every test writes one JSONL receipt;
//! every FAIL banks a permanent regression fixture; every batch
//! begins by replaying ALL banked fixtures. No agent orchestration:
//! this binary is the loop.

use crate::checker::{check, Verdict};
use crate::graph;
use crate::rng::{derive_seed, Rng};
use crate::subjects::all_subjects;
use crate::transforms::{transform_by_name, Class, TRANSFORMS};
use std::collections::BTreeMap;
use std::fs;
use std::io::Write;
use std::time::{Instant, SystemTime, UNIX_EPOCH};

pub struct Manifest {
    pub graphs: Vec<String>,
    pub subjects: Vec<String>,
    pub transforms: Vec<String>,
    pub seed_lo: u64,
    pub seed_hi: u64,
}

pub fn parse_manifest(text: &str) -> Manifest {
    let mut m = Manifest {
        graphs: Vec::new(),
        subjects: vec!["all".to_string()],
        transforms: vec!["all".to_string()],
        seed_lo: 1,
        seed_hi: 16,
    };
    for line in text.lines() {
        let line = line.trim();
        if line.is_empty() || line.starts_with('#') {
            continue;
        }
        let mut parts = line.splitn(2, ' ');
        let key = parts.next().unwrap_or("");
        let val = parts.next().unwrap_or("").trim();
        match key {
            "graph" => m.graphs.push(val.to_string()),
            "subjects" => {
                m.subjects = val.split(',').map(|s| s.trim().to_string()).collect()
            }
            "transforms" => {
                m.transforms = val.split(',').map(|s| s.trim().to_string()).collect()
            }
            "seeds" => {
                let mut it = val.split("..");
                m.seed_lo = it.next().unwrap().parse().unwrap();
                m.seed_hi = it.next().unwrap().parse().unwrap();
            }
            _ => {}
        }
    }
    if m.graphs.is_empty() {
        m.graphs = graph::GRAPH_NAMES.iter().map(|s| s.to_string()).collect();
    }
    m
}

pub fn esc(s: &str) -> String {
    let mut out = String::with_capacity(s.len());
    for c in s.chars() {
        match c {
            '\\' => out.push_str("\\\\"),
            '"' => out.push_str("\\\""),
            '\n' => out.push_str("\\n"),
            '\r' => out.push_str("\\r"),
            '\t' => out.push_str("\\t"),
            c if (c as u32) < 0x20 => out.push_str(&format!("\\u{:04x}", c as u32)),
            c => out.push(c),
        }
    }
    out
}

fn num_or_null(x: Option<f64>) -> String {
    match x {
        Some(v) => format!("{}", v),
        None => "null".to_string(),
    }
}

// --- minimal extraction for our own flat fixture JSON ---------------

fn extract_string(text: &str, key: &str) -> Option<String> {
    let pat = format!("\"{}\"", key);
    let start = text.find(&pat)? + pat.len();
    let rest = &text[start..];
    let colon = rest.find(':')?;
    let rest = rest[colon + 1..].trim_start();
    if !rest.starts_with('"') {
        return None;
    }
    let mut out = String::new();
    let mut chars = rest[1..].chars();
    while let Some(c) = chars.next() {
        match c {
            '"' => return Some(out),
            '\\' => match chars.next()? {
                'n' => out.push('\n'),
                'r' => out.push('\r'),
                't' => out.push('\t'),
                '\\' => out.push('\\'),
                '"' => out.push('"'),
                other => {
                    out.push('\\');
                    out.push(other);
                }
            },
            c => out.push(c),
        }
    }
    None
}

fn extract_u64(text: &str, key: &str) -> Option<u64> {
    let pat = format!("\"{}\"", key);
    let start = text.find(&pat)? + pat.len();
    let rest = &text[start..];
    let colon = rest.find(':')?;
    let rest = rest[colon + 1..].trim_start();
    let num: String = rest.chars().take_while(|c| c.is_ascii_digit()).collect();
    num.parse().ok()
}

fn extract_first_array_string(text: &str, key: &str) -> Option<String> {
    let pat = format!("\"{}\"", key);
    let start = text.find(&pat)? + pat.len();
    let rest = &text[start..];
    let bracket = rest.find('[')?;
    let rest = &rest[bracket + 1..];
    let q1 = rest.find('"')?;
    let rest = &rest[q1 + 1..];
    let q2 = rest.find('"')?;
    Some(rest[..q2].to_string())
}

// --- fixtures ---------------------------------------------------------

pub struct Fixture {
    pub graph_name: String,
    pub graph_canonical: String,
    pub subject: String,
    pub transform: String,
    pub seed: u64,
    pub expected: String,
    pub actual: String,
}

fn load_fixtures(dir: &str) -> Vec<(String, Fixture)> {
    let mut out = Vec::new();
    if let Ok(rd) = fs::read_dir(dir) {
        let mut paths: Vec<_> = rd.filter_map(|e| e.ok().map(|e| e.path())).collect();
        paths.sort();
        for p in paths {
            if p.extension().map(|e| e == "json").unwrap_or(false) {
                if let Ok(text) = fs::read_to_string(&p) {
                    let f = Fixture {
                        graph_name: extract_string(&text, "graph_name").unwrap_or_default(),
                        graph_canonical: extract_string(&text, "graph_canonical")
                            .unwrap_or_default(),
                        subject: extract_string(&text, "subject").unwrap_or_default(),
                        transform: extract_first_array_string(&text, "transform_chain")
                            .unwrap_or_default(),
                        seed: extract_u64(&text, "seed").unwrap_or(0),
                        expected: extract_string(&text, "expected").unwrap_or_default(),
                        actual: extract_string(&text, "actual").unwrap_or_default(),
                    };
                    out.push((p.display().to_string(), f));
                }
            }
        }
    }
    out
}

fn next_fixture_id(dir: &str) -> u64 {
    let mut max_id = 0u64;
    if let Ok(rd) = fs::read_dir(dir) {
        for e in rd.filter_map(|e| e.ok()) {
            let name = e.file_name().to_string_lossy().to_string();
            if let Some(rest) = name.strip_prefix("fixture-") {
                if let Some(num) = rest.strip_suffix(".json") {
                    if let Ok(v) = num.parse::<u64>() {
                        max_id = max_id.max(v);
                    }
                }
            }
        }
    }
    max_id + 1
}

// --- batch ------------------------------------------------------------

#[derive(Default)]
struct TransformStats {
    tests: u64,
    pass: u64,
    fail: u64,
    measured: u64,
    not_applicable: u64,
    residuals: Vec<f64>,
    drifts: Vec<f64>,
}

pub fn run(manifest_path: &str, batch: Option<String>) -> i32 {
    let text = fs::read_to_string(manifest_path)
        .unwrap_or_else(|e| panic!("cannot read manifest {}: {}", manifest_path, e));
    let manifest = parse_manifest(&text);
    let batch = batch.unwrap_or_else(|| {
        let secs = SystemTime::now()
            .duration_since(UNIX_EPOCH)
            .unwrap()
            .as_secs();
        format!("batch-{}", secs)
    });
    fs::create_dir_all("receipts").unwrap();
    fs::create_dir_all("fixtures").unwrap();
    let receipts_path = format!("receipts/{}.jsonl", batch);
    if fs::metadata(&receipts_path).is_ok() {
        eprintln!("receipts file {} already exists; refusing to overwrite", receipts_path);
        return 2;
    }
    let mut receipts = fs::File::create(&receipts_path).unwrap();
    let subjects = all_subjects();
    let subject_by_name = |name: &str| subjects.iter().find(|s| s.name() == name);

    let batch_start = Instant::now();
    let mut total_tests: u64 = 0;

    // ---- fixture replay (every batch, all fixtures) ----
    let fixtures = load_fixtures("fixtures");
    let mut replay_reproduced = 0u64;
    let mut replay_not_reproduced = 0u64;
    for (path, f) in &fixtures {
        let g = graph::Graph::parse_canonical(&f.graph_canonical);
        let subj = match subject_by_name(&f.subject) {
            Some(s) => s,
            None => {
                replay_not_reproduced += 1;
                continue;
            }
        };
        let tdef = match transform_by_name(&f.transform) {
            Some(t) => t,
            None => {
                replay_not_reproduced += 1;
                continue;
            }
        };
        let base = subj.conclude(&g);
        let base_full = subj.full_ranks(&g);
        let mut rng = Rng::new(derive_seed(&f.graph_name, &f.transform, f.seed));
        let outcome = (tdef.apply)(&g, &mut rng);
        let mutated = subj.conclude(&outcome.graph);
        let mutated_full = subj.full_ranks(&outcome.graph);
        let result = check(
            tdef.class,
            &g,
            &base,
            base_full.as_deref(),
            &outcome,
            &mutated,
            mutated_full.as_deref(),
        );
        let reproduced = result.verdict == Verdict::Fail && base.canonical() == f.expected;
        if reproduced {
            replay_reproduced += 1;
        } else {
            replay_not_reproduced += 1;
        }
        writeln!(
            receipts,
            "{{\"kind\":\"fixture_replay\",\"batch\":\"{}\",\"fixture\":\"{}\",\"subject\":\"{}\",\"transform\":\"{}\",\"seed\":{},\"verdict\":\"{}\",\"stored_actual_matches\":{},\"detail\":\"{}\"}}",
            esc(&batch),
            esc(path),
            esc(&f.subject),
            esc(&f.transform),
            f.seed,
            if reproduced { "REPRODUCED" } else { "NOT-REPRODUCED" },
            mutated.canonical() == f.actual,
            esc(&result.detail.chars().take(300).collect::<String>()),
        )
        .unwrap();
    }

    // ---- main batch ----
    let transform_names: Vec<String> = if manifest.transforms == vec!["all".to_string()] {
        TRANSFORMS.iter().map(|t| t.name.to_string()).collect()
    } else {
        manifest.transforms.clone()
    };
    let subject_names: Vec<String> = if manifest.subjects == vec!["all".to_string()] {
        subjects.iter().map(|s| s.name().to_string()).collect()
    } else {
        manifest.subjects.clone()
    };

    let mut stats: BTreeMap<String, TransformStats> = BTreeMap::new();
    let mut fixtures_banked = 0u64;
    let mut next_fid = next_fixture_id("fixtures");

    for graph_name in &manifest.graphs {
        let g = match graph::builder(graph_name) {
            Some(g) => g,
            None => {
                eprintln!("unknown graph {}", graph_name);
                return 2;
            }
        };
        let ghash = g.hash();
        for subject_name in &subject_names {
            let subj = subject_by_name(subject_name).unwrap_or_else(|| {
                panic!("unknown subject {}", subject_name);
            });
            let base = subj.conclude(&g);
            let base_full = subj.full_ranks(&g);
            for transform_name in &transform_names {
                let tdef = transform_by_name(transform_name).unwrap_or_else(|| {
                    panic!("unknown transform {}", transform_name);
                });
                for seed in manifest.seed_lo..=manifest.seed_hi {
                    let t0 = Instant::now();
                    let mut rng = Rng::new(derive_seed(graph_name, transform_name, seed));
                    let outcome = (tdef.apply)(&g, &mut rng);
                    let mutated = subj.conclude(&outcome.graph);
                    let mutated_full = subj.full_ranks(&outcome.graph);
                    let result = check(
                        tdef.class,
                        &g,
                        &base,
                        base_full.as_deref(),
                        &outcome,
                        &mutated,
                        mutated_full.as_deref(),
                    );
                    let wall_us = t0.elapsed().as_micros() as u64;
                    total_tests += 1;
                    let st = stats.entry(transform_name.clone()).or_default();
                    st.tests += 1;
                    match result.verdict {
                        Verdict::Pass => st.pass += 1,
                        Verdict::Fail => st.fail += 1,
                        Verdict::Measured => st.measured += 1,
                        Verdict::NotApplicable => st.not_applicable += 1,
                    }
                    if let Some(r) = result.residual {
                        st.residuals.push(r);
                    }
                    if let Some(d) = result.drift {
                        st.drifts.push(d);
                    }
                    writeln!(
                        receipts,
                        "{{\"kind\":\"test\",\"batch\":\"{}\",\"graph\":\"{}\",\"graph_hash\":\"{}\",\"subject\":\"{}\",\"transform\":\"{}\",\"class\":\"{}\",\"seed\":{},\"verdict\":\"{}\",\"wall_us\":{},\"residual\":{},\"drift\":{},\"detail\":\"{}\"}}",
                        esc(&batch),
                        esc(graph_name),
                        ghash,
                        esc(subject_name),
                        esc(transform_name),
                        tdef.class.as_str(),
                        seed,
                        result.verdict.as_str(),
                        wall_us,
                        num_or_null(result.residual),
                        num_or_null(result.drift),
                        esc(&result.detail.chars().take(300).collect::<String>()),
                    )
                    .unwrap();

                    if result.verdict == Verdict::Fail {
                        let fid = next_fid;
                        next_fid += 1;
                        fixtures_banked += 1;
                        let fixture_json = format!(
                            "{{\n  \"fixture_id\": \"fixture-{:04}\",\n  \"graph_name\": \"{}\",\n  \"graph_canonical\": \"{}\",\n  \"graph_hash\": \"{}\",\n  \"subject\": \"{}\",\n  \"transform_chain\": [\"{}\"],\n  \"seed\": {},\n  \"expected\": \"{}\",\n  \"actual\": \"{}\",\n  \"detail\": \"{}\"\n}}\n",
                            fid,
                            esc(graph_name),
                            esc(&g.canonical_string()),
                            ghash,
                            esc(subject_name),
                            esc(transform_name),
                            seed,
                            esc(&base.canonical()),
                            esc(&mutated.canonical()),
                            esc(&result.detail),
                        );
                        fs::write(format!("fixtures/fixture-{:04}.json", fid), fixture_json)
                            .unwrap();
                    }
                }
            }
        }
    }

    let wall_secs = batch_start.elapsed().as_secs_f64();
    let tests_per_sec = if wall_secs > 0.0 {
        total_tests as f64 / wall_secs
    } else {
        0.0
    };

    // ---- summary ----
    const GATE: [&str; 4] = [
        "symbol_permutation",
        "serialization_shuffle",
        "graph_isomorphism",
        "cross_domain_relabelling",
    ];
    let gate_fails: u64 = GATE
        .iter()
        .map(|name| stats.get(*name).map(|s| s.fail).unwrap_or(0))
        .sum();
    // Required coverage (fix 2026-12-01, external review High finding):
    // a gate transform with no recorded tests is MISSING COVERAGE, not
    // zero failures. The gate may only PASS when every required transform
    // actually ran (tests > 0) and recorded zero failures.
    let gate_missing: Vec<&str> = GATE
        .iter()
        .filter(|name| stats.get(**name).map(|s| s.tests).unwrap_or(0) == 0)
        .cloned()
        .collect();
    // ONE verdict value, used by the summary, the console line and the
    // process exit code — three renderings of the gate must never diverge.
    let gate_verdict = if !gate_missing.is_empty() {
        "FAIL — MISSING REQUIRED COVERAGE"
    } else if gate_fails == 0 {
        "PASS"
    } else {
        "FAIL — ENGINE BUG"
    };
    let total_fails: u64 = stats.values().map(|s| s.fail).sum();

    let mut summary = String::new();
    summary.push_str("{\n");
    summary.push_str(&format!("  \"batch\": \"{}\",\n", esc(&batch)));
    summary.push_str(&format!("  \"total_tests\": {},\n", total_tests));
    summary.push_str(&format!("  \"total_fails\": {},\n", total_fails));
    summary.push_str(&format!(
        "  \"acceptance_gate\": {{\"transforms\": [{}], \"fails\": {}, \"missing_coverage\": [{}], \"verdict\": \"{}\"}},\n",
        GATE.iter().map(|g| format!("\"{}\"", g)).collect::<Vec<_>>().join(", "),
        gate_fails,
        gate_missing.iter().map(|g| format!("\"{}\"", g)).collect::<Vec<_>>().join(", "),
        gate_verdict
    ));
    summary.push_str(&format!(
        "  \"contradiction_survival\": \"NOT-EXPRESSIBLE — the three deterministic subjects have no claim representation; a contested arc is either present or absent in the graph, so no conclusion can hold a claim and its negation simultaneously. Activates with a claim-bearing subject.\",\n"
    ));
    summary.push_str(&format!("  \"tests_per_sec\": {:.1},\n", tests_per_sec));
    summary.push_str(&format!("  \"wall_secs\": {:.3},\n", wall_secs));
    summary.push_str(&format!(
        "  \"fixtures_banked\": {},\n  \"fixtures_replayed\": {},\n  \"fixture_replay_reproduced\": {},\n  \"fixture_replay_not_reproduced\": {},\n",
        fixtures_banked,
        fixtures.len(),
        replay_reproduced,
        replay_not_reproduced
    ));
    summary.push_str("  \"per_transform\": {\n");
    let mut first = true;
    for (name, st) in &stats {
        if !first {
            summary.push_str(",\n");
        }
        first = false;
        let tdef = transform_by_name(name).unwrap();
        let inv_rate = if tdef.class == Class::Reversible && st.tests > 0 {
            format!("{}", st.fail as f64 / st.tests as f64)
        } else {
            "null".to_string()
        };
        let (rmean, rmax) = if st.residuals.is_empty() {
            ("null".to_string(), "null".to_string())
        } else {
            (
                format!("{}", st.residuals.iter().sum::<f64>() / st.residuals.len() as f64),
                format!("{}", st.residuals.iter().cloned().fold(0.0f64, f64::max)),
            )
        };
        let (dmean, dmax) = if st.drifts.is_empty() {
            ("null".to_string(), "null".to_string())
        } else {
            (
                format!("{}", st.drifts.iter().sum::<f64>() / st.drifts.len() as f64),
                format!("{}", st.drifts.iter().cloned().fold(0.0f64, f64::max)),
            )
        };
        summary.push_str(&format!(
            "    \"{}\": {{\"class\": \"{}\", \"tests\": {}, \"pass\": {}, \"fail\": {}, \"measured\": {}, \"not_applicable\": {}, \"invariance_failure_rate\": {}, \"residual_mean\": {}, \"residual_max\": {}, \"drift_mean\": {}, \"drift_max\": {}}}",
            name,
            tdef.class.as_str(),
            st.tests,
            st.pass,
            st.fail,
            st.measured,
            st.not_applicable,
            inv_rate,
            rmean,
            rmax,
            dmean,
            dmax
        ));
    }
    summary.push_str("\n  }\n}\n");
    let summary_path = format!("receipts/{}.summary.json", batch);
    fs::write(&summary_path, &summary).unwrap();

    println!("batch {} complete", batch);
    println!("tests: {}  fails: {}  fixtures banked: {}", total_tests, total_fails, fixtures_banked);
    println!(
        "fixture replay: {} replayed, {} reproduced, {} not reproduced",
        fixtures.len(),
        replay_reproduced,
        replay_not_reproduced
    );
    println!("tests/sec: {:.1}  wall: {:.2}s", tests_per_sec, wall_secs);
    println!(
        "ACCEPTANCE GATE (permutation/shuffle/isomorphism/cross-domain on deterministic subjects): {} ({} fails, {} missing)",
        gate_verdict,
        gate_fails,
        gate_missing.len()
    );
    for (name, st) in &stats {
        if st.fail > 0 {
            println!("  FAILURES in {}: {}/{}", name, st.fail, st.tests);
        }
    }
    println!("receipts: {}  summary: {}", receipts_path, summary_path);
    if gate_verdict == "PASS" {
        0
    } else {
        1
    }
}

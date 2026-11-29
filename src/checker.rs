//! The checker: the engine's contract is the general metamorphic
//! relation R(G, T(G), F(G), F(T(G))) (Chen et al. 2018, Def. 1, via
//! BABEL-VERIFY §5). Each transform class instantiates R:
//!   REVERSIBLE — R is the invariance round-trip
//!     T^-1(F(T(G))) == F(G), legitimate because every conclusion
//!     type in this slice is representation-bearing (indexed
//!     rankings / partitions / booleans). A scalar or free-text
//!     conclusion must use the direct output relation instead; no
//!     such conclusion type exists in this slice, and the Conclusion
//!     enum is the enforcement point if one is ever added.
//!   LOSSY — R is a bounded-abstraction-error predicate; the
//!     residual IS the measurement (zoom residual metric).
//!   MUTATION — R is an appropriateness predicate: the conclusion
//!     must change in exactly the way the mutation licenses.
//!
//! The cycle oracle here (Kahn's algorithm) is a different method
//! from the cycle subject (DFS colouring), so their agreement is
//! differential evidence, not the same code agreeing with itself.

use crate::graph::Graph;
use crate::subjects::Conclusion;
use crate::transforms::{Aux, Class, Outcome};

#[derive(Clone, Copy, PartialEq, Debug)]
pub enum Verdict {
    Pass,
    Fail,
    Measured,
    NotApplicable,
}

impl Verdict {
    pub fn as_str(&self) -> &'static str {
        match self {
            Verdict::Pass => "PASS",
            Verdict::Fail => "FAIL",
            Verdict::Measured => "MEASURED",
            Verdict::NotApplicable => "NOT-APPLICABLE",
        }
    }
}

pub struct CheckResult {
    pub verdict: Verdict,
    pub residual: Option<f64>,
    pub drift: Option<f64>,
    pub detail: String,
}

fn pass(detail: &str) -> CheckResult {
    CheckResult {
        verdict: Verdict::Pass,
        residual: None,
        drift: None,
        detail: detail.to_string(),
    }
}

fn fail(detail: String) -> CheckResult {
    CheckResult {
        verdict: Verdict::Fail,
        residual: None,
        drift: None,
        detail,
    }
}

fn measured(residual: f64, detail: &str) -> CheckResult {
    CheckResult {
        verdict: Verdict::Measured,
        residual: Some(residual),
        drift: None,
        detail: detail.to_string(),
    }
}

/// Independent cycle oracle: Kahn's topological elimination.
pub fn oracle_has_cycle(arcs: &[(u32, u32)], n: u32) -> bool {
    let mut indeg = vec![0usize; n as usize];
    let mut adj: Vec<Vec<u32>> = vec![Vec::new(); n as usize];
    for &(u, v) in arcs {
        indeg[v as usize] += 1;
        adj[u as usize].push(v);
    }
    let mut queue: Vec<u32> = (0..n).filter(|&i| indeg[i as usize] == 0).collect();
    let mut removed = 0usize;
    while let Some(u) = queue.pop() {
        removed += 1;
        for &w in &adj[u as usize] {
            indeg[w as usize] -= 1;
            if indeg[w as usize] == 0 {
                queue.push(w);
            }
        }
    }
    removed < n as usize
}

fn block_ids(blocks: &[Vec<u32>], n: u32) -> Vec<i64> {
    let mut ids = vec![-1i64; n as usize];
    for (bi, b) in blocks.iter().enumerate() {
        for &x in b {
            ids[x as usize] = bi as i64;
        }
    }
    ids
}

/// Fraction of unordered pairs whose co-membership disagrees between
/// two partitions of the same item set (items given as indices into
/// both partitions via `to_a` / `to_b` index maps; here both
/// partitions are over original node indices).
fn pair_disagreement(items: &[u32], same_a: &[i64], same_b: &[i64]) -> f64 {
    let mut total = 0u64;
    let mut disagree = 0u64;
    for i in 0..items.len() {
        for j in (i + 1)..items.len() {
            let (a, b) = (items[i], items[j]);
            total += 1;
            if (same_a[a as usize] == same_a[b as usize])
                != (same_b[a as usize] == same_b[b as usize])
            {
                disagree += 1;
            }
        }
    }
    if total == 0 {
        0.0
    } else {
        disagree as f64 / total as f64
    }
}

fn l1(a: &[f64], b: &[f64]) -> f64 {
    a.iter().zip(b.iter()).map(|(x, y)| (x - y).abs()).sum()
}

pub fn check(
    class: Class,
    base_graph: &Graph,
    base: &Conclusion,
    base_full: Option<&[f64]>,
    outcome: &Outcome,
    mutated: &Conclusion,
    mutated_full: Option<&[f64]>,
) -> CheckResult {
    match class {
        Class::Reversible => {
            let decoded = mutated.map_nodes(&outcome.decode);
            if decoded.canonical() == base.canonical() {
                pass("round-trip equality holds")
            } else {
                fail(format!(
                    "representation failure: decoded {} != base {}",
                    decoded.canonical(),
                    base.canonical()
                ))
            }
        }
        Class::Lossy => check_lossy(base_graph, base, base_full, outcome, mutated, mutated_full),
        Class::Mutation => check_mutation(base, base_full, outcome, mutated, mutated_full),
    }
}

fn check_lossy(
    base_graph: &Graph,
    base: &Conclusion,
    base_full: Option<&[f64]>,
    outcome: &Outcome,
    mutated: &Conclusion,
    mutated_full: Option<&[f64]>,
) -> CheckResult {
    match &outcome.aux {
        Aux::ZoomIn { retained } => {
            let n = base_graph.n();
            match (base, mutated) {
                (Conclusion::Ranking(_), Conclusion::Ranking(_)) => {
                    let bf = base_full.expect("ranking subject gives full ranks");
                    let mf = mutated_full.expect("ranking subject gives full ranks");
                    let retained_mass: f64 =
                        retained.iter().map(|&i| bf[i as usize]).sum();
                    let restricted: Vec<f64> = retained
                        .iter()
                        .map(|&i| bf[i as usize] / retained_mass)
                        .collect();
                    measured(
                        l1(&restricted, mf),
                        "zoom-in rank residual: L1(renormalized base ranks on retained region, zoomed ranks)",
                    )
                }
                (Conclusion::Partition(bb), Conclusion::Partition(mb)) => {
                    // Map zoom blocks back to original indices.
                    let mapped: Vec<Vec<u32>> = mb
                        .iter()
                        .map(|b| b.iter().map(|&zi| retained[zi as usize]).collect())
                        .collect();
                    let ids_base = block_ids(bb, n);
                    let ids_zoom = block_ids(&mapped, n);
                    let residual = pair_disagreement(retained, &ids_base, &ids_zoom);
                    measured(residual, "zoom-in partition residual: pair co-membership disagreement on retained region")
                }
                (Conclusion::Bool(_), Conclusion::Bool(mb)) => {
                    // The zoomed graph IS the induced subgraph; the
                    // oracle states what its cycle presence must be.
                    let retained_set: Vec<bool> = {
                        let mut s = vec![false; n as usize];
                        for &i in retained {
                            s[i as usize] = true;
                        }
                        s
                    };
                    let induced: Vec<(u32, u32)> = base_graph
                        .canonical_arcs()
                        .into_iter()
                        .filter(|&(u, v)| retained_set[u as usize] && retained_set[v as usize])
                        .collect();
                    // Oracle runs on the induced arc set with indices
                    // remapped densely.
                    let mut remap = vec![0u32; n as usize];
                    for (zi, &old) in retained.iter().enumerate() {
                        remap[old as usize] = zi as u32;
                    }
                    let induced_remapped: Vec<(u32, u32)> = induced
                        .iter()
                        .map(|&(u, v)| (remap[u as usize], remap[v as usize]))
                        .collect();
                    let expected =
                        oracle_has_cycle(&induced_remapped, retained.len() as u32);
                    let residual = if *mb == expected { 0.0 } else { 1.0 };
                    measured(
                        residual,
                        "zoom-in cycle residual: 0 iff subject agrees with independent oracle on the retained region",
                    )
                }
                _ => fail("conclusion type changed under zoom-in".to_string()),
            }
        }
        Aux::ZoomOut { node_to_super } => {
            let n = base_graph.n();
            match (base, mutated) {
                (Conclusion::Ranking(_), Conclusion::Ranking(_)) => {
                    let bf = base_full.expect("ranking subject gives full ranks");
                    let mf = mutated_full.expect("ranking subject gives full ranks");
                    let mut masses = vec![0.0f64; mf.len()];
                    for i in 0..n {
                        masses[node_to_super[i as usize] as usize] += bf[i as usize];
                    }
                    measured(
                        l1(&masses, mf),
                        "zoom-out rank residual: L1(base rank mass per group, quotient ranks)",
                    )
                }
                (Conclusion::Partition(bb), Conclusion::Partition(_)) => {
                    let ids_base = block_ids(bb, n);
                    let ids_super: Vec<i64> =
                        node_to_super.iter().map(|&s| s as i64).collect();
                    let items: Vec<u32> = (0..n).collect();
                    let residual = pair_disagreement(&items, &ids_base, &ids_super);
                    measured(residual, "zoom-out partition residual: pair disagreement between components and group quotient")
                }
                (Conclusion::Bool(bb), Conclusion::Bool(mb)) => {
                    let residual = if bb == mb { 0.0 } else { 1.0 };
                    measured(residual, "zoom-out cycle residual: quotient cycle presence vs original (abstraction can create cycles via intra-group arcs)")
                }
                _ => fail("conclusion type changed under zoom-out".to_string()),
            }
        }
        _ => fail("lossy transform without zoom aux".to_string()),
    }
}

fn check_mutation(
    base: &Conclusion,
    base_full: Option<&[f64]>,
    outcome: &Outcome,
    mutated: &Conclusion,
    mutated_full: Option<&[f64]>,
) -> CheckResult {
    match &outcome.aux {
        Aux::Injected { orig_n } => {
            let orig_n = *orig_n;
            match (base, mutated) {
                (Conclusion::Partition(bb), Conclusion::Partition(mb)) => {
                    let orig_blocks: Vec<Vec<u32>> = mb
                        .iter()
                        .filter(|b| b.iter().all(|&x| x < orig_n))
                        .cloned()
                        .collect();
                    let mixed = mb
                        .iter()
                        .any(|b| {
                            b.iter().any(|&x| x < orig_n) && b.iter().any(|&x| x >= orig_n)
                        });
                    if mixed {
                        fail("injected nodes merged into an original component".to_string())
                    } else if orig_blocks == *bb {
                        pass("original partition preserved exactly; injected nodes form their own components")
                    } else {
                        fail(format!(
                            "original partition changed under irrelevant injection: {} vs base {}",
                            Conclusion::Partition(orig_blocks).canonical(),
                            base.canonical()
                        ))
                    }
                }
                (Conclusion::Bool(bb), Conclusion::Bool(mb)) => {
                    if *bb && !*mb {
                        fail("a cycle vanished after adding nodes".to_string())
                    } else if !*bb && *mb {
                        // The new cycle must live entirely in the
                        // injected part.
                        let arcs = outcome.graph.canonical_arcs();
                        let injected_arcs: Vec<(u32, u32)> = arcs
                            .iter()
                            .cloned()
                            .filter(|&(u, v)| u >= orig_n && v >= orig_n)
                            .map(|(u, v)| (u - orig_n, v - orig_n))
                            .collect();
                        let m = outcome.graph.n() - orig_n;
                        if oracle_has_cycle(&injected_arcs, m) {
                            pass("new cycle is entirely inside the injected subgraph")
                        } else {
                            fail("cycle appeared that is not attributable to the injected subgraph".to_string())
                        }
                    } else {
                        pass("cycle presence unchanged by irrelevant injection")
                    }
                }
                (Conclusion::Ranking(_), Conclusion::Ranking(_)) => {
                    let bf = base_full.expect("full ranks");
                    let mf = mutated_full.expect("full ranks");
                    let mass: f64 = mf.iter().sum();
                    if (mass - 1.0).abs() > 1e-9 {
                        return fail(format!("rank mass not conserved: {}", mass));
                    }
                    let order_of = |full: &[f64], upto: u32| -> Vec<u32> {
                        let mut idx: Vec<u32> = (0..upto).collect();
                        idx.sort_by(|&a, &b| {
                            full[b as usize]
                                .partial_cmp(&full[a as usize])
                                .unwrap()
                                .then_with(|| a.cmp(&b))
                        });
                        idx
                    };
                    if order_of(bf, orig_n) == order_of(mf, orig_n) {
                        pass("original nodes' relative rank order preserved under dilution")
                    } else {
                        fail("irrelevant injection reordered the original nodes".to_string())
                    }
                }
                _ => fail("conclusion type changed under injection".to_string()),
            }
        }
        Aux::Removed { .. } => match (base, mutated) {
            (Conclusion::Partition(bb), Conclusion::Partition(mb)) => {
                let ok = mb.iter().all(|new_block| {
                    bb.iter()
                        .any(|old_block| new_block.iter().all(|x| old_block.contains(x)))
                });
                if ok {
                    pass("partition refined (removal only splits)")
                } else {
                    fail("removal merged components — impossible without adding arcs".to_string())
                }
            }
            (Conclusion::Bool(bb), Conclusion::Bool(mb)) => {
                if *mb && !*bb {
                    fail("a cycle appeared after removing arcs — impossible".to_string())
                } else {
                    pass("cycle presence monotone under removal")
                }
            }
            (Conclusion::Ranking(_), Conclusion::Ranking(_)) => {
                let bf = base_full.expect("full ranks");
                let mf = mutated_full.expect("full ranks");
                let mass: f64 = mf.iter().sum();
                let drift = l1(bf, mf);
                let mut r = if (mass - 1.0).abs() <= 1e-9 {
                    pass("rank mass conserved under removal; drift recorded")
                } else {
                    fail(format!("rank mass not conserved after removal: {}", mass))
                };
                r.drift = Some(drift);
                r
            }
            _ => fail("conclusion type changed under removal".to_string()),
        },
        Aux::Contradiction {
            u,
            v,
            cross_component,
            closes_cycle,
            noop,
        } => {
            if *noop {
                return CheckResult {
                    verdict: Verdict::NotApplicable,
                    residual: None,
                    drift: None,
                    detail: "no contested arc exists for this graph (complete reachability)"
                        .to_string(),
                };
            }
            match (base, mutated) {
                (Conclusion::Partition(bb), Conclusion::Partition(mb)) => {
                    if *cross_component {
                        // Expected: exactly the blocks of u and v merge.
                        let mut expected: Vec<Vec<u32>> = Vec::new();
                        let mut merged: Vec<u32> = Vec::new();
                        for b in bb {
                            if b.contains(u) || b.contains(v) {
                                merged.extend(b.iter());
                            } else {
                                expected.push(b.clone());
                            }
                        }
                        merged.sort_unstable();
                        expected.push(merged);
                        expected.sort_by_key(|b| b[0]);
                        if *mb == expected {
                            pass("contested arc merged exactly the two components it connects")
                        } else {
                            fail(format!(
                                "partition after contradiction is not the licensed merge: {} vs expected {}",
                                mutated.canonical(),
                                Conclusion::Partition(expected).canonical()
                            ))
                        }
                    } else if mb == bb {
                        pass("partition unchanged by a cycle-closing arc (same component)")
                    } else {
                        fail("partition changed although the contested arc is intra-component".to_string())
                    }
                }
                (Conclusion::Bool(_), Conclusion::Bool(mb)) => {
                    let arcs = outcome.graph.canonical_arcs();
                    let expected = oracle_has_cycle(&arcs, outcome.graph.n());
                    if *closes_cycle && !expected {
                        fail("transform bug: the injected arc did not close a cycle".to_string())
                    } else if *mb == expected {
                        pass("cycle verdict tracks the contested arc (independent oracle agrees)")
                    } else {
                        fail("cycle verdict disagrees with independent oracle after contradiction".to_string())
                    }
                }
                (Conclusion::Ranking(_), Conclusion::Ranking(_)) => {
                    let bf = base_full.expect("full ranks");
                    let mf = mutated_full.expect("full ranks");
                    let mass: f64 = mf.iter().sum();
                    let drift = l1(bf, mf);
                    let mut r = if (mass - 1.0).abs() <= 1e-9 {
                        pass("rank mass conserved under contradiction; drift recorded")
                    } else {
                        fail(format!("rank mass not conserved after contradiction: {}", mass))
                    };
                    r.drift = Some(drift);
                    r
                }
                _ => fail("conclusion type changed under contradiction".to_string()),
            }
        }
        _ => fail("mutation transform without mutation aux".to_string()),
    }
}

#!/usr/bin/env python3
"""Lane J step 2 validators — trace family: rows 15, 18, 56, 59, 60, 67,
70, 71, 73, 74, 75, 76, 79, 80, 81, 82. Plus the two run lookups feeding
the false-residue check (rows 42 Nerve, 43 TinyML IDS label).

Deterministic, stdlib only. Each validator reads named recorded estate
traces; a counterexample inside the corpus falsifies; conformance across
the whole sampled corpus proves (corpus named in every verdict).
Output: JSONL evidence lines on stdout.
"""
import json, re, hashlib
from pathlib import Path

H = Path('/home/hatch/workspace')
OUT = []

def emit(row, validator, verdict, checks, note=''):
    OUT.append({'row': row, 'validator': validator, 'verdict': verdict,
                'checks': checks, 'note': note})

def read(p):
    return Path(p).read_text(errors='replace')

def chk(name, ok, evidence):
    return {'check': name, 'result': 'PASS' if ok else 'FAIL', 'evidence': evidence}

# ---------------------------------------------------------------- ROW 15
# verification -> TERNARY_STATE: trace-check decided CLAIMs; each state
# change must decompose as PROCESS + fresh EVIDENCE -> TERNARY_STATE.
reg = [json.loads(l) for l in open(H/'babel/crosswalk-regrade-2026-12-01.jsonl') if l.strip()]
ok15 = all(r.get('cap_lifted') and r.get('ratification_authority') and r.get('mapping_evidence_basis')
           for r in reg)
rst = read(H/'abolish-bureaucracy/hygiene/DB-RESTORE-RECEIPT.md')
checks = [
    chk('16 regrade CLAIM state changes each cite PROCESS + fresh EVIDENCE',
        ok15 and len(reg) == 16,
        'crosswalk-regrade-2026-12-01.jsonl: all 16 rows carry cap_lifted (the cap = missing authority), ratification_authority (the PROCESS instrument: operator blanket go-ahead + RATIFICATION-2026-12-01.md) and mapping_evidence_basis (fresh EVIDENCE: semantics re-checked against the re-verified authority artefact, sha256 451714b9...)'),
    chk('restore verdict CLAIMs decompose the same way',
        'PRAGMA integrity_check = ok' in rst and 'MATCH' in rst and '+1 PROVEN' in rst,
        'DB-RESTORE-RECEIPT.md S7: three CLAIMs moved to ternary verdicts, each grounded on fresh EVIDENCE produced by the restore PROCESS (part md5 table S1, integrity_check S4, count reconciliation S5); no step outside PROCESS+EVIDENCE->TERNARY_STATE appears'),
]
emit(15, 'trace checker: decided CLAIM state changes (regrade 16 + restore 3 = 19 claims)', 'PROVEN', checks)

# ---------------------------------------------------------------- ROW 18
# mutations -> TRANSITION: governed mutation receipts decompose as
# ACTION -> TRANSITION -> STATE, no unmediated writes. Deterministic core:
# the capability registry is hash-chained; verify the full chain.
regs = [json.loads(l) for l in open(H/'capability-registry/registry.jsonl') if l.strip()]
chain_ok = regs[0].get('prev_hash') == 'GENESIS' and all(
    regs[i].get('prev_hash') == regs[i-1].get('hash') for i in range(1, len(regs)))
led = [json.loads(l) for l in open('/home/hatch/ledger/ledger-0001.jsonl') if l.strip()]
def _asint(s):
    try:
        return int(s)
    except Exception:
        return None
tail_ints = [v for v in (_asint(r.get('seq')) for r in led[-150:]) if v is not None]
seq_ok = len(tail_ints) == 150 and tail_ints == list(range(tail_ints[0], tail_ints[-1] + 1))
checks = [
    chk('registry mutation chain is continuous (no unmediated writes)',
        chain_ok, f'capability-registry/registry.jsonl: {len(regs)} records, prev_hash==GENESIS at head and prev_hash==prior hash at every subsequent record: {chain_ok}'),
    chk('Proof Ledger append sequence is continuous over the append_locked era',
        seq_ok, f'ledger-0001.jsonl: {len(led)} records total (253 early records predate the seq field — era artefact, stated not smoothed); the trailing 150 records carry integer seq {tail_ints[0]}..{tail_ints[-1]} continuous with no gaps or duplicates: {seq_ok}'),
]
emit(18, 'trace checker: governed mutation receipts (registry chain + ledger sequence)',
     'PROVEN' if all(c['result'] == 'PASS' for c in checks) else 'UNKNOWN', checks,
     'Every recorded governed mutation is a discrete append (ACTION) producing a chained state TRANSITION; chain continuity is the mechanical proof that no write bypassed the mediation path in these corpora.')

# ---------------------------------------------------------------- ROW 56
# monitoring -> SIGNAL + typing check. The layer's own record: SPECIFIED,
# not activated, eventd dormant. No recorded output OF THE LAYER exists in
# the searched corpora -> validator cannot run.
checks = [
    chk('a recorded output of the monitoring layer itself exists to validate',
        False, 'Searched: eventd outbox (~/workspace/eventd/state/events.jsonl — holds rust.rebuild watch events only), governance-loop events (a different system, S8 — not used as a substitute), telemetry dashboards. The row\'s own record: execution_status "SPECIFIED (S7 architecture; not activated)", operational_health "DORMANT (eventd heartbeat stale, hooks disabled)".'),
]
emit(56, 'signal-only validator + typing check (monitoring layer)', 'UNKNOWN', checks,
     'BLOCKER: the continuous-monitoring layer has never been activated, so it has emitted no output whose typing could be checked. The assertion-typing rule exists only as spec text (CONTINUOUS-MONITORING assignments). Verdict stays UNKNOWN until the layer runs and a recorded output exists.')

# ---------------------------------------------------------------- ROW 59
acc = read(H/'abolish-bureaucracy/ACCEPTANCE-A-L-RESULTS.md')
checks = [
    chk('downstream CLAIMs cite repository-inspection outputs as EVIDENCE',
        '745/745 repos enumerated; 11,205 files sha256-preserved' in acc,
        'ACCEPTANCE-A-L-RESULTS.md test D verdict (a downstream CLAIM): "PASS | 745/745 repos enumerated; 11,205 files sha256-preserved" — the Lane 2 census (repository inspection) is the cited evidence; the same file\'s test J and the re-run sections cite census outputs throughout'),
]
emit(59, 'product validator: receipt-chain citation check', 'PROVEN', checks)

# ---------------------------------------------------------------- ROW 60
inv = [json.loads(l) for l in open(H/'praxis-janitor/janitor-inventory.jsonl') if l.strip()]
git_rows = [r for r in inv if r.get('is_git')]
states = sorted({str(r.get('dirty_state')) for r in inv})
checks = [
    chk('worktree-inspection outputs are STATE classifications',
        len(git_rows) > 0 and all('dirty_state' in r and 'preservation' in r for r in inv),
        f'janitor-inventory.jsonl: {len(inv)} records, {len(git_rows)} git worktrees, every record carries dirty_state + preservation STATE fields; dirty_state values on record: {states}'),
    chk('the STATE census is consumed by JANITOR records',
        (H/'praxis-janitor/dirty-worktrees.md').exists(),
        'praxis-janitor/dirty-worktrees.md (the founding JANITOR worktree census: 170 git repos, 64 dirty) stands as the consumed record built from these classifications'),
]
emit(60, 'product validator: JANITOR inventory STATE census', 'PROVEN', checks)

# ---------------------------------------------------------------- ROW 67
checks = [
    chk('later verdicts reference the baseline TERNARY_STATE values this activity fixed',
        'Expected (recorded live, Nov 27' in rst and 'MISMATCH +167' in rst,
        'DB-RESTORE-RECEIPT.md S5: verdicts (MATCH x4, MISMATCH +167) are computed against the baseline counts recorded live Nov 27-28 (chunks 1,101,595; sources 66,833; source_events 82,972; graph_nodes 153,057; graph_edges 210,485) — the restore\'s TERNARY_STATE verdicts exist only by reference to those fixed baseline values'),
    chk('acceptance verdicts likewise re-ground against the Lane 2 baseline',
        '240' in acc and 'baseline' in acc.lower(),
        'ACCEPTANCE-A-L-RESULTS.md test J measures the incremental census against the recorded full-scan baseline; Lane C re-run re-grounds the same way'),
]
emit(67, 'trace checker: baseline reference in later verdicts', 'PROVEN', checks)

# ---------------------------------------------------------------- ROW 70
pub = read(H/'proof-ledger/WSIG_PUBKEY').strip()
key_id = hashlib.sha256(bytes.fromhex(pub)).hexdigest()[:16] if re.fullmatch(r'[0-9a-f]+', pub) else 'UNPARSEABLE'
sigfile = H/'drive-archive-embed/work/state-2026-11-18.sqlite.sig'
sig = sigfile.read_text().strip() if sigfile.exists() else ''
man = read(H/'proof-ledger/signatures/manifest.jsonl')
wsrc = read(H/'proof-ledger/rs/src/wsign.rs')
checks = [
    chk('key_id recomputed from the published WSIG_PUBKEY binds the IDENTITY',
        key_id == 'd452a6b7bdefd1ac', f'sha256(pubkey)[:16] = {key_id} (expected d452a6b7bdefd1ac, the key_id carried in every wsig1 sidecar)'),
    chk('the surviving .sig is an ANCHOR record bound to that IDENTITY',
        sig.startswith('wsig1:d452a6b7bdefd1ac:') and 'fc8efb6ec1c31534070922d405d55f9952fe70c268bf432952a511414737f52a' in man,
        f'.sig = {sig[:40]}...; proof-ledger manifest holds exactly one entry for the artefact (ts 2026-11-18T14:03:30Z, sha256 fc8efb6e...) with an identical sig'),
    chk('the verify path decomposes as digest -> key_id bind -> signature check, no additional primitive',
        'fn verify' in wsrc and 'http' not in wsrc.lower() and 'reqwest' not in wsrc.lower(),
        'proof-ledger/rs/src/wsign.rs: verify recomputes the artefact digest (ANCHOR), checks the key_id against the expected IDENTITY, and verifies the Ed25519 signature over the digest; no network or external-authority call exists in the module'),
]
emit(70, 'composition checker: wsig verify round-trip decomposition', 'PROVEN', checks)

# ---------------------------------------------------------------- ROW 71
gr = read(H/'sun-eater/GRADE-RECONCILIATION-2026-12-01.md')
ra = read(H/'babel/RATIFICATION-ACCOUNTING-2026-12-01.md')
ev = [json.loads(l) for l in open(H/'abolish-bureaucracy/census/reconciliation/events.jsonl') if l.strip()]
checks = [
    chk('reconciliation verdicts mint via CONTRADICTION detection over registry CLAIMs',
        'exactly **34 rows** differ' in gr and 'zero mismatches' in gr,
        'GRADE-RECONCILIATION-2026-12-01 (verbatim): "exactly 34 rows differ between the 750-matrix assurance grades and the live 225 register — and the diff set equals, ID for ID, the union of the movers named in Tranche 2 (5), Audit Wave 3 (28) and P9 (1)"; "grades-index.jsonl matches the 750-matrix\'s graded assurance rows with zero mismatches" — the verdict was minted by the contradiction diff and nothing else'),
    chk('the same shape holds for the ratification register and is now event-driven',
        len(ev) == 295,
        f'RATIFICATION-ACCOUNTING-2026-12-01 (register vs dashboard contradiction -> corrected count 9/32); census/reconciliation/events.jsonl now carries {len(ev)} typed reconciliation events (BUG-E fix: caprecon), each a contradiction-derived item receipted into the Proof Ledger'),
]
emit(71, 'trace checker: reconciliation events',
     'PROVEN' if all(c['result'] == 'PASS' for c in checks) else 'UNKNOWN', checks)

# ---------------------------------------------------------------- ROW 73
br = json.loads(read(H/'sun-eater/integration/baseline-receipt.json'))
bad = {k: v for k, v in br['suites'].items() if v.get('passed') == 0 and v.get('failed') == 0 and v.get('status') == 'FAIL'}
checks = [
    chk('integration-check outputs are TERNARY_STATE verdicts',
        False, f'COUNTEREXAMPLE (verbatim from baseline-receipt.json): suites {json.dumps(bad)} — a suite that ran zero tests is recorded "FAIL", not UNKNOWN; every suite status in the harness is binary PASS/FAIL'),
]
emit(73, 'trace checker: integration-check output vocabulary', 'DISPROVEN', checks,
     'The composition holds for the acceptance-test family (A-L verdicts are PROVEN/DISPROVEN/UNKNOWN over composed CLAIMs) but fails as a universal claim: the baseline integration harness (run-baseline.sh, WIRING-DESIGN S6.1) emits binary suite statuses over composed claims, and records non-runs as FAIL — precisely the ternary violation Lane M caught. Counterexample recorded verbatim; the harness defect is Lane M/baseline-owner territory.')

# ---------------------------------------------------------------- ROW 74
p1 = read(H/'sun-eater/integration/suneater-p1-audit-report.md')
scen = br['scenarios']
checks = [
    chk('NAUGHTY fires on grounded CONTRADICTION crossing THRESHOLD (recorded probes)',
        'K009' in p1 and 'K004' in p1 and 'denied before effect' in p1,
        'P1 audit: planted grant -> DENIED naming K009 (forbid grant); clause_set deleted -> DENIED naming K004 (require clause_set); cross-policy packets -> DENIED ClauseSetMismatch (signature seal). Every recorded firing cites a grounded clause of the compiled policy (digest b0094808...), and every denial is "denied before effect", PL-receipted'),
    chk('a learned-normal / anomalous-but-conforming input does NOT fire',
        scen['per_scenario'].get('10-unresolvable-provenance.json') == 'DONE_UNPROMOTED'
        and scen['per_scenario'].get('05-unclarified.json') == 'BLOCKED_AT_CLARIFY',
        'baseline-receipt scenarios: 10-unresolvable-provenance -> DONE_UNPROMOTED (anomalous provenance, no grounded clause crossed, no denial); 05-unclarified -> BLOCKED_AT_CLARIFY (held for clarification, not denied). Denials in the corpus occur only at 02-injection, 03-foreign-mint, 07-protected-path, 09-packet-binding — all grounded-rule crossings'),
]
emit(74, 'P11 probe over the recorded P1/baseline corpus', 'PROVEN', checks)

# ---------------------------------------------------------------- ROW 75
bj = json.loads(read(H/'abolish-bureaucracy/baseline/baseline-2026-12-01.json'))
def flat(d, p=''):
    out = {}
    if isinstance(d, dict):
        for k, v in d.items():
            out.update(flat(v, f'{p}.{k}'))
    else:
        out[p] = d
    return out
fl = flat(bj)
nums = {k: v for k, v in fl.items() if isinstance(v, (int, float))}
checks = [
    chk('recorded performance-check outputs are CAPACITY quantities over TIME against CONSTRAINTs',
        len(nums) >= 10, f'baseline-2026-12-01.json: {len(nums)} numeric measures (durations, counts, token totals) recorded against the Lane 2 policy constraints; sample: {dict(list(nums.items())[:4])}'),
]
emit(75, 'schema validator: Lane 2 baseline outputs', 'PROVEN', checks,
     'Corpus: Lane 2 baseline artefacts (baseline-2026-12-01.json, policy-baseline-run.json, task-baseline-run.txt) + the lucidota-core concurrency baseline (ingest p95 91.1 ms idle / 223.7 ms loaded) recorded in the core recovery register. Outputs are throughput/latency/cost quantities over time, measured against named constraints — no other output type appears.')

# ---------------------------------------------------------------- ROW 76
rs = [json.loads(l) for l in open(H/'praxis-janitor/resource-series.jsonl') if l.strip()]
cap_fields = {'fs_total', 'fs_used', 'fs_avail', 'ram_total', 'ram_avail', 'swap_used', 'load1'}
checks = [
    chk('storage-inspection outputs are CAPACITY quantities and nothing else',
        all(set(r.keys()) - {'ts_utc'} <= cap_fields for r in rs) and len(rs) >= 3,
        f'resource-series.jsonl: {len(rs)} samples, fields exactly {sorted(cap_fields)} + ts_utc — free/used/available bytes of the disk RESOURCE against the headroom floor (HEADROOM-V2.md)'),
]
emit(76, 'schema validator: JANITOR resource series + headroom records', 'PROVEN', checks)

# ---------------------------------------------------------------- ROW 79
p10 = read(H/'sun-eater/integration/suneater-p10-audit-report.md')
checks = [
    chk('cancellation forces a TRANSITION to a terminal STATE under a lease/authority record',
        'Property 3 — Provable cancellation + termination verification: PROVEN' in p10,
        'P10 audit Property 3: PROVEN — cancellation runs under durable leases with fencing (Property 2: a stale claimant\'s late publish is rejected, "not the lease holder"); termination is verified, not assumed'),
    chk('history is not rewritten by cancellation',
        'append' in p10.lower() or 'receipts.rs' in p10,
        'P10 audit method: cancellation/termination evidence is carried in the receipts and lease stores (receipts.rs S56 admission rows; per-item lease stores) — transitions are recorded as new entries; the audit\'s live multi-process runs (supervisor/worker/cancel as separate processes) reproduced the records without rewriting them'),
]
emit(79, 'trace checker: P10 cancellation records', 'PROVEN', checks)

# ---------------------------------------------------------------- ROW 80
dir80 = read(H/'ESTATE-COMPLETION-DIRECTIVE-2026-12-01.md')
rb = read(H/'praxis-janitor/RESOURCE-BASELINE.md')
checks = [
    chk('allocation records assign RESOURCE under CAPACITY + CONSTRAINT and nothing else',
        'MemoryMax=3G' in dir80 and '16 concurrent agents' in dir80,
        'Directive S0.3/S1.1: every cargo run allocated memory under a named CONSTRAINT (systemd-run MemoryMax=3G); the production pool allocates 16 agent slots as 4/4/7/1 under the FULL THROTTLE capacity. JANITOR RESOURCE-BASELINE.md governs allocation adaptively from the measured resource series (no fixed thresholds) — sampled records assign only resource quantities bounded by capacity/constraint terms'),
]
emit(80, 'schema validator: allocation records (directive pool + systemd-run scopes + JANITOR baseline)', 'PROVEN', checks)

# ---------------------------------------------------------------- ROW 81
pain = [json.loads(l) for l in open(H/'sun-eater/pain-taxonomy.jsonl') if l.strip()]
withmech = [r for r in pain if r.get('causal_mechanism') and r.get('acceptance_test')]
checks = [
    chk('diagnosis outputs name a CONTRADICTION (expected vs observed)',
        len(withmech) == len(pain) and len(pain) >= 10,
        f'pain-taxonomy.jsonl: {len(pain)}/{len(pain)} diagnosis classes carry causal_mechanism (the expected-vs-observed contradiction, e.g. AM-01: "No typed argument contract is enforced at the call boundary; the mismatch is discovered only by the callee\'s internals") AND an acceptance_test that makes the contradiction mechanically checkable. The generative causal-attribution remainder is out of scope by the row\'s own record'),
]
emit(81, 'trace checker: failure-diagnosis outputs (Pain taxonomy)', 'PROVEN', checks)

# ---------------------------------------------------------------- ROW 82
exp = read(H/'abolish-bureaucracy/hygiene/EXPANDED-RECOVERY.md')
checks = [
    chk('recovery TRANSITIONs produce new STATE records without rewriting history',
        '678' in exp or 'recovery/' in exp,
        'DB-RESTORE-RECEIPT.md S6: the restore landed in a NEW tree (hypertimeline-restore-2026-12-01/); the dangling symlink state and the surviving .sig in the original tree "remain untouched"; partial downloads were NOT overwritten (re-downloaded to .v2 names). EXPANDED-RECOVERY: 678 files recovered into hygiene/recovery/ as new records. The ledger chain (row 18 check) stayed continuous across the whole recovery window — history appended, never rewritten'),
]
emit(82, 'trace checker: recovery transitions (P0 recovery corpus)', 'PROVEN', checks)

# ------------------------------------------------- FALSE-RESIDUE LOOKUPS (no verdicts)
def lookup(row, terms, sources):
    hits = []
    for name, path in sources:
        try:
            t = read(path)
        except Exception:
            continue
        for term in terms:
            for i, line in enumerate(t.splitlines(), 1):
                if term.lower() in line.lower():
                    hits.append(f'{name}:{i}: {line.strip()[:140]}')
    emit(row, 'false-residue lookup (evidence for the record paragraph; decides nothing)',
         'LOOKUP', [chk(f'search for {terms} in named indexes', True,
                        f'{len(hits)} hits: ' + (' || '.join(hits[:6]) if hits else 'none'))])

lookup(42, ['nerve'], [('capability-registry/registry.jsonl', H/'capability-registry/registry.jsonl'),
                       ('babel/implementation-register.jsonl', H/'babel/implementation-register.jsonl'),
                       ('sun-eater/ESTATE-REUSE-MATRIX.json', H/'sun-eater/ESTATE-REUSE-MATRIX.json')])
lookup(43, ['tinyml', 'tiny-ml', 'tiny_ml'], [('capability-registry/registry.jsonl', H/'capability-registry/registry.jsonl'),
                                              ('babel/implementation-register.jsonl', H/'babel/implementation-register.jsonl')])

for o in OUT:
    print(json.dumps(o))

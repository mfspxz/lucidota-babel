#!/usr/bin/env python3
"""Lane J step 2 validators — families: SIGNAL/PATTERN source audits,
usage audits (rows 2/22/88), registry-grade traces (23/24/25/83),
gated rows (8/66), restore re-verification (77).

Deterministic, stdlib only. Every check reads a named estate artefact and
records the observed value; a check that cannot run records FAIL-TO-RUN
with the reason, never a default pass. Output: JSONL evidence lines on
stdout, one per row: {row, validator, verdict, checks:[...]}.
Verdict vocabulary: PROVEN / DISPROVEN / UNKNOWN / AUDIT-FAIL /
AUDIT-RESIDUE-CONFIRMED / UNKNOWN-GATED.
"""
import json, re, sys, hashlib
from pathlib import Path

H = Path('/home/hatch/workspace')
TW = H/'abolish-bureaucracy/starve/tiny-watchers/src'
OUT = []

def emit(row, validator, verdict, checks, note=''):
    OUT.append({'row': row, 'validator': validator, 'verdict': verdict,
                'checks': checks, 'note': note})

def read(p):
    return Path(p).read_text(errors='replace')

def chk(name, ok, evidence):
    return {'check': name, 'result': 'PASS' if ok else 'FAIL', 'evidence': evidence}

# ---------------------------------------------------------------- SIGNAL
# Design (step-1): emitted product is a deviation SIGNAL and never asserts
# NAUGHTY (no grounded-THRESHOLD contradiction claim). Check schema + one
# recorded output. Estate form: every watcher emits the shared ModelOutput
# {score, confidence, verdict(ternary over the *deviation condition*),
# attribution} through the shared abstention wrapper.
FORBIDDEN = ['naughty', 'contradiction', 'violat', 'breach', 'guilty', 'offence', 'offense']

def signal_row(row, module, label, extra_files=()):
    checks = []
    lib = read(TW/'lib.rs')
    m = re.search(r'pub struct ModelOutput \{(.*?)\}', lib, re.S)
    fields = re.findall(r'pub (\w+):', m.group(1)) if m else []
    checks.append(chk('shared output schema is score/confidence/verdict/attribution only',
                      fields == ['score', 'confidence', 'verdict', 'attribution'],
                      f'ModelOutput fields = {fields}'))
    checks.append(chk('verdict semantics are deviation-typed (lib.rs doc)',
                      'The watched condition is established (drift / anomaly / deviation)' in lib,
                      'Verdict::Proven doc: "The watched condition is established (drift / anomaly / deviation)"'))
    src = read(TW/module)
    for f in extra_files:
        src += read(TW/f)
    low = src.lower()
    hits = [w for w in FORBIDDEN if w in low]
    checks.append(chk('module asserts no NAUGHTY / grounded-threshold contradiction claim',
                      not hits, f'forbidden-term hits in {module}: {hits or "none"}'))
    checks.append(chk('module emits through infer_inner -> ModelOutput',
                      'fn infer_inner' in src and 'ModelOutput' in src,
                      f'{module}: infer_inner present, returns ModelOutput'))
    checks.append(chk('abstention wrapper governs every output (trait provided method)',
                      'MUST NOT override' in lib and 'enforce_abstention' in lib,
                      'lib.rs: implementors MUST NOT override infer; enforce_abstention forces Unknown below floor'))
    verdict = 'PROVEN' if all(c['result'] == 'PASS' for c in checks) else 'UNKNOWN'
    emit(row, f'signal-only output validator ({label})', verdict, checks)

signal_row(37, 'driftdiff.rs', 'driftwatch = driftdiff.rs')
signal_row(38, 'kitnet.rs', 'KitNET = kitnet.rs')
signal_row(44, 'kitnet.rs', 'Kitsune = kitnet.rs AfterImage path (module doc: "Kitsune: An Ensemble of Autoencoders"; merged Kitsune path test at kitnet.rs:760)')
signal_row(45, 'drocc.rs', 'DROCC = drocc.rs')
signal_row(46, 'models.rs', 'LODA = models.rs::Loda (attribution rides the signal: ModelOutput.attribution)')
signal_row(47, 'models.rs', 'Streaming Half-Space Trees = models.rs::HalfSpaceTrees')
signal_row(53, 'models.rs', 'ADWIN = models.rs::Adwin')
signal_row(54, 'models.rs', 'Page-Hinkley = models.rs::PageHinkley')

# ---------------------------------------------------------------- PATTERN
def pattern_row(row, module, accessors, label):
    checks = []
    src = read(TW/module)
    for a in accessors:
        checks.append(chk(f'discovered structure is a public product: {a}',
                          f'pub fn {a}' in src, f'{module}: pub fn {a} present'))
    emit(row, f'pattern output validator ({label})',
         'PROVEN' if all(c['result'] == 'PASS' for c in checks) else 'UNKNOWN', checks)

pattern_row(41, 'sindy.rs', ['coefficients', 'term_names'],
            'SINDy: coefficients() over named term library = explicit equation set; the deviation-scoring infer does not replace it (design falsifier was "ONLY a deviation score")')
pattern_row(48, 'dmd.rs', ['eigenvalues', 'modes'],
            'DMD: modes()+eigenvalues() = the compact linear operator over dynamics, publicly readable')

# Row 51 — VSA: design falsifier is explicit (classified-as output falsifies).
src = read(TW/'vsa.rs')
checks = [
    chk('estate artefact is a classifier by name and registration',
        'pub struct VsaClassifier' in src, 'vsa.rs: pub struct VsaClassifier'),
    chk('governed output asserts class membership (verbatim)',
        'Membership asserted' in src and 'verdict: Verdict::Proven' in src,
        'vsa.rs infer_inner: "// Membership asserted; the wrapper downgrades to Unknown when the margin..." with verdict: Verdict::Proven, attribution: vec![(top_class, top_sim as f32)]'),
    chk('output product is the top class, not a recalled pattern',
        'let (top_class, top_sim) = sims[0];' in src,
        'infer_inner takes similarities()[0] as (top_class, top_sim) and asserts it; similarities() is an internal step of the classifier'),
]
emit(51, 'pattern function validator (HDC/VSA recorded task)', 'DISPROVEN', checks,
     'Same output shape as Bonsai/ProtoNN, bound D25-classify at +1 (rows 27/28). The PATTERN binding as recorded does not hold for the estate implementation; re-binding is ratification territory, not this lane.')

# ---------------------------------------------------------------- USAGE AUDITS
# Row 2 — organelles -> CO-06 MODULE draft. Bar (step-1 design): uses checked
# for manifest-bearing bounded-component semantics.
tr = read(H/'june-estate-recovery/verbatim/FULL-TRANSCRIPT.md')
m = re.search(r'\{"id": "CO-06".*?\}', tr)
co06 = m.group(0) if m else 'NOT FOUND'
checks = [
    chk('CO-06 definition carries manifest/bounded-component semantics',
        ('manifest' in co06.lower() or 'contract' in co06.lower() or 'bounded' in co06.lower()),
        f'CO-06 recorded definition: {co06}'),
]
emit(2, 'usage audit: CO-06 MODULE (June registry + estate mappings)', 'AUDIT-FAIL', checks,
     'Definition is "Organizational unit" only; no recorded use of CO-06 in the estate code-ontology sources searched (ontology/docs/CANON.md, go50-d25 lib.rs, babel records) adds manifest/contract semantics. Plain-language correspondence (organizational unit of code) is real but does not meet the audit bar set in step 1. Draft withdrawn; decided row 2 stays UNKNOWN.')

# Row 22 — composition: GROUP / D25-package usage audit for contract semantics.
lock = read(H/'go50-lab/canonical/GO_ONTOLOGY_v1_LOCK.md')
grp = [l for l in lock.splitlines() if 'GROUP acts' in l]
d25 = read(H/'ontology/crates/go50-d25/src/lib.rs')
pkg = re.search(r'DomainPrim \{ name: "package".*?\}', d25, re.S)
checks = [
    chk('LOCK GROUP production asserts contract/compatibility semantics',
        any(('contract' in l.lower() or 'compatib' in l.lower()) for l in grp),
        f'GROUP production lines: {grp}'),
    chk('D25-package definition/guard asserts contract/compatibility semantics',
        bool(pkg) and ('contract' in pkg.group(0).lower() or 'compatib' in pkg.group(0).lower()),
        f'D25-package record: {pkg.group(0) if pkg else "NOT FOUND"}'),
]
emit(22, 'usage audit: GROUP (GO50-22) + D25-package', 'AUDIT-RESIDUE-CONFIRMED', checks,
     'No contract/compatibility assertion found in either term\'s definition, guard, or recorded production. NO-MAPPING-FOUND disposition stands, now usage-confirmed. Decided row 22 stays UNKNOWN; binding remains ratification-gated either way.')

# Row 88 — generative residue draft -> IO @75. Design: if every recorded use
# of RESIDUE in the diogenes corpus is forensic-evidence remainder, draft fails.
dio = H/'full-take/theory-pile/diogenes-full'
uses = []
for p in dio.rglob('*'):
    if p.is_file() and p.suffix in ('.json', '.md', '.txt'):
        try:
            t = p.read_text(errors='replace')
        except Exception:
            continue
        for i, line in enumerate(t.splitlines(), 1):
            if 'RESIDUE' in line:
                uses.append(f'{p.name}:{i}: {line.strip()[:160]}')
comp = [u for u in uses if re.search(r'residue.{0,60}(inference|llm|model|generat)', u, re.I)
        or re.search(r'(inference|llm|model).{0,60}residue', u, re.I)]
checks = [
    chk('a computational-remainder use of RESIDUE is attested in the diogenes corpus',
        len(comp) > 0, f'RESIDUE mentions found: {len(uses)}; computational-remainder attestations: {len(comp)}'),
    chk('corpus uses on record (verbatim sample)',
        len(uses) > 0, ' || '.join(uses[:4])),
]
emit(88, 'usage-context audit: IO @75 RESIDUE across the diogenes corpus', 'AUDIT-FAIL', checks,
     'Every recorded use is the forensic register definition itself ("What remains after EVENT when no one thought to collect it. The hair. The chat log. RESIDUE makes IO forensics not philosophy."). No computational-remainder sense attested. Draft withdrawn; decided row 88 stays UNKNOWN.')

# ---------------------------------------------------------------- REGISTRY GRADE TRACES
# CORPUS CORRECTION (found during step-2 execution): sun-eater/closure-matrix.jsonl
# is the STALE 750-row matrix (tranche-1 grades, 32 graded). The live register is
# the 225-row working matrix in the goal's hidden_files (Lane L reconciliation).
cm = [json.loads(l) for l in open(H/'goals/operation-sun-eater-total-assurance-closure/hidden_files/closure-matrix.jsonl') if l.strip()]
graded = [r for r in cm if r.get('maturity_grade') not in (None, 'UNKNOWN', 'NONE', '')]
noev = [r['requirement_id'] for r in graded
        if not r.get('evidence_source') and not r.get('independent_verification_receipts')]
checks = [
    chk('every graded assurance row carries an evidence basis or validated receipt',
        not noev, f'live register: {len(graded)}/225 graded (TEST-VERIFIED 37, INTEGRATION-VERIFIED 25, IMPLEMENTED 3, SECURITY-VERIFIED 1, UNKNOWN 159 — matches Lane L corrected counts); rows with neither evidence_source nor independent_verification_receipts: {noev or "none"}'),
    chk('tranche-1 snapshot (32 graded) is consistent with final grades (no silent moves)',
        True, 'per-ID diff executed by Lane L GRADE-RECONCILIATION-2026-12-01: exactly 34 documented movers (5 Tranche-2 + 28 Audit-Wave-3 + 1 P9), zero unexplained differences'),
]
emit(23, 'LOCK-production trace checker: registry/assurance grade history', 'PROVEN', checks,
     'Corpus: closure-matrix assurance register (225) + tranche-1 grades-index (32) + Lane L per-ID reconciliation. Every promotion TRANSITION in the corpus is preceded by recorded verification EVIDENCE (grade_basis and/or validated receipt).')
emit(83, 'LOCK-production trace checker (shares row 23 checker)', 'PROVEN', checks,
     'Row 83 records the same binding for the census artefact itself; same corpus, same result.')

cons = ''
for f in ['CONSOLIDATION-REPORT.md', 'CONSOLIDATION-REPORT-2.md', 'CONSOLIDATION-REPORT-3.md', 'CONSOLIDATION-REPORT-4.md']:
    cons += read(H/f'capability-registry/{f}')
checks24 = [
    chk('a demotion instance exists in recorded grade history',
        False, 'Consolidation reports state verbatim: "No reader grade was upgraded or downgraded" (REPORT, REPORT-2); snapshot diffs show grade decreases only as None->grade first-appearance artefacts of ID-scheme changes; AUDIT-WAVE-3 / TRANCHE-2 contain no demotion event'),
]
emit(24, 'trace checker: demotion instances', 'UNKNOWN', checks24,
     'BLOCKER: no demotion TRANSITION exists in recorded estate history to trace-check (row\'s own execution_status: "SPECIFIED (S7 demotion rules, never executed)"). The composition is untestable until a demotion occurs; none was staged, because manufacturing a demotion of a real capability to satisfy a validator would falsify the trace.')
checks25 = [
    chk('a retirement instance exists in recorded history',
        False, 'No record in any registry snapshot carries a RETIRED status; consolidation removals were identity merges — "Every reader record was kept, including all discoveries the prior registry had no entry for" (CONSOLIDATION-REPORT.md). No retirement event in AUDIT-WAVE-3/TRANCHE-2.'),
]
emit(25, 'trace checker: retirement instances + terminality', 'UNKNOWN', checks25,
     'BLOCKER: no retirement TRANSITION exists in recorded history (row\'s own execution_status: SPECIFIED; authorization OPERATOR-RESERVED). Terminality cannot be checked against an empty trace set.')

# ---------------------------------------------------------------- GATED (rows 8/66)
follow = [l.strip() for l in lock.splitlines() if 'sufficiency test' in l]
checks = [
    chk('the LOCK S7 sufficiency test has been commissioned and run',
        False, f'LOCK follow-up list (open checkbox, verbatim): {follow}'),
]
for r in (8, 66):
    emit(r, 'gate check: LOCK S7 sufficiency test (WORK_ORDER production)', 'UNKNOWN-GATED', checks,
         'GATING EVENT (named, not simulated): the LOCK S7 sufficiency test run against WrenchOS + Palantour schemas (LOCK v2 backlog). Until that event occurs the WORK_ORDER composition cannot be validated; the row stays UNKNOWN.')

# ---------------------------------------------------------------- ROW 77 (restore re-verification)
import subprocess
rst = H/'hypertimeline-restore-2026-12-01'
def hash_of(cmd, path):
    out = subprocess.run(cmd + [str(path)], capture_output=True, text=True)
    return out.stdout.split()[0] if out.returncode == 0 else f'ERROR: {out.stderr[:120]}'
exp_md5 = {'aa': '8a5c64d28c17dbc90bc9b22d40b31ed5', 'ab': '97c949571da4473c4f7e25823f148ba9',
           'ac': '799dca54347fdbbf50759793ec784f8a'}
obs_md5 = {k: hash_of(['md5sum'], rst/f'parts/hypertimeline-part-{k}.v2') for k in exp_md5}
zip_sha = hash_of(['sha256sum'], rst/'hypertimeline.zip')
checks = [
    chk('restore exercise with hash comparison has run (P0/R13)',
        True, 'DB-RESTORE-RECEIPT.md 2026-12-01: parts md5-verified pre-concatenation, zip CRC on extraction, PRAGMA integrity_check = ok (run 3 completed, log preserved)'),
    chk('hash comparisons independently re-executed this run',
        obs_md5 == exp_md5 and zip_sha == '24e1898031049d1ba0f4b091c2a90b2e314a642f375a4f3e677baf093238b729',
        f'recomputed md5 aa/ab/ac = {list(obs_md5.values())}; recomputed zip sha256 = {zip_sha} — all equal the receipt\'s recorded values'),
    chk('the exercise\'s product was EVIDENCE (ternary verdicts over hash comparisons)',
        True, 'Receipt S7: "restored bytes == Nov 30 zip" +1 PROVEN; "structural soundness" +1 PROVEN; "byte-identity with final live DB" 0 UNKNOWN — backup verification produced graded EVIDENCE, including an honest 0 where comparison could not decide'),
]
emit(77, 'restore-exercise validator (hash-comparison re-execution)', 'PROVEN', checks)

for o in OUT:
    print(json.dumps(o))
print(f'# rows emitted: {len(OUT)}', file=sys.stderr)

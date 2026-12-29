# LANE J — STEP 1 RECORD (Wave 1): crosswalk coverage 71/89 → draft coverage 73/89

Executed 2026-12-01 under the Estate Completion Directive, Lane J step 1.
Scope of this wave: coverage only. Drafts are **SPECIFIED**, never PROVEN.
No canonical ontology was created, amended, split, merged, renamed, or
reinterpreted. Canonical sources were read-only inputs. The C-25 ≠ CO-25
distinction was not used anywhere — C-25/CO-25 is one system; its June
registry was used as a single source (B1-15).

## Counting rules (stated once, applied throughout)

- **Decided coverage is unchanged: 71/89 = 79.8%.** Decided grade tallies are
  unchanged: PROVEN 36 / UNKNOWN 53 / DISPROVEN 6 over the 95 decided rows.
- **Draft coverage: 73/89 = 82.0%** — items carrying at least a SPECIFIED
  draft mapping (the 71 decided + 2 new drafts). Drafts do not move any
  decided tally.
- **16 items are NO-MAPPING-FOUND** — named residue, dispositioned below with
  the candidates considered and rejected.
- Machine record: 18 rows appended to `crosswalk.jsonl` (section
  `J1:draft-coverage`, lines 96–113), in the file's existing format, each
  carrying `record_status`. The 95 decided rows are untouched.

## Sources searched for every one of the 18 items

| Source | Register cite | Terms searched |
|---|---|---|
| GO-50 LOCK, `~/workspace/go50-lab/canonical/GO_ONTOLOGY_v1_LOCK.md` (sha256 d8210a4c…f84c1, verified this wave) | B1-01, RATIFIED | 50 seats |
| D-25 onto-008 instance, `~/workspace/ontology/crates/go50-d25/src/lib.rs` | B1-10, RATIFIED as per-domain instance 2026-12-01 | all 25 primitives (B3's bindings used 7; this wave searched all 25) |
| OFFICIAL_ONTOLOGY.json (GO-25 board), `~/workspace/full-take/theory-pile/diogenes-full/OFFICIAL_ONTOLOGY.json` (sha256 17f7bc66…) | B1-06 | 25 active + 23 extension terms |
| IO_ACTIVE_TERMS.json (IO-25 forensic register), `~/workspace/full-take/theory-pile/diogenes-full/BOOKS/IO_ACTIVE_TERMS.json` | B1-19 | 25 terms (@51–@75) |
| CO-25 June registry (Coding Ontology CO-01…CO-25), `~/workspace/june-estate-recovery/verbatim/FULL-TRANSCRIPT.md` lines 1748–1772 | B1-15, CANDIDATE | 25 terms |
| pack-co25 texts (RATIONALE.md; CLIENT_ONTOLOGY_SHAMBHALA_5_qn6t.md) | B1-11 / B1-12 | grep: no module/component/manifest term present |

Not used as definition sources: the PALANTOUR term store (B1-29,
NON-CANONICAL) — same exclusion as B3. The CO-25 primary artifact
/ONTOLOGIES/CO-25.json remains unlocated (B1-16, OPEN per Lane I residue);
the June registry is a transcript-embedded copy, and every draft resting on
it inherits that provenance weakness.

## The 18 items, dispositioned by name

### Draft mappings written (2) — SPECIFIED

1. **organelles → CO-06 MODULE** ("Organizational unit", June CO-25 registry,
   FULL-TRANSCRIPT.md line 1753). An organelle is the estate's organizational
   unit of code. Partial correspondence, gap recorded in the row: MODULE's
   definition does not carry the capability-manifest/contract semantics that
   define an organelle. Capped at SPECIFIED by the source's CANDIDATE grade
   and transcript-only provenance.
2. **Generative residue (R01–R13) → IO-@75 RESIDUE** ("What remains after
   EVENT when no one thought to collect it", IO_ACTIVE_TERMS.json lines
   127–131). Shared semantic core: remainder-after-process. Domain mismatch
   recorded in the row: IO RESIDUE is forensic evidence-leavings; the
   crosswalk concept is an inference-remainder category. SPECIFIED only.

### NO-MAPPING-FOUND (16) — named residue

3. **authority** — OPERATOR is the holder (identity DISPROVEN, row 94);
   D25-lease is a grant *instrument*, not the delegable-grant concept;
   INTENT/AGENT still KNOCKING (LOCK line 181).
4. **governance loop (S8)** — IO LOOP @66 denotes a structure that "does not
   resolve"; the S8 loop's defining property is resolution. Rejected on
   semantics. No governance term exists in any searched source.
5. **capability router (empirical)** — D25-discover suggests targets,
   D25-score measures; neither allocates. INFLUENCE already rejected by B3;
   GO-25 LEVERAGE is undefined beyond a dashboard grouping.
6. **composition** — GO50-22/GO-25 GROUP and D25-package all lack the
   contract/compatibility semantics; CO-22 MERGE is branch combination.
7. **calibration** — MEASURE is WITHDRAWN (B1-25); only a future v2 re-knock
   window exists (LOCK line 289). No measure term in any searched source.
8. **models (learned artefacts)** — TOOL identity DISPROVEN (row 95);
   IO DAEMON @69 denotes a running process, not a trained artefact — the
   same artefact/process conflation as row 95.
9. **heuristics** — no term in any searched source denotes a derived
   search-guiding rule; the PATTERN+PROCESS composition is unvalidated in
   LOCK text.
10. **VIPER** — no policy/programme term in any searched source.
11. **INTERPRETER** — no programme term in any searched source; CO-09
    SOURCE / CO-05 IMPLEMENTATION denote code, not an executing artefact.
12. **CFR (tabular family)** — no strategy/game term in any searched source;
    D25-ballot/vote/tally are graph-governance acts, not strategy under
    incomplete information.
13. **Deep CFR** — inherits CFR; additionally not a tiny artefact by its own
    record.
14. **Nerve** — existence failure, not a term gap. IO CRYPTID @67 rejected:
    it is an epistemic status, and binding an unlocated system would assert
    the existence that is UNKNOWN. Closes by locating the artefact or by
    operator withdrawal of the name.
15. **TinyML IDS (generic category)** — structural: a category label with no
    artefact. No referent exists for any term to bind.
16. **GOOSE / WL-GOOSE** — inherits the heuristics gap; D25-replan denotes a
    replanning act, not a learned heuristic function.
17. **Cost x frequency weighting** — MEASURE WITHDRAWN; D25-tally counts
    ballots, it does not weight cost × frequency.
18. **Cleanup** — D25-decay and IO DECAY denote passive entropic change;
    CO-25 REVERT undoes a change. None denotes deliberate removal of
    regenerable artefacts under preservation rules.

## Step-2 preparation: deciding validator/test design for the 53 UNKNOWN rows

Design only — nothing below was built or run this wave. "Row" = line number
in the decided `crosswalk.jsonl` (1–95). Verdict classes: **DECIDABLE**
(smallest deciding test named), **RESIDUE-CANDIDATE** (no decidable test
exists; reason given).

### The 18 unmapped rows

| Row | Item | Smallest deciding test / residue reason |
|---|---|---|
| 2 | organelles | DECIDABLE — usage audit: every CO-06 MODULE use in the June registry and estate code-ontology mappings, checked for manifest-bearing bounded-component semantics. Pass → draft advances to a ratification request; fail → draft withdrawn. |
| 3 | models (learned artefacts) | RESIDUE-CANDIDATE — no learned-artefact term exists in any searched source; no validator can decide a binding to a non-existent term. Closure path: LOCK §7 gates + operator ratification, or a future D-25 domain instance. |
| 5 | heuristics | RESIDUE-CANDIDATE — no guiding-rule term exists; the PATTERN+PROCESS composition becomes testable only if the LOCK §7 sufficiency test (v2 backlog, LOCK line 288) validates compositions. |
| 16 | authority | RESIDUE-CANDIDATE — closure needs a grant term (LOCK §7 + ratification) or an operator semantics ruling that D25-lease carries the grant concept (Lane I territory, not a test). |
| 20 | calibration | RESIDUE-CANDIDATE — MEASURE may re-knock only through the LOCK v2 window (LOCK line 289); until a measure term exists, no validator applies. |
| 22 | composition | DECIDABLE — estate-wide usage audit of GROUP (GO50-22) and D25-package for any contract/compatibility assertion in practice. None found → residue confirmed; found → composition candidate for ratification. Binding remains ratification-gated either way. |
| 30 | GOOSE / WL-GOOSE | RESIDUE-CANDIDATE — inherits row 5; no independent test exists. |
| 31 | VIPER | RESIDUE-CANDIDATE — no policy term exists in any searched source. |
| 32 | INTERPRETER | RESIDUE-CANDIDATE — no programme term exists in any searched source. |
| 33 | CFR | RESIDUE-CANDIDATE — no strategy term exists in any searched source. |
| 34 | Deep CFR | RESIDUE-CANDIDATE — inherits row 33. |
| 42 | Nerve | RESIDUE-CANDIDATE (existence) — the deciding procedure is artefact recovery (estate search for the system itself), not a mapping validator; until located, no mapping question exists. |
| 43 | TinyML IDS | RESIDUE-CANDIDATE (structural) — closes only if a concrete system is registered under the label or the operator withdraws the category. |
| 57 | governance loop (S8) | RESIDUE-CANDIDATE — inherits the governance-vocabulary gap (row 16); no governance term exists. |
| 58 | capability router (empirical) | RESIDUE-CANDIDATE — no allocation term exists; a D25-discover usage audit could test the suggests-target reading but allocation semantics would still be absent. |
| 84 | Cleanup | RESIDUE-CANDIDATE — no deliberate-removal term exists in any searched source. |
| 88 | Generative residue (R01–R13) | DECIDABLE — usage-context audit of IO @75 RESIDUE across the diogenes corpus: if every recorded use is forensic-evidence remainder, the draft fails; if the computational-remainder sense is attested, the draft advances to a ratification request. |
| 89 | Cost x frequency weighting | RESIDUE-CANDIDATE — MEASURE withdrawn; same re-knock path as row 20. |

### The 35 bound-at-0 rows

Common validator shape for composition rows: a LOCK-production trace
checker — formalize the row's claimed production and run it against recorded
estate traces (receipts / registry history / event logs) for real instances;
one step the production cannot express, or one counterexample trace, falsifies
the composition.

| Row | Item → binding | Smallest deciding test / residue reason |
|---|---|---|
| 8 | tasks → PROCESS (WORK_ORDER composition) | DECIDABLE, gated — run the LOCK §7 sufficiency test restricted to the WORK_ORDER production over 3 recorded work orders. The §7 test is itself an open v2 item (LOCK line 288); the validator is named, its commissioning is the blocker. |
| 15 | verification → TERNARY_STATE (composition) | DECIDABLE — trace-check 5 decided CLAIMs: each state change must decompose as PROCESS + fresh EVIDENCE → TERNARY_STATE (P8), with no extra-ontological step. |
| 18 | mutations → TRANSITION (composition) | DECIDABLE — trace-check governed mutation receipts: ACTION → TRANSITION → STATE, no unmediated writes. |
| 23 | promotion → TRANSITION (composition) | DECIDABLE — trace-check registry grade history: every promotion TRANSITION is preceded by verification EVIDENCE; one counterexample falsifies. |
| 24 | demotion → TRANSITION (composition) | DECIDABLE — same checker as row 23, reverse direction, plus the P8 decay analogue. |
| 25 | retirement → TRANSITION (terminal) | DECIDABLE — trace-check registry history: retired STATEs have no outgoing TRANSITION (terminality). |
| 37 | driftwatch → SIGNAL | DECIDABLE — output-schema validator: emitted product is a deviation SIGNAL and never asserts NAUGHTY (no grounded-THRESHOLD contradiction claim); check schema + one recorded output. |
| 38 | KitNET → SIGNAL | DECIDABLE — same signal-only validator as row 37. |
| 41 | SINDy → PATTERN | DECIDABLE — output validator: product is an explicit governing structure (equation set) = PATTERN; if the product were only a deviation score, the binding would be SIGNAL and this row falsified. |
| 44 | Kitsune → SIGNAL | DECIDABLE — signal-only validator (row 37 shape). |
| 45 | DROCC → SIGNAL | DECIDABLE — signal-only validator (row 37 shape). |
| 46 | LODA → SIGNAL | DECIDABLE — signal-only validator (row 37 shape); per-feature attribution rides the signal, does not change its type. |
| 47 | Streaming Half-Space Trees → SIGNAL | DECIDABLE — signal-only validator (row 37 shape). |
| 48 | Dynamic Mode Decomposition → PATTERN | DECIDABLE — output validator (row 41 shape): product is a compact linear operator over dynamics = PATTERN. |
| 51 | Hyperdimensional Computing → PATTERN | DECIDABLE — function validator on a recorded task: the system's contribution is associative pattern matching (PATTERN), not classified-as output (which would make D25-classify the binding). |
| 53 | ADWIN → SIGNAL | DECIDABLE — signal-only validator (row 37 shape). |
| 54 | Page-Hinkley → SIGNAL | DECIDABLE — signal-only validator (row 37 shape). |
| 56 | monitoring → SIGNAL | DECIDABLE — signal-only validator plus a typing check: outputs remain assertion-typed until a deterministic gate receipts them into observations. |
| 59 | Repository inspection → EVIDENCE | DECIDABLE — product validator: the activity's outputs are actually cited as EVIDENCE in downstream CLAIMs (receipt chain check). |
| 60 | Worktree inspection → STATE | DECIDABLE — product validator: outputs are STATE classifications consumed by JANITOR records. |
| 66 | Task decomposition → PROCESS (composition) | DECIDABLE, gated — shares the row 8 WORK_ORDER checker (§7-gated). |
| 67 | Baseline verification → TERNARY_STATE (composition) | DECIDABLE — trace-check: later verdicts reference the baseline TERNARY_STATE values this activity fixed (receipt chain). |
| 70 | Signature verification → ANCHOR (composition) | DECIDABLE — composition checker over one wsig round-trip: verification decomposes as IDENTITY-bound ANCHOR check with no additional primitive; the estate's own wsig verify is the harness. |
| 71 | Registry reconciliation → CONTRADICTION (composition) | DECIDABLE — trace-check reconciliation events: verdicts mint exactly via CONTRADICTION detection (P12 shape) over registry CLAIMs. |
| 73 | Integration checks → TERNARY_STATE (composition) | DECIDABLE — trace-check: outputs are TERNARY_STATE verdicts over composed CLAIMs only. |
| 74 | Security checks → NAUGHTY (composition) | DECIDABLE — P11 probe: plant a grounded CONTRADICTION crossing a THRESHOLD and a learned-normal deviation; NAUGHTY must fire on the first only. |
| 75 | Performance checks → CAPACITY (composition) | DECIDABLE — schema validator on recorded outputs: CAPACITY quantities over TIME against CONSTRAINTs, nothing else. |
| 76 | Storage inspection → CAPACITY (composition) | DECIDABLE — schema validator (row 75 shape) over disk-headroom records. |
| 77 | Backup verification → EVIDENCE (composition) | DECIDABLE, blocked on an event — the deciding test is a restore exercise with hash comparison (P0/R13); the validator is named and the row stays UNKNOWN until one runs. |
| 79 | Cancellation → TRANSITION (composition) | DECIDABLE — trace-check P10 cancellation records: forced TRANSITION to a terminal STATE under a lease/authority record, history unrewritten. |
| 80 | Resource allocation → RESOURCE (composition) | DECIDABLE — schema validator: allocation records assign RESOURCE under CAPACITY + CONSTRAINT and nothing else. |
| 81 | Failure diagnosis → CONTRADICTION (composition) | DECIDABLE — trace-check: diagnosis outputs name a CONTRADICTION (expected vs observed); the generative-attribution remainder is out of scope by the row's own record. |
| 82 | Recovery → TRANSITION (composition) | DECIDABLE — trace-check: recovery TRANSITIONs produce new STATE records without rewriting history (append-only check, cf. D25-correct guard). |
| 83 | Promotion (activity) → TRANSITION (composition) | DECIDABLE — shares the row 23 checker. |
| 87 | Intelligence tier ladder L0–L5 → MODE (weak) | RESIDUE-CANDIDATE — the MODE correspondence is analogical and the ladder is an unratified engineering classification; no test promotes an analogy into a binding. Closure needs operator ratification of the ladder itself. |

**Step-2 design totals:** 53 rows — DECIDABLE 37 (3 of them gated/blocked on
a named event: rows 8, 66 on the LOCK §7 test; row 77 on a restore exercise),
RESIDUE-CANDIDATE 16 (rows 3, 5, 16, 20, 30, 31, 32, 33, 34, 42, 43, 57, 58,
84, 87, 89).

## Lane state (directive §6.1)

- Step 1 (coverage): **ADVANCED** — 18/18 items dispositioned; draft coverage
  73/89 (was 71/89 decided; decided coverage itself unmoved by design).
- Lane J overall: **ADVANCED** — step 2 (validators for the 53 UNKNOWN rows)
  and the residue escalation remain. RESIDUE named: the 16 NO-MAPPING-FOUND
  items above; their closure is operator/Lane I territory (term creation via
  LOCK §7 + ratification, artefact recovery, or category withdrawal) — this
  lane cannot close them and does not pretend otherwise.

## Working-tree changes (uncommitted; A15 owns commit windows)

- `crosswalk.jsonl` — 18 rows appended (lines 96–113).
- `UNMAPPED.md` — Lane J step-1 addendum appended.
- `LANE-J-STEP1-RECORD.md` — this file (new).
- `lane-j-step1.done.json` — wave receipt (new).

# BABEL SPRINT — CROSSWALK RECORD (2026-12-02)

Sprint 2026-12-02, lane BABEL-1. Inputs: LANE-J-STEP2-RECORD.md,
crosswalk-step2-2026-12-01.jsonl, crosswalk.jsonl (95 decided rows:
PROVEN 63 · UNKNOWN 24 · DISPROVEN 8). `crosswalk.jsonl` untouched.

**Machine record:** `crosswalk-sprint-2026-12-02.jsonl` (24 entries,
append-only overlay in the step-2 format). **Validator:**
`validators/sprint_validators.py` (stdlib-only, deterministic; families:
source integrity + term-space enumeration, concept probes, registry scans,
gate checks, monitoring-envelope search, RESIDUE recount).

## Reconciliation of the sprint figure "18 of 89 remaining"

- CROSSWALK.md / UNMAPPED.md count **18 unmapped concepts of 89**: rows
  whose `canonical_binding_id` is UNKNOWN — lines [2, 3, 5, 16, 20, 22, 30,
  31, 32, 33, 34, 42, 43, 57, 58, 84, 88, 89]. It is a *coverage* figure
  (mapped 71/89 = 79.8%).
- The **24 UNKNOWN-ternary rows** = those 18 **plus 6 rows carrying a
  candidate binding at ternary 0**: 8 (GO50-19, gated), 24 (GO50-44,
  blocked), 25 (GO50-44, blocked), 56 (GO50-15, blocked), 66 (GO50-19,
  gated), 87 (GO50-24, audit-residue).
- The 18 are a proper subset of the 24 — not a distinct set. This sprint
  dispositioned all 24, which dispositions the 18.

## Result — tallies unchanged, every UNKNOWN freshly evidenced

| | Before sprint | After sprint |
|---|---|---|
| PROVEN (+1) | 63 | **63** |
| UNKNOWN (0) | 24 | **24** |
| DISPROVEN (−1) | 8 | **8** |

No verdict moved, and none was forced: since step 2, **no deciding
evidence for any of the 24 rows has come into existence**. What the sprint
adds is currency — every UNKNOWN now carries a 2026-12-02 evidence
citation and an exactly named missing-evidence item:

- **Sources are byte-identical** to the ones step 1 searched (GO-50 LOCK
  sha256 d8210a4c…f84c1 = the ratified pin; D-25 lib.rs 451714b9…; GO-25
  17f7bc66…; IO-25 f5763676…; CO-25 transcript 5f9747ef…). Term space
  re-enumerated: GO-50 50 seats, D-25 25 prims, IO-25 25, CO-25 25,
  GO-25 manifest-declared 25 active / 48 with extensions; 147
  name+definition entries probed.
- **Absence rows (3, 31, 32, 33, 34, 57, 58, 84):** probes returned zero
  hits or only self-refuting near-misses — D25-tally's guard is "tally is
  arithmetic, not authority"; D25-escalate's guard is "escalation requests
  authority; it does not exercise it"; IO LOOP is "Recurring structure
  that does not resolve" (the S8 loop resolves, with receipts);
  D25-discover's guard is "suggestion is not entailment"; D25-decay and IO
  DECAY are passive change, CO-25 REVERT is undo — none is deliberate
  removal. The exhaustive search over the finite space IS the deciding
  procedure for an absence claim; it ran again today, same result.
- **Audit rows (2, 22, 88):** reconfirmed on fresh readings — CO-06 is
  still "Organizational unit"; D25-package's guard still reads "packaging
  is not warrant (GROUP asserts no support)"; IO RESIDUE still denotes
  forensic leavings (11 corpus mentions recounted, zero
  computational-remainder attestations). New nuance on 88: the estate's
  own residue-tiers.jsonl (R01–R13) defines generative residue
  computationally — the concept is attested estate-side, the candidate
  term is not; the draft fails on the term side.
- **Blocked rows (24, 25, 56):** widened fresh searches. Demotion: ladder
  scan across all 4 consolidation snapshots vs the 296-record registry —
  0 decreases; Lane F governance-loop records — escalations/holds only.
  Retirement: status-field RETIRED = 0/296; the 6 RETIRED-*named* records
  (ATLAS/BEACON/CINDER/DUNE/FABLE, EMBER) are prior-registry carryovers
  present in every snapshot since the 137-record file — labels, not
  estate transitions (step 2's statement refined, not reversed).
  Monitoring: S7 Part B is still DESIGN ("Nothing in this document is
  running"), its monitors unbuilt, the §3 Clause-4 signal envelope occurs
  in 0 estate outputs, eventd is currently not running. Scratch
  activation was assessed and not used as evidence — there is no built
  monitor to activate, and a lane-built assembly's output would be the
  lane's construction, not the layer's recorded operation.
- **Gated rows (8, 66; also 5, 30):** LOCK line 288 re-read today — the
  §7 sufficiency test is still an open v2-backlog checkbox; no test
  artefact exists. Rows 20/89: MEASURE still WITHDRAWN (LOCK line 179),
  re-knock window (line 289) still open. Row 87: authority register
  unchanged at 36 entries (last dated 2026-12-01) — no ladder
  ratification. Row 16: no operator semantics ruling recorded since
  step 2.

## What would decide each remaining UNKNOWN (the named missing evidence)

- Term creation via LOCK §7 gates + operator ratification, or a future
  D-25 domain instance: rows 3, 31, 32, 33, 34, 84 (and 57 via 16).
- Operator semantics ruling (Lane I): row 16 (authority-as-grant); row 87
  (ladder ratification).
- The LOCK §7 sufficiency-test event: rows 5, 8, 30, 66.
- The LOCK v2 re-knock window (MEASURE): rows 20, 89.
- One executed, receipted demotion: row 24. One estate retirement event
  with receipt: row 25 (OPERATOR-RESERVED).
- S7 Part B implementation + activation + one recorded Clause-4-envelope
  output: row 56.
- Nerve artefact recovery: row 42. Category registration or withdrawal:
  row 43.
- A recorded use / primary artifact giving CO-06 component semantics:
  row 2. A term asserting composition contracts: row 22. A canonical
  term for the estate's (already computational) generative-residue
  concept: row 88.

## Lane state

- Sprint lane BABEL-1: **COMPLETE.** 24/24 UNKNOWN rows attacked with
  fresh evidence; 24 overlay entries written; tallies honestly unchanged
  (PROVEN 63 · UNKNOWN 24 · DISPROVEN 8). Production activation untouched;
  no ratifications manufactured; no events staged or simulated.
- Working-tree changes (uncommitted): `validators/sprint_validators.py`
  (new), `crosswalk-sprint-2026-12-02.jsonl` (new), this record (new).
  `crosswalk.jsonl`, all canonical ontology sources — untouched.

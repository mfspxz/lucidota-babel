# LANE J — STEP 2 RECORD (Wave 2): deciding validators for the 53 UNKNOWN rows

Executed 2026-12-01 under the Estate Completion Directive, Lane J step 2.
Inputs: LANE-J-STEP1-RECORD.md (37 DECIDABLE designs, 16 RESIDUE-CANDIDATE),
crosswalk.jsonl (95 decided rows + 18 J1 rows), CROSSWALK-REGRADE-2026-12-01
(PROVEN 36 / UNKNOWN 53 / DISPROVEN 6).

**Method.** Two deterministic, stdlib-only validator scripts in the babel
tree, house style after `ratification_count.py` (fail-loud, no defaults):
`validators/step2_validators.py` (signal/pattern source audits, usage
audits, registry-grade traces, gated rows, restore re-verification) and
`validators/step2_traces.py` (recorded-trace checkers). Every verdict cites
its validator and the run output; every check names the artefact it read.
Two dynamic re-executions back the static audits: (1) the tiny-watchers
suite ran green under the governed wrapper — `cargo test --offline`
(systemd-run, MemoryMax=3G): **200 passed / 0 failed** lib tests + 1
compose-registration test; (2) the DB-restore hash comparisons were
independently recomputed (md5 ×3 parts, sha256 of the assembled zip — all
equal the receipt's recorded values).

**Machine record:** `crosswalk-step2-2026-12-01.jsonl` (39 entries: the 37
decidable rows + 2 J1-draft audit entries), append-only overlay in the
regrade format. `crosswalk.jsonl` is untouched.

## Tallies — before / after (95 decided rows)

| | Before step 2 | After step 2 |
|---|---|---|
| PROVEN (+1) | 36 | **63** |
| UNKNOWN (0) | 53 | **24** |
| DISPROVEN (−1) | 6 | **8** |

Of the 37 DECIDABLE rows: **27 PROVEN, 2 DISPROVEN, 3 UNKNOWN with named
blockers, 2 UNKNOWN-GATED on a named event, 3 decided by usage audit**
(their decided ternary stays 0 by design — the audits judge the J1 drafts /
the no-mapping disposition, and promotion is ratification-gated).

## Per-row results — the 37 DECIDABLE rows

### PROVEN (27)

| Row | Item → binding | Validator | Run result (evidence) |
|---|---|---|---|
| 15 | verification → TERNARY_STATE | trace checker: decided CLAIM state changes | 19 CLAIMs checked (16 regrade + 3 restore verdicts): every state change decomposes as PROCESS + fresh EVIDENCE → TERNARY_STATE, no extra-ontological step |
| 18 | mutations → TRANSITION | trace checker: governed mutation receipts | registry hash chain continuous over all 295 records (GENESIS head, prev_hash == prior hash throughout); Proof Ledger append seq continuous 23124–23273 over the append_locked era (253 pre-seq records are an era artefact, stated not smoothed) |
| 23 | promotion → TRANSITION | LOCK-production trace checker: grade history | live register: 66/225 graded, **zero** graded rows without evidence_source or independent verification receipts; per-ID diff = exactly the 34 documented movers (see corpus correction below) |
| 37 | driftwatch → SIGNAL | signal-only output validator (driftdiff.rs) | shared ModelOutput schema {score, confidence, verdict, attribution}; verdict semantics deviation-typed; no NAUGHTY/contradiction assertion in module; suite green |
| 38 | KitNET → SIGNAL | signal-only output validator (kitnet.rs) | same schema checks pass; KitNET's alert is a learned-normal deviation score — no grounded-THRESHOLD contradiction claim anywhere in the module |
| 41 | SINDy → PATTERN | pattern output validator (sindy.rs) | `coefficients()` + `term_names()` are public: the discovered equation set (sparse coefficients over a named term library) is a readable product; the deviation-scoring infer does not replace it (the design's falsifier was "only a deviation score") |
| 44 | Kitsune → SIGNAL | signal-only output validator (kitnet.rs AfterImage path) | module doc + merged Kitsune path (stream → AfterImage features → KitNET); same schema checks pass |
| 45 | DROCC → SIGNAL | signal-only output validator (drocc.rs) | schema checks pass; product is an anomaly score under the abstention wrapper |
| 46 | LODA → SIGNAL | signal-only output validator (models.rs::Loda) | schema checks pass; per-feature attribution rides ModelOutput.attribution — it annotates the signal, does not change its type |
| 47 | Streaming Half-Space Trees → SIGNAL | signal-only output validator (models.rs::HalfSpaceTrees) | schema checks pass |
| 48 | Dynamic Mode Decomposition → PATTERN | pattern output validator (dmd.rs) | `modes()` + `eigenvalues()` are public: the compact linear operator over dynamics is a readable product |
| 53 | ADWIN → SIGNAL | signal-only output validator (models.rs::Adwin) | schema checks pass |
| 54 | Page-Hinkley → SIGNAL | signal-only output validator (models.rs::PageHinkley) | schema checks pass |
| 59 | Repository inspection → EVIDENCE | product validator: receipt-chain citation | downstream CLAIMs cite the inspection output as their evidence — ACCEPTANCE test D verdict: "745/745 repos enumerated; 11,205 files sha256-preserved" (the Lane 2 census) |
| 60 | Worktree inspection → STATE | product validator: JANITOR inventory | 27,425 inventory records; the 170 git worktrees carry dirty_state as STATE classification (105 clean, 64 dirty-with-count, 1 unclassified) — the 64-dirty figure matches the founding JANITOR census (dirty-worktrees.md) exactly |
| 67 | Baseline verification → TERNARY_STATE | trace checker: baseline reference | restore verdicts (MATCH ×4, MISMATCH +167) exist only by reference to the baseline counts fixed Nov 27–28; acceptance test J likewise re-grounds against the Lane 2 baseline |
| 70 | Signature verification → ANCHOR | composition checker: wsig round-trip | key_id recomputed from WSIG_PUBKEY: sha256(pubkey)[:16] = d452a6b7bdefd1ac — binds the IDENTITY; the surviving .sig is the ANCHOR record and matches the proof-ledger manifest entry exactly; wsign.rs verify = digest → key_id bind → Ed25519 verify, no additional primitive (no network/external call in the module) |
| 71 | Registry reconciliation → CONTRADICTION | trace checker: reconciliation events | GRADE-RECONCILIATION: verdict minted by the per-ID contradiction diff ("exactly 34 rows differ… the diff set equals, ID for ID, the union of the movers"; "zero mismatches"); caprecon now emits 295 typed reconciliation events, ledger-receipted (BUG-E fix) |
| 74 | Security checks → NAUGHTY | P11 probe over the recorded P1/baseline corpus | FIRE side: every recorded DENIED cites a grounded clause (planted grant → K009; clause_set deleted → K004; cross-policy → ClauseSetMismatch), all "denied before effect", PL-receipted. NO-FIRE side: anomalous-but-conforming inputs did not fire (10-unresolvable-provenance → DONE_UNPROMOTED; 05-unclarified → BLOCKED_AT_CLARIFY) |
| 75 | Performance checks → CAPACITY | schema validator: Lane 2 baseline outputs | baseline-2026-12-01.json: 58 numeric measures (durations, counts, token totals) against named policy constraints; concurrency baseline likewise (ingest p95 91.1 ms idle / 223.7 ms loaded); no non-CAPACITY output type in the corpus |
| 76 | Storage inspection → CAPACITY | schema validator: resource series | resource-series.jsonl fields are exactly {fs_total, fs_used, fs_avail, ram_total, ram_avail, swap_used, load1} + ts_utc — capacity quantities of the disk RESOURCE against the headroom floor (HEADROOM-V2) |
| 77 | Backup verification → EVIDENCE | restore-exercise validator (hash re-execution) | the gating event HAS occurred: the 2026-12-01 restore exercise ran with hash comparison (parts md5-verified pre-concatenation, zip CRC, integrity_check = ok). This run recomputed md5 aa/ab/ac = 8a5c64d2…/97c94957…/799dca54… and zip sha256 = 24e18980… — all equal the receipt. The exercise's product was graded EVIDENCE (S7: +1/+1/0 — including an honest 0 where comparison could not decide) |
| 79 | Cancellation → TRANSITION | trace checker: P10 records | P10 audit Property 3 "Provable cancellation + termination verification: PROVEN"; Property 2 fencing (stale claimant rejected — "not the lease holder"); transitions recorded as new receipt/store entries, history unrewritten |
| 80 | Resource allocation → RESOURCE | schema validator: allocation records | directive §0.3/§1.1: cargo allocated under systemd-run MemoryMax=3G (named CONSTRAINT); pool allocates 16 slots 4/4/7/1 under FULL THROTTLE capacity; JANITOR RESOURCE-BASELINE governs adaptively from the measured series. Sampled records assign only resource quantities bounded by capacity/constraint terms |
| 81 | Failure diagnosis → CONTRADICTION | trace checker: Pain taxonomy | pain-taxonomy.jsonl: every diagnosis class carries causal_mechanism (the expected-vs-observed contradiction — e.g. AM-01: "No typed argument contract is enforced at the call boundary; the mismatch is discovered only by the callee's internals") AND an acceptance_test making it mechanically checkable. The generative attribution remainder is out of scope by the row's own record |
| 82 | Recovery → TRANSITION | trace checker: P0 recovery corpus | restore landed in a NEW tree; originals untouched (dangling symlink state and .sig "remain untouched"; partials NOT overwritten — re-downloaded to .v2 names); 678 files recovered into hygiene/recovery/ as new records; ledger chain continuous across the recovery window |
| 83 | Promotion (activity) → TRANSITION | shares row 23 checker | same corpus, same result |

**Corpus correction recorded (row 23/83):** the first pass of the validator
read `sun-eater/closure-matrix.jsonl` — the STALE 750-row tranche-1 matrix
(32 graded). The live register is the 225-row working matrix in the Sun
Eater goal's hidden_files (159 UNKNOWN / 37 TEST / 25 INTEGRATION / 3
IMPLEMENTED / 1 SECURITY, per Lane L). The validator script was corrected
and the check re-run against the live register: 66 graded, zero
evidence-free. The stale-matrix trap is the same one Lane L reconciled;
it is named here so no later lane repeats it.

### DISPROVEN (2) — counterexamples recorded verbatim

**Row 51 — Hyperdimensional Computing → PATTERN: DISPROVEN.**
The step-1 design's falsifier: "not classified-as output (which would make
D25-classify the binding)". The estate implementation is `VsaClassifier`
(vsa.rs); its governed output takes `similarities()[0]` as
`(top_class, top_sim)` and asserts it — verbatim from infer_inner:
"// Membership asserted; the wrapper downgrades to Unknown when the
margin (hence confidence) is below the floor", with
`verdict: Verdict::Proven, attribution: vec![(top_class, top_sim as f32)]`.
The crate's own recorded task agrees: `vsa_classifies_both_classes`
(suite green this run). The output shape is identical to Bonsai/ProtoNN,
bound D25-classify at +1 (rows 27/28). Associative matching is the
*mechanism*; classification is the *product*. The PATTERN binding as
recorded does not hold. Re-binding to D25-classify is ratification
territory, not this lane.

**Row 73 — Integration checks → TERNARY_STATE: DISPROVEN.**
Counterexample, verbatim from `sun-eater/integration/baseline-receipt.json`:
suites `guardwire_graph {expected_passed: 69, failed: 0, passed: 0,
status: "FAIL"}`, `host_boundary {13, 0, 0, "FAIL"}`,
`kernel_wire {73, 0, 0, "FAIL"}` — a suite that ran zero tests is recorded
FAIL, not UNKNOWN, and every suite status in the harness is binary
PASS/FAIL. The composition holds for the acceptance-test family (A–L
verdicts are ternary over composed CLAIMs) but fails as a universal claim
about estate integration checks: the baseline harness (run-baseline.sh,
WIRING-DESIGN §6.1) emits binary statuses over composed claims and records
non-runs as FAIL — the exact ternary violation Lane M caught. The harness
defect itself is Lane M / baseline-owner territory; this lane records the
counterexample.

### UNKNOWN — named blockers (3)

- **Row 24 — demotion → TRANSITION.** No demotion TRANSITION exists in
  recorded estate history to trace-check. Consolidation reports state
  verbatim "No reader grade was upgraded or downgraded"; snapshot diffs
  show decreases only as None→grade first-appearance artefacts of
  ID-scheme changes; AUDIT-WAVE-3 / TRANCHE-2 contain no demotion event.
  The row's own execution_status: "SPECIFIED (S7 demotion rules, never
  executed)". No demotion was staged: manufacturing a demotion of a real
  capability to satisfy a validator would falsify the trace.
- **Row 25 — retirement → TRANSITION.** No record in any registry snapshot
  carries a RETIRED status; consolidation removals were identity merges
  ("Every reader record was kept" — CONSOLIDATION-REPORT.md). No retirement
  event exists in the searched corpora; the row is OPERATOR-RESERVED and
  SPECIFIED. Terminality cannot be checked against an empty trace set.
- **Row 56 — monitoring → SIGNAL.** The continuous-monitoring layer has
  never been activated (its own record: SPECIFIED, eventd DORMANT, hooks
  disabled), so it has emitted no output whose typing could be checked.
  Searched for a recorded output of the layer itself: eventd outbox (holds
  rust.rebuild watch events only), telemetry dashboards; the S8 governance
  loop's signal.json is a *different system's* output and was not used as
  a substitute. The assertion-typing rule exists only as spec text.
  BLOCKER: layer activation + one recorded output.

### UNKNOWN-GATED — the named event has not occurred (2)

- **Rows 8 (tasks) and 66 (Task decomposition)** — the WORK_ORDER
  composition (§7). GATING EVENT: the LOCK §7 sufficiency test run against
  WrenchOS + Palantour schemas. The LOCK's own follow-up list carries it
  as an open v2-backlog checkbox (verbatim: "(v2 backlog) sufficiency test
  §7 run against WrenchOS + Palantour schemas"). It has not been
  commissioned or run; per instructions it was not simulated. Both rows
  stay UNKNOWN.

### Usage audits — J1 drafts and the no-mapping disposition (3)

- **Row 2 / J1 line 96 — organelles → CO-06 MODULE: AUDIT FAIL, draft
  withdrawn.** The audit bar (step 1): uses checked for manifest-bearing
  bounded-component semantics. CO-06's recorded definition is
  "Organizational unit" — no manifest, boundedness, or contract content —
  and no recorded use of CO-06 in the searched estate code-ontology
  sources (June registry, ontology/docs/CANON.md, go50-d25 lib.rs, babel
  records) adds any. The plain-language correspondence is real but does
  not meet the bar step 1 set. Decided row 2 stays UNKNOWN.
- **Row 88 / J1 line 97 — Generative residue → IO @75 RESIDUE: AUDIT FAIL,
  draft withdrawn.** 5 RESIDUE mentions exist in the diogenes corpus; every
  one is the forensic register itself ("What remains after EVENT when no
  one thought to collect it. The hair. The chat log. RESIDUE makes IO
  forensics not philosophy."). Zero computational-remainder attestations.
  Per the design ("if every recorded use is forensic-evidence remainder,
  the draft fails"), the draft fails. Decided row 88 stays UNKNOWN.
- **Row 22 — composition: AUDIT — residue confirmed.** LOCK's only GROUP
  production: "GROUP acts SEARCH across DIMENSION(registry) over TIME" —
  a search act. D25-package's own guard: "packaging is not warrant (GROUP
  asserts no support)". No contract/compatibility assertion exists in
  either term's definition, guard, or recorded production. The
  NO-MAPPING-FOUND disposition stands, now usage-confirmed; any binding
  remains ratification-gated either way. Decided row 22 stays UNKNOWN.

## False-residue check — the 16 RESIDUE-CANDIDATE rows

For each: is a decidable test hiding, or does the residue stand? Two rows
(42, 43) had runnable lookups, which were run in this dispatch
(`validators/step2_traces.py`, LOOKUP entries). **No row moved back into
the decidable set** — in every case either the deciding procedure for the
claim is the exhaustive search that has already run (three independent
passes: B1, B3, step 1), or the missing element is an act of authority /
a governance event that no test can supply.

- **Row 3 — models (learned artefacts).** The claim is absence: no term in
  the searched space (GO-50 50 + D-25 25 + GO-25 48 + IO-25 25 + CO-25 25)
  denotes a learned artefact. For an absence claim over a finite,
  enumerated space, exhaustive search IS the deciding procedure, and it
  has run three times with one result. A "validator" could only re-run
  the same search. The IO DAEMON candidate fails on a reading, not a
  measurement: @69 denotes a running process. Residue stands.
- **Row 5 — heuristics.** One candidate test exists in principle: the
  PATTERN+PROCESS composition becomes testable if the LOCK §7 sufficiency
  test validates compositions. That is the same uncommissioned v2 event
  gating rows 8/66 — named, not hidden, and not simulable by this lane.
  Until the event, no decidable test exists. Residue stands (gated).
- **Row 16 — authority.** The testable sub-fact was read directly:
  D25-lease's guard is "lease is operational commitment (ASSUME warrant
  rule applies)" — commitment semantics, not delegable-grant semantics.
  But the row does not turn on that measurement: binding *authority* to
  any term is an operator semantics ruling (Lane I territory). A validator
  can measure definitions; it cannot ratify one. Residue stands.
- **Row 20 — calibration.** MEASURE was withdrawn from the board by
  operator ruling (B1-25). Its only return path is the LOCK v2 re-knock
  window — a governance event. No test can resurrect a withdrawn term,
  and resurrecting it by synonym is prohibited by the LOCK itself.
  Residue stands.
- **Row 30 — GOOSE / WL-GOOSE.** Inherits row 5 in full: its only
  candidate path is the heuristics composition, gated on the same §7
  event. D25-replan denotes a replanning act ("replanned-as"), read and
  rejected on semantics. No independent test exists. Residue stands
  (gated).
- **Row 31 — VIPER.** Absence over the same finite space: no policy /
  programme term exists in any searched source. VIPER the *system* exists
  (tiny-watchers trees.rs, suite green) — but the row asks for a canonical
  term denoting a policy artefact, and a system's existence does not mint
  a term. D25-propose was considered and rejected on a reading (a
  Claim-substrate act, "proposal is not authorization"). Residue stands.
- **Row 32 — INTERPRETER.** Same absence shape. CO-09 SOURCE ("Original
  code") and CO-05 IMPLEMENTATION ("Actual code") denote code artefacts;
  neither denotes an executing programme, and stretching either would be
  a name-match, the exact error this crosswalk exists to prevent.
  Residue stands.
- **Row 33 — CFR (tabular family).** No strategy/game term exists in the
  searched space. D25-ballot/vote/tally were read in lib.rs: graph-
  governance acts over Claims/Evidence, not strategy under incomplete
  information. CFR the system exists (cfr.rs) — again, system ≠ term.
  Residue stands.
- **Row 34 — Deep CFR.** Inherits row 33's gap in full, and its own record
  adds that it is not a tiny artefact by any claim. No separate test is
  possible. Residue stands.
- **Row 42 — Nerve (existence).** The available deciding procedure was
  RUN in this dispatch: a fresh search for the artefact across the
  capability registry (295 records), the babel implementation register,
  and the Sun Eater estate-reuse matrix — **0 hits**, consistent with
  S5's earlier estate-wide result. But the procedure is artefact
  recovery, not a mapping validator: the corpus is open, so a negative
  result is coverage-bounded, and a positive result would open the
  mapping question rather than decide it. The row is existence-residue;
  the fresh search strengthens the record without pretending to close
  it. Residue stands.
- **Row 43 — TinyML IDS (generic category).** The lookup was RUN: no
  record under the label (tinyml / tiny-ml / tiny_ml) exists in the
  capability registry or the implementation register — **0 hits**.
  Concrete IDS systems exist and are bound individually (KitNET row 38,
  Kitsune row 44, both PROVEN this wave), which confirms the category has
  members in the world but no registered referent under the label
  itself. Closure requires an act — registering a concrete system under
  the label, or operator withdrawal of the category — not a test.
  Residue stands.
- **Row 57 — governance loop (S8).** Inherits row 16's vocabulary gap.
  The one concrete candidate, IO LOOP @66, was rejected on a reading:
  "Recurring structure that does not resolve" contradicts the S8 loop's
  defining property (it resolves, with receipts). A semantic rejection
  already decided by reading is not awaiting a test. Residue stands.
- **Row 58 — capability router (empirical).** Step 1 floated a
  D25-discover usage audit. Discover's full prim record was read:
  substrate Relationship, kind_label "suggests-target", guard "suggestion
  is not entailment (RELATIONSHIP != ENTAILMENT)". A usage audit could
  only re-confirm what the definition already states — discover suggests
  targets; allocation semantics are absent from the definition itself,
  and no binding can be built from usage the definition forecloses. The
  decidable question (does any term carry allocation semantics?) was
  decided by the exhaustive definition search. No hidden test. Residue
  stands.
- **Row 84 — Cleanup.** Absence shape with an authority twist: D25-decay
  and IO DECAY denote passive entropic change; CO-25 REVERT undoes a
  change; none denotes deliberate removal of regenerable artefacts under
  preservation rules — and under the P0 preservation invariant, cleanup
  is an authority-laden act whose term, if it ever exists, arrives by
  ratification, not by test. Residue stands.
- **Row 87 — Intelligence tier ladder L0–L5 → MODE (weak).** Usage was
  checked: the ladder is in active use as *classification labels* (the
  S3 tiny-stack inventory grades systems L2 etc.; residue tiers are
  explicitly HYPOTHESIS). Nothing in the recorded implementations
  switches an operating MODE by tier at runtime, and even a perfect
  usage audit could not promote the correspondence: the ladder itself is
  an unratified engineering classification, and the step-1 reason holds —
  no test promotes an analogy into a binding. Closure needs operator
  ratification of the ladder. Residue stands.
- **Row 89 — Cost × frequency weighting.** Same governance-event closure
  as row 20: MEASURE is withdrawn. The one concrete candidate was decided
  by reading: D25-tally counts ballots — a count, not a cost×frequency
  weighting. Residue stands.

## Lane state (directive §6.1)

- Step 2 (validators): **ADVANCED → the decidable set is exhausted.**
  37/37 DECIDABLE rows carry a verdict with evidence: 27 PROVEN,
  2 DISPROVEN, 3 UNKNOWN-blocked (named), 2 UNKNOWN-gated (named event),
  3 audit-decided (drafts withdrawn ×2, residue confirmed ×1).
- Lane J overall: **ADVANCED.** Remaining UNKNOWN over the 95: exactly
  24 rows = 16 residue-candidates (false-residue check complete, all
  stand) + 3 audit rows (2, 22, 88 — decided as audits, ternary unmoved
  by design) + 3 blocked rows (24, 25, 56 — named blockers) + 2 gated
  rows (8, 66 — named event). Every remaining UNKNOWN is named residue, a
  named blocker, or a named gating event — none is undecided for lack of
  a test this lane can run.
- RESIDUE (operator / Lane I territory, unchanged by this wave): term
  creation via LOCK §7 + ratification (rows 3, 5, 16, 20, 30, 31, 32, 33,
  34, 57, 58, 84, 89 and the 16 NO-MAPPING-FOUND items), the §7
  sufficiency-test event (rows 5, 8, 30, 66), Nerve artefact recovery
  (row 42), category registration/withdrawal (row 43), ladder
  ratification (row 87), monitoring activation (row 56), and the first
  demotion / retirement events (rows 24, 25).

## Working-tree changes (uncommitted; A15 owns commit windows)

- `validators/step2_validators.py` — new.
- `validators/step2_traces.py` — new.
- `crosswalk-step2-2026-12-01.jsonl` — new (39-entry append-only overlay).
- `LANE-J-STEP2-RECORD.md` — this file (new).
- `lane-j-step2.done.json` — wave receipt (new).
- `crosswalk.jsonl`, `CROSSWALK.md`, all canonical ontology sources —
  untouched. `metrics.json` — untouched (tallies recorded here instead).

# LANE K — STEP 1 RECORD: compiled-validator binding audit

Estate Completion Directive, Lane K step 1 (audit only — no gate wiring; step 2
is a separate dispatch). Executed 2026-12-01/02. Denominator: **296** registry
records (295 at directive issuance + 1 Lane F promotion record `beaffbe0…`,
ledger seq 23294 — the delta is named, per dispatch).

Deliverable twin: `LANE-K-BINDING-CHECKS.jsonl` (296 lines, one per registry
record, registry order). The registry itself was **not** modified (read-only;
sha256 at check time `45ce7652…`). **No grade changed** — check results live in
the checks file, not in registry records.

---

## 1. The compiled validators — what they actually enforce (from source + tests)

### 1.1 organelle-typed (the canonical binding validator)
`~/workspace/organelles/crates/organelle-typed/src/lib.rs` (2,874 lines).
Verified live this run: `cargo test -p organelle-typed --offline` →
**43 passed, 0 failed** (the "43/43" of the ratification accounting,
reproduced, not cited).

`validate_manifest_v1` / `validate_manifest_v1_json` enforce, in order:
1. `schema_version == "typed-1"`.
2. The embedded base manifest validates under the October validator
   (`organelle-manifest::validate_manifest_json`) — a typed manifest never
   weakens the base.
3. **Term membership** — `ontology.go`: mandatory, non-empty; every term must
   be in the loaded GO-50 lock; duplicates and empty strings rejected.
   `ontology.domain` / `ontology.client`: may be empty; **any non-empty
   binding is REFUSED** — `LockRegistry::with_go50()` loads no DO-25/CO-25
   lock, and a missing lock is "a BLOCKER, not a default-allow".
4. Typed contracts cover base contracts exactly (no extras, omissions, or
   duplicate ops); input/output types non-empty; output schemas deep-validated
   (`validate_schema_shape`, recursive).
5. At registration/discovery: validation is fail-closed and atomic
   (`register_typed`, `load_manifests_dir` — all valid or none recorded;
   duplicate codons refused; discovery never overwrites).
6. **Lock-pin enforcement**: `TypedDispatcher::insert_lock` refuses a GO-50
   lock whose `source_sha256` ≠ the compiled pin `GO50_LOCK_SHA256`
   (F6-H6). The pin on disk today is the **ratified** digest
   `d8210a4c…f84c1` — repointed after the RATIFICATION record §6 was written,
   and verified this run by direct hash of
   `~/workspace/go50-lab/canonical/GO_ONTOLOGY_v1_LOCK.md` (sha256 =
   `d8210a4c569a069be2daf383ff6fcd88bcbf95d447199b2882660f79f07f84c1`).
   The embedded `GO50_TERMS` are **identical to the LOCK §1 board** (50/50,
   seat order — compared programmatically against the seat table).
7. **Ternary handling**: `TruthStatus` (Proven/Candidate/Disproven) is a
   per-output live judgment with a mandatory basis string (`ClaimTruth`);
   it is never converted to or from the static `Valence` declaration.
   Unknown/invalid never defaults to Proven anywhere in the crate.

Test coverage of the binding rules (from the 43): `unknown_go_term_rejected`,
`register_typed_rejects_unknown_go_term`, `duplicate_go_term_rejected`,
`empty_go_array_rejected`, `empty_string_term_rejected`,
`do_binding_refused_without_lock`, `co_binding_refused_without_lock`,
`do_binding_accepted_once_lock_exists`, `missing_ontology_arrays_rejected_at_json`,
`f6_go50_lock_sha_pin`, `f6_lock_replacement_fails_next_dispatch`,
`go50_lock_has_fifty_terms`, `typed_contract_coverage_enforced`,
`base_manifest_weakening_rejected`, `bad_schema_version_rejected`.

### 1.2 The other compiled representations (inventoried, roles distinguished)
- **go50-d25** (onto-008, `~/workspace/ontology/crates/go50-d25/`): the
  ratified D-25 per-domain instance itself — 25 DomainPrims, each carrying a
  non-collapse guard referencing GO-50 terms; injective encodings. Tests this
  run: **9/9 pass**. It validates its own primitives; it is not reachable from
  organelle-typed (no DO-25 lock exists there).
- **go50-core / go50-compiler / go50-gbnf / go50-checker** (ontology
  workspace): constructors/projectors as types, grammar (P1–P12) compilation,
  assume→claim transition checks. They enforce grammar and construction, not
  manifest bindings.
- **luci2ota-layer2 `CompiledOntology`**
  (`OPERATION-LOUISIANA/src/crates/luci2ota-layer2/src/ontology.rs`):
  exact-match membership (`contains_exact` / `require_term`, fail-closed) over
  compiled boards. Its GO50 term list is the board verbatim; **its
  `GO50_LOCK_SHA256` still pins the DRAFT digest `18e06c34…`** (see §3, F1).
  It also ships non-canonical modes (Basic10 default, Custom, Nvidia
  Auto-Ontology) that validate membership in caller-supplied sets.
- **ref-ontology-terms**: term store + `TernaryValence` (from_int saturates to
  Candidate — unknown maps to the UNKNOWN class, never to Proven). Its
  `bootstrap_core()` set is the **PALANTOUR** vocabulary (see §3, F2). Tests
  this run: 13/13 pass — the crate is internally consistent; its *binding* is
  to the wrong board.
- **validator-rs** (`full-throttle/ontology/validator-rs`, 1,167 lines +
  Python oracle): validates ontology *graph datasets* (structural invariants:
  one-active-per-pair, exactly-one-holder, done-requires-proof,
  evidence-ternary-and-sourced, reservation-exactly-one, relationship
  collapse). It holds no lock and checks no term bindings.
- **Crosswalk consistency is NOT enforced by any compiled validator.** No
  compiled code consumes `crosswalk.jsonl`. Consistency is maintained by
  Lane J's Python deciding validators (`validators/step2_validators.py`,
  `step2_traces.py`) and the regrade overlays; unmapped rows are preserved as
  `canonical_binding_id: "UNKNOWN"` in the data (18 named in UNMAPPED.md) —
  UNKNOWN is a recorded state, never concealed, but the enforcement is
  procedural, not compiled. Named here because the dispatch listed crosswalk
  consistency among the example rules: in compiled code, it does not exist.

### 1.3 Estate binding surfaces (measured, not assumed)
- Typed manifest JSONs in the estate: **exactly 2** (typed-hash, typed-commit).
- Registry records carrying an ontology field: **0/296** (schema has 21 keys,
  none ontological — B2 inventory gap G1, re-verified this run).
- Sources pinning `GO50_LOCK_SHA256`: exactly 2 (organelle-typed, layer2).
- Embedded term stores: exactly 1 (ref-ontology-terms).

---

## 2. Two-sided diff — compiled validators vs Lane I's ratified register

Effective ratified set (authority-register.jsonl, 36 lines incl. 4 appended
supersessions; RATIFICATION-ACCOUNTING-2026-12-01.md): **9 RATIFIED** —
B1-01, B1-06, B1-08, B1-10, B1-11, B1-12, B1-24, B1-25, B1-31 — plus ratified
rulings D2–D8 (RATIFICATION-2026-12-01.md) closing the forks on them.

### 2.1 Ratified-but-unvalidated (ratified rule → no compiled counterpart)
| Ratified item | State of validation |
|---|---|
| **B1-06** GO-25 (OFFICIAL_ONTOLOGY.json), ratified on its in-file declaration; conflict with B1-01 qualified-not-reconciled (D5/E4) | **No compiled validator loads or enforces the GO-25 set.** The file has no code consumer. (D5 preserves B1-01 as the operative canonical lock; B1-06 stands as a ratified historical artifact with zero enforcement.) |
| **B1-08** D-25 pattern (per-domain ≤25, typed specialization of GO-50, rings never merge) | **Not validated by the canonical validator** — organelle-typed has no DO-25 lock, so D-25 bindings are refused, not checked. Instance-level only: go50-d25's own guards; layer2's ≤25 budget check. No compiled check enforces GO-50 parentage of domain terms. |
| **B1-10** onto-008 ratified per-domain instance | Self-validating (9/9 tests, guards) but **unreachable from the binding validator** — same missing-lock gap as B1-08. |
| **B1-11** CO-25 client pattern (Nov-29 sense) | **No counterpart.** No canonical CO term set exists to validate against (B1-16 primary artifact UNKNOWN; B1-17 existence DISPROVEN). organelle-typed refuses CO bindings; layer2 checks only the ≤25 budget of caller-supplied terms. |
| **B1-12** Shambhala CO-25 instance (exactly 25 terms) | **No compiled validator holds its term set.** Unvalidated. |
| **B1-24** Grammar P1–P12 + static productions | Enforced by the ontology-workspace compiler chain (go50-compiler/gbnf, B2: PROVEN) — **not** by the binding validator, which checks membership only. Partial counterpart, outside Lane K's validator. |
| **B1-25** S5 dispositions (DEMOTED / EXECUTED / SUPERSEDED / KNOCKING-unseated) | Enforced only negatively-by-absence on the GO side (demoted/executed terms are off-board, so GO membership rejects them — right outcome, no disposition mechanism). As a disposition system (incl. domain-side legality of demoted terms): **unvalidated** — and unvalidatable until a DO-25 lock exists. |
| **B1-31** Strata (WORLD / KNOWLEDGE / SYSTEM / OBSERVER), ratified as proposed | **No compiled validator assigns or checks strata.** Unvalidated. |
| **D8d / Modified K3** IO-25 dual registers preserved, authority independent | **No compiled validator consumes either IO register** (IO_ACTIVE_TERMS.json has no code consumer). Unvalidated. |

Covered ratified rules, for the record: **B1-01** (full counterpart —
organelle-typed membership + pin, §1.1); **D7/G1** truth-states-as-metadata
(embodied in `TruthStatus`/`ClaimTruth` and `TernaryValence` type design);
**D8c/J2** scoped homonymy (LockRegistry is keyed per ontology id; gloss-level
checks do not exist); **D8a/Modified H1** (coexistence without equivalence —
compliance by absence: no compiled artifact asserts board↔constructor
equivalence).

### 2.2 Validator rules WITHOUT ratified source (the dangerous side)
| # | Rule / enforcement | Why it is dangerous |
|---|---|---|
| **V1** | **ref-ontology-terms `bootstrap_core()`** enforces the PALANTOUR 50-term set as its membership board | B1-29 registers PALANTOUR as a NON-CANONICAL named system, quarantined ("never a source for the canonical board"); its status as a canonical system is UNKNOWN. The crate is TEST-VERIFIED in the registry and has an integrated production caller (ref-epistemic-gate, per B2). Anything resolving terms through it is resolving against the wrong board under a GO-50 label. **Highest danger in this audit.** |
| **V2** | **luci2ota-layer2 `GO50_LOCK_SHA256` = draft digest** `18e06c34…` | Every binding citing this pin cites pre-countersign provenance (B1-03/B1-28 defect class). Terms are conformant; the anchor is not. The crate composes the Louisiana production path (record: INTEGRATION-VERIFIED). |
| **V3** | **luci2ota-layer2 Basic10 (default preset) / Custom / NvidiaAutoOntology modes** validate membership in unratified, caller-supplied boards (BASIC10 contains DECISION, MATTER — not board terms) | No ratified source; the *default* preset of a production-composed validator is a non-canonical ontology. Mode-confusion risk: `contains_exact` answers are board-relative, and the board is selectable. |
| **V4** | **validator-rs graph-invariant rule set** (one-active-per-pair, exactly-one-holder, done-requires-proof, evidence-ternary-and-sourced, reservation-exactly-one, relationship-collapse) | Traces to full-throttle working documents (slot2d/slot4), DRAFT-grade. No B1 register item ratifies graph-record invariants. Fail-closed structural checks — low danger, but they are not ratified ontology law and must not be cited as such. |
| **V5** | **go50-c25 projection law (onto-009)** — compiled, test-backed | Register status CANDIDATE (B1-14). D6/F-1 ratified only the vocabulary≠projection *distinction*, not the law. Its outputs must not be cited as ratified C-25 bindings. |

Explicitly NOT a rogue rule: organelle-typed's DO/CO **refusal** is the
fail-closed consequence of the register itself (B1-16 UNKNOWN, B1-17
DISPROVEN, no authored locks). It traces to ratified/registered state,
correctly.

### 2.3 Records staleness found en route (not a check failure)
Registry record seq 8 (`22ea6d04865e`, Typed dispatcher) still cites
`GO50_LOCK_SHA256=18e06c34…` in its symbols string. The source was repointed
to `d8210a4c…`; the registry record text was not updated. Same defect class
as B1-01's remaining conflict (stale registers). The §3 check ran against
source artifacts and passes; the record text is stale. Correction is a
registry-consolidation action, not this lane's (registry read-only here).

---

## 3. Batch run — binding checks over all 296 records

**Check rules, stated before outcomes** (surface determined deterministically
from the record's own paths + estate artifacts, in this order):
- **M — typed manifest exists** → run the compiled validator
  (`validate_manifest_v1_json`, `LockRegistry::with_go50()`) over it, as-is,
  via a scratch harness crate depending on the unmodified organelle-typed.
- **P — subject source pins `GO50_LOCK_SHA256`** → pin must equal sha256 of
  the canonical lock file AND the embedded GO50 term set must equal the
  LOCK §1 board set.
- **T — subject is an embedded term store** → its bootstrapped set must equal
  the ratified board set.
- **N — no binding surface** → not-applicable, with the reason recorded per
  record. (Directive vocabulary: pass / fail-with-named-term /
  not-applicable-with-reason; the dispatch's "not-checkable" is this bucket.)

**Compiled-validator execution evidence** (harness, this run):
- typed-hash.v1.json → **pass**; typed-commit.v1.json → **pass**.
- Negative probes through the same compiled code: unknown GO term → fail,
  error names the term (`unknown GO-50 term "NOT_A_TERM" (not in lock GO-50
  v1)`); a domain binding → fail (`no DO-25 lock loaded; DO-25 bindings
  refused`); duplicate GO term → fail, names the term. The validator's
  fail path names terms exactly as the directive's target requires.

**Results (296/296 records carry a check result — directive state was 0/295):**

| Outcome | Count | Records |
|---|---|---|
| pass | **4** | seq 8, 9 (organelle-typed ×2, surface P) · seq 34 (ref-typed-hash, M) · seq 35 (ref-typed-commit, M) |
| fail | **2** | seq 33 (ref-ontology-terms, T) · seq 173 (luci2ota-layer2 ontology_compilation, P) |
| not-applicable | **290** | no binding surface exists (see below) |

**Failure classes (grouped):**
- **F1 — draft-lock digest pin (1 record).** Seq 173, `24e5e41d839c`
  ontology_compilation_go50_d25_c25 (luci2ota-layer2): `GO50_LOCK_SHA256` =
  `18e06c34…` (B1-03 draft) instead of ratified `d8210a4c…` (B1-01).
  Term set conformant (50/50); the binding's provenance anchor is superseded.
  (= diff item V2.)
- **F2 — non-canonical term set enforced (1 record).** Seq 33, `6b76341d0019`
  Ontology terms (ref-ontology-terms): `bootstrap_core()` enforces the
  PALANTOUR set — 46 of its 50 terms are not on the ratified board
  (ABSURD, AGENT, ATTESTATION, BONSAI, CAS, CHRONO_LEDGER, CONTRACT, COUNCIL,
  DEEPLANE, DSPY, EDGE, FASTLANE, FORGE, GATE, GAUNTLET, GHOST, GRAPH,
  HYPERTIME, INDY_READS, IRONCLAW, KRAMPUS, LEDGER, MAMBA, MNEME, NEEDLES,
  OBJECT, ORACLE, ORGANELLE, OUROBOROS, PERCYPHON, QUEUE, RECEIPT,
  REFUTATION, RESONANCE, RIVER, SHELL, SLOWLANE, SNOWBALL, TERNARY,
  TICKLETRUNK, TREELITE, TRIPARTOKEN, TRUFFLEPIG, VENTURI, VOID, WELD);
  board intersection is 4/50 (EVENT, TIME, TOOL, MODE). The record's own name
  claims a GO-50 binding the artifact does not carry. (= diff item V1.)

**The not-applicable mass (290) is the substantive finding:** those records
do not fail a binding check — there is no binding to check. The registry
schema cannot express one (no ontology field; B2 gap G1) and no typed
manifest, pin, or term store exists for them. Per directive step 5, closing
that is a schema/semantics decision for Lane J/operator territory, never the
gate's. Three N/A records carry specific watch notes in the checks file:
seq 296 (Lane F promotion record — generic N/A), seq 278 (GIS aggregate —
contains the B1-29 go-ontology family; not double-counted, its binding
failure is recorded at seq 33), seq 216 (polymath aggregate — go50-redteam
member is a harness over GO-50, not a binding consumer), and seq 204
(validator-rs — dataset validator, covered at V4).

**Compliance count, with denominators (no single spun figure):**
- Check coverage: **296/296** records carry a binding check result.
- Records with a checkable binding surface: **6/296** (2.0%).
- Of checkable bindings: **4/6 conform, 2/6 fail** (one per failure class).
- Grades changed: **0**. Fails open a non-compliance list (F1, F2 above);
  per the directive they are filed as per-capability findings with the named
  term/digest — fixing semantics is Lane J/operator territory.

---

## 4. Bounds compliance
Registry read-only (checks file is a separate artifact in babel/).
Validators run as-is: organelle-typed 43/43, ref-typed-hash 9/9,
ref-typed-commit 12/12, ref-ontology-terms 13/13, go50-d25 9/9 — nothing
fixed, nothing edited. No gate wiring (step 2 is a separate dispatch).
No network, no Decide calls, no metrics.json edits, no git commits.
Ledger: one append via `ledger.py append_locked` (see record footer).

*Lane K step 1 — audit complete. Step 2 (production mutation-gate wiring +
planted-record probe) not started, per dispatch.*

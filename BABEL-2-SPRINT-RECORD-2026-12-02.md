# BABEL-2 SPRINT RECORD — F1 residue + F2 attack + ratification packets (2026-12-02)

Sprint lane BABEL-2 (ESTATE sprint 2026-12-02, Babel budget share ~150k).
Progress file: `~/workspace/sprint-2026-12-02/babel-bindings.md`.
Bounds observed: no production behaviour changes; no ratifications
manufactured; no destructive git ops; the only production-tree edit is the
INDEX.md addendum in §1.3, which the brief explicitly authorised.

---

## 1. F1 / F1B — fixes re-verified HOLDING; residue dispositioned

### 1.1 Re-verification (this lane's own runs, 2026-12-02)

Digests by direct hash:

- `sha256sum ~/workspace/go50-lab/canonical/GO_ONTOLOGY_v1_LOCK.md`
  = `d8210a4c569a069be2daf383ff6fcd88bcbf95d447199b2882660f79f07f84c1` (ratified, B1-01)
- `sha256sum ~/workspace/user/files/GO_ONTOLOGY_v1_LOCK_4_8hx6.md`
  = `18e06c3486b507fbeae9f87529f5e5dd1d43c87c9c2f0acdd84f74f1bb740041` (the draft)

Pins on disk, all three = ratified digest:

- `OPERATION-LOUISIANA/src/crates/luci2ota-layer2/src/ontology.rs` —
  `GO50_LOCK_SHA256` = `d8210a4c…f84c1` ✓ (F1)
- `organelles/crates/organelle-typed/src/lib.rs:112-113` —
  `GO50_LOCK_SHA256` = `d8210a4c…f84c1` ✓
- `cutecity-git/lucidota/go50-gbnf/src/board.rs:22` —
  `BOARD_SHA256` = `d8210a4c…f84c1` ✓ (F1B); fixture header
  `tests/fixtures/go50-board-seats.txt:3` = `d8210a4c…f84c1` ✓;
  design doc `05_OUTPUTS/JCODE_GO50_CONSTRAINED_GENERATION_DESIGN.md` §2.1
  pin = `d8210a4c…f84c1` ✓

Suites re-run:

- `cargo test -p luci2ota-layer2 --offline` — **62/62 pass**
  (3+15+3+7+3+31+0), identical to the F1 record.
- `cargo test -p organelle-typed --offline f6` — **10/10 pass**, incl.
  `f6_go50_lock_sha_pin` and `f6_lock_replacement_fails_next_dispatch`.
- `cargo test --offline` in go50-gbnf — lib **56/56**; phase0 27 passed /
  1 failed, the failure being `harness_end_to_end`, **pre-existing and
  pin-unrelated**: it panics on the missing old-worktree fixture path
  `~/workspace/cutecity-git/lucidota-go50-gbnf/go50-gbnf/tests/fixtures/hello.txt`
  (Errno 2) before any board assertion — byte-for-byte the F1B baseline.
  `board_matches_lock_fixture` run individually: **ok**.

**Verdict: F1 and F1B hold. +1 PROVEN (re-verified).**

### 1.2 Prepared correction diff — RFC-0000 (NOT edited; Louisiana-owned spec text)

File: `~/workspace/OPERATION-LOUISIANA/src/docs/RFC-0000-ENGINEERING-MASTER-SPEC.md:99`
(§2.2, Go50 preset). Exact one-line diff for the Louisiana/operator lane:

```diff
-   - Exact 50-term board from `GO_ONTOLOGY_v1_LOCK.md` (pinned SHA-256 `18e06c3486b507fbeae9f87529f5e5dd1d43c87c9c2f0acdd84f74f1bb740041`).
+   - Exact 50-term board from `GO_ONTOLOGY_v1_LOCK.md` (pinned SHA-256 `d8210a4c569a069be2daf383ff6fcd88bcbf95d447199b2882660f79f07f84c1`).
```

The RFC is a dated record; both prior lanes left the text standing and
named it. This lane concurs: the correction is one tap for the owning
lane, and the stale line misstates no behaviour (the code it specifies was
fixed by F1).

### 1.3 INDEX.md stale defect note — CLOSED (authorised edit)

`OPERATION-LOUISIANA/ontology-packs/INDEX.md` carries no `.sig` sidecar
(checked) and is a living index (dated assembly header + sections), so the
brief's additive-note route applies. The pack-go50 row's "One open defect"
clause was **not** rewritten (it is the 2026-11-29 record); instead a
dated addendum section was appended at the end of the file:
"## Addendum — 2026-12-02 (sprint BABEL-2): pack-go50 defect note CLOSED",
recording the F1 (ledger 23318) + F1B (ledger 23321) closure, this lane's
re-verification figures, and that the pack's snapshot copy
`organelle-typed-lib.rs` still shows the pre-fix pin by design (packs are
point-in-time copies). **This residue item is CLOSED.**

### 1.4 Prepared correction diff — BOARD_STATUS (NOT edited; shipped-string constant)

File: `cutecity-git/lucidota/go50-gbnf/src/board.rs:25`. The const's own
doc comment defines its semantics: "Lock status as stated in the LOCK
file header." The two headers, read this lane:

- Draft (as-found): "**Status:** CANDIDATE-LOCK. Becomes LOCKED on operator
  countersign + repo hash."
- Ratified LOCK (`go50-lab/canonical/GO_ONTOLOGY_v1_LOCK.md`): "**Status:**
  LOCKED — countersigned as canonical by the operator, Zachary Cameron,
  2026-11-27 (operator ruling D1…)."

Exact diff for the operator/Lane-I disposition (defect already filed as
BUG-STATUS-LOCK in the defect intake):

```diff
 /// Lock status as stated in the LOCK file header.
-pub const BOARD_STATUS: &str = "CANDIDATE-LOCK";
+pub const BOARD_STATUS: &str = "LOCKED";
```

Blast radius, from the F1B record: `BOARD_STATUS` is stamped into harness
receipts (`harness.rs:710`, `"board_status"` field), so the change alters
receipt content — which is precisely why it is an operator disposition
and not a pin-class fix. Companion decision in the same tap: the fixture
header line 4 (`# Status per file header: CANDIDATE-LOCK (countersign +
repo hash pending)`) quotes the *source draft's* header at generation
time; the F1B lane treated the fixture's provenance lines as history.
Whether that line is history or a live claim is the operator's call; if
live, it moves with the const.

---

## 2. F2 — attack executed in scratch; fork made one-tap-ready; NOTHING landed

Finding restated (Lane K step 1, binding check seq 33): registry record
`6b76341d0019…` ("Ontology terms (GO-50 canonical valence + 50-term
bootstrap; O-25/C-25 UNIMPLEMENTED)", ladder TEST-VERIFIED) — the crate
`organelles/crates/ref-ontology-terms` enforces, in
`InMemoryOntology::bootstrap_core()`, the PALANTOUR set (B1-29:
quarantined, "never a source for the canonical board").

### 2.1 Set arithmetic, re-measured this lane

Deterministic set comparison of `bootstrap_core()`'s 50 term literals
against the ratified board (go50-gbnf `BOARD_TERMS`, bound to the LOCK by
the passing `board_matches_lock_fixture` test): **intersection = exactly
{EVENT, TIME, TOOL, MODE} = 4/50; 46 PALANTOUR terms are off-board; 46
board terms are absent from the store.** Confirms Lane K's figure.

### 2.2 Caller census — the production behaviour change, measured exactly

Greps over live source (organelles workspace; OPERATION-LOUISIANA/src;
ontology workspace; lucidota-core-recovery; sun-eater; dispatch-fabric):

- `bootstrap_core` / `InMemoryOntology` callers outside the crate itself:
  **zero.** No live code outside ref-ontology-terms calls the store.
- The crate's only dependent: **ref-epistemic-gate**
  (`crates/ref-epistemic-gate/Cargo.toml:18`), and it consumes exactly one
  symbol — `gate.rs:7: pub use ref_ontology_terms::TernaryValence as
  Valence;` (default-features = false). It never touches the term store.
- The crate's own organelle surface (codon `ot`, feature "organelle")
  builds its store from `bootstrap_core()`; it is **not** registered in
  organelle-equivalence's host (which registers 12 other ref organelles)
  and no other registration was found in live source.
- The registry record's own `callers` field names only
  "ref-epistemic-gate (TernaryValence)".

So the behaviour change of either option is confined to: (i) the crate's
own test suite, and (ii) any future registration of the `ot` organelle.
**No production caller breaks under option A, on any term** — because no
production caller resolves terms through this store at all. The often-
repeated "TEST-VERIFIED with a production caller" is true of the *crate*
(the gate compiles against it) and false of the *term set* (nothing
production resolves through it); this record states both halves.

### 2.3 Option A — patch built and tested in scratch

Scratch: `~/workspace/sprint-2026-12-02/scratch/f2-optA/` (copy of the
crate; standalone Cargo.toml pointing at the real organelle-host/manifest
by path; production tree untouched). `OPTION-A-PATCH.diff` (532 lines,
`diff -u` of production vs scratch `ontology.rs`): replaces the
`bootstrap_core()` body with construction of exactly the ratified 50 board
terms in LOCK §1 seat order (definition strings cite the LOCK + seat;
parents empty; valence 0; type axis only where a board name coincides
with one). `lib.rs` byte-identical — `TernaryValence`, `OntologyTerm`,
the `OntologyStore` trait, and the organelle glue are untouched.

Test results (scratch, `cargo test --offline`, run under both
`--no-default-features` and default features — identical outcomes; the
default-features run proves the `ot` organelle glue compiles and runs on
the canonical store):

- **New enforcement tests 3/3 PASS:** `canonical_board_exact_set`
  (store = exactly the 50 board seats, each resolves),
  `palantour_only_terms_refused` (all 46 PALANTOUR-only names resolve
  `None`), `overlap_terms_present` (EVENT/TIME/TOOL/MODE resolve).
- **Neutral legacy tests 5/5 PASS:** `bootstrap_50`,
  `bootstrap_loads_50_terms`, `all_valence_in_range`, `unknown_none`,
  `ternary_valence_roundtrip` (the gate's dependency surface).
- **Legacy PALANTOUR-semantics tests 8 FAIL** — `resolve_ternary`,
  `by_type_agents`, `proven_terms`, `tainted_terms`, `hierarchy_is_a`,
  `parent_children_symmetric`, `term_count_by_type`,
  `tripartoken_is_a_term_not_code`. Each asserts PALANTOUR content
  (TERNARY as a Mode term, RECEIPT/ATTESTATION valence +1, VOID/
  TRUFFLEPIG valence −1, the PALANTOUR parent hierarchy and type counts,
  TRIPARTOKEN's presence). These tests *are* the wrong-board binding
  stated as assertions; landing option A replaces them with the
  enforcement tests above. They are enumerated here so the landing lane
  deletes/replaces exactly these 8 and no others.

Landing cost beyond the patch: authoring real per-term definitions from
the LOCK §3 productions (the scratch definitions are provenance strings —
honest placeholders, flagged in the patch header). The enforcement
property does not depend on definition text.

### 2.4 Option B — record-correction text, prepared (NOT appended anywhere)

Registry records are append-only and corrections ride consolidation
(the registry-citation-correction lane's finding stands: no append-format
correction mechanism exists). The verbatim correction text for the next
consolidation's successor record for seq 33 (`6b76341d0019…`):

> **name (corrected):** "Ontology terms (PALANTOUR valence + 50-term
> bootstrap; NOT the GO-50 board; O-25/C-25 UNIMPLEMENTED)"
> **io_out (corrected):** "bootstrap_core() serves the PALANTOUR 50-term
> set (B1-29, non-canonical named system, quarantined — never a source
> for the canonical board); intersection with the ratified GO-50 board
> is 4/50 (EVENT, TIME, TOOL, MODE). TernaryValence is the canonical
> ternary type consumed by ref-epistemic-gate. As a GO-50 binding this
> record FAILS (Lane K binding check seq 33); the crate is quarantined
> from GO-50 binding surfaces under operator ruling <F2 fork, option B,
> date>."
> **ladder_note (corrected):** "TEST-VERIFIED (PALANTOUR slice, as its
> own system); FAIL as a GO-50 binding; O-25/C-25 SPECIFIED-only"

Quarantine companions under option B: the crate manifest description in
`ref-ontology-terms/src/lib.rs` ("GO-50 ontology term store + canonical
TernaryValence") and the registry `callers` field stay as-is only if the
consolidation text above lands; the binding-check failure at seq 33
remains on the books *by design* under B (the verifier is not weakened —
the record stops claiming the binding instead).

### 2.5 The fork

Presented as packet **P-22** in
`~/workspace/babel/RATIFICATION-PACKETS-SPRINT-2026-12-02.md`, with the
lane recommendation (**A**) and its basis. Neither option was landed.

---

## 3. Ratification packets — delivered

`~/workspace/babel/RATIFICATION-PACKETS-SPRINT-2026-12-02.md` — count
reconciled by re-running `ratification_count.py` (register 36 lines):
**RATIFIED 9 · PROVISIONAL 17 · OPEN 5 · SUPERSEDED 1**; the sprint
list's "23 remaining" = 32 − 9, of which B1-02 (SUPERSEDED) owes no act,
leaving 22 actionable items in packets P-0…P-22 (P-0 = the C-4 master
question covering B1-07/14/15/18/19 + B1-24's record completion; P-5 and
P-18 bundle pairs). Every packet names the item, the act, a
recommendation with its basis (or an explicit no-recommendation where the
record supports none — P-15), and the evidence path. **Zero
ratifications manufactured; the register was not touched.**

## 4. Bounds compliance

Production-tree edits: exactly one — the INDEX.md addendum (§1.3),
explicitly authorised by the brief. Scratch work confined to
`~/workspace/sprint-2026-12-02/scratch/`. No registry edits, no register
edits, no git operations, no network, no Decide calls, no metrics.json
edits. One ledger append via `ledger.py append_locked` closes this record.

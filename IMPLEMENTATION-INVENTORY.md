# BABEL Lane B2 — Ontology Implementation Inventory (§3)

Recover-before-building inventory of executable ontology machinery on disk.
Method: deterministic filename find over `~/workspace`, `rg` content search in scoped
roots (ontology, organelles, OPERATION-LOUISIANA, full-throttle/ontology, go50-lab,
capability-registry), direct source reads, sha256 of every principal file, and a full
parse of the capability registry. Nothing was built in this lane.
Machine-readable twin: `implementation-register.jsonl` (24 items).
Ternary: +1 PROVEN · 0 UNKNOWN · −1 DISPROVEN/not-found in searched corpus.

## Headline counts (24 items)

| State | Count | Detail |
|---|---|---|
| Exists PROVEN | 19 | incl. 16-crate ontology workspace, organelles pair, luci2ota-layer2, validator, GBNF crate |
| Exists PARTIAL (0) | 2 | external adapters, ontology-aware graph traversal — patterns/records only, no verified implementation |
| Exists DISPROVEN (−1, coverage-bounded) | 3 | GO_ACTIVE_TERMS.json, TriPartoken implementation, @-numbering implementation |
| Integrated — named production caller | 3 | ref-ontology-terms ← ref-epistemic-gate; organelle-typed ← surface-mcp + organelle-equivalence; luci2ota-layer2 CompiledOntology ← Louisiana production composition |
| Integrated — workspace-internal only | 16 | the whole `~/workspace/ontology` workspace composes internally and is called by nothing outside itself that this lane could find |
| Activated (live now) PROVEN | **0** | no ontology/surface process observed in the ps check; every item's activation is UNKNOWN, none is proven live |
| Verified operation | TEST-VERIFIED 2 records · INTEGRATION-VERIFIED 1 · DISCOVERED 2 | ref-ontology-terms, GO contract validator (TEST); ontology_compilation_go50_d25_c25 (INTEGRATION); pt-semantic, GIS aggregate (DISCOVERED). All other grades UNKNOWN |

## §3 requirement compliance — production bindings referencing ontology version + digest

**Capability registry: 0 / 295.**
The registry schema (21 keys: callers, grade_change, hash, id, io_in, io_out,
io_unknown_reason, ladder, ladder_note, last_verified, legacy, name, note, owner,
paths, prior_registry, source, supersedes, symbols, tests) contains **no ontology
field at all**. 5/295 records mention "ontology" in prose; 1/295 (pt-semantic)
mentions `ontology_version` in a prose note ("414 is ontology_version, no 414-entry
table"); **0/295 carry an ontology version or digest as a field.**

**Organelle manifests: 0 sampled.** `manifest-json-schema.json` has no ontology
binding field; the sampled production manifest (claim-reconciler) carries
authority/codon/contracts/description/name/receipt_policy/schema_version/transports/
version — an ontology binding cannot currently be *expressed* in a manifest.

**The single exception in the whole estate:** `organelle-typed` pins
`GO50_LOCK_ID="GO-50"`, `GO50_LOCK_VERSION="v1"`, `GO50_LOCK_SHA256=18e06c34…0041`
and validates locks against it (lib.rs ~1519). But that sha is the **as-found draft**
(`GO_ONTOLOGY_v1_LOCK_4_8hx6.md`), not the canonical lock
(`GO_ONTOLOGY_v1_LOCK.md`, sha256 `d8210a4c…f84c1`, re-verified this lane), and the
source comment self-describes it as a CANDIDATE-LOCK whose countersign is pending.
So: bindings referencing version+digest today = **1, and it points at the draft.**

## What exists, by §3 function

- **Typed Rust representations — PROVEN, four times over.** `go50-core` (589 LOC:
  Constructor/Projector/Reality/Kind/Status/Repr/Warrant/Verdict, 15 invariants,
  REALITY vs WORKING_REALITY as types), `go50-d25` (DomainPrim), `go50-c25`
  (projection law), plus parallel implementations in organelles
  (`ref-ontology-terms` 880 LOC with TernaryValence −1/0/+1; `organelle-typed`
  2,873 LOC), Louisiana (`luci2ota-layer2::CompiledOntology`), and a fourth in
  full-send/projects/go-ontology. Duplication is the problem, not absence.
- **Canonical identifiers — PARTIAL.** GO50_LOCK_ID/VERSION consts, productions
  P1–P12 (go50-lab registry.json), seat-row layout 1–50 in GO50_TERMS.
  **@-numbering (@1–75): NOT FOUND as code.**
- **Versioned schemas — exist as data, unconsumed.** OFFICIAL_ONTOLOGY.json
  (version 1.0) and IO_ACTIVE_TERMS.json sit in the Diogenes trees with **no code
  consumer found**. **GO_ACTIVE_TERMS.json: NOT FOUND anywhere** (only the IO file
  exists, 5 copies).
- **Grammar validators — PROVEN.** go50-compiler (Sexp spec parser/compiler),
  go50-gbnf crate (constrained generation; the real crate is in cutecity-git —
  `~/workspace/go50-gbnf` is a docs-only shell), and the slot4 contract validator.
- **Semantic compatibility checks — PROVEN.** go50-checker (assume→claim,
  evidence→claim, authority→truth transitions emitting Receipts);
  luci2ota-layer2 `require_term`/`contains_exact` exact-membership enforcement.
- **Deterministic serialization — PROVEN.** go50-core `Receipt::to_json` +
  `content_id` (sha256 of canonical form); validator-rs JCS-style `canonical_json`
  differentially tested against its Python oracle.
- **Ontology-aware graph traversal — UNKNOWN.** The validator consumes ontology
  graph *records*; graph invariants are specified (full-throttle slot2d);
  OFFICIAL_ONTOLOGY.json embeds graph schemas. No dedicated traversal
  implementation was verified.
- **External terminology adapters — UNKNOWN.** OWL 2 one-way export (horned-owl)
  exists only as a harvested pattern in pack-d25's rationale; pt-bridge-matrix /
  pt-bridge-odin are named inside a DISCOVERED aggregate record, per-crate
  unverified.
- **TriPartoken — TERM ONLY (−1 for implementation).** Its own test in
  ref-ontology-terms (`tripartoken_is_a_term_not_code`) states the three-lane
  tokenization is "doc/data only".

## Contested / stale records (preserved, not reconciled)

1. **Ratification of the GO-50 lock is contradicted by two estate sources:**
  go50-lab/canonical/registry.json says "countersign not executed as a lock act;
  strata unadjudicated; exam transcript unarchived"; the Louisiana pack INDEX says
  "countersigned 2026-11-27". B1/operator question — this lane reconciles nothing.
2. **OFFICIAL_ONTOLOGY.json declares a GO-25 lock** (v1.0, locked 2026-05-29,
  25 terms) competing with the GO-50 lock. Independent historical system; preserved.
3. **Registry paths for the validator are stale:** graph.rs / matching.rs /
  pattern.rs / project.rs / store.rs do not exist at the recorded root; the Rust
  port is a single 1,167-LOC lib.rs at full-throttle/ontology/validator-rs.
4. **ref-ontology-terms' registry record** itself notes O-25/C-25 UNIMPLEMENTED in
  that crate, while go50-d25/go50-c25 and luci2ota-layer2 implement them elsewhere
  — three sources, three different D/CO states, all true of different code.

## Gaps → smallest closing actions (build items, NOT built here)

| # | Gap | Smallest closing action |
|---|---|---|
| G1 | Registry has no ontology version/digest field (0/295 compliant) | Add optional `ontology_version` + `ontology_digest` fields to the registry schema; backfill the 5 ontology records first |
| G2 | organelle-typed pins the draft sha, self-described CANDIDATE-LOCK | Operator/B1 ratification ruling, then a one-const repoint to `d8210a4c…f84c1` + regression test — do not repoint silently while ratification is contested |
| G3 | GO_ACTIVE_TERMS.json missing; IO file unconsumed | B1 authority decision: recover a GO terms file from the Diogenes corpus or declare the LOCK board + registry.json the canonical GO term source |
| G4 | TriPartoken is a term, not code | Recover the spec (Hypertimeline/Drive search) before any implementation is authorised |
| G5 | Validator registry paths stale | Correct the paths in the next registry consolidation (one record edit, hash-chain re-verify) |
| G6 | Four parallel ontology implementations | Name ONE canonical: the production-integrated pair (ref-ontology-terms + organelle-typed) is the evidence-backed candidate; demote the ontology workspace + full-send app to reference/prototype in the registry |
| G7 | Graph traversal unverified | Audit validator-rs lib.rs graph functions + the GIS go-ontology crate; one read lane, verdict per function |
| G8 | External adapters unverified (OWL export, pt-bridge-*) | Locate horned-owl usage by rg over the estate; if absent, record adapters as SPECIFIED-only and defer |
| G9 | Manifest schema cannot express an ontology binding | Add an optional `ontology {version, digest}` object to manifest-json-schema.json; require it for new manifests only |
| G10 | Nothing is activated | Operations decision, not a build: activation follows B1 ratification + G2; no lane should claim "live" until a process receipt exists |

## Bottom line

The estate does not lack ontology machinery — it has **four implementations, two
competing locks, and zero compliant bindings**. §3's deficit is not code; it is
convergence (one canonical implementation), ratification (which lock), and the
binding field itself (registry + manifest schemas). Every one of those is a small,
named action above; none requires inventing a new ontology system.

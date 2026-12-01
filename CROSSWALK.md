# CROSSWALK — OPERATION BABEL Lane B3

Crosswalk of the Abolish the Bureaucracy / Starve the Giant operation into the
ratified ontology. Machine-readable full record: `crosswalk.jsonl` (95 rows).
Unmapped concepts, counted and clustered: `UNMAPPED.md` (headline deliverable).

## Coverage

| Section | Mapped | Total | Notes |
|---|---|---|---|
| A — Babel §2 concept categories | 19 | 25 | 12 at ternary +1, 7 at 0 (compositions / CANDIDATE instance) |
| B — Named systems (S1–S8 harvests) | 24 | 33 | 3 at +1, 21 at 0 |
| C — Census activities + P-series artefacts | 28 | 31 | 5 at +1, 23 at 0 |
| **Total** | **71** | **89** | **79.8% mapped; 18 unmapped; +1 PROVEN = 20, 0 UNKNOWN = 69 (incl. all 18 unmapped)** |
| D — Disproven mappings (separate) | 6 | — | ternary −1, excluded from the coverage denominator |

## Term sources (authority discipline)
- **GO-50 board** — B1-01: countersigned LOCK, RATIFIED (operator ruling D1,
  Zachary Cameron, 2026-11-27). Pack copy used for text checks is byte-identical
  to canonical (sha256 d8210a4c…). Bindings cite seat numbers GO50-01…GO50-50.
- **D-25 onto-008 instance** — B1-10: ratification CANDIDATE (pattern RATIFIED
  per B1-08). Every D-25 binding is therefore capped at ternary 0 regardless of
  semantic exactness — the instance is not ratified, and this lane does not
  promote it.
- **Not used:** the PALANTOUR `ref-ontology-terms` store (B1-29: NON-CANONICAL
  named system; its definitions differ from LOCK and were not used to ground any
  rationale), OFFICIAL_ONTOLOGY.json / GO-25 (B1-06: a competing RATIFIED board
  whose conflict with GO-50 B1 itself records as unresolved — B3 binds to the
  GO-50 LOCK per the Babel directive's GO-50 primacy and flags the conflict
  rather than silently reconciling it).

## Method
- Original terminology preserved verbatim in every row (provenance).
- A binding was made only where the semantics correspond under LOCK grammar —
  productions and onto-008 guards — never on name similarity. Two worked
  refusals: monitoring's product binds to SIGNAL but **not** NAUGHTY (NAUGHTY
  requires CONTRADICTION against a grounded THRESHOLD, P11; a learned-normal
  deviation is not yet a contradiction), and the capability router was left
  UNKNOWN rather than bound to the lookalike INFLUENCE.
- Computational mechanisms were not mistaken for ontological primitives:
  systems bind by their estate *function* (classify / score / hypothesize /
  discover / fetch / signal), and where the function itself is untermed
  (heuristics, policy, strategy) the system is UNKNOWN.
- Per §6, every row carries four distinct fields: execution_status,
  authorization_status, epistemic_status (= ternary), operational_health.
  Worked example: eBPF-Jev — execution DISCOVERED, authorization NOT-AUTHORIZED
  (pack UNSIGNED → BLOCKED, which is correct operation), epistemic 0,
  health UNKNOWN. A correctly enforced refusal is recorded as healthy
  governance, not as a failed mapping (governance-loop row: health HEALTHY,
  authorisation OPERATOR-RESERVED).

## Strongest bindings (+1, LOCK-validated)
ENTITY, RELATIONSHIP, EVENT, TRANSITION, RESOURCE, CONSTRAINT, CLAIM,
EVIDENCE, HYPOTHESIS, TERNARY_STATE (for uncertainty), TOOL (capabilities;
rill-ml), PROCESS (algorithms incl. D* Lite and Minifish search, via the
seat-19 ALGORITHM demotion), CONTEXT, DEPENDENCY, ANCHOR (ledger append),
NARRATIVE (operator reporting), IDENTITY (P1 correlation-ID chain, via P7).

## §D — Mappings marked DISPROVEN (−1), and why
1. **algorithm as its own primitive** — demoted at seat 19 (ALGORITHM ⊂ PROCESS); register B1-25 RATIFIED.
2. **receipt = EVENT/transition** — onto-008 guard verbatim: "receipt is not the transition."
3. **prediction / NNUE score = EVIDENCE or truth** — onto-008 guards: "score is not reality"; "hypothesis is not evidence."
4. **not-found = ABSENCE** — ABSENCE was RETIRED; the P12 puzzle solves not-found inside the set (FRAME-closure + CONTRADICTION mints EVIDENCE, TERNARY_STATE −1).
5. **authority = OPERATOR** — typed-twins type error: holder ≠ grant. Authority itself stays UNKNOWN.
6. **learned model = TOOL (identity)** — mechanism mistaken for primitive (Babel §4; LOCK Preamble 1). A software library (rill-ml) does bind to TOOL; a trained artefact does not.

## Findings beyond the table
- **The governance vocabulary gap is the operation's biggest ontological
  finding:** authority, composition, calibration, the router, and governance
  itself — the concepts this operation is *about* — are 5 of the 18 unmapped.
  Under LOCK §7 these are candidate Global gaps for the sufficiency test; any
  closure needs the three membership gates plus operator ratification. This
  lane creates no terms.
- **D-25 onto-008 is doing heavy lifting** (7 primitives — lease, receipt,
  classify, score, hypothesize, discover, fetch — carrying 16 bindings) while
  sitting at CANDIDATE. Ratifying or replacing that instance is the single
  highest-leverage authority action for this crosswalk — it would let 16
  exact-semantics bindings be re-evaluated above 0. Recorded as a finding,
  not a request.
- **GO-25 vs GO-50 conflict (B1-06 vs B1-01) touches this lane:** B3 followed
  the Babel directive (GO-50 primacy). If the operator rules otherwise, every
  GO-50 binding in crosswalk.jsonl must be re-derived — none may be carried
  over by name.

## Status of this lane
- Execution: COMPLETE — crosswalk.jsonl (95 rows: 89 concepts + 6 disproven), CROSSWALK.md, UNMAPPED.md
- Authorization: AUTHORIZED for crosswalk production; NO canonical term created, amended, or promoted
- Epistemic: coverage counts are PROVEN (deterministic count over the written jsonl); individual bindings carry their own ternary per row
- Health: HEALTHY — nothing in production depends on this crosswalk yet

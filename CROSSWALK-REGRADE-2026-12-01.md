# CROSSWALK RE-GRADE — 2026-12-01 (post-ratification)

Executed under the operator blanket go-ahead 2026-12-01 ~15:30 CST, after
RATIFICATION-2026-12-01.md §§1–3 (D2–D8 ratified; onto-008 ratified as a
per-domain instance with dual status). Machine record:
`crosswalk-regrade-2026-12-01.jsonl` (16 rows). The original
`crosswalk.jsonl` and `CROSSWALK.md` are preserved unedited; this document
supersedes their ternary counts only.

## Method and discipline
- The re-grade set was measured, not assumed: every row in crosswalk.jsonl
  whose `canonical_binding_id` is a D25-* primitive of onto-008. That set
  is **16 rows** — exactly the set Lane B3 itself counted ("16
  exact-semantics bindings", CROSSWALK.md; CUT-AUDIT.md concurs).
- Every one of the 16 carried the same recorded cap, in its own text:
  source_authority "PACK-COPY of onto-008 D-25 instance (B1-10,
  ratification CANDIDATE; D-25 pattern RATIFIED per B1-08, instance not
  ratified)"; two rows state it in the rationale verbatim: "Instance is
  CANDIDATE, so ternary 0 despite exact semantics" (leases; Receipt
  creation).
- Ratification lifted the cap; it did not confer the grade. Each row was
  then re-graded on its recorded mapping evidence: the rationale's
  definition-and-guard correspondence argument and verification_status
  "semantics checked against onto-008 DomainPrim definitions+guards
  (pack-d25 go50-d25-lib.rs)". The authority artefact itself was
  re-verified this execution: `~/workspace/ontology/crates/go50-d25/
  src/lib.rs` sha256 451714b989f13312bf8af818cb849d2b4eac8915171751f566fc19b6c7550b7a
  — identical to register B1-10 — with all seven primitives present
  (classify, score, hypothesize, discover, fetch, receipt, lease).
- Result: **16 of 16 rise 0 → +1.** Per-row reservations already present
  in the original records are carried into the regrade record, not
  erased: ProtoNN (ranking secondary), LDC (execution DEFERRED on
  evidence/patent grounds — a separate field; the grade covers the
  function binding only), eBPF-Jev (authorization NOT-AUTHORIZED stands —
  a separate field), API contract retrieval (the CONTRACT artefact gap
  stands; the grade covers the retrieval act).

## The 16 rows
| # | Term | Binding | Was | Now |
|---|---|---|---|---|
| 17 | leases | D25-lease | 0 | +1 |
| 26 | eBPF-Jev | D25-classify | 0 | +1 |
| 27 | Bonsai | D25-classify | 0 | +1 |
| 28 | ProtoNN | D25-classify | 0 | +1 |
| 29 | NNUE (Sable / Luminex) | D25-score | 0 | +1 |
| 39 | FastGRNN | D25-hypothesize | 0 | +1 |
| 40 | Tsetlin Machine | D25-discover | 0 | +1 |
| 49 | Recursive Least Squares | D25-hypothesize | 0 | +1 |
| 50 | Echo State Networks | D25-hypothesize | 0 | +1 |
| 52 | Low-Dimensional Computing (LDC) | D25-classify | 0 | +1 |
| 62 | Capability discovery | D25-discover | 0 | +1 |
| 63 | Documentation retrieval | D25-fetch | 0 | +1 |
| 64 | API contract retrieval | D25-fetch | 0 | +1 |
| 68 | Receipt creation | D25-receipt | 0 | +1 |
| 69 | Receipt verification | D25-receipt | 0 | +1 |
| 78 | Lease management | D25-lease | 0 | +1 |

## Counts — before / after (deterministic count over crosswalk.jsonl + regrade)
| | Before | After |
|---|---|---|
| ternary +1 PROVEN | 20 | **36** |
| ternary 0 UNKNOWN | 69 | **53** |
| ternary −1 DISPROVEN | 6 | 6 |
| Coverage (mapped / 89 concepts) | 71/89 = 79.8% | 71/89 = 79.8% |

Coverage does not move: ratification raised grades on existing bindings;
it created no bindings and no terms.

## Rows examined and deliberately NOT re-graded
- **18 UNKNOWN-binding rows** (the UNMAPPED set): their cap is the
  absence of a canonical term. No D2–D8 ruling creates a term, and
  UNMAPPED.md records closure requires the LOCK §7 three gates + operator
  ratification of specific terms. Unchanged at 0.
- **GO50-bound rows at 0** (tasks, verification, mutations, promotion,
  demotion, retirement, Cancellation, Recovery, and the SIGNAL/PATTERN-
  class system rows): their authority (the LOCK) was already RATIFIED
  under D1; their 0 is Lane B3's composition/partial-correspondence
  grading, and no row's record names a D2–D8 fork as its cap. Changing
  them would require new mapping evidence, not ratification. Unchanged.
- **§D disproven rows (−1)**: two cite onto-008 guard text as their
  authority (receipt = EVENT; prediction/score = EVIDENCE). Ratifying the
  guard text confirms the disproofs; −1 stands. Unchanged.
- **Rows citing onto-008 only as a searched source** (verification_status
  "searched GO-50 board and onto-008 D-25 instance: no canonical term"):
  onto-008 was part of the search space, not the cap. Unchanged.

## On the "51 rows" figure in the tasking
The tasking stated 51 crosswalk rows were capped at 0 as bindings to
unratified onto-008. That figure is not reproducible from
crosswalk.jsonl by any count this lane could construct: D25-bound rows =
16; rows citing onto-008 in source_authority = 18; total ternary-0 rows
= 69. The re-grade covers the measured binding set (16). If a different
denominator was intended, its source is not in the babel records.

# UNMAPPED — OPERATION BABEL Lane B3

Headline deliverable. Every concept in the Abolish/Starve crosswalk that could
**not** be bound to a canonical term, counted and clustered. An unmapped concept
is a statement about the ontology's coverage of this operation — never a licence
to invent a term, and none of these were concealed inside COMMENT fields, opaque
JSON, or convenient synonyms.

**Coverage: 71 mapped / 89 total concepts = 79.8%. Unmapped: 18.**
(Plus 6 mappings evaluated and marked DISPROVEN at −1 — see CROSSWALK.md §D.
Disproven mappings are not counted in the coverage denominator.)

Term sources searched for every row: GO-50 board, 50 seats (B1-01, RATIFIED,
operator ruling D1 2026-11-27) and the onto-008 D-25 instance, 25 primitives
(B1-10, ratification CANDIDATE). The PALANTOUR term store was **not** used as a
definition source — B1-29 registers it NON-CANONICAL.

## The 18 unmapped concepts

### Cluster 1 — Governance vocabulary (5) — the headline gap
The operation's central concepts have no canonical terms.

| Concept | Why no binding exists |
|---|---|
| authority | OPERATOR (seat 23) is the holder; a scoped, delegable grant has no term. INTENT/AGENT are recorded in LOCK §5 as KNOCKING, unseated. |
| governance loop (S8) | The loop composes lease+gate+registry+receipts, but GOVERNANCE itself is untermable in the current board. |
| capability router (empirical) | Per-task allocation by measured outcome ≠ INFLUENCE (standing field). A name-match would be a semantic error. |
| composition | GROUP is a set of ENTITYs and asserts nothing about contracts/compatibility. |
| calibration | The agreement measurement between confidence and outcomes has no seat; MEASURE was WITHDRAWN (B1-25) and may not be resurrected by synonym. |

### Cluster 2 — Learned-artefact vocabulary (4)
| Concept | Why |
|---|---|
| models (learned artefacts) | No seat denotes state+function whose outputs are CLAIMs. TOOL would mistake mechanism for primitive. |
| organelles | The bounded component-with-manifest has no term; ENTITY conceals its contract semantics. |
| heuristics | PATTERN is what is hunted, PROCESS is the running; the guiding rule itself is untermed. (GOOSE inherits this.) |
| generative residue (R01–R13) | Defined by subtraction; its outputs bind (CLAIM/HYPOTHESIS), the category does not. |

### Cluster 3 — Policy / strategy / programme vocabulary (4)
| Concept | Why |
|---|---|
| VIPER | A distilled POLICY; the tree's leaves classify but the artefact's semantics are the policy. |
| INTERPRETER | An editable tree PROGRAMME; no seat denotes a programme. |
| CFR (tabular family) | Strategy under incomplete information; no game/strategy term, and its exploitability certificate is the semantics PROCESS would conceal. |
| Deep CFR | Inherits CFR's gap; additionally not a tiny artefact by any claim. |

### Cluster 4 — Existence or category failures (3)
| Concept | Why |
|---|---|
| Nerve | Not located anywhere in the estate (S5). Existence itself UNKNOWN; a binding cannot attach to an unlocated system. |
| TinyML IDS (generic category) | A category label, not a system. Nothing exists to bind. |
| GOOSE / WL-GOOSE | Inherits the Cluster-2 heuristics gap: its function (learned planning heuristics) is itself unmapped, so the system is too. |

### Cluster 5 — Measurement & lifecycle housekeeping (2)
| Concept | Why |
|---|---|
| cost × frequency weighting | A measure; MEASURE withdrawn from the board (B1-25). |
| cleanup | Regenerable-artefact removal under preservation rules; BOUNDARY would be a name-match only. |

**Count check (from crosswalk.jsonl, section counts):**
- Section A (concept categories): 6 unmapped of 25 — organelles, models, heuristics, authority, calibration, composition
- Section B (named systems): 9 unmapped of 33 — GOOSE, VIPER, INTERPRETER, CFR, Deep CFR, Nerve, TinyML IDS, governance loop, capability router
- Section C (activities/artefacts): 3 unmapped of 31 — cleanup, generative residue, cost×frequency weighting
- **Total: 18 unmapped of 89.**

## What would close each cluster (recorded, NOT authorised by this lane)
- Governance + policy clusters (9 of 18): these are candidate Global gaps under
  the LOCK §7 sufficiency test. Closing them requires a term to pass all three
  membership gates (grammar, non-derivability, use) **and operator ratification**
  — Babel §7: no LLM may independently amend canonical ontology.
- Learned-artefact cluster: a future D-25 domain instance for the
  inference/governance domain could carry domain terms (the onto-008 pattern
  shows how), but that instance does not exist and its pattern-level legitimacy
  does not make any specific term canonical today.
- Existence failures (Nerve, TinyML IDS): close by locating the artefact or by
  the operator withdrawing the name — not by ontology work.

## Status fields for this document itself
- Execution status: COMPLETE (crosswalk.jsonl written, 95 rows incl. §D)
- Authorization status: AUTHORIZED (Lane B3 tasking; no canonical term created or amended)
- Epistemic status: 0 (UNKNOWN) for every unmapped row above — by construction
- Operational health: HEALTHY (no production binding depends on this crosswalk yet)

---

## Addendum — Lane J step 1 (2026-12-01): extended-source search

The 18 concepts above were re-searched against the full Lane J primary-source
set (this document's original search covered GO-50 + onto-008 only):
OFFICIAL_ONTOLOGY.json (GO-25, 48 terms), IO_ACTIVE_TERMS.json (IO-25, 25
terms), the CO-25 June registry (25 terms), the full 25-primitive D-25
instance, and the pack-co25 texts. Full record: `LANE-J-STEP1-RECORD.md`;
machine rows appended to `crosswalk.jsonl` (section `J1:draft-coverage`).

- **Draft mappings (SPECIFIED, not decided): 2** — organelles → CO-06 MODULE;
  Generative residue (R01–R13) → IO-@75 RESIDUE. Draft coverage is now
  73/89; decided coverage is unchanged at 71/89.
- **NO-MAPPING-FOUND: the other 16** — each with candidates considered and
  rejected on semantics (recorded per item in the step-1 record). They remain
  UNKNOWN and are named residue: closure still requires what this document's
  "What would close each cluster" section says — LOCK §7 gates + operator
  ratification, artefact recovery (Nerve), or operator withdrawal of a
  category label (TinyML IDS). No term was created or amended by this lane.

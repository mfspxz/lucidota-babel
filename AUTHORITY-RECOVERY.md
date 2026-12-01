# OPERATION BABEL — Lane B1: Canonical Authority Recovery

Date: 2026-12-01. Method: recover, do not invent, do not silently reconcile.
Every item below was located on disk this run (or its absence established
against a named prior hunt), hashed with sha256, and recorded with its
ratification status and its conflicts **unresolved**. Full machine-readable
record: `authority-register.jsonl` (32 items).

**Counts:** 32 items — RATIFIED 7 · CANDIDATE 13 · DRAFT 5 · SUPERSEDED 1 ·
UNKNOWN 6. Ternary: +1 PROVEN 18 · 0 UNKNOWN 13 · −1 DISPROVEN 1
(the −1 is the *existence* of `CO_ACTIVE_TERMS.json`, documented never seeded).

---

## 1. The GO-50 board — RATIFIED, with two stale registers

- **Canonical LOCK:** `~/workspace/go50-lab/canonical/GO_ONTOLOGY_v1_LOCK.md`,
  sha256 `d8210a4c569a069b…f84c1` (17,740 B). The ontology-packs copy
  (`pack-go50/GO_ONTOLOGY_v1_LOCK.canonical.md`) is byte-identical.
- **Ratification:** operator ruling **D1 (option A1) — "Countersign the LOCK
  as canonical"**, Zachary Cameron, main chat **2026-11-27 21:55 CST**;
  applied 2026-11-28 in `full-throttle/ontology/slot1d-d1-ruling-applied.md`,
  ledger seq **22992**, entry `d34122c2…567d`. The as-found pre-countersign
  original is preserved at `GO_ONTOLOGY_v1_LOCK.as-found-2026-11-27.md`
  (sha `ca763144…c27`, self-declared CANDIDATE-LOCK).
- **Stale registers (conflict, unresolved):** `SOURCE-REGISTER.md` and
  `canonical/registry.json` both still record the LOCK as **CANDIDATE-LOCK**
  and (the register) D-25/C-25 as "no populated artifact recovered." Both
  predate D1 and the harness/packs. Recorded, not edited, not reconciled.
- **Open defect (PROVEN, from the pack INDEX):** shipped code pins the
  *draft* lock sha `18e06c34…` (`~/workspace/user/files/GO_ONTOLOGY_v1_LOCK_4_8hx6.md`),
  not the canonical `d8210a4c…`. Content differs only in the 18-line status
  block, but every production binding citing the pin cites the draft. This is
  Babel §3's first named fix target.

### The board's structural features — preserved verbatim from the LOCK

**50 seats, original geometry, six seats re-won** (LOCK §1):

| # | Terms |
|---|---|
| 1–5 | ENTITY · ATTRIBUTE · RELATIONSHIP · FRICTION · LEVERAGE |
| 6–10 | VISIBILITY · ACTION · EVENT · TIME · PATTERN |
| 11–15 | HYPOTHESIS · CLAIM · EVIDENCE · IDENTITY † · SIGNAL |
| 16–20 | GLOW · KIND † · TOOL · PROCESS † · NAUGHTY |
| 21–25 | NICE · GROUP · OPERATOR · MODE · COMMENT |
| 26–30 | REALITY · WORKING_REALITY · CONTRADICTION · ANCHOR · NARRATIVE |
| 31–35 | CONTEXT · FRAME · LOVE † · BOUNDARY · THRESHOLD |
| 36–40 | TRIGGER · CONSEQUENCE · DEPENDENCY · CONSTRAINT · CAPACITY |
| 41–45 | RESOURCE · TENSION · INFLUENCE † · TRANSITION · STATE |
| 46–50 | PHASE · VECTOR · DIMENSION · TERNARY_STATE † · ATTUNEMENT |

† = seat changed occupant during adversarial review, validated by operator
productions: 14 ATOMIC_ID→IDENTITY · 17 TERM→KIND · 19 ALGORITHM→PROCESS ·
33 LAYER→LOVE · 43 RESOLUTION→INFLUENCE · 49 TRUTH→TERNARY_STATE.

**The open field / the blank / the unoccupied cell.** The board carries no
empty seat in its 50 — the openness is doctrinal, and it is operator-ruled:
ledger **22883** — round-1 red-team complaints "covered by TERNARY_STATE and
the open field"; ledger **22884** — **"The blank is a working state; nothing
(0) is powerful; +1 0 −1 as-is, as necessary."** The grammar's own shape
carries the same opening: LOCK §4's twin pattern (ACTION : INFLUENCE ::
KIND : LOVE) records that "the KIND row's empty field-slot predicted" the
standing twin before it was named — an empty slot in the pattern is a
working position, not a defect. Any Babel representation that fills,
deletes, or renames this openness without an operator ruling is a violation
of the recovered record.

**Observer stratum (LOCK §1, verbatim header: "Strata (PROPOSED — not yet
adjudicated by operator; confirm or strike on lock)"):**

- WORLD (limits, forces, structure): FRICTION LEVERAGE TIME BOUNDARY
  THRESHOLD TRIGGER CONSEQUENCE DEPENDENCY CONSTRAINT CAPACITY RESOURCE
  TENSION INFLUENCE TRANSITION STATE PHASE VECTOR DIMENSION EVENT ACTION
  PROCESS ENTITY ATTRIBUTE RELATIONSHIP IDENTITY GROUP
- KNOWLEDGE (epistemic spine): HYPOTHESIS CLAIM EVIDENCE SIGNAL PATTERN
  CONTRADICTION REALITY WORKING_REALITY TERNARY_STATE NARRATIVE ANCHOR
  CONTEXT FRAME
- SYSTEM (this system's machinery): TOOL MODE OPERATOR COMMENT
- OBSERVER (coupling and valence): VISIBILITY GLOW ATTUNEMENT NICE KIND
  NAUGHTY LOVE

Status: the **board** is ratified; the **strata** were never separately
adjudicated — stratum assignment remains **0 UNKNOWN** (register B1-31).

**Discrete acts vs standing fields (LOCK §4 typed twins, verbatim pattern):**
ACTION (discrete exertion) : INFLUENCE (standing exertion, control) ::
KIND (discrete benefit) : LOVE (standing benefit, no control) — impulse vs
field. Further twin axes: VISIBILITY (public salience) vs GLOW (observer
salience); CLAIM vs act; discrete/standing, claim/act, public/observer —
"the set does not collapse lookalikes; it splits them by ontological type."

**REALITY vs WORKING_REALITY:** both are seats (26, 27). The exam's
registry-absence production (LOCK §3) runs on the distinction verbatim:
WORKING_REALITY holds a CLAIM; search yields no SIGNAL → REALITY *collides*
with WORKING_REALITY → CONTRADICTION fires → TERNARY_STATE = −1; and the
no-SIGNAL path leaves TERNARY_STATE = 0. OFFICIAL_ONTOLOGY.json (B1-06)
independently carries both as extension terms, with the operator as
"abductive_chooser_of_working_reality_under_receipt_discipline."

**MOTION holds no seat** — EXECUTED by the operator (LOCK §5): "Everything
is async as fuck" — no shared clock, no universal now; motion is reader-side
reconstruction from VECTOR + TIME through ATTUNEMENT.

**Names are mnemonic; grammar is authoritative.** LOCK Preamble: a term's
meaning is its productions. Membership gates (§2): grammar gate (≥1
production doing work), non-derivability gate (not composable in ≤2 steps),
use gate (naming it changes what the operator can do).

**Fidelity exam (LOCK §6, the validation receipt):** 5×10 exam,
2026-07-12/13 session — **50/50 terms used · 45 at +1 · 5 at 0 · 0 at −1 ·
no bust · closure puzzle solved inside the set.** Zeros on record:
BOUNDARY (Q1); REALITY, WORKING_REALITY, TOOL, STATE (Q3). The exam
*transcript* artefact itself is a registered unknown (B1-32) — the LOCK is
the index, not the substitute, in its own words.

## 2. OFFICIAL_ONTOLOGY.json — the GO-25 conflict, recorded whole

`OFFICIAL_ONTOLOGY.json` (sha `17f7bc66…`, 5,008 B; identical copies in
full-take, remote-repos, and remote-migrations Diogenes trees) declares:
`"official_ontology": "GO-25"`, locked **2026-05-29 by the operator**,
25 terms, 48 with extensions, and **never mentions GO-50**. Its ternary
doctrine: "All complexity is expressed via ternary state on these 25 terms.
No new terms. The ontology does not grow — the state space does."

This is a genuine conflict with the countersigned GO-50 board, recorded —
**not reconciled**. What the record does contain: slot1d's annotation
collapses finding F2 into D1 ("GO-50 is official on countersign"), and
slot1b's D5 option E3 (GO-25 keeps the crown until a GO-50 lock completes)
is mooted by D1-A1. But the locked file itself was never amended, and
Babel takes no position: an operator ruling that speaks to
OFFICIAL_ONTOLOGY.json directly is still owed if the two files are ever to
agree in their own texts. It also archives **ROOT-414** ("Do not reactivate
unless explicit operator order") against the June/SOUL live treatment —
fork **D4**, open.

## 3. D-25 and CO-25 / C-25 — patterns, instances, and the name collisions

**D-25 (domain):** pattern RATIFIED (LOCK §7 + operator FACT 2026-11-29:
one ontology of ≤25 **per domain**, typed specialization of GO-50, rings
never merge). Instances on disk: Event Site Logistics C2 (25 terms with
GO-50 parents, `0cd2ccd9…`) and the harness crate `go50-d25` (onto-008,
9 tests, `451714b9…`). **Forks open:** D3 (register says no populated D-25
exists; harness says built and PROVEN-mechanical — the dual-status option
B3 is unruled) and D8b (per-domain ceiling vs the harness's singular
"the D-25"), which feeds D8a (13 constructors vs board as formal core —
equivalence UNKNOWN, no source states it).

**CO-25 — two systems, one name, both recorded:**
1. **Client ontology (Nov-29 sense) — RATIFIED pattern.** Operator FACT
   2026-11-29 22:47 CST: "CO25 is CLIENT ao thats specific to the User."
   Instance 1: Shambhala, exactly 25 terms (`a8cac3ab…`), PROVEN as a
   recorded instance. Instance 2: CO25-FACTORY-DRAFT (`ff593cfa…`),
   **DRAFT — unratified**, says so in its own header.
2. **Coding Ontology (June sense) — secondary recovery only.** Registry
   CO-01 IMPORT … CO-25 REVERT survives solely as June-transcript Listing B
   (slot1f verdict: PARTIAL). Primary `/ONTOLOGIES/CO-25.json` (+
   `co_schema.sql`, `code_ontology_mapper.py`, `co_terms.json`):
   **UNKNOWN** — absent from every searched surface. `CO_ACTIVE_TERMS.json`:
   documented MISSING by three estate documents — the working-layer CO
   block (@26–@50) was **never seeded**; existence DISPROVEN (−1) on that
   record, with GO's 48 terms squatting the ID range ("convergence
   landmine").
The collision between (1) and (2) maps to **D2** and is not reconciled here.
Kept separate from both, per the pack RATIONALE's three-way distinction:
the **go50-c25 projection law** (onto-009 — lossy-by-design, declared loss,
status-monotone; a function, not a vocabulary) and PALANTOUR's C-25
per-client *Functions* namesake. What kind of thing C-25 is — vocabulary,
projection, or functions — is fork **D6**, unrulable before D2.

## 4. IO-25 — two registers, do not merge

- **Canonical register:** IO-01 **PERSONA** ("AI identity") … IO-25
  **REFLECTION** ("Self-review"), June transcript structured registry
  (~lines 1784–1808), "Verified Terms: All 25 found." Primary
  `/ONTOLOGIES/IO-25.json` unrecovered → recovery **PARTIAL**, secondary
  evidence only.
- **Forensic register:** `IO_ACTIVE_TERMS.json` — ontology "IO-25",
  layer "−1", author Indy_READs, 2026-05-28; terms **@51 LIE … @75**
  (GHOST, ECHO, SCAR, HUNGER, QUARRY, BLIND, TRAIL, DEN, MASK…). All
  located copies are sha-identical (`f5763676…`) across the three Diogenes
  trees. This register was **used in production** (graph edge types + a
  production prompt, lane-03 Evidence 5).
- The two registers share **0 of 25 terms** (lane-03 mechanical result),
  and the @-scheme's unified numbering (GO @01–25 + CO @26–50 + IO @51–75,
  no 414) is incompatible with the June four-system numbering. Fork
  **D8d/F12** — open, follows D2. Neither register supersedes the other on
  any evidence in hand.

## 5. Maps and red-team reports — all four in `~/workspace/cute-city-wiring/`

| File | sha256 (measured this run) | Status |
|---|---|---|
| GO50-MAP.md | `a3946513…` (matches register) | Working map; superseded as operative by the H9 map per operator correction, retained on record |
| GO50-H9-MAP.md | `fc989328…` — **register says `7b539db5…`** | Operative map, **KNOWN-DEFECTIVE**: attributes 9front mechanisms (venti, factotum, snapshots, plumber) to h9-as-built; correction owed (Directive §11, R2 lane 8) |
| GO50-REDTEAM.md | `09ff0c28…` (matches register) | Round 1, preserved with operator ruling prepended (ledger 22883) |
| GO50-REDTEAM-R2.md | `804d67c2…` (matches register) | Round 2, preserved as filed; findings enter §12 reclassification |

The H9 map's hash conflict is new this run: either the file changed after
the register was compiled or the register hash is stale — which, is
UNKNOWN. Recorded, not reconciled. (A third, distinct red-team artefact —
the `go50-redteam` crate, onto-013, 17 tests — exists in the harness canon;
it is not either report.)

## 6. Grammar, productions, rejected terms, amendments

- **Grammar (RATIFIED):** LOCK §3 — 12 canonical productions P1–P12 in the
  operator's verbs (16-verb set: becomes, crushes, reduces, hunts, arrays,
  phase-locks, collides, fires, mints, decays, transmits, emits, resolves,
  transforms, re-types, grounds) + 8 retained static productions (ENTITY
  has ATTRIBUTE · ENTITY has RELATIONSHIP to ENTITY · EVIDENCE supports
  CLAIM · CLAIM forms HYPOTHESIS · SIGNAL reveals PATTERN · GLOW is
  observer-specific · TOOL runs PROCESS via OPERATOR under MODE · COMMENT
  is judgment attached to an ANCHOR). Laboratory restatement:
  `go50-lab/grammar/B-02-GRAMMAR.md` (+ B-05-RINGS.md) — working packets;
  the grammar they quote is the LOCK's.
- **Rejected/demoted/executed (LOCK §5, ratified with the board):**
  DEMOTED to Domain — ATOMIC_ID, TRUTH, ALGORITHM, TERM, LAYER, RESOLUTION.
  EXECUTED — MOTION. SUPERSEDED — INFLUENCE-as-composite. KNOCKING,
  unseated — INTENT, AGENT. Gate-killed in §2 — RESOLUTION, LAYER, MOTION,
  MEAN. Laboratory verdicts: `go50-lab/registries/rejected-registry.jsonl`.
- **Amendments in force:** exactly the six seat changes (§1 above) + the
  §5 dispositions, all inside the countersigned LOCK. **Everything later
  is proposal-grade:** slot2b amendment proposals (B3/B12/B2/B1) declare
  themselves "PROPOSALS ONLY" in their own header and amended nothing.

## 7. TriPartoken and organelle contracts

- **TriPartoken:** designed 2026-11-25. Located: `full-send/projects/
  tripartoken/SEEK-REPORT.md` (sha `075f2776…`). The register's cited
  `cross-ai-report/TRIPARTOKEN-DEEP-DIVE-ANALYSIS.md` was **not found at
  that path this run** — register citation stale or file moved, UNKNOWN
  which (provenance gap, recorded). Wiring status per the register: the
  four primitives (principal identity, minting authority, ownership,
  ephemeral capability tokens) were formally undefined at the wiring level;
  laboratory packet A-11 types all four in board terms and reclassifies
  the remainder as operator policy decisions for a D-25 specification.
  **No ratified TriPartoken specification was located** — CANDIDATE/design
  grade only.
- **Organelle contracts:** `organelles/crates/organelle-typed` ships
  `GO50_TERMS` + `GO50_LOCK_SHA256` pin (the stale-draft pin, §1 above);
  `organelles/crates/ref-ontology-terms` ships the term store +
  `TernaryValence`; harness `go50-organelle` (onto-014) is manifest +
  interface with host integration BLOCKED on org-002. Contract surfaces in
  full-throttle: slot3a–h organelle-boundaries dossiers, slot4-contracts,
  validator-rs (slot2g Rust validator). Implementations proven on disk;
  none of the working contract documents is itself ratified.

## 8. PALANTOUR go-ontology — named NON-CANONICAL system

Registered so no lane conflates it again. PALANTOUR's `go-ontology` crate
carries a **different, unrelated 50-term set** (OBJECT/EVENT/EDGE/TOOL/
MODE/AGENT/SHELL taxonomy; OBJECT, RECEIPT, GATE, GRAPH, CAS, QUEUE,
ORGANELLE, CONTRACT, VOID, LEDGER, REFUTATION, ATTESTATION, SNOWBALL,
CHRONO_LEDGER, WELD, TRIPARTOKEN…). The framework file's own header:
**"NOT SHAMBHALA'S GO-50."** The Custodian register quarantines it:
"a separate vocabulary — never a source for the canonical board."
Its stack names the middle slot O-25 (Object-Types) and C-25 as per-client
Functions — both foreign to the canonical line and inputs to D2/D6 only as
evidence of the collision. Its framework doc's category counts are also
arithmetically wrong as printed (slot1b M1: TOOL 10 not 8, MODE 12 not 9,
SHELL 3 not 4 — corrected headings sum to the asserted 50); the fix is
agent-closable and was stated, not applied, by slot1b.

## 9. Registered unknowns (never to be filled by invention)

ACTIVE_ONTOLOGY.json (the pointer LOCK §9 would move from "GO-25" to
"GO-v1") · GO_ACTIVE_TERMS.json · the 5×10 exam transcript · the GO-25
predecessor board as an artefact separate from OFFICIAL_ONTOLOGY.json ·
414's definition (D4) · the LOCK strata adjudication (B1-31) · whether the
June CO-25 registry was generated from a real file (B1-16).

## 10. Top named conflicts requiring operator rulings

| # | Conflict | Fork | Status of the fork |
|---|---|---|---|
| 1 | Which systems occupy the stack, peers or rings — June stack (GO-50, CO-25, IO-25, 414 concurrent) vs harness rings (GO-50 → D-25 → C-25) vs PALANTOUR (O-25 middle). CO-25 = Coding (June) vs Client (Nov-29 FACT) lives here. | **D2** | OPEN — load-bearing; D6 and half of D8 cannot close before it |
| 2 | OFFICIAL_ONTOLOGY's GO-25 vs the countersigned GO-50 as "the official ontology" in the files' own texts | **D5/F2** (E3 residue after D1) | PARTIALLY collapsed into D1 by annotation; the locked file itself unamended — a direct ruling is still owed if the texts are to agree |
| 3 | Do D-25 / C-25 exist *canonically* — Custodian register (no) vs harness canon (built, PROVEN-mechanical) | **D3** | OPEN — dual-status option B3 unruled; stale register (§1) is this fork's symptom |
| 4 | 414: archived (OFFICIAL_ONTOLOGY rule) vs live foundation (June + SOUL) | **D4** | OPEN — reactivation requires the explicit order the archived rule names |
| 5 | What kind of thing C-25 is: vocabulary vs projection vs functions | **D6** | OPEN — cannot be ruled before D2 |
| 6 | Truth states: terms (June registry GO-21…25, GO-37) vs status (LOCK seat 49 + OFFICIAL doctrine) | **D7** | OPEN — under D1-A1, G1 (status wins) follows almost mechanically but was never separately ruled |
| 7 | Formal core: 13 constructors + 2 projectors vs the 50-term board + P1–P12; equivalence unproven | **D8a/F4** | OPEN — dossier slot1h exists; H1 (two layers) requires an equivalence spec that does not exist |
| 8 | D-25: per-domain ceiling vs one canonical set | **D8b/F5** | OPEN — follows D3 |
| 9 | June stack shared terms RECEIPT / EVIDENCE / WITNESS across "separate" systems (slot1e: EVIDENCE identical gloss, WITNESS near-identical, RECEIPT genuinely incompatible — three different situations, not one) | **D8c/F11** | OPEN |
| 10 | IO-25: canonical register vs forensic @51–75 register, 0/25 overlap, incompatible numbering schemes | **D8d/F12** | OPEN — follows D2 |
| — | LOCK strata adjudication; GO50-H9-MAP hash drift (fc989328… vs registered 7b539db5…); shipped-code draft-sha pin | no fork number | Strata: confirm-or-strike owed. Hash drift + stale pin: agent-verifiable defects, named for Babel §3/§7 lanes, no ruling needed to *detect* — correction of the H9 map is already owed per Directive §11 |

**D1 is the only closed fork** (countersigned 2026-11-27, ledger 22992;
F15 and F2 closed/collapsed with it per slot1d). D2–D8 all stand exactly
as slot1b recorded them. Nothing in this recovery merged, aliased,
normalized, or promoted anything.

— Babel Lane B1. Forks preserved as found.

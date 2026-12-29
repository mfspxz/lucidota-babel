# RATIFICATION ACCOUNTING — OPERATION BABEL Lane I, step 1 reconciliation (2026-12-01)

**Lane:** ESTATE COMPLETION DIRECTIVE, Lane I (Authority ratification accounting), steps 1–4.
**Scope:** accounting only. No ontology semantics were created, split, merged, renamed, or
reinterpreted by this record (ONTOLOGY-MUTATION-PROHIBITION.md). No new ratifications were
made; items were classified from the records, and ambiguities are named, not resolved.

## Sources reconciled (three, deterministically)

1. **Authority register:** `~/workspace/babel/authority-register.jsonl` — 36 lines:
   32 original B1 lines + 4 `status_update` lines appended by the 2026-12-01 ratification
   execution (B1-10, B1-31, B1-08, B1-01). Effective status per item = latest record in
   file order (the register's own supersession rule; originals preserved).
2. **Ratification record + instrument:** `~/workspace/babel/RATIFICATION-2026-12-01.md`,
   executing the operator blanket go-ahead (Zachary Cameron, 2026-12-01 ~15:30 CST,
   approving the outstanding-decisions list from checkpoint 20261201T212614Z; Babel items
   verbatim: "Babel provisional rulings D2-D8 + observer strata ratification; onto-008
   ratification or replacement"; condition: nothing destructive, nothing that removes
   functionality; forks resolve on the executing lanes' documented recommendations).
3. **Dashboard source:** `~/workspace/telemetry/metrics.json`, OPERATION BABEL line
   "Authority ratification".

## Before / after

| Count | Value | How obtained |
|---|---|---|
| Dashboard as found | **7/32** | metrics.json stored num (hand-stored, stale) |
| Register, original 32 lines only | **7/32** | `ratification_count.py` logic over the first 32 register lines: RATIFIED = B1-01, B1-06, B1-08, B1-11, B1-12, B1-24, B1-25 |
| Register truth (all 36 lines, latest wins) | **9/32** | `ratification_count.py` over the full register |
| Dashboard after this fix | **9/32** | metrics.json num set to the computed count; verified equal (see Verification) |

**Divergence mechanism, proven:** the dashboard's *note* was updated when the ratification
landed ("D2-D8 + observer strata RATIFIED 2026-12-01 … onto-008 ratified as per-domain
instance") but its *num* was never recomputed — it still held the pre-ratification count of
the 7 items ratified under earlier instruments. The ratification execution appended two
item-level status changes to the register (B1-10 CANDIDATE→RATIFIED, B1-31 UNKNOWN→RATIFIED);
7 + 2 = 9. The count and the record disagreed because the count was stored, not computed.

## Category mapping (accounting convention, stated for audit)

The register's vocabulary is RATIFIED / CANDIDATE / DRAFT / UNKNOWN / SUPERSEDED; Lane I's
target buckets are RATIFIED / PROVISIONAL / OPEN. The counting script applies, deterministically:
status `RATIFIED*` → **RATIFIED**; `CANDIDATE` or `DRAFT` → **PROVISIONAL**; `UNKNOWN` → **OPEN**;
`SUPERSEDED` → reported as **SUPERSEDED**, outside the three buckets (Conflict C-2 — named,
not silently bucketed). Result over 32 items: **RATIFIED 9 · PROVISIONAL 17 · OPEN 5 · SUPERSEDED 1**.

## The 32 items

| ID | Item | Category | Effective register status | Ratifying instrument / evidence cite |
|---|---|---|---|---|
| B1-01 | GO-50 canonical LOCK (countersigned board) | RATIFIED | RATIFIED (unchanged) | Operator ruling D1 (option A1), 2026-11-27 21:55 CST; ledger seq 22992 |
| B1-02 | GO-50 LOCK as-found (pre-countersign original) | SUPERSEDED | SUPERSEDED | Superseded by B1-01 via the D1 countersign; preserved as provenance — see Conflict C-2 |
| B1-03 | GO-50 LOCK draft copy (user/files 4_8hx6) | PROVISIONAL | CANDIDATE | — |
| B1-04 | Canonical SOURCE-REGISTER (Custodian register) | PROVISIONAL | DRAFT | — |
| B1-05 | go50-lab canonical registry.json | PROVISIONAL | DRAFT | — |
| B1-06 | OFFICIAL_ONTOLOGY.json — GO-25 official ontology | RATIFIED | RATIFIED | Register cites the file's own in-file declaration (locked_by operator, 2026-05-29) — see Conflict C-3 |
| B1-07 | June registry GO-50 set (GO-01..GO-50, transcript) | PROVISIONAL | CANDIDATE | — (D7 touches its recorded conflict; no item status update — see Conflict C-4) |
| B1-08 | D-25 pattern (per-domain ceiling, LOCK S7) | RATIFIED | RATIFIED (unchanged) | LOCK S7 as countersigned (D1) + operator FACT 2026-11-29 22:47 CST; D8b/F5 conflict closed by status_update 2026-12-01 (ratified I1) |
| B1-09 | D-25 instance: Event Site Logistics C2 (25 terms) | PROVISIONAL | CANDIDATE | — |
| B1-10 | go50-d25 crate (onto-008, investigative+runtime domain) | RATIFIED | RATIFIED (per-domain instance; dual status: canonical-recovered: none; harness-built: exists, populated, test-backed) | RATIFIED-2026-12-01 — blanket go-ahead (checkpoint 20261201T212614Z list: 'onto-008 ratification or replacement'); RATIFICATION-2026-12-01.md S3, per ratified D3=B3 + D8b=I1 + D2=A-IV; dual status recorded; NOT replaced, NOT promoted to canonical-recovered |
| B1-11 | CO-25 client pattern (per-client ontology, Nov-29 sense) | RATIFIED | RATIFIED | Operator FACT correction 2026-11-29 22:47 CST; SOUL.md S1 |
| B1-12 | CO-25 instance: Shambhala client ontology (exactly 25 terms) | RATIFIED | RATIFIED | Recorded instance; pack INDEX grades Shambhala PROVEN (instrument as recorded in the register line) |
| B1-13 | CO25-FACTORY-DRAFT (factory operator's own 25) | PROVISIONAL | DRAFT | — |
| B1-14 | go50-c25 crate — client projection law (onto-009) | PROVISIONAL | CANDIDATE | — (D6=F-1 ratified the kind distinction; no item status update — see Conflict C-4) |
| B1-15 | CO-25 June registry — Coding Ontology (CO-01 IMPORT..CO-25 REVERT) | PROVISIONAL | CANDIDATE | — (D2 touches its recorded name conflict; no item status update — see Conflict C-4) |
| B1-16 | CO-25 primary artifact /ONTOLOGIES/CO-25.json (+ co_schema.sql, code_ontology_mapper.py, co_terms.json) | OPEN | UNKNOWN | — |
| B1-17 | CO_ACTIVE_TERMS.json / @26-50 CO block of the working layer | OPEN | UNKNOWN | — |
| B1-18 | IO-25 canonical register (IO-01 PERSONA..IO-25 REFLECTION, June) | PROVISIONAL | CANDIDATE | — (D8d=Modified K3 ratified 'preserve both registers; verify authority independently'; no item status update — see Conflict C-4) |
| B1-19 | IO_ACTIVE_TERMS.json — forensic register @51-75 | PROVISIONAL | CANDIDATE | — (same D8d note as B1-18 — see Conflict C-4) |
| B1-20 | GO50-MAP (board -> primitive basis) | PROVISIONAL | DRAFT | — |
| B1-21 | GO50-H9-MAP (board -> H9 transit) | PROVISIONAL | DRAFT | — (register also records a hash conflict for this file: register states 7b539db5..., disk hashes fc989328...; unresolved on the register line) |
| B1-22 | GO50-REDTEAM.md — red-team round 1 | PROVISIONAL | CANDIDATE | — |
| B1-23 | GO50-REDTEAM-R2.md — red-team round 2 | PROVISIONAL | CANDIDATE | — |
| B1-24 | Original grammar: LOCK S3 productions P1-P12 + retained static productions | RATIFIED | RATIFIED | LOCK S3 as countersigned (D1). Records note: its original line's D8a/F4 conflict was closed by ratified Modified H1 on 2026-12-01, but no status_update line was appended for B1-24 (status already RATIFIED; closure unrecorded in the register) |
| B1-25 | Rejected / demoted / executed terms + rejected-claims registry | RATIFIED | RATIFIED | LOCK S5 dispositions as countersigned (D1) |
| B1-26 | Historical amendments: seat changes + amendment proposals | PROVISIONAL | CANDIDATE | Mixed item — see Conflict C-5: six seat swaps ratified inside the countersigned LOCK; the slot2b amendment proposals in the same item are unratified |
| B1-27 | TriPartoken specifications | PROVISIONAL | CANDIDATE | — |
| B1-28 | Organelle contracts referencing the ontology | PROVISIONAL | CANDIDATE | — |
| B1-29 | PALANTOUR go-ontology crate — NON-CANONICAL named system | OPEN | UNKNOWN | — (registered as UNKNOWN *as a canonical system* because its own header declares it non-canonical; existence PROVEN, ternary +1) |
| B1-30 | 414 / ROOT-414 | OPEN | UNKNOWN | OPEN by the ruling's own terms: ratified D4 (C3) sequences recovery for SEPARATE EXPERIMENTATION before any operational decision; operational status undecided |
| B1-31 | LOCK strata (WORLD / KNOWLEDGE / SYSTEM / OBSERVER) | RATIFIED | RATIFIED (confirmed as proposed; not struck) | RATIFIED-2026-12-01 — blanket go-ahead (checkpoint 20261201T212614Z list names 'observer strata ratification' as a distinct item); RATIFICATION-2026-12-01.md S2 (confirmed as proposed, not struck) |
| B1-32 | Registered unknowns: ACTIVE_ONTOLOGY.json, GO_ACTIVE_TERMS.json, 5x10 exam transcript, GO-25 predecessor board | OPEN | UNKNOWN | — |

## OPEN items — by name (no inference of ratification)

These 5 items are covered by no ratifying instrument in any of the three sources. They stay OPEN:

1. **B1-16 — CO-25 primary artifact /ONTOLOGIES/CO-25.json (+ co_schema.sql, code_ontology_mapper.py, co_terms.json)** — status UNKNOWN; the artifact itself was never recovered (register: hunted exhaustively in slot1f, zero hits; unexhausted surfaces named on its register line).
2. **B1-17 — CO_ACTIVE_TERMS.json / @26-50 CO block of the working layer** — status UNKNOWN; the estate's own documents record the working-layer CO population as never seeded (existence as a file DISPROVEN on the documented record, ternary −1 for existence).
3. **B1-29 — PALANTOUR go-ontology crate — NON-CANONICAL named system** — status UNKNOWN *as a canonical system*, by its own header's declaration ("NOT SHAMBHALA'S GO-50"); registered so no lane conflates it with B1-01. Its existence is PROVEN; canonical ratification is not applicable on the current record and none is inferred.
4. **B1-30 — 414 / ROOT-414** — status UNKNOWN; OPEN by the ratified ruling's own terms: D4 (C3, ratified 2026-12-01) sequences recovery for SEPARATE EXPERIMENTATION before any operational decision, and OFFICIAL_ONTOLOGY.json's archived rule ("Do not reactivate unless explicit operator order") stands for operational use.
5. **B1-32 — Registered unknowns: ACTIVE_ONTOLOGY.json, GO_ACTIVE_TERMS.json, 5x10 exam transcript, GO-25 predecessor board** — status UNKNOWN; the Custodian register's own class: "never to be filled by invention."

Also not ratified (PROVISIONAL, 17 items — listed so nothing hides in the middle bucket):
B1-03 (GO-50 LOCK draft copy), B1-04 (Canonical SOURCE-REGISTER), B1-05 (go50-lab canonical
registry.json), B1-07 (June registry GO-50 set), B1-09 (D-25 instance: Event Site Logistics C2),
B1-13 (CO25-FACTORY-DRAFT), B1-14 (go50-c25 crate, onto-009), B1-15 (CO-25 June registry —
Coding Ontology), B1-18 (IO-25 canonical register), B1-19 (IO_ACTIVE_TERMS.json forensic
register), B1-20 (GO50-MAP), B1-21 (GO50-H9-MAP), B1-22 (GO50-REDTEAM round 1), B1-23
(GO50-REDTEAM-R2), B1-26 (Historical amendments + proposals), B1-27 (TriPartoken
specifications), B1-28 (Organelle contracts referencing the ontology).

## Conflicts — named, not resolved by preference

- **C-1 — Dashboard vs register (the headline divergence).** Stored dashboard count 7/32 vs
  register truth 9/32. Mechanism proven deterministically (see Before/after): the note was
  updated at ratification, the num was not. Fixed at the source in this lane (see Fix).
- **C-2 — B1-02 fits no directive bucket.** Its effective status is SUPERSEDED (the as-found
  pre-countersign LOCK, superseded as live text by B1-01 under D1, preserved as provenance).
  Lane I's target names only RATIFIED / PROVISIONAL / OPEN. It is reported as SUPERSEDED and
  counted in none of the three; it is not OPEN (nothing about it awaits a ruling) and not
  RATIFIED. The bucket gap is the directive's, recorded here for operator-visible amendment
  if wanted.
- **C-3 — B1-06's RATIFIED rests on a self-declared instrument.** The register records
  OFFICIAL_ONTOLOGY.json as RATIFIED on the authority of the file's own declaration
  ("locked_at 2026-05-29, locked_by operator") — no chat ruling or ledger entry for it
  appears in any of the three sources. The same item carries the unresolved GO-25-vs-GO-50
  conflict, which ratified D5 (E4) *qualifies* without amending the file. It is counted
  RATIFIED because the register — the directive's designated source of truth — records it
  so; the weakness of its instrument is named here, not repaired by this lane.
- **C-4 — Rulings ratified, item statuses not updated (6 items).** The blanket go-ahead
  ratified rulings D2–D8 as propositions, and RATIFICATION-2026-12-01.md executed
  item-level supersessions for exactly two items (B1-10, B1-31) plus conflict notes on two
  already-RATIFIED items (B1-01, B1-08). Six further items record forks that those rulings
  closed, but carry no status_update line and keep their pre-ruling status: **B1-07** (D7),
  **B1-14** (D6), **B1-15** (D2), **B1-18** and **B1-19** (D8d), and **B1-24**'s D8a conflict
  note (its status was already RATIFIED, so only the closure is unrecorded). Whether a
  ratified ruling about an item's fork ratifies *the item* is genuinely ambiguous between
  the ratification record (which chose to supersede only B1-10/B1-31) and the register
  (which records nothing further). This lane does not resolve it: the six stay at their
  register statuses (PROVISIONAL for B1-07/14/15/18/19), and the question is listed for the
  operator in the residue.
- **C-5 — B1-26 is a mixed item.** One register line bundles six seat changes ratified
  inside the countersigned LOCK with slot2b amendment proposals that are "PROPOSALS ONLY by
  their own header." The line's status is CANDIDATE (→ PROVISIONAL), which understates the
  ratified half and correctly states the proposal half. Splitting the item is a register
  action for a later lane/operator ruling, not an accounting inference.
- **C-6 — Denominator note.** The directive's Lane I STATE says "7/32" and its denominator
  lock does not list the B1 register; the 32-item denominator used here is the register's
  own item count (32 ids, B1-01…B1-32), which matches the dashboard line's den. No
  denominator was moved by this lane.

## The fix (dashboard can no longer diverge silently)

- **Script:** `~/workspace/babel/ratification_count.py` — deterministic, stdlib-only.
  Reads `authority-register.jsonl`, takes the latest record per id, applies the category
  mapping above, prints the per-item table, `--count` (bare number for pipelines), or
  `--json`. A malformed register line is a hard error; no partial count is ever printed
  as if complete.
- **metrics.json:** the "Authority ratification" line's num is now 9 and its note names
  the script and this record, and instructs that num is computed, not hand-edited. All
  other lines preserved exactly (edit was scoped to that one item).
- **Verification (run 2026-12-01, this lane):**

```
$ python3 ~/workspace/babel/ratification_count.py --count
9
$ python3 ratification_count.py            # full register, 36 lines
...
RATIFIED 9/32  (register lines: 36)
$ head -32 authority-register.jsonl | <same logic>
lines: 32 ratified: 7 / 32   (ratified ids: B1-01, B1-06, B1-08, B1-11, B1-12, B1-24, B1-25)
$ metrics.json "Authority ratification" num == script count
metrics.json num = 9 ; script = 9 ; MATCH
```

- **Remaining divergence risk, named:** metrics.json is still a stored JSON file — the fix
  makes the count *reproducible and checkable* at any moment (Lane Q / directive §6.2's
  script-reproducibility rule), and the note forbids hand-editing; it does not make the
  checkpoint pipeline invoke the script automatically. Wiring `checkpoint.py` to call
  `ratification_count.py --count` at generation time is a one-line follow-up for the
  telemetry/dashboard lane (Lane Q's tree), not done here to respect tree ownership.

## Lane state

- Lane I step 1 (reconciliation): **CLOSED** — item-level table above (32/32 items with a
  named status and instrument/evidence cite), counts reconciled, divergence fixed at the
  source and verified (computed count == displayed count, 9 == 9).
- Lane I overall: **ADVANCED (accounting predicate met: register and dashboard agree
  exactly, item by item)** — the directive's VERIFY ("computed count == displayed count at
  the next checkpoint") completes when the next hourly checkpoint renders 9/32; that
  rendering is the checkpoint cron's, outside this lane.
- **RESIDUE (named):** (i) the C-4 question — do ratified D-rulings ratify the six items
  whose forks they closed (B1-07, B1-14, B1-15, B1-18, B1-19, + B1-24's unrecorded closure)?
  Operator ruling needed; statuses unchanged until then. (ii) C-2's missing SUPERSEDED
  bucket in the directive's status vocabulary. (iii) C-3's instrument weakness for B1-06.
  (iv) C-5's mixed B1-26 line. (v) checkpoint.py auto-invocation of the count script
  (telemetry lane's tree).

— Lane I step 1, executed 2026-12-01. Register originals preserved; nothing deleted;
no commits (A15's windows); no ontology semantics touched.

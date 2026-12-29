# RATIFICATION PACKETS — OPERATION BABEL (sprint BABEL-2, 2026-12-02)

**Prepared for:** Zachary Cameron. **Prepared by:** sprint lane BABEL-2.
**Nothing in this file ratifies anything.** Each packet is one operator act,
decidable in one tap: **RATIFY** / **REJECT** / **HOLD** (leave as-is).
Executing any packet = an appended `status_update` line in
`~/workspace/babel/authority-register.jsonl` (originals preserved) + a ledger
entry. No packet edits ontology semantics.

## Count reconciliation (computed, not stored)

`python3 ~/workspace/babel/ratification_count.py` over
`authority-register.jsonl` (36 lines, latest-per-id wins), re-run 2026-12-02:

**RATIFIED 9 · PROVISIONAL 17 · OPEN 5 · SUPERSEDED 1 = 32.**

The sprint list's "23 remaining" = 32 − 9 RATIFIED. Of the 23: **B1-02 is
SUPERSEDED and owes no act** (packet P-23, listed so the count reconciles),
leaving **22 actionable items**, covered by packets P-0 … P-22 below
(P-0 is one ruling that disposes of six items at once).

Evidence for every packet: `~/workspace/babel/authority-register.jsonl`
(the register line cited), `~/workspace/babel/RATIFICATION-ACCOUNTING-2026-12-01.md`
(Lane I accounting, conflicts C-2…C-6), `~/workspace/babel/RATIFICATION-2026-12-01.md`
(the D1–D8 ratification record).

---

## P-0 — THE C-4 MASTER QUESTION (one tap disposes of six items)

**Question:** does a ratified D-ruling that closes an item's only recorded
fork ratify *the item*, to the extent of that ruling?

The 2026-12-01 ratification executed item-level supersessions for exactly
two items (B1-10, B1-31) and left six items whose forks the same rulings
closed still carrying pre-ruling statuses, because the executing lane would
not infer item ratification from ruling ratification (accounting conflict
C-4). The six: **B1-07** (fork closed by D7=G1), **B1-14** (D6=F-1),
**B1-15** (D2=A-IV), **B1-18** + **B1-19** (D8d=Modified K3), and **B1-24**
(already RATIFIED; only its D8a conflict closure is unrecorded).

**Recommendation: YES** — append the six status_update lines. Basis: the
ratification record's own practice for B1-10/B1-31; the register is the
estate's source of truth for status, and leaving ratified law unrecorded in
it is the mechanism that produced the C-1 dashboard divergence. **Stated
limit:** ratification extends exactly as far as each ruling reaches —
for B1-18/B1-19 it ratifies the K3 disposition (both registers preserved,
authority to be verified independently), **not** either register's term set
as canonical; for B1-15 it ratifies the item under the A-IV/J2 namespace
treatment, **not** the name "CO-25" for the June Coding Ontology (see P-4).

If P-0 = YES, packets P-1…P-5 execute as recordings, not new decisions.
If P-0 = NO or HOLD, each of P-1…P-5 stands as an individual decision.

---

## P-1 — B1-24 record completion (no status change)

**Item:** Original grammar — LOCK §3 productions P1–P12 + retained static
productions. Status: RATIFIED (D1 countersign). Its D8a/F4 conflict was
closed by ratified Modified H1 (board and constructors coexist, no
equivalence claimed); no status_update line records that closure.
**Act:** append the closure note. **Recommendation: RATIFY (record it)** —
pure bookkeeping; the ruling already exists. Evidence: register line 24;
RATIFICATION-2026-12-01.md §1 D8a; accounting table B1-24 row.

## P-2 — B1-07 · June registry GO-50 set (GO-01..GO-50, transcript)

**Item:** a second 50-term set answering to "GO-50", recovered only as
transcript (secondary evidence). Shares 10 of 88 union terms with the LOCK
board; reifies truth states as terms — the treatment ratified D7 (G1)
superseded as doctrine. Status: PROVISIONAL (CANDIDATE).
**Act if P-0 = NO:** ratify / reject / hold individually.
**Recommendation: HOLD as PROVISIONAL** — do not ratify as any form of
canonical GO-50 (three disjoint sets bear the name; D1 settled which one is
the board). The useful act, if wanted, is a provenance label ("June
registry of record, historical"), not a ratification. Evidence: register
line 7; accounting C-4.

## P-3 — B1-14 · go50-c25 crate — client projection law (onto-009)

**Item:** a *function* (lossy-by-design projection, declared loss,
status-monotone; harness CANON "PROVEN (mechanical)", 8 tests), not a
vocabulary. Ratified D6 (F-1) settled its kind: vocabulary and projection
mechanisms are different things. Status: PROVISIONAL (CANDIDATE).
**Recommendation: RATIFY as the C-25 projection law (onto-009)** — in that
kind only, never as a term set. Evidence: register line 14;
RATIFICATION-2026-12-01.md §1 D6; pack-co25 RATIONALE three-way distinction.

## P-4 — B1-15 · CO-25 June registry — Coding Ontology (CO-01..CO-25)

**Item:** the June "CO-25" = a *Coding Ontology*, a different system from
the Nov-29 client CO-25 (B1-11, RATIFIED) under a colliding name. Content
recovered as transcript secondary evidence only (25/25 reconciled by the
salvage lane); its primary artifact is B1-16, unrecovered. Ratified D2
(A-IV) + D8c (J2, scoped homonymy) govern the collision.
**Recommendation: HOLD** — do not ratify under the name CO-25. Either
ratify it under a June-namespace name ("June Coding Ontology, historical")
as a separate act, or leave PROVISIONAL. Ratifying the bare name would
re-create the conflation D2's correction withdrew. Evidence: register
lines 11, 15; RATIFICATION-2026-12-01.md §1 D2 + D8c.

## P-5 — B1-18 + B1-19 · the two IO-25 registers (one tap, both)

**Items:** B1-18, the June canonical register (IO-01 PERSONA..IO-25
REFLECTION, transcript-recovered, PARTIAL); B1-19, IO_ACTIVE_TERMS.json,
the forensic register @51–75 (recovered artifact, sha f5763676…, was *used
in production*). The two share **0/25 terms** and incompatible numbering.
Ratified D8d (Modified K3): preserve both; verify authority independently;
no merge authorised.
**Recommendation: RATIFY the K3 disposition** (both preserved, neither
canonical over the other; independent authority verification still owed as
work). Do **not** ratify either register as *the* IO-25 term set — with
0/25 overlap that would record a contradiction. Evidence: register lines
18, 19; RATIFICATION-2026-12-01.md §1 D8d.

---

## The OPEN five

## P-6 — B1-16 · CO-25 primary artifact (/ONTOLOGIES/CO-25.json + companions)

**Item:** the June registry's claimed primary artifact — never recovered.
Hunted exhaustively in slot1f (filenames full-depth, bounded content
search, Hypertimeline filename/archive/FTS — all zero). Unexhausted
surfaces named on the register line: git object DBs of the Diogenes trees,
live Drive beyond the 2026-11-18 inventory, Postgres term_registry.
**Act:** (a) order recovery on the three named surfaces first; (b) rule
the transcript Listing B the best-available record (provenance: secondary);
(c) hold OPEN.
**Recommendation: (a), then re-packet.** No ratification of an unrecovered
artifact is possible; a ruling before the named surfaces are searched
would repeat the partial-inventory absence error. Evidence: register
line 16; accounting OPEN list #1.

## P-7 — B1-17 · CO_ACTIVE_TERMS.json (@26–50 CO block)

**Item:** the working layer's CO block. The estate's own documents record
it as **never seeded** — existence as a file is DISPROVEN on the documented
record (ternary −1 for existence; OPUS_BRIEFING.md:107, ORGAN_REGISTRY.md:241,
WAVE-3.md:62, sha-verified copies).
**Act:** close the item as CLOSED-DISPROVEN (the file never existed), or
hold OPEN.
**Recommendation: RATIFY the negative — close it.** The CO-25 concept is
unaffected (carried by B1-11/B1-12); closing stops future lanes hunting a
file the record already disproves. Evidence: register line 17; accounting
OPEN list #2.

## P-8 — B1-29 · PALANTOUR go-ontology crate — recognition act

**Item:** the PALANTOUR 50-term system (the set ref-ontology-terms'
`bootstrap_core()` enforces — see the F2 packet, P-22). Its own framework
header declares it "NOT SHAMBHALA'S GO-50… a different, unrelated 50-term
set"; the Custodian register quarantines it: "never a source for the
canonical board." Existence PROVEN (+1); registered UNKNOWN *as a
canonical system* because it is not one.
**Act:** (a) ratify its status as a **distinct, non-canonical named
system** (recognition, not canonization; quarantine unchanged); (b) hold
UNKNOWN.
**Recommendation: (a).** The fact is already settled everywhere except the
register's status field; a permanent UNKNOWN for a settled fact invites
exactly the conflation the item was registered to prevent. Evidence:
register line 29; accounting OPEN list #3; LANE-K-BINDING-CHECKS.jsonl
seq 33.

## P-9 — B1-30 · 414 / ROOT-414

**Item:** no canonical 414 artifact exists; its only definition is
transcript prose. OFFICIAL_ONTOLOGY.json archives ROOT-414 under the rule
"Do not reactivate unless explicit operator order." Ratified D4 (C3)
sequenced: recover for SEPARATE EXPERIMENTATION before any operational
decision; operational status undecided *by the ruling's own terms*.
**Act available now:** (a) order the recovery-for-experimentation work;
(b) explicit reactivation order (no lane record recommends this); (c) hold
as D4 sequenced it.
**Recommendation: (c) HOLD** — D4 already decided the sequence; no tap is
needed unless you want the recovery work started (then (a)). Evidence:
register line 30; RATIFICATION-2026-12-01.md §1 D4 + §7.

## P-10 — B1-32 · Registered unknowns bundle (four items in one line)

**Item:** ACTIVE_ONTOLOGY.json · GO_ACTIVE_TERMS.json · the 5×10 exam
transcript · the GO-25 predecessor board — the Custodian register's class
"never to be filled by invention." The four have *different* states:
GO_ACTIVE_TERMS.json is named in the LOCK header as superseded by the
LOCK; the exam is evidenced inside the LOCK §6 receipt (50/50) though the
transcript artifact is unrecovered; ACTIVE_ONTOLOGY.json is entangled with
the B1-06 fork; the GO-25 predecessor board *is* B1-06.
**Act:** split the bundle into four register lines with individual states
(register hygiene), or hold bundled.
**Recommendation: SPLIT.** No ratification is available for any of the
four on current evidence; the bundle's single UNKNOWN understates two of
them and overstates none. Evidence: register line 32; accounting OPEN
list #5.

---

## The remaining PROVISIONAL items

## P-11 — B1-09 · D-25 instance: Event Site Logistics C2 (25 terms)

**Item:** a recovered D-25 instance; every term records GO-50 parents;
gate-validated; pack INDEX grades pattern + both instances PROVEN; **no
conflicts on its line**. The identical act for the other instance
(onto-008, B1-10) was executed 2026-12-01: ratified as a per-domain
instance under ratified I1 (one D-25 per domain).
**Recommendation: RATIFY** — as the D-25 instance of the Event Site
Logistics domain (per-domain; not *the* D-25). The cleanest tap in this
file. Evidence: register line 9; ontology-packs/INDEX.md pack-d25 row;
RATIFICATION-2026-12-01.md §3 (the B1-10 precedent).

## P-12 — B1-03 · GO-50 LOCK draft copy (user/files 4_8hx6)

**Item:** the pre-countersign draft; §1 byte-identical to the ratified
LOCK; two copies sha-identical (18e06c34…). B1-02 already preserves the
as-found original as provenance.
**Recommendation: HOLD** — no act needed; B1-02 carries the provenance
role. Note for the records lane (not a ratification): its line's recorded
conflict ("shipped code pins THIS draft's sha") is **closed** by F1/F1B
(verified 2026-12-02, sprint BABEL-2 record) — the conflict note is stale
and owed a records update. Evidence: register line 3;
BABEL-2-SPRINT-RECORD-2026-12-02.md §1.

## P-13 — B1-04 · Canonical SOURCE-REGISTER (Custodian register)

**Item:** DRAFT register that still records the LOCK as CANDIDATE-LOCK and
D-25/C-25 as "no populated artifact recovered" — both superseded (D1;
harness crates + packs). Ratified B3 requires the dual status to be
*cross-referenced in register and canon* — that edit is owed.
**Act:** authorize the records-lane correction (update the two stale
statements + add the B3 cross-reference), or ratify the document as a
historical snapshot as-is.
**Recommendation: authorize the correction; do not ratify as-is** —
ratifying a document known to state superseded facts freezes error into
the Custodian register. Evidence: register line 4;
RATIFICATION-2026-12-01.md §7 ("Stale registers").

## P-14 — B1-05 · go50-lab canonical registry.json

**Item:** same staleness class as P-13 (records CANDIDATE-LOCK; states a
GO50-H9-MAP sha, 7b539db5…, that no longer matches the file on disk,
fc989328…).
**Recommendation: authorize the correction with P-13** (one records act
covers both); do not ratify as-is. Evidence: register line 5.

## P-15 — B1-13 · CO25-FACTORY-DRAFT (the factory operator's own 25)

**Item:** a CO-25 instance draft for the factory operator, self-declared
DRAFT — unratified; the pack RATIONALE records that operator examples,
when given, supersede its terms.
**Recommendation: NO LANE RECOMMENDATION — operator's own call.** It is
your client-ontology draft; ratifying a self-declared draft over your own
examples rule is not a lane's call to make. Options: RATIFY as the
factory's CO-25 instance / return for revision / HOLD. Evidence: register
line 13; pack-co25 RATIONALE.

## P-16 — B1-20 · GO50-MAP (board → primitive basis)

**Item:** working map, wsign-signed, sha matches the register (a3946513…),
ternary +1 — but the SOURCE-REGISTER records it "superseded as operative
by the H9 map per operator correction."
**Act:** record as SUPERSEDED-as-operative (kept as record), or ratify as
current.
**Recommendation: SUPERSEDED-as-operative.** Ratifying it as current
would contradict the operator correction already on file. Evidence:
register line 20.

## P-17 — B1-21 · GO50-H9-MAP (board → H9 transit)

**Item:** the operative map per operator correction — and **KNOWN-
DEFECTIVE** on its own register line: it attributes 9front mechanisms
(venti, factotum, snapshots, plumber) to h9-as-built; correction owed per
Directive S11 and red-team R2 lane 8. Plus an unresolved hash conflict:
register + registry.json state 7b539db5…, the file on disk hashes
fc989328… — which changed, register or file, is UNKNOWN.
**Act:** (a) order the S11 correction + hash reconciliation first, then
re-packet for ratification; (b) ratify as-is with the defect noted.
**Recommendation: (a).** Do not ratify a map its own register calls
known-defective. Evidence: register line 21; accounting table B1-21 row.

## P-18 — B1-22 + B1-23 · GO50 red-team rounds 1 and 2 (one tap, both)

**Items:** the two preserved red-team reports against the board
(cute-city-wiring, shas match register: 09ff0c28…, 804d67c2…; ternary +1).
Round 1 already carries an operator ruling (ledger 22883: complaints
covered by TERNARY_STATE and the open field; five failures withdrawn as
failures).
**Act:** ratify both as the red-team record of record (archival
ratification — "these are the rounds that happened"), or hold.
**Recommendation: RATIFY as records of record.** Evidence artifacts, not
doctrine; the act is low-risk and closes two CANDIDATE lines honestly.
Evidence: register lines 22, 23.

## P-19 — B1-26 · Historical amendments bundle — SPLIT before any ratify

**Item:** one line bundling (i) the six LOCK seat swaps — already ratified
inside the countersigned LOCK (seats 14 IDENTITY, 17 KIND, 19 PROCESS, 33
LOVE, 43 INFLUENCE, 49 TERNARY_STATE, each with its receipt) — with
(ii) slot2b amendment proposals that are "PROPOSALS ONLY by their own
header." Accounting conflict C-5.
**Act:** split the line (ratified half → cross-reference B1-01/B1-25;
proposals half stays CANDIDATE), or hold bundled.
**Recommendation: SPLIT; do not ratify the bundle whole** — a whole-bundle
ratification would launder unratified proposals into force, the exact
failure class the D2 correction named. Evidence: register line 26;
accounting C-5.

## P-20 — B1-27 · TriPartoken specifications

**Item:** design/seek-grade material only; no ratified specification was
located. Provenance gap on its line: the register cites
TRIPARTOKEN-DEEP-DIVE-ANALYSIS.md at a cross-ai-report path where it was
not found — register citation stale or file moved, UNKNOWN which.
**Act:** (a) order provenance recovery (locate the deep-dive analysis),
then re-packet; (b) ratify the SEEK-REPORT as the spec of record.
**Recommendation: (a).** Do not ratify a specification over an open
provenance gap. Evidence: register line 27; RATIFICATION-2026-12-01.md §7.

## P-21 — B1-28 · Organelle contracts referencing the ontology

**Item:** the shipped referencing set (organelle-typed GO50_TERMS + pin;
ref-ontology-terms term store; go50-organelle onto-014, host integration
BLOCKED on org-002). Its line's recorded conflict was the stale draft pin
— **closed** by F1/F1B (verified 2026-12-02). Composition caveat:
ref-ontology-terms' membership in this set is exactly what the F2 fork
(P-22) puts in question; an option-B outcome changes this set.
**Act:** ratify the referencing set as-of the F1/F1B fix (with the
org-002 block noted), or hold pending P-22.
**Recommendation: HOLD pending P-22** — ratifying the set before the F2
fork settles would pre-decide F2 by composition. Evidence: register
line 28; BABEL-2-SPRINT-RECORD-2026-12-02.md §§1–2.

---

## P-22 — THE F2 FORK · registry seq 33 (ref-ontology-terms)

**Finding (Lane K, re-verified this sprint):** `bootstrap_core()` enforces
the PALANTOUR 50-term set — 46/50 terms off the ratified board, intersection
exactly {EVENT, TIME, TOOL, MODE} — while registry seq 33 names the
capability "GO-50 canonical valence + 50-term bootstrap." The capreg gate
already refuses NEW F2-shaped appends; the shipped crate is the residue.

**Measured blast radius (sprint BABEL-2, scratch proof):** in live source,
`bootstrap_core` has **zero external callers**; the crate's only dependent,
ref-epistemic-gate, uses `TernaryValence` only (untouched by either
option). Option A was built and tested in scratch
(`~/workspace/sprint-2026-12-02/scratch/f2-optA/`, OPTION-A-PATCH.diff):
the 3 new enforcement tests pass (canonical set exact, 46 PALANTOUR-only
terms refused, overlaps resolve); the 8 legacy tests that encode
PALANTOUR semantics fail — they are the wrong-board binding stated as
tests, and option A replaces them.

**Option A — enforce the canonical board in the crate.** Land the scratch
patch: `bootstrap_core()` serves exactly the ratified 50; PALANTOUR terms
stop resolving through anything named GO-50. Cost: the PALANTOUR set
loses its GO-50-labelled store (it remains available as B1-29's own
system, e.g. via `load_from_json` or a renamed crate, if P-8 recognises
it). Registry seq 33's name becomes true.

**Option B — correct the record + quarantine the caller.** Keep the code;
a consolidation-carried correction renames seq 33 to name the PALANTOUR
set honestly (text prepared in BABEL-2-SPRINT-RECORD-2026-12-02.md §2.3),
and the crate is quarantined from GO-50 binding surfaces (its manifest
description and the registry `callers` field corrected; binding checks
keep failing it *as a GO-50 binding* by design). Cost: a permanently
mislabelled-by-history crate stays in the tree under quarantine; the
"GO-50 canonical" claim dies in the record instead of in the code.

**Recommendation: A.** The estate's rule is repair the producer, never
weaken the verifier; B leaves a store that answers GO-50 queries with a
quarantined vocabulary and relies on every future reader heeding the
quarantine — the conflation B1-29 was registered to prevent. A is proven
buildable today at zero measured external blast radius.

## P-23 — B1-02 · GO-50 LOCK as-found — NO ACT

SUPERSEDED by B1-01 under D1; preserved as provenance (sha ca763144…).
Listed only so the 23-item count reconciles: 22 actionable packets above
(P-0…P-22, with P-0/P-5/P-18 bundling) + this no-act item = the full
non-RATIFIED mass. **No tap requested.**

---

*End of packets. Prepared 2026-12-02, sprint BABEL-2. Companion record:
`~/workspace/babel/BABEL-2-SPRINT-RECORD-2026-12-02.md`. No ratifications
were manufactured in the preparation of this file.*

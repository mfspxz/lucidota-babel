# LANE K — F1B FIX: go50-gbnf board pin (BOARD_SHA256)

Small fix lane, dispatched from the F1 fix lane's RESIDUE
(`LANE-K-F1-FIX.md` §(a): `cutecity-git/lucidota/go50-gbnf/src/board.rs:22` —
`BOARD_SHA256` claiming the canonical LOCK hash, holding the B1-03 draft's).
Executed 2026-12-02. Pin correction only: no term changes, no behavior
changes beyond the corrected pin value, no git commits (edits left in the
working tree for the operator's commit flow).

## What BOARD_SHA256 actually binds (step 1 — semantics before the fix)

`BOARD_SHA256` is a **provenance pin on the canonical LOCK file**, not a
hash of any crate-local artifact:

- Its doc comment (board.rs:21) claims exactly that: "sha256 of the
  canonical LOCK file (`GO_ONTOLOGY_v1_LOCK.md`)".
- No code anywhere hashes the LOCK file (or any file) and compares against
  the const. Its consumers use it as an identity stamp for the board
  revision: `harness.rs:327` and `benchmark.rs:335` feed it into
  `cache_key(...)`; `harness.rs:709` stamps it into receipts as
  `"board_hash"`; `harness.rs:777` emits it as an EVIDENCE ref.
- The one equality check is `board_matches_lock_fixture`
  (tests/phase0.rs:702): the fixture's `# LOCK sha256:` header must equal
  `BOARD_SHA256`, and the fixture's 50 seat terms must equal `BOARD_TERMS`.
  Const and fixture header are a bound pair — they must move together.

So this was the brief's **case 1**: the const pins the canonical LOCK, and
the correct value is the ratified lock's digest — not a hash of the board,
the fixture, or a grammar artifact.

Digests verified by direct hash before writing:

- `sha256sum ~/workspace/go50-lab/canonical/GO_ONTOLOGY_v1_LOCK.md`
  = `d8210a4c569a069be2daf383ff6fcd88bcbf95d447199b2882660f79f07f84c1` (ratified, B1-01)
- `sha256sum ~/workspace/user/files/GO_ONTOLOGY_v1_LOCK_4_8hx6.md`
  = `18e06c3486b507fbeae9f87529f5e5dd1d43c87c9c2f0acdd84f74f1bb740041` (the draft —
  the old pin was a correct hash of the wrong artifact)
- §1 (THE BOARD) of the draft and the ratified LOCK are **byte-identical**
  (diff empty), so the embedded `BOARD_TERMS` and the fixture's seat lines
  are exactly the ratified board — no term or seat changes were needed or made.

## The fix (three one-line edits)

1. `cutecity-git/lucidota/go50-gbnf/src/board.rs:22`
   `BOARD_SHA256`: `18e06c34…0041` → `d8210a4c…f84c1`. The doc comment is
   unchanged — it was the value that was false; the comment is now true.
2. `cutecity-git/lucidota/go50-gbnf/tests/fixtures/go50-board-seats.txt:3`
   `# LOCK sha256:` header: same repoint (test-bound to the const, above).
   The `# Source:` line naming the as-found draft copy is generation
   history and is **not** edited — the fixture was in fact generated from
   that file on 2026-11-18, and §1 is identical in both files.
3. `cutecity-git/lucidota/05_OUTPUTS/JCODE_GO50_CONSTRAINED_GENERATION_DESIGN.md:56`
   §2.1 "The canonical ontology is the operator-designated GO-50 board in
   `GO_ONTOLOGY_v1_LOCK.md`… Pinned by file sha256:" — the same false
   claim in present-tense design text; repointed to `d8210a4c…f84c1`.

**Not edited:** `05_OUTPUTS/JCODE_GO50_GBNF_PHASE0_RECEIPT.md:24` — it
identifies the board source as the specific file
`~/workspace/user/files/GO_ONTOLOGY_v1_LOCK_4_8hx6.md` (17,034 bytes) with
that file's true sha256. A true historical statement about the artifact
actually used in Phase 0; it does not claim the digest is the canonical
LOCK's hash. Correct history, left standing.

## Signatures (detached .sig sidecars)

All three edited files carry wsig sidecars (key `d452a6b7bdefd1ac`). The
edits invalidated them, so they were re-signed through the estate's own
mechanism (`~/workspace/proof-ledger/pl wsign op=sign`, production key —
nothing bypassed or stripped):

- Control proof: unedited `src/lib.rs` verifies OK pre- and post-lane;
  edited `board.rs` verified **SIGNATURE INVALID** (exit 1) after the edit
  and before re-signing — the sigs bind content, as designed.
- Post-re-sign: all three files `wsign verify OK`
  (board.rs sig `6ebe7a96…`, fixture sig `3c89e254…`, design doc sig `865e4339…`;
  signings also recorded in proof-ledger's `signatures/manifest.jsonl`).

## Verification (step 3)

- **Baseline (pre-edit):** `cargo test --offline` in go50-gbnf — lib
  56/56 pass; phase0 integration 27 passed / 1 failed. The one failure,
  `harness_end_to_end`, is pre-existing and unrelated to the pin: it dies
  on a missing fixture path from the old Phase-0 worktree layout
  (`~/workspace/cutecity-git/lucidota-go50-gbnf/go50-gbnf/tests/fixtures/hello.txt`
  does not exist in this checkout) before any board assertion.
- **Post-edit:** identical results — lib 56/56; phase0 27 passed / the
  same single pre-existing failure. `board_matches_lock_fixture`
  specifically: **ok** on the corrected pair.
- **Rejects the draft (proven):** in a scratch copy of the crate
  (source in /tmp, target on disk), the fixture header alone was reverted
  to the draft digest: `board_matches_lock_fixture` **FAILED** —
  `left: Some("18e06c34…") != right: Some("d8210a4c…")`. The pin check
  accepts the corrected value and rejects the draft. (Scratch removed.)
- **Consumers:** no other crate in the repo depends on go50-gbnf (only
  its own Cargo.toml names it); there is no consumer suite to re-run.

## Estate-wide re-scan (step 4)

Method note: a fresh full-estate `rg` scan was attempted and was killed
(SIGTERM, ~20 min, box under heavy parallel load) before completing. The
classification below therefore rests on (a) the F1 lane's mechanically
verified full-estate scan of the same day (its appendix), (b) fresh scoped
re-scans this lane of every live tree that scan flagged, and (c) the
delta: exactly the three files edited above no longer carry the digest in
the live cutecity tree (fresh scoped scan confirms — the only remaining
live-tree hit is the Phase 0 receipt, classified below).

**No remaining LIVE source pins the draft digest as the canonical LOCK
hash.** What remains, classified:

- **(a) Claiming context in a dated record — not edited (Louisiana tree,
  outside this lane's surface):**
  `OPERATION-LOUISIANA/src/docs/RFC-0000-ENGINEERING-MASTER-SPEC.md:99`
  states the Go50 preset's board as "pinned SHA-256 `18e06c34…`" in
  present-tense spec text. The code it specifies is fixed (F1); the RFC
  text is a dated record. Named for the Louisiana/operator disposition,
  same as the F1 lane left it.
- **(b) True history — the digest is the examined file's real hash:**
  `cutecity-git/lucidota/05_OUTPUTS/JCODE_GO50_GBNF_PHASE0_RECEIPT.md`
  (names the draft file by path + bytes); `~/workspace/go50-gbnf/`
  Phase-A research records — `findings/F3-dispatcher.md` (shows the
  sha256sum command against the draft path), `findings/F3a-go50-board.md`
  (table of the examined file, 17,034 bytes), `findings/F5-hostile-review.md`
  (reviewer's own recomputation, 2026-11-18), `SYNTHESIS-PHASEA.md`
  (synthesis of those findings) — all examination records of the as-found
  draft, none read by any code; `polymath-factory/go50-redteam/src/data.rs`
  (`SHIPPED_DECLARED_LOCK_SHA`, self-labeled: canonical and user-upload
  hashes both printed and distinguished at lines 2–3);
  `OPERATION-LOUISIANA/ontology-packs/pack-go50/RATIONALE.md` (hash table
  of the as-found draft); the babel ratification/audit records and the
  capability-registry records (append-only history; see F1 record).
- **(c) Already-correct labeling:**
  `OPERATION-LOUISIANA/ontology-packs/INDEX.md` distinguishes canonical
  `d8210a4c…` from draft `18e06c34…` correctly. Its pack-go50 row still
  carries a defect note ("shipped code pins the draft's sha") that the
  F1 + this fix have since closed — the note itself is now stale; flagged
  here for the pack owners, not edited.
- **(d) Pre-fix snapshots / mutant trees / backups / archives / exports**
  (per the F1 appendix: Louisiana scratch + redteam trees,
  dirty-work-snapshot, review-zip staging, all-source-zip blobs,
  repomix snapshots, conversation exports, agent logs, etc.) — records
  of the pre-fix state; the digest appears as quoted history. Never edited.

## Adjacent observations (not acted on — outside this lane's bounds)

- **Git index state:** in `cutecity-git` (branch master), the entire
  go50-gbnf tree and the 05_OUTPUTS GO50 files stand staged as deleted
  (`D`) in the index while the files live in the worktree (`??`). This
  pre-dates the lane; the index was not touched. The three edits are
  worktree-only, unstaged, uncommitted, per the lane bounds.
- **`BOARD_STATUS` (board.rs:25)** still reads `"CANDIDATE-LOCK"` and is
  stamped into harness receipts (`harness.rs:710`). The lock has since
  been ratified (B1-01), but the status string is a separate claim from
  the digest pin and changing it alters receipt content — left for an
  operator/Lane-I disposition, named here only.

## Bounds compliance

Three files edited (one line each) + their three .sig sidecars re-signed
via the estate's own wsign mechanism. No term changes, no behavior changes
beyond the corrected pin value and its bound fixture/doc echoes, no
registry edits, no network, no Decide calls, no metrics.json edits, no
git commits or index changes. Tests: go50-gbnf 56/56 lib + 27/28 phase0
post-edit, identical to baseline (the 1 failure pre-existing and
pin-unrelated); draft-rejection proven in a scratch copy. Ledger: one
append via `ledger.py append_locked` — **ledger-0001 seq 23321**.

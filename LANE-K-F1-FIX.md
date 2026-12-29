# LANE K — F1 FIX: draft-lock digest pin repoint (luci2ota-layer2)

Small fix lane, dispatched from Lane K step 1 finding **F1**
(`LANE-K-STEP1-RECORD.md` §3: seq 173, luci2ota-layer2
`ontology_compilation_go50_d25_c25` — `GO50_LOCK_SHA256` pinned the B1-03
DRAFT lock digest instead of the ratified B1-01 lock digest; = step-1 diff
item V2). Executed 2026-12-01. Pin repoint only: no term changes, no
behavior changes, no grade changes, no registry edits, no git commits.

## The fix (one line, one file)

`~/workspace/OPERATION-LOUISIANA/src/crates/luci2ota-layer2/src/ontology.rs:17-18`

```
 pub const GO50_LOCK_SHA256: &str =
-    "18e06c3486b507fbeae9f87529f5e5dd1d43c87c9c2f0acdd84f74f1bb740041";
+    "d8210a4c569a069be2daf383ff6fcd88bcbf95d447199b2882660f79f07f84c1";
```

Target digest verified **by direct hash before writing**:
`sha256sum ~/workspace/go50-lab/canonical/GO_ONTOLOGY_v1_LOCK.md` =
`d8210a4c569a069be2daf383ff6fcd88bcbf95d447199b2882660f79f07f84c1`
(the ratified lock, B1-01). The draft digest `18e06c34…0041` is the true
sha256 of the as-found draft copy (`~/workspace/user/files/GO_ONTOLOGY_v1_LOCK_4_8hx6.md`)
— it is a correct hash of the wrong artifact.

Within the live layer2 crate this was the **only** occurrence (crate-wide
grep: definition at ontology.rs:17-18, re-export at lib.rs:12; no test,
example, or other source file references the digest or the const's value).

## Verification

- **Baseline (pre-edit):** `cargo test -p luci2ota-layer2 --offline` — all
  suites passing (final suites shown green; the pin const is referenced by
  no test, so no pin-sensitive baseline exists).
- **Post-edit:** `cargo test -p luci2ota-layer2 --offline` — **62 passed,
  0 failed** across all suites (3 + 15 + 3 + 7 + 3 + 31 + 0 doc-tests).
- **Compiled artifact:** the freshly built
  `target/debug/deps/libluci2ota_layer2-453ac13d2559ff03.rlib` contains the
  ratified digest (2 hits) and zero occurrences of the draft digest. (Older
  rlibs in the same target dir still carry the draft digest — stale build
  cache from pre-fix builds, replaced on rebuild; build artifacts are
  regenerable and are not a source surface.)
- **Pin enforcement (the estate's enforcement point):** layer2 itself
  performs no lock-vs-pin comparison — the const is a provenance anchor,
  re-exported only. Enforcement lives in organelle-typed
  (`TypedDispatcher::insert_lock`), whose pin was already ratified.
  Re-ran its pin tests this lane: `cargo test -p organelle-typed --offline f6`
  → **10/10 pass**, including `f6_go50_lock_sha_pin` (accepts the ratified
  lock) and `f6_lock_replacement_fails_next_dispatch` (a lock whose digest
  does not match the pin — the draft-digest case — fails dispatch).
  organelle-typed's on-disk pin re-verified directly:
  `organelles/crates/organelle-typed/src/lib.rs:112-113` =
  `d8210a4c…f84c1`. ✓

## Registry correction note (step 3 — records NOT edited)

Registry records are append-only history; neither record below was modified.
Both are named here as stale-text defects for the registry's own
consolidation/correction mechanism:

- **Seq 173** (`24e5e41d839cabfc…`, luci2ota-layer2
  ontology_compilation_go50_d25_c25): the record describes the capability
  whose source pinned the draft digest. **The source is now fixed** (above);
  any record text citing the draft pin for this capability is stale as of
  this fix.
- **Seq 8** (`22ea6d04865e48ba…`, Typed dispatcher / organelle-typed): its
  symbols string still cites `GO50_LOCK_SHA256=18e06c34…`. The organelle-typed
  source was repointed earlier and pins `d8210a4c…f84c1` on disk (verified
  above); only the record text is stale. (Same finding as step-1 record §2.3.)

## Estate-wide occurrence report (step 4)

Method: pre-edit targeted grep over `OPERATION-LOUISIANA` (prefix
`18e06c34`), then a post-edit estate-wide scan
`rg -l --no-ignore --hidden "18e06c3486b507fbeae9f87529f5e5dd1d43c87c9c2f0acdd84f74f1bb740041"`
over `~/workspace` (full 64-char digest; text files — rg's binary handling
matches grep's; compiled artifacts were checked separately, above).
**Before list = after list + exactly one file** — the fixed
`OPERATION-LOUISIANA/src/crates/luci2ota-layer2/src/ontology.rs` — because
this lane edited exactly one file and its pre-edit content is proven by the
pre-edit grep. Louisiana-tree reconciliation is exact: pre-edit 19
full-digest files (plus `ontology-packs/INDEX.md`, which cites only the
truncated `18e06c34…` form and so appears only in the prefix grep) →
post-edit 18, the delta being the fixed file.

**No remaining LIVE source pins the draft digest as the GO-50 lock pin.**
The surviving occurrences classify as:

- **(a) Sibling finding — live source, OUT OF THIS LANE'S SCOPE:**
  `~/workspace/cutecity-git/lucidota/go50-gbnf/src/board.rs:22` —
  `pub const BOARD_SHA256: &str = "18e06c34…"` under the doc comment
  "sha256 of the canonical LOCK file (`GO_ONTOLOGY_v1_LOCK.md`)". Same
  defect class as F1 (a const claiming the canonical lock's hash, holding
  the draft's), in a different repo under a different const name — which is
  why step 1's census of `GO50_LOCK_SHA256` pins (exactly 2) did not catch
  it. **Named for a follow-up lane; not touched here** (this lane's bounds:
  the F1/layer2 surface only; that crate's fixture
  `go50-gbnf/tests/fixtures/go50-board-seats.txt` and docs
  `JCODE_GO50_*` also carry the digest and must be dispositioned together
  with it).
- **(b) Live-tree spec doc, now stale (not edited — RFCs are records):**
  `OPERATION-LOUISIANA/src/docs/RFC-0000-ENGINEERING-MASTER-SPEC.md:99`
  states the pinned SHA-256 as `18e06c34…`. The code it specifies is fixed;
  the spec text is a dated record and is named here for the same follow-up
  disposition as (a).
- **(c) Provenance records where `18e06c34…` is CORRECT history** (it is the
  draft file's true hash): `babel/RATIFICATION-2026-12-01.md`,
  `babel/authority-register.jsonl`, `babel/LANE-K-BINDING-CHECKS.jsonl`,
  `babel/LANE-K-STEP2-RECORD.md` (audit trail naming the draft digest);
  `OPERATION-LOUISIANA/ontology-packs/pack-go50/RATIONALE.md` (hash table of
  the as-found draft copy); `polymath-factory/go50-redteam/src/data.rs`
  (`SHIPPED_DECLARED_LOCK_SHA` — records what the shipped code declared,
  with the draft identified as "user-upload copy" in its own comment);
  the capability-registry records (see correction note above) and their
  pre-consolidation copies and snapshots.
- **(d) Pre-fix snapshots / fixtures / backups — records of the pre-fix
  state, not live source:** Louisiana redteam mutant trees (reattack4–7),
  `.scratch-*` trees, `ontology-packs/pack-go50/organelle-typed-lib.rs`
  (pack snapshot), `gate4-scratch/`, `scratch-f04-mutants/`,
  `luci2ota-audit/`, `polaris-rating/source/`, checkpoint staging under
  `review-zip-2026-12-01/`, `dirty-work-snapshot-2026-12-01/`, and the many
  scratch/restore/worktree copies of `organelle-typed/src/lib.rs`
  (restored/, full-send/, pipe-wave-work/, polymath-factory verify trees,
  factory-takeover scratch restores, restore-proof) — all pre-repoint
  copies; the canonical organelle-typed source pins the ratified digest.
- **(e) Archives, blob stores, inventories, conversation exports, agent
  logs** (all-source-zip blobs, hypertimeline-audit queues, side-chat
  exports, bedrock-ii documents, lifeboat SOURCE-INVENTORY, kimi-40
  payloads, repomix snapshots, `agents/*/exec-logs` incl. this lane's own
  search logs, etc.) — historical records; the digest appears as quoted
  history. Never edited.

Full post-edit scan output (every file still containing the full draft
digest) is the appendix below; the pre-edit list is that appendix plus the
one fixed file named above.

## Bounds compliance

One file edited (one line). No term changes, no behavior changes, no grade
changes, no registry edits, no network, no Decide calls, no git commits.
Tests: layer2 62/62 post-edit; organelle-typed f6 pin tests 10/10
(read-only re-run — that crate was not modified). Ledger: one append via
`ledger.py append_locked` — **ledger-0001 seq 23318**.

## Appendix — post-edit estate-wide scan (full draft digest, files)

```
OPERATION-LOUISIANA/.scratch-metrics-verify/src/crates/luci2ota-layer2/src/ontology.rs
OPERATION-LOUISIANA/.scratch-phaseB/live-backup/crates/luci2ota-layer2/src/ontology.rs
OPERATION-LOUISIANA/.scratch-phaseB/live-backup/docs/RFC-0000-ENGINEERING-MASTER-SPEC.md
OPERATION-LOUISIANA/.scratch-phaseB/probe/crates/luci2ota-layer2/src/ontology.rs
OPERATION-LOUISIANA/.scratch-phaseB/probe/docs/RFC-0000-ENGINEERING-MASTER-SPEC.md
OPERATION-LOUISIANA/.scratch-phaseB/source/luci2ota/crates/luci2ota-layer2/src/ontology.rs
OPERATION-LOUISIANA/.scratch-phaseB/source/luci2ota/docs/RFC-0000-ENGINEERING-MASTER-SPEC.md
OPERATION-LOUISIANA/ontology-packs/pack-go50/RATIONALE.md
OPERATION-LOUISIANA/ontology-packs/pack-go50/organelle-typed-lib.rs
OPERATION-LOUISIANA/redteam/reattack4/mutant-tree/crates/luci2ota-layer2/src/ontology.rs
OPERATION-LOUISIANA/redteam/reattack4/mutant-tree/docs/RFC-0000-ENGINEERING-MASTER-SPEC.md
OPERATION-LOUISIANA/redteam/reattack5/mutant-tree/crates/luci2ota-layer2/src/ontology.rs
OPERATION-LOUISIANA/redteam/reattack5/mutant-tree/docs/RFC-0000-ENGINEERING-MASTER-SPEC.md
OPERATION-LOUISIANA/redteam/reattack6/mutant-tree/crates/luci2ota-layer2/src/ontology.rs
OPERATION-LOUISIANA/redteam/reattack6/mutant-tree/docs/RFC-0000-ENGINEERING-MASTER-SPEC.md
OPERATION-LOUISIANA/redteam/reattack7/mutant-tree/crates/luci2ota-layer2/src/ontology.rs
OPERATION-LOUISIANA/redteam/reattack7/mutant-tree/docs/RFC-0000-ENGINEERING-MASTER-SPEC.md
OPERATION-LOUISIANA/src/docs/RFC-0000-ENGINEERING-MASTER-SPEC.md
abolish-bureaucracy/hygiene/bugj-pair/arm-a-work/registry.jsonl
abolish-bureaucracy/hygiene/bugj-pair/snapshot/registry.jsonl
abolish-bureaucracy/hygiene/reconciliation-scratch/plant2-registry.jsonl
abolish-bureaucracy/hygiene/reconciliation-scratch/registry-live-copy.jsonl
agents/2c82801c-ef47-4de0-9bd9-25ef1567a1c2/tool-output/exec-call_01a23196bd1d70fea202388b55838c50.json
agents/6dd1ae36-5cdb-4b04-9e27-39d1c6562218/exec-logs/proc_bc0be64fc73c.log
agents/d0722d5a-d783-4368-abe1-5335636a8470/exec-logs/proc_593ba4c4fced.log
agents/ec7e1912-1fa1-4a4e-989f-819595dcf7d0/exec-logs/proc_a907696fb580.log
all-source-zip/work/merged/blobs/1f5e5d0eb6e08c3e53beca4fe3bea51bcddde56db660fa532d23002b841e1cff
all-source-zip/work/merged/blobs/3dd1a79a2a089488b7abf9d3469433531cd80485577c204673b59545232c5f7b
all-source-zip/work/merged/blobs/bb4fa35281319fd8968c1e8cb7a5a0e8a28600942652dae8fe5c644b7e8be8e7
all-source-zip/work/merged/blobs/c5e67b0777198c468b073d5c227d02f84f43f84e69b2d568ce5fe98ff539ae95
all-source-zip/work/merged/blobs/d2e445b2639462f5304f64106123ef410d2f6b482e0420abbbb1e40a9322a7ea
all-source-zip/work/merged/blobs/ec896920fc6a28e5e1c873855b5f03180c170afc9b57bae7cf0eb2192c5e0857
all-source-zip/work/shard-1/blobs/3dd1a79a2a089488b7abf9d3469433531cd80485577c204673b59545232c5f7b
all-source-zip/work/shard-1/blobs/bb4fa35281319fd8968c1e8cb7a5a0e8a28600942652dae8fe5c644b7e8be8e7
all-source-zip/work/shard-1/blobs/c5e67b0777198c468b073d5c227d02f84f43f84e69b2d568ce5fe98ff539ae95
all-source-zip/work/shard-1/blobs/ec896920fc6a28e5e1c873855b5f03180c170afc9b57bae7cf0eb2192c5e0857
all-source-zip/work/shard-2/blobs/1f5e5d0eb6e08c3e53beca4fe3bea51bcddde56db660fa532d23002b841e1cff
all-source-zip/work/shard-2/blobs/3dd1a79a2a089488b7abf9d3469433531cd80485577c204673b59545232c5f7b
all-source-zip/work/shard-2/blobs/bb4fa35281319fd8968c1e8cb7a5a0e8a28600942652dae8fe5c644b7e8be8e7
all-source-zip/work/shard-2/blobs/ec896920fc6a28e5e1c873855b5f03180c170afc9b57bae7cf0eb2192c5e0857
all-source-zip/work/shard-5/blobs/d2e445b2639462f5304f64106123ef410d2f6b482e0420abbbb1e40a9322a7ea
babel/LANE-K-BINDING-CHECKS.jsonl
babel/LANE-K-STEP2-RECORD.md
babel/RATIFICATION-2026-12-01.md
babel/authority-register.jsonl
bedrock-ii/team-a/A02/documents.jsonl
bedrock-ii/team-a/A02/work/census-workspace.jsonl
capability-registry/registry-pre-consolidation2-2026-12-01.jsonl
capability-registry/registry-pre-consolidation3-2026-12-01.jsonl
capability-registry/registry-pre-consolidation4-2026-12-01.jsonl
capability-registry/registry.jsonl
cutecity-git/lucidota/05_OUTPUTS/JCODE_GO50_CONSTRAINED_GENERATION_DESIGN.md
cutecity-git/lucidota/05_OUTPUTS/JCODE_GO50_GBNF_PHASE0_RECEIPT.md
cutecity-git/lucidota/go50-gbnf/src/board.rs
cutecity-git/lucidota/go50-gbnf/tests/fixtures/go50-board-seats.txt
dirty-work-snapshot-2026-12-01/workspace__capability-registry.patch
dirty-work-snapshot-2026-12-01/workspace__capability-registry/registry-pre-consolidation2-2026-12-01.jsonl
dirty-work-snapshot-2026-12-01/workspace__capability-registry/registry-pre-consolidation3-2026-12-01.jsonl
dirty-work-snapshot-2026-12-01/workspace__capability-registry/registry.jsonl
dirty-work-snapshot-2026-12-01/workspace__cutecity-git__lucidota.patch
dirty-work-snapshot-2026-12-01/workspace__cutecity-git__lucidota/05_OUTPUTS/JCODE_GO50_CONSTRAINED_GENERATION_DESIGN.md
dirty-work-snapshot-2026-12-01/workspace__cutecity-git__lucidota/05_OUTPUTS/JCODE_GO50_GBNF_PHASE0_RECEIPT.md
dirty-work-snapshot-2026-12-01/workspace__cutecity-git__lucidota/go50-gbnf/src/board.rs
dirty-work-snapshot-2026-12-01/workspace__cutecity-git__lucidota/go50-gbnf/tests/fixtures/go50-board-seats.txt
dirty-work-snapshot-2026-12-01/workspace__manualforge/clauses-eval/work/rfc0000.json
dirty-work-snapshot-2026-12-01/workspace__polymath-factory.patch
dirty-work-snapshot-2026-12-01/workspace__polymath-factory/go50-redteam/build.stderr
dirty-work-snapshot-2026-12-01/workspace__polymath-factory/go50-redteam/src/data.rs
factory-engine-bench/repos/real-FWX-034/MANIFEST.jsonl
factory-engine-bench/worktrees/FWX-034/MANIFEST.jsonl
factory-takeover-2026-11-24/scratch-w45-46/restore/bk076/x/code-restored-organelles/restored/organelles/crates/organelle-typed/src/lib.rs
factory-takeover-2026-11-24/scratch-w45-46/restore/bk076/x/code-restored-shambhala/restored/shambhala/MANIFEST.jsonl
full-report-2026-12-01/registry/registry.jsonl
full-send/.backup-stage/monorepo/organelles/crates/organelle-typed/src/lib.rs
full-send/projects/krampus-chimney/organelles/crates/organelle-typed/src/lib.rs
gate4-scratch/pre-4c4cb3c/crates/luci2ota-layer2/src/ontology.rs
gate4-scratch/pre-4c4cb3c/docs/RFC-0000-ENGINEERING-MASTER-SPEC.md
go50-gbnf/SYNTHESIS-PHASEA.md
go50-gbnf/findings/F3-dispatcher.md
go50-gbnf/findings/F3a-go50-board.md
go50-gbnf/findings/F5-hostile-review.md
hypertimeline-audit-2026-11-19/load-queue/muse/conversations.jsonl
hypertimeline-audit-2026-11-19/load-queue/muse/conversations/raw/batch-1448.json
hypertimeline-audit-2026-11-19/load-queue/muse/conversations/raw/batch-1451.json
hypertimeline-audit-2026-11-19/load-queue/muse/staging/batch-1448.fit.json
hypertimeline-audit-2026-11-19/load-queue/muse/staging/batch-1451.fit.json
hypertimeline-audit-2026-11-19/load-queue/muse/workspace-docs.jsonl
inbox-zero-2026-11-18/storage-agent-2/hashes-I-Z.tsv
inbox-zero-2026-11-18/storage-receipts-agent-2.jsonl
investor-pack/repomix-organelles.xml
kimi-40-wide/runs/RUN-2026-11-30-001/payload-02.txt
kimi-40-wide/runs/RUN-2026-11-30-001/payload-19.txt
lifeboat/SOURCE-INVENTORY.jsonl
luci-louisiana-repomix.txt
luci2ota-audit/luci2ota/crates/luci2ota-layer2/src/ontology.rs
luci2ota-audit/luci2ota/docs/RFC-0000-ENGINEERING-MASTER-SPEC.md
lucidota-ecosystem-map/repomix/snapshots/cutecity-git-lucidota-go50-gbnf/v1-2026-11-19/quarantine/arch.md
lucidota-ecosystem-map/repomix/snapshots/cutecity-git-lucidota-go50-gbnf/v1-2026-11-19/quarantine/full.md
lucidota-ecosystem-map/repomix/snapshots/cutecity-git-lucidota-go50-phase1/v1-2026-11-19/quarantine/arch.md
lucidota-ecosystem-map/repomix/snapshots/cutecity-git-lucidota-go50-phase1/v1-2026-11-19/quarantine/full.md
lucidota-ecosystem-map/repomix/snapshots/organelles/v1-2026-11-19/quarantine/full.md
manualforge/clauses-eval/work/rfc0000.json
pipe-wave-work/organelles/crates/organelle-typed/src/lib.rs
polaris-rating/source/luci2ota/crates/luci2ota-layer2/src/ontology.rs
polaris-rating/source/luci2ota/docs/RFC-0000-ENGINEERING-MASTER-SPEC.md
polymath-factory/go50-redteam/build.stderr
polymath-factory/go50-redteam/src/data.rs
polymath-factory/orl1-bench-work/organelles/crates/organelle-typed/src/lib.rs
polymath-factory/verify-orl1/wt/crates/organelle-typed/src/lib.rs
polymath-factory/work-verify/organelles-verify/crates/organelle-typed/src/lib.rs
praxis-janitor/praxis-graph-nodes.jsonl
restore-proof-2026-11-24/repo/organelles/crates/organelle-typed/src/lib.rs
restored/indy-reads/organelles/crates/organelle-typed/src/lib.rs
restored/organelles/crates/organelle-typed/src/lib.rs
restored/shambhala/MANIFEST.jsonl
review-zip-2026-12-01/staging/build/checkpoint-2026-12-01-build/capability-registry/registry.jsonl
review-zip-2026-12-01/staging/build/checkpoint-2026-12-01-build/manualforge/clauses-eval/work/rfc0000.json
review-zip-2026-12-01/staging/build/checkpoint-2026-12-01-build/sun-eater/estate-read/agent1-core-neighborhood.md
review-zip-2026-12-01/staging/louisiana/.scratch-metrics-verify/src/crates/luci2ota-layer2/src/ontology.rs
review-zip-2026-12-01/staging/louisiana/ontology-packs/pack-go50/RATIONALE.md
review-zip-2026-12-01/staging/louisiana/ontology-packs/pack-go50/organelle-typed-lib.rs
review-zip-2026-12-01/staging/louisiana/redteam/reattack4/mutant-tree/crates/luci2ota-layer2/src/ontology.rs
review-zip-2026-12-01/staging/louisiana/redteam/reattack4/mutant-tree/docs/RFC-0000-ENGINEERING-MASTER-SPEC.md
review-zip-2026-12-01/staging/louisiana/redteam/reattack5/mutant-tree/crates/luci2ota-layer2/src/ontology.rs
review-zip-2026-12-01/staging/louisiana/redteam/reattack5/mutant-tree/docs/RFC-0000-ENGINEERING-MASTER-SPEC.md
review-zip-2026-12-01/staging/louisiana/redteam/reattack6/mutant-tree/crates/luci2ota-layer2/src/ontology.rs
review-zip-2026-12-01/staging/louisiana/redteam/reattack6/mutant-tree/docs/RFC-0000-ENGINEERING-MASTER-SPEC.md
review-zip-2026-12-01/staging/louisiana/redteam/reattack7/mutant-tree/crates/luci2ota-layer2/src/ontology.rs
review-zip-2026-12-01/staging/louisiana/redteam/reattack7/mutant-tree/docs/RFC-0000-ENGINEERING-MASTER-SPEC.md
review-zip-2026-12-01/staging/louisiana/src/crates/luci2ota-layer2/src/ontology.rs
review-zip-2026-12-01/staging/louisiana/src/docs/RFC-0000-ENGINEERING-MASTER-SPEC.md
scratch-f04-mutants/src/crates/luci2ota-layer2/src/ontology.rs
scratch-f04-mutants/src/docs/RFC-0000-ENGINEERING-MASTER-SPEC.md
shambhala-ingest/diff-inventories.json
shambhala-ingest/mneme/gen_in.jsonl
side-chat-exports-oct05-13/.s8-work/stage/4148d949-d793-4d95-83b0-723e1dd4acdf.jsonl
side-chat-exports-oct05-13/5d4b1cb3-2f3a-4ccd-9823-fafa36625608/items.jsonl
spec-reconciliation/recovery-manifest.csv
sun-eater/estate-read/agent1-core-neighborhood.md
```

(Appendix accuracy: the 15 all-source-zip blob paths were re-verified
mechanically against a fresh subtree scan — three had a two-character
transcription drop (`5c`) in the first writing of this record and were
corrected; all 15 now match verbatim, line for line. The full scan output
is also preserved in the lane's exec log `proc_46f6b22ccdc6`.)

# LANE K — STEP 2 RECORD: production mutation-gate wiring + planted-record probe

Estate Completion Directive, Lane K step 2. Executed 2026-12-01/02.
Step 1 (audit) record: `LANE-K-STEP1-RECORD.md`, ledger 23307.
This step's ledger receipt: **seq 23312** (via `ledger.py append_locked`).

**Binding compliance, stated up front (denominators separate):**
- Checked-with-surface: **6/6** of the records that carry a binding surface
  are re-checked by the wired gate with verdicts identical to step 1
  (pass 4 — seq 8, 9 P; seq 34, 35 M · refuse 2 — seq 33 T, seq 173 P).
  Full-registry gate check: **296/296 records, 0 disagreements with
  step 1** (pass 4 / refuse 2 / no-surface 290).
- Gate live on the canonical append path: **YES** — `capreg_gate.py` in
  the caprecon package is the canonical append entry point, demonstrated
  refusing a planted non-compliant record on the live path (dry-run;
  live registry byte-identical) and appending correctly on a scratch
  copy (caprecon-verified chain 298/298). See §1 for what "the canonical
  append path" turned out to be — the finding matters.
- Bypass paths: named in §5 (residue).
- Grades changed: **0**. F2 (seq 33, ref-ontology-terms/PALANTOUR):
  **untouched** — no code, no record. The gate *refuses new appends* of
  F2-shaped bindings; the existing record stands as step 1 left it,
  pending the operator's decision.

---

## 1. The production mutation path — what actually appends (step 2.1)

Enumeration method: read of the registry crate source, estate-wide
greps for `registry.jsonl` / `prev_hash` writers in Python, the
registry repo's git log (read-only), the consolidation reports, and the
Lane F full-run record. Findings:

| Path | Writes the live registry? | Form |
|---|---|---|
| **Direct appends by lanes** in the registry's own format (canonical JSON, prev_hash chained, hash = sha256 of canonical record minus `hash` — caprecon's rule) | **YES — the most recent production append** (Lane F promotion, ledger 23294; verified 296/296 by caprecon audit after the fact) | one line, open-append |
| **Consolidation merge scripts** (`.consolidationN-merge.py`, registry dir) | YES — consolidations 1–4 | one-off scripts; **full-file rewrites**, not an append entry point |
| **`capreg register`** (`capability-registry/src/main.rs`) | An append entry point in estate code, but writes the **legacy capreg schema** (`state` ∈ advertised/installed/reachable/proven, no `ladder`/`paths`/…) | **0 of 296 live records carry that schema** — it has written nothing in the live file's current lineage |
| **`capreg-serve`** (`src/bin/serve.rs`) | NO — read-only by construction (GET only, 405 otherwise, no write path in the binary) | — |
| **caprecon** (`caprecon.py`) | NO — reads the registry; writes only its own events/items/state files | — |

**Conclusion: no reusable append function exists in estate code.** The
production mutation "path" is a format convention re-implemented per
append and verified after the fact by caprecon. Per the dispatch (wire
the canonical one; do not invent a new append path), the gate
formalizes the Lane F direct-append — the latest production append, in
the registry's own format — as the canonical append entry point, in
caprecon's package (the registry's deterministic tooling home), with
the hash rule **imported from caprecon** (`canon`, `record_hash`,
`load_jsonl`) so the rule keeps a single source.

## 2. The gate (step 2.2)

`~/workspace/abolish-bureaucracy/census/reconciliation/capreg_gate.py`
(+ `binding-check/` — a runner crate over the **unmodified**
organelle-typed, the step-1 harness pattern made durable; release build
in place). Documented in the package README.

On append, surface detection mirrors step 1's stated rules, from the
record's own `paths` + the artifacts they resolve to (crate-relative
paths resolved against the estate's code roots):

- **M** — a typed manifest (`schema_version "typed-1"`) in the crate
  root of a resolved path (or itself a resolved path) → the compiled
  validator runs (`validate_manifest_v1_json` vs
  `LockRegistry::with_go50()`). Any error REFUSES, in the validator's
  own words (field + message; terms named).
- **P** — a resolved source pins `GO50_LOCK_SHA256` → the pin must equal
  **both** the sha256 of the canonical LOCK file and organelle-typed's
  compiled pin (both read at runtime; nothing hardcoded); an embedded
  `GO50_TERMS` array must equal the LOCK §1 board set (parsed from the
  LOCK file at runtime). Mismatch REFUSES naming the pin / off-board
  terms.
- **T** — a resolved source contains a `bootstrap_core` term store →
  its bootstrapped set must equal the board. Mismatch REFUSES naming
  the off-board terms.
- **No surface** → appends as today, **plus** a per-append
  `APPENDED-NO-SURFACE` entry with an explicit gap note in the gate log
  (`gate-log.jsonl`, beside the gate) — the schema gap is counted in
  the gate's own output, never smoothed.
- Integrity (the registry's own rules, previously post-hoc only):
  duplicate id REFUSED (caprecon treats it as fatal); prev_hash chains
  on the tail; id minted by the registry's dominant rule (sha256 of
  canonical `{name, owner}`) when the caller supplies none.
- Fail-closed: an M-surface record whose validator binary is missing
  is REFUSED (validator-unavailable), never waved through.

## 3. Planted-record probe (step 2.3) — scratch registry only

Scratch: byte copy of the live registry (296) + fixture crates under
`/tmp/lane-k-step2/`; gate log `/tmp/lane-k-step2/gate-log.jsonl`.
All five outcomes as specified:

| Probe | Planted defect | Outcome |
|---|---|---|
| (a) unknown GO term | typed manifest with `ontology.go[0] = "ZZ_NOT_A_TERM"` | **REFUSED** exit 2 — `ontology.go: unknown GO-50 term "ZZ_NOT_A_TERM" (not in lock GO-50 v1)` (validator's words) |
| (b) draft digest pin | subject source pinning `18e06c3486b507fbeae9f87529f5e5dd1d43c87c9c2f0acdd84f74f1bb740041` | **REFUSED** exit 2 — pin named against both ground truths (LOCK-file sha256 and the validator's compiled pin, both `d8210a4c…f84c1`) |
| (c) DO binding | typed manifest with `ontology.domain = ["SOMETHING"]` | **REFUSED** exit 2 — `ontology.domain: no DO-25 lock loaded; DO-25 bindings refused (missing lock is a BLOCKER, not a default-allow)` |
| (d) valid GO binding | verbatim copy of the typed-hash manifest in a fixture crate | **APPENDED** exit 0 |
| (e) no binding surface | record whose only path is a README | **APPENDED-NO-SURFACE** exit 0, gap note emitted to the gate log |

Scratch registry 296 → **298** lines (only (d) and (e) landed);
post-probe `caprecon audit` over the scratch registry: **hash_ok
298/298, chain_ok true** — gate-written records are byte-exact in the
registry's format.

**Gate regression against step 1 (the audit as test suite):**
`capreg_gate.py check-registry` over the live registry (read-only)
reproduces step 1's verdict on **296/296 records with 0 disagreements**:
pass 4 (seq 8, 9 P · seq 34, 35 M), refuse 2 (seq 33 T — PALANTOUR
off-board terms named · seq 173 P — draft pin `18e06c34…` named),
no-surface 290.

## 4. Live-path demonstration (step 2.4)

No legitimately queued record exists: no queue artifact in the Babel
or Sun Eater records names a pending registry append, and step 1
assigned the one known correction (seq 8's stale record text) to
registry consolidation, not to this lane. **No record was manufactured.**
Demonstration on the live path, dry-run mode, logged to the production
gate log (`gate-log.jsonl`, 2 entries):

- planted bad record (a) against the **live** registry path →
  **REFUSED**, exit 2, term named; the append never landed.
- valid record (d) against the live path → `WOULD-APPEND`, exit 0.
- Live registry before and after: **sha256
  `45ce76527a42b551023ff2d9be9cce5715b4f4a34fbc630a1c885f38ea0ae42c`,
  296 lines — byte-identical.** (State which, per dispatch: the live
  registry ends byte-identical; the only live-path writes were the two
  gate-log entries.)

## 5. Regression + latency (step 2.5) and residue

- `caprecon audit` over the live registry after wiring: **hash_ok
  296/296, chain_ok true** — unchanged.
- Latency, scratch medians (the append act itself, in-process):
  raw pre-gate append **4.29 ms** (n=15) · gated no-surface **6.52 ms**
  (n=15) · gated M-surface **11.09 ms** (n=8, includes the validator
  subprocess). Same class throughout; the gate adds ~2 ms of surface
  detection, ~7 ms when a manifest must be validated. Appends are
  human/lane-paced; no latency class change.

**RESIDUE — bypass paths (named, not hidden):** the gate is a tooling
gate; it cannot physically prevent writes to the file.
1. Direct file appends or rewrites by any process that does not call
   the gate — including future consolidation-style merge scripts
   (the historical bulk path) and ad-hoc lane appends (the historical
   single-record path). Mitigation in place: caprecon's audit +
   the armed eventd `capreg-reconciliation` trigger detect any
   ungated change after the fact; routing future appends through the
   gate is a lane-brief discipline, now documented in the package
   README and this record.
2. `capreg register` (legacy schema) — gates nothing today because it
   writes nothing live; if it is ever revived for the live registry it
   must route through the gate first.
3. The 290/296 no-surface mass is untouched by design: binding
   compliance for those records is **not checkable**, and stays
   Lane J / operator schema territory (registry schema has no ontology
   field). The gate's contribution is that every future append through
   it re-states that fact in the log, counted.

**Four-state summary.** CLOSED: append path identified (§1); gate
wired into the canonical append entry point with M/P/T checks (§2);
planted probe 5/5 (§3); live-path refusal demonstrated with the live
registry byte-identical (§4); caprecon regression clean, latency
same-class (§5). ADVANCED: binding compliance now enforced pre-append
instead of audited post-hoc — checked-with-surface 6/6 under the gate.
BLOCKED-WITH-CAUSE: none. RESIDUE: the three bypass paths above; the
290-record schema gap (Lane J/operator); F1's draft pin still stands
in layer2 source (a separate fix lane owns the repoint — the gate now
refuses any *new* record pinning it); F2 stands untouched pending the
operator's decision.

*Lane K step 2 — gate wired and probed. Ledger seq 23312.*

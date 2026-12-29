# Registry Citation Correction — Lane M Step-3 Flags

Date: 2026-12-01 (executed 2026-12-02T05:50Z window) · Lane: GO-wave registry citation correction
Input flag: `~/workspace/sun-eater/LANE-M-VALIDATION-2026-12-01.md`, Step 3 (1 FAILED-REVERIFICATION + 1 citation drift).

## VERDICT: STOPPED AT THE HARD BOUND — no established append-format correction exists

The brief's step 3 (append correction records via the gate) has a stated stop
condition: *"if no established correction format exists in the registry's
history, STOP and report that as the finding (do not invent a format)."* That
condition is met. No records were appended; the registry is byte-untouched
(sha256 `45ce76527a42b551023ff2d9be9cce5715b4f4a34fbc630a1c885f38ea0ae42c`,
296 lines — identical to the live hash Lane K step 2 recorded). Both
citations were independently verified (below), so a future consolidation can
consume this record directly.

## Step 1 — the registry's correction mechanism, recovered from its own history

The registry has exactly two established mutation shapes, and neither is an
append-format correction of an existing record's text:

1. **Consolidation (the correction mechanism for record text).** Consolidations
   1–4 rewrote the file as a new generation: a successor record carries
   `supersedes: [<prior id>]` + `prior_registry: [{id, name, owner, ladder,
   source}]`, the superseded record is *removed* from the live file, and its
   text survives in `registry-pre-consolidationN-2026-12-01.jsonl` + the
   consolidation report's supersession table (CONSOLIDATION-REPORT-4.md,
   lines 16, 28–29). Measured over the live file: **0 of 296 records supersede
   an id present in the same file** — every `supersedes` target (40 records
   carry the field) lives in a prior-generation file. The live file never
   carries a record and its successor side by side.
   The disposition for wrong/stale record text is stated in the registry's own
   record: CONSOLIDATION-REPORT-4.md line 70, on a stale `callers` field
   flagged in consolidation 3 — *"still named, still not edited — its
   correction belongs to a consolidation whose inputs include a fresh read of
   that surface."* Lane K step 1 said the same of registry record seq 8:
   *"Correction is a registry-consolidation action"* (LANE-K-STEP1-RECORD.md).
   The two `grade_change`-field records (lines 179–180) are consolidation
   successor records, not appends: each supersedes a prior-generation id and
   restates the whole capability record.
2. **Gate append (new capability records only).** `capreg_gate.py` (Lane K
   step 2) formalizes the Lane F promotion append: a *new* capability record
   in the registry's uniform capability schema (the schema has no record-kind
   field; all 296 records share it). The gate refuses duplicate ids, and both
   flagged records' ids follow the registry's mint rule
   `sha256(canon{name, owner})` (verified for both, below) — so a
   same-capability replacement record would mint the identical id and be
   **refused by the gate itself**. A differently-named/owned "correction"
   record would be a new capability record asserting a correction about
   another — a format with zero precedent in 296 records and 4 consolidations.

caprecon's event store is a derived projection of registry diffs, not a
registry correction format; it does not amend record text.

**Conclusion:** the established route for both flags is the next registry
consolidation, whose inputs include fresh reads of the two suites — exactly
the fresh reads performed in step 2 below. Inventing an append-format
correction (or a gate bypass) was the prohibited move and was not taken.

## Step 2 — both citations independently verified against the live suites

### Flag 1 — capability `f4db3c6d4e063645ffc4860802aef5249b9092f8ddcd321df55efc2e3833498b`
(luci2ota_bin_node_server_and_cli, INTEGRATION-VERIFIED, registry line 190)

- Cited, verbatim (third entry of the record's `tests` battery,
  `luci2ota-bin/tests/http_auth.rs:`):
  `babel_audit_cli_verifies_graphapp_and_kills_all_mutants`
- **Absent:** no function of that name exists in the luci2ota-bin crate
  (full-crate source search; the string occurs nowhere in the Louisiana or
  organelles code trees — only in the registry record and Lane M's record).
- Actual test, verbatim: `babel_audit_cli_verifies_graphapp_and_reports_honest_mutant_accounting`
  — `OPERATION-LOUISIANA/src/crates/luci2ota-bin/tests/http_auth.rs:232`.
- **Re-run by this lane:** `cargo test --offline -p luci2ota-bin --test http_auth`
  → **3 passed / 0 failed**, including
  `babel_audit_cli_verifies_graphapp_and_reports_honest_mutant_accounting ... ok`
  and the battery's other two cited tests, both ok. (Lane M's package-wide
  figure was 22/22.) The claim as cited does not reproduce: "kills_all_mutants"
  asserts strictly more than the real test's "reports_honest_mutant_accounting".

### Flag 2 — capability `45444757e873d12ba1cd6b22829deda663305c575a9bba9ff7847c0258a90e7e`
(Breaker + quota, TEST-VERIFIED, registry line 20)

- Cited, verbatim (first entry of the record's `tests`):
  `trips_exactly_at_threshold`
- **Absent as an exact name:** no test of that name exists in ref-breaker-quota;
  the cited string occurs only as a prefix of the real name.
- Actual test, verbatim: `trips_exactly_at_threshold_not_one_earlier`
  — `organelles/crates/ref-breaker-quota/src/lib.rs:1491`.
- **Re-run by this lane:** `cargo test --offline -p ref-breaker-quota`
  → **17 passed / 0 failed**, including
  `tests::trips_exactly_at_threshold_not_one_earlier ... ok` (matches Lane M's
  17/17). Citation drift only; the battery reproduces under the full name.

## Step 4 — post-state (nothing appended, by the stop above)

- Registry: 296 records, sha256 `45ce76527a42b551023ff2d9be9cce5715b4f4a34fbc630a1c885f38ea0ae42c`
  — byte-identical to the pre-lane state and to Lane K step 2's recorded live hash.
- caprecon audit: `hash_ok 296/296`, `chain_ok true`.
- Grades changed: **0** (no appends; both records keep their ladders —
  f4db3c6d INTEGRATION-VERIFIED, 45444757 TEST-VERIFIED).

## The corrections a consolidation should apply (prepared, verbatim)

1. Record `f4db3c6d…`, `tests` battery entry:
   `babel_audit_cli_verifies_graphapp_and_kills_all_mutants`
   → `babel_audit_cli_verifies_graphapp_and_reports_honest_mutant_accounting`.
2. Record `45444757…`, `tests` entry:
   `trips_exactly_at_threshold`
   → `trips_exactly_at_threshold_not_one_earlier`.
   Both are citation-text corrections only; neither implies a grade change —
   both batteries pass in full under the corrected names (evidence: step 2).

## What unblocks execution

Either (a) a registry consolidation run whose inputs include the fresh suite
reads in step 2 (the established route — the same route already owed for
registry seq 8's and seq 173's stale texts, per Lane K step 1 / F1), or
(b) an operator ruling establishing an append-format correction record for
this registry, after which the gate appends can be executed as briefed.

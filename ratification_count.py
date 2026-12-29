#!/usr/bin/env python3
"""Deterministic ratification accounting for OPERATION BABEL Lane I.

Computes the ratified count from ~/workspace/babel/authority-register.jsonl.
The register is the single source of truth: for each item id, the LAST
record in file order determines the effective ratification_status
(status_update lines supersede the original line; originals are preserved).

Category mapping (accounting convention, stated here so it is auditable —
the register's own vocabulary is RATIFIED / CANDIDATE / DRAFT / UNKNOWN /
SUPERSEDED; the directive's buckets are RATIFIED / PROVISIONAL / OPEN):
  effective status == "RATIFIED" or startswith "RATIFIED"  -> RATIFIED
  effective status in {"CANDIDATE", "DRAFT"}               -> PROVISIONAL
  effective status == "UNKNOWN"                            -> OPEN
  effective status == "SUPERSEDED"                         -> SUPERSEDED
      (outside the directive's three buckets; reported as a named
       conflict in the reconciliation record, never silently bucketed)

Usage:
  ratification_count.py            # human-readable table + count line
  ratification_count.py --json     # machine-readable per-item table
  ratification_count.py --count    # just the ratified count (for pipelines)

Exit code is 0 on success; a malformed register line is a hard error
(no partial counts are ever printed as if complete).
"""
import json
import os
import sys

REGISTER = os.path.expanduser("~/workspace/babel/authority-register.jsonl")


def categorize(status):
    if status == "RATIFIED" or status.startswith("RATIFIED"):
        return "RATIFIED"
    if status in ("CANDIDATE", "DRAFT"):
        return "PROVISIONAL"
    if status == "UNKNOWN":
        return "OPEN"
    if status == "SUPERSEDED":
        return "SUPERSEDED"
    return "UNMAPPED:" + status


def load_effective(path=REGISTER):
    """Return (items, raw_line_count). items: list of dicts in first-seen
    id order, each carrying the effective (latest) record's fields plus
    the count of register lines for that id."""
    order = []
    effective = {}
    lines = 0
    with open(path) as f:
        for lineno, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError as e:
                raise SystemExit(f"FATAL: register line {lineno} is not valid JSON: {e}")
            lines += 1
            rid = rec.get("id")
            if rid not in effective:
                order.append(rid)
                effective[rid] = {"record": rec, "register_lines": 0}
            effective[rid]["record"] = rec
            effective[rid]["register_lines"] += 1
    items = []
    for rid in order:
        rec = effective[rid]["record"]
        status = rec.get("ratification_status", "")
        items.append({
            "id": rid,
            "item": rec.get("item", ""),
            "effective_status": status,
            "category": categorize(status),
            "source_authority": rec.get("source_authority", ""),
            "register_lines": effective[rid]["register_lines"],
            "record_type": rec.get("record_type", "original"),
        })
    return items, lines


def main():
    items, lines = load_effective()
    ratified = sum(1 for i in items if i["category"] == "RATIFIED")
    if "--json" in sys.argv:
        print(json.dumps({
            "register": REGISTER,
            "register_lines": lines,
            "items_total": len(items),
            "ratified_count": ratified,
            "items": items,
        }, indent=1))
        return
    if "--count" in sys.argv:
        print(ratified)
        return
    for i in items:
        print(f'{i["id"]}  {i["category"]:<11}  {i["effective_status"][:60]}  {i["item"]}')
    print(f"RATIFIED {ratified}/{len(items)}  (register lines: {lines})")


if __name__ == "__main__":
    main()

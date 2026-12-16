#!/usr/bin/env python3
"""Check CSV structure and assignments; it cannot verify an exhibit or booking."""
import argparse
import csv
import sys
from datetime import date, datetime
from urllib.parse import urlsplit

FIELDS = "id,name,objective,campus,hall,booth,evidence,source_url,checked_date,owner,start,end,action".split(",")
EVIDENCE = {"verified", "tentative", "unknown"}
ACTIONS = {"uncontacted", "drafted", "requested", "confirmed", "visited", "follow-up", "skipped"}

def validate(path):
    errors, ids, slots = [], set(), {}
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = csv.DictReader(f)
        if rows.fieldnames != FIELDS:
            return ["Expected columns in sample CSV order"]
        for n, row in enumerate(rows, 2):
            def fail(msg):
                errors.append(f"Line {n}: {msg}")
            if None in row or any(value is None for value in row.values()):
                fail("Wrong number of columns")
                continue
            r = {k: v.strip() for k, v in row.items()}
            id_ = r["id"]
            if not id_ or id_ in ids:
                fail("Blank or duplicate target ID")
            ids.add(id_)
            if not r["name"] or r["evidence"] not in EVIDENCE or r["action"] not in ACTIONS:
                fail("Missing name or invalid evidence/action status")
            if r["evidence"] == "verified" or r["action"] == "confirmed":
                u = urlsplit(r["source_url"])
                if u.scheme != "https" or not u.hostname or not r["checked_date"]:
                    fail("Verified/confirmed rows need an HTTPS source and a check date")
            if r["checked_date"]:
                try:
                    if date.fromisoformat(r["checked_date"]).isoformat() != r["checked_date"]:
                        raise ValueError
                except ValueError:
                    fail("Use YYYY-MM-DD for the check date")
            if r["start"] or r["end"]:
                try:
                    start, end = (datetime.fromisoformat(r[k]) for k in ("start", "end"))
                    if not r["owner"] or start.utcoffset() is None or end.utcoffset() is None or end <= start:
                        raise ValueError
                except ValueError:
                    fail("Timed rows need an owner and increasing ISO datetimes with UTC offsets")
                    continue
                slots.setdefault(r["owner"].casefold(), []).append((start, end, n))
    for blocks in slots.values():
        latest_end, latest_n = None, None
        for start, end, n in sorted(blocks):
            if latest_end is not None and start < latest_end:
                errors.append(f"Line {n}: owner overlaps line {latest_n}")
            if latest_end is None or end > latest_end:
                latest_end, latest_n = end, n
    return errors

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    findings = validate(p.parse_args().csv)
    if findings:
        print("\n".join(findings), file=sys.stderr)
        sys.exit(1)
    print("CSV passed structural checks; verify all sources and permissions separately.")

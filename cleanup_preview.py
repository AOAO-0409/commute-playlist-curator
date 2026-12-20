#!/usr/bin/env python3
"""List expired agent-created playlists. Never modify a library."""
import argparse
from datetime import date, datetime
import json
from pathlib import Path
import sys
from zoneinfo import ZoneInfo


def plan(records, today):
    if not isinstance(records, list) or not isinstance(today, date):
        raise ValueError("records must be a list and today must be a date")
    # If an ID has two labels, stop guessing: it is not a cleanup candidate.
    counts = {}
    for item in records:
        if isinstance(item, dict) and isinstance(item.get("id"), str):
            counts[item["id"]] = counts.get(item["id"], 0) + 1
    candidates, skipped = [], []
    for item in records:
        if not isinstance(item, dict):
            skipped.append({"id": None, "reason": "invalid-record"})
            continue
        ident, title = item.get("id"), item.get("title")
        if not isinstance(ident, str) or not ident.strip() or counts.get(ident) != 1:
            reason = "missing-or-duplicate-id"
        elif item.get("created_by") != "assistant" or item.get("verified_creation") is not True:
            reason = "unverified-assistant-creation"
        elif item.get("kind") != "daily-discovery" or item.get("keep", False) is not False:
            reason = "out-of-scope-or-kept"
        else:
            value = item.get("playlist_date")
            try:
                day = date.fromisoformat(value)
                if value != day.isoformat():
                    raise ValueError("noncanonical date")
            except (ValueError, TypeError):
                reason = "invalid-date"
            else:
                # Read the year from the manifest, not from a title like 12.31.
                # New Year's Day is where month-only sorting gets into trouble.
                prefix = day.strftime("%m.%d") + "｜"
                if not isinstance(title, str) or not title.startswith(prefix) or not title[len(prefix):].strip():
                    reason = "title-date-mismatch"
                elif day >= today:
                    reason = "today-or-future"
                else:
                    # This is a shortlist, not a delete button. No side effects here.
                    candidates.append({"id": ident, "title": title, "playlist_date": value})
                    continue
        skipped.append({"id": ident if isinstance(ident, str) else None, "reason": reason})
    return {"today": today.isoformat(), "mode": "dry-run", "candidates": candidates, "skipped": skipped}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    clock = parser.add_mutually_exclusive_group(required=True)
    clock.add_argument("--today", type=date.fromisoformat, help="local YYYY-MM-DD")
    clock.add_argument("--timezone", help="IANA time zone, e.g. Asia/Shanghai")
    args = parser.parse_args()
    try:
        today = args.today if args.today else datetime.now(ZoneInfo(args.timezone)).date()
        records = json.loads(args.manifest.read_text(encoding="utf-8"))
        print(json.dumps(plan(records, today), ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError) as e:
        print(f"preview failed: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

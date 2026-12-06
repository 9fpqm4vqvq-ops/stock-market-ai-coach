#!/usr/bin/env python3
"""Validate the Stock Market AI Coach video-library JSON using only Python stdlib."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

ALLOWED_VERIFICATION = {"verified", "partially_verified", "needs_review", "quarantined", "unavailable"}
ALLOWED_CURRICULUM = {"approved", "supplemental", "advanced_only", "pending_content_review", "excluded"}
REQUIRED = {"id", "platform", "video_id", "url", "title", "creator", "published_date", "level", "topics", "direction", "curriculum_status", "verification_status", "last_verified_date", "teaching_use"}
YOUTUBE_ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")

def fail(message: str) -> None:
    print(f"ERROR: {message}")
    raise SystemExit(1)

def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("references/video-library.json")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"Could not parse {path}: {exc}")
    records = data.get("records")
    if not isinstance(records, list) or not records:
        fail("'records' must be a non-empty list")
    seen = set()
    errors = []
    for index, record in enumerate(records):
        label = f"records[{index}]"
        if not isinstance(record, dict):
            errors.append(f"{label} is not an object")
            continue
        missing = sorted(REQUIRED - record.keys())
        if missing:
            errors.append(f"{label} missing fields: {', '.join(missing)}")
        key = (record.get("platform"), record.get("video_id"))
        if key in seen:
            errors.append(f"{label} duplicate platform/video_id: {key}")
        seen.add(key)
        if record.get("verification_status") not in ALLOWED_VERIFICATION:
            errors.append(f"{label} has invalid verification_status")
        if record.get("curriculum_status") not in ALLOWED_CURRICULUM:
            errors.append(f"{label} has invalid curriculum_status")
        if record.get("verification_status") == "quarantined" and record.get("curriculum_status") != "excluded":
            errors.append(f"{label} is quarantined but not excluded from curriculum")
        if record.get("platform") == "youtube":
            vid = record.get("video_id", "")
            if not YOUTUBE_ID_RE.match(vid):
                errors.append(f"{label} YouTube video_id must be 11 URL-safe characters")
            expected = f"https://www.youtube.com/watch?v={vid}"
            if record.get("url") != expected:
                errors.append(f"{label} URL/video_id mismatch; expected {expected}")
        if not isinstance(record.get("topics"), list):
            errors.append(f"{label} topics must be a list")
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        raise SystemExit(1)
    print(f"OK: {len(records)} records validated; {len(seen)} unique platform/video IDs.")
    print("Note: structural validation does not confirm that videos remain online or that content/transcripts match metadata.")

if __name__ == "__main__":
    main()

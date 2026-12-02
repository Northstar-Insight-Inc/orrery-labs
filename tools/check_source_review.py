"""Fail closed if an original source lacks a recorded scan or a core claim lacks proof criteria."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "library"
registry = json.loads((ROOT / "sources.json").read_text())["sources"]
review = json.loads((ROOT / "source-review.json").read_text())["entries"]
source_ids = {item["id"] for item in registry}
review_ids = {item["id"] for item in review}
if len(registry) != len(source_ids) or len(review) != len(review_ids) or not source_ids <= review_ids:
    raise SystemExit("FAIL: duplicate IDs or original source missing its review")
by_id = {item["id"]: item for item in review}
for original in registry:
    row = by_id[original["id"]]
    for field in ("upstream", "revision", "license_evidence"):
        if original.get(field) != row.get(field):
            raise SystemExit(f"FAIL: pinned evidence drift for {row['id']} ({field})")
for row in review:
    if not row.get("reason") or not row.get("upstream") or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", row.get("checked_at", "")):
        raise SystemExit(f"FAIL: missing review evidence for {row['id']}")
    tier = row.get("disposition")
    if tier not in {"core-method", "supporting", "hold"}:
        raise SystemExit(f"FAIL: invalid disposition for {row['id']}")
    if tier == "core-method" and not all(row.get(field) for field in ("artifact_and_handoff", "failure_check")):
        raise SystemExit(f"FAIL: untestable core method {row['id']}")
    if row.get("evidence_level") != "publisher-source-reviewed":
        raise SystemExit(f"FAIL: this register does not accept unverified execution claims ({row['id']})")
print(f"PASS: {len(review)} source decisions and provenance checked")

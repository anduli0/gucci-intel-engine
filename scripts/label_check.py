#!/usr/bin/env python
"""Draw the day's blind re-labelling sample (methodology §3.2f).

Writes data/label_check/<date>-items.json: up to 40 of the day's items without their labels, spread over
the regions, the same draw every time for a date. The sentiment-classifier labels them a second time into
data/label_check/<date>.json and compute_gmai.py turns the disagreement into part of the error margin.

Usage: python scripts/label_check.py YYYY-MM-DD
"""
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIELDS = ("id", "region", "source", "source_type", "tier", "published_at", "title", "summary")

date = sys.argv[1]
picked = []
for region in ("NEA", "SEA", "NA", "EU"):
    p = ROOT / "data" / "raw" / date / f"{region}.json"
    if p.exists():
        raw = json.loads(p.read_text(encoding="utf-8"))
        items = raw if isinstance(raw, list) else raw.get("items", [])
        items = sorted(items, key=lambda x: str(x.get("id")))
        picked += random.Random(date + region).sample(items, min(10, len(items)))
out = ROOT / "data" / "label_check" / f"{date}-items.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps([{k: it.get(k) for k in FIELDS} for it in picked], ensure_ascii=False, indent=1), encoding="utf-8")
print(f"label check: {len(picked)} items -> {out.relative_to(ROOT)}")

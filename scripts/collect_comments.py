#!/usr/bin/env python
"""Consumer opinion from YouTube comments (official Data API) - stands in for Reddit, which refuses access.

collect: for the day's most commented Gucci videos (found by collect_engagement.py) read the top comments and
keep those that name the brand -> data/comments/<date>.json. Needs YOUTUBE_API_KEY; without it nothing is written.
--merge: add them to data/raw/<date>/<REGION>.json as T3 community items, so they are labelled like any other item.

Rules: last 7 days, at most 2 comments per video and 12 per region, no author names or ids, text cut to 200
characters. Region = the script the comment is written in, else the video's region when known, else NA (most English-language traffic).

Usage: python scripts/collect_comments.py YYYY-MM-DD [--merge]
"""
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://www.googleapis.com/youtube/v3/commentThreads?"
REGIONS = ("NEA", "SEA", "NA", "EU")
BRAND = re.compile(r"gucci|구찌|グッチ|古驰|古馳|กุชชี่", re.I)
SCRIPTS = [(re.compile("[가-힣぀-ヿ一-鿿]"), "NEA"), (re.compile("[฀-๿]"), "SEA")]
MAX_VIDEOS, PER_VIDEO, PER_REGION = 60, 2, 12


def videos(day):
    """[(comment count, video id, title, region or None)], most commented first."""
    found = {}
    for region in REGIONS:
        p = ROOT / "data" / "engagement" / day / f"{region}.json"
        if not p.exists():
            continue
        for it in json.loads(p.read_text(encoding="utf-8")).get("items", []):
            if str(it.get("id", "")).startswith("yt:") and it.get("media") == "earned" and it.get("comments"):
                known = region if float(it.get("alloc", 1)) == 1.0 else None
                found[it["id"][3:]] = (it["comments"], it["id"][3:], it.get("title") or "", known)
    return sorted(found.values(), key=lambda v: -v[0])[:MAX_VIDEOS]


def fetch(vid, key):
    q = urllib.parse.urlencode({"part": "snippet", "videoId": vid, "order": "relevance", "maxResults": 100,
                                "textFormat": "plainText", "key": key})
    with urllib.request.urlopen(API + q, timeout=30) as r:
        return json.load(r).get("items", [])


def collect(day, key, get=fetch):
    since = (date.fromisoformat(day) - timedelta(days=6)).isoformat()
    picked, errors = {r: [] for r in REGIONS}, []
    for _, vid, title, known in videos(day):
        try:
            threads = get(vid, key)
        except Exception as e:  # noqa: BLE001 - comments switched off, quota, ...
            errors.append(f"{vid}: {str(e).replace(key, '***')}")
            continue
        n = 0
        for t in threads:
            sn = t["snippet"]["topLevelComment"]["snippet"]
            text = " ".join((sn.get("textDisplay") or "").split())
            if n >= PER_VIDEO or len(text) < 15 or not BRAND.search(text) or not since <= sn["publishedAt"][:10] <= day:
                continue
            region = next((r for rx, r in SCRIPTS if rx.search(text)), known or "NA")
            picked[region].append((sn.get("likeCount") or 0, {
                "source": "YouTube comment", "source_type": "community", "tier": "T3",
                "url": f"https://www.youtube.com/watch?v={vid}&lc={t['id']}", "published_at": sn["publishedAt"][:10],
                "title": text[:200], "summary": f"Viewer comment under the video: {title[:120]}",
                "reach": None, "likes": None, "comments": None, "shares": None}))
            n += 1
    return {"date": day, "errors": errors,
            "regions": {r: [it for _, it in sorted(v, key=lambda x: -x[0])[:PER_REGION]] for r, v in picked.items()}}


def merge(day):
    src = ROOT / "data" / "comments" / f"{day}.json"
    if not src.exists():
        print("comments: none collected")
        return
    for region, items in json.loads(src.read_text(encoding="utf-8"))["regions"].items():
        p = ROOT / "data" / "raw" / day / f"{region}.json"
        if not p.exists():
            continue
        raw = json.loads(p.read_text(encoding="utf-8"))
        pool = raw if isinstance(raw, list) else raw["items"]
        have = {it.get("url") for it in pool}
        new = [{"id": f"{region}-{day.replace('-', '')}-C{i:02d}", "region": region, **it}
               for i, it in enumerate(items, 1) if it["url"] not in have]
        pool += new
        p.write_text(json.dumps(raw, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"{region}: +{len(new)} YouTube comments")


if __name__ == "__main__":
    DAY = sys.argv[1]
    if "--merge" in sys.argv:
        merge(DAY)
    elif os.environ.get("YOUTUBE_API_KEY"):
        doc = collect(DAY, os.environ["YOUTUBE_API_KEY"])
        out = ROOT / "data" / "comments" / f"{DAY}.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
        print("comments:", {r: len(v) for r, v in doc["regions"].items()}, "errors", len(doc["errors"]))
    else:
        print("comments: skipped (no YOUTUBE_API_KEY)")

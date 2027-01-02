#!/usr/bin/env python
"""Objective share-of-voice counts (methodology §3.2d) — deterministic, symmetric, auditable.

Google News RSS returns at most 100 articles per query, so counts used to stop there: on 2027-01-02 the US
edition gave 83 Gucci articles where day-sized queries found 328. One rule for every brand and edition:
 1. ask for the trailing 7 days:  ("<English name>" OR "<local alias>") when:7d
 2. only if that answer is full, ask again by date (after:/before:) for the days not finished yet, in pairs,
    and split a full pair into single days.
(Date queries alone are no substitute for step 1: for small brands they miss articles that step 1 returns.)
Titles accumulate in data/sov_articles/store.json; the count is the number of distinct titles dated inside
the 7 days per brand per block, so an article seen on an earlier run still counts. Titles about a
namesake (Celine Dion, Valentino Rossi, towns called Saint-Laurent, ...) are left out: see NOT_BRAND.

Usage: python scripts/collect_sov.py [YYYY-MM-DD]  -> data/sov/<date>.json
"""
import hashlib
import json
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request
from datetime import date, timedelta
from email.utils import parsedate_to_datetime
from html import unescape
from pathlib import Path

UA = {"User-Agent": "Mozilla/5.0 (gucci-intel sov scan)"}
# (gl, hl) editions per block; the alias language picks the local name for the query
EDITIONS = {
    "NEA": [("KR", "ko"), ("JP", "ja"), ("HK", "zh-HK")],
    "SEA": [("TH", "th"), ("SG", "en")],
    "NA": [("US", "en")],
    "EU": [("GB", "en"), ("FR", "fr"), ("IT", "it")],
}
SCRIPT = {  # which alias script belongs to which query language
    "ko": re.compile(r"[가-힣]"), "ja": re.compile(r"[぀-ヿ]"), "zh-HK": re.compile(r"[一-鿿]"),
    "th": re.compile(r"[฀-๿]"),
}
WINDOW_DAYS = 7
FULL = 95          # an answer this long was cut off by the 100 limit
PAUSE = 1.2


def local_alias(aliases, hl):
    rx = SCRIPT.get(hl)
    if not rx:
        return None
    for a in aliases:
        if rx.search(a) and not (hl == "zh-HK" and SCRIPT["ja"].search(a)):
            return a
    return None


# Same name, not the house: people, places, teams, films. Checked against the title, seen in the feeds of 2027-01-02.
NOT_BRAND = {b: re.compile(rx, re.I) for b, rx in {
    "Gucci": r"gucci mane|구찌 ?메인|グッチ・メイン",
    "Celine": r"dion\b|디옹|디온|ディオン|迪翁|迪昂|ดิออน|marcoux|star academy",
    "Valentino": r"rossi\b|로시|ロッシ|羅西|罗西|รอสซี|moto ?gp|vr46|marquez|márquez|lorenzo|yamaha|rudolph|rodolfo|"
                 r"san valentino|(castello|parco) del valentino| vs ",
    "Saint Laurent": r"^(?!.*yves).*saint-laurent|fleuve|(boulevard|ville|rue) saint laurent",
    "Armani": r"olimpia|euroleague|eurolega|basket|virtus|openjobmetis|올림피아|オリンピア",
    "Prada": r"wears prada|악마는 프라다|プラダを着た悪魔|habille en prada|veste prada|穿(著|着)?\s*prada|惡魔|恶魔|นางมาร",
    "Chanel": r"slayyyter|chanel (anthony|rogers|west)\b",
    "Dior": r"dior johnson", "Versace": r"chris versace", "Burberry": r"ceechynaa",
}.items()}
ANY = re.compile(r"\bobituar", re.I)


def is_house(brand, title):
    return not (ANY.search(title) or (brand in NOT_BRAND and NOT_BRAND[brand].search(title)))


def norm_title(t):
    t = unicodedata.normalize("NFKC", t).lower()
    t = re.sub(r"\s*[-–—|]\s*[^-–—|]{2,40}$", "", t)   # strip trailing " - Outlet"
    return re.sub(r"[^\w가-힣぀-ヿ一-鿿฀-๿]+", " ", t).strip()


def rss(q, gl, hl):
    url = "https://news.google.com/rss/search?" + urllib.parse.urlencode(
        {"q": q, "hl": hl, "gl": gl, "ceid": f"{gl}:{hl.split('-')[0]}"})
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        xml = r.read().decode("utf-8", "replace")
    out = []
    for it in xml.split("<item>")[1:]:
        title = unescape(re.search(r"<title>(.*?)</title>", it, re.S).group(1)) if "<title>" in it else ""
        link = re.search(r"<link>(.*?)</link>", it, re.S)
        pub = re.search(r"<pubDate>(.*?)</pubDate>", it)
        src = re.search(r'<source url="(.*?)">(.*?)</source>', it)
        try:
            day = parsedate_to_datetime(pub.group(1)).date() if pub else None
        except (TypeError, ValueError):
            day = None
        out.append({"title": title[:300], "day": day, "url": (link.group(1).strip() if link else ""),
                    "source": unescape(src.group(2)) if src else ""})
    return out


def windows(days):
    """Consecutive days in pairs: [d1,d2,d3] -> [(d1,d2),(d3,d3)]."""
    out = []
    for d in sorted(days):
        if out and out[-1][0] == out[-1][1] == d - timedelta(days=1):
            out[-1] = (out[-1][0], d)
        else:
            out.append((d, d))
    return out


def run(date_str, root):
    root = Path(root)
    pool = json.load(open(root / "data" / "sources" / "pool.json", encoding="utf-8"))
    brands = ["Gucci"] + list(pool.get("competitor_set", []))
    aliases = pool.get("brand_aliases", {})
    end = date.fromisoformat(date_str)
    days = [end - timedelta(days=i) for i in range(WINDOW_DAYS)][::-1]
    start = days[0]
    store_path = root / "data" / "sov_articles" / "store.json"
    # "region|edition|brand" -> {day: {"final": bool, "ids": [title hashes]}}
    store = json.loads(store_path.read_text(encoding="utf-8")) if store_path.exists() else {}
    regions, evidence, errors, capped, queries = {}, {}, [], [], 0

    def ask(q, gl, hl, a=None, b=None):
        nonlocal queries
        q += f" after:{a.isoformat()} before:{(b + timedelta(days=1)).isoformat()}" if a else " when:7d"
        try:
            items = rss(q, gl, hl)
        except Exception:  # noqa: BLE001 - usually HTTP 429
            if len(errors) >= 5:
                raise              # blocked for good: do not wait on every query
            time.sleep(30)
            items = rss(q, gl, hl)
        queries += 1
        time.sleep(PAUSE)
        return items

    for region, eds in EDITIONS.items():
        regions[region], evidence[region] = {}, {}
        for brand in brands:
            outlets, examples, shown, ids = {}, [], set(), set()
            for gl, hl in eds:
                have = store.setdefault(f"{region}|{gl}-{hl}|{brand}", {})
                for d in [d for d in have if d < start.isoformat()]:
                    del have[d]
                alias = local_alias(aliases.get(brand, []), hl)
                q = f'("{brand}" OR "{alias}")' if alias else f'"{brand}"'
                items, done = [], []
                try:
                    items = ask(q, gl, hl)
                    cut = len(items) >= FULL
                    for a, b in windows([d for d in days if not have.get(d.isoformat(), {}).get("final")]) if cut else []:
                        more = ask(q, gl, hl, a, b)
                        if len(more) >= FULL and a != b:
                            more += ask(q, gl, hl, a, a) + ask(q, gl, hl, b, b)
                        elif len(more) >= FULL:
                            capped.append(f"{region}/{brand}/{gl}-{hl}/{a}")
                        items += more
                        done += [a, b]
                except Exception as e:  # noqa: BLE001 - keep what came back; the next run fills the rest
                    errors.append(f"{region}/{brand}/{gl}-{hl}: {e}")
                for d in done:
                    have.setdefault(d.isoformat(), {"ids": []})["final"] = d < end   # today is still being written
                for it in items:
                    key = norm_title(it["title"])
                    if not key or not is_house(brand, it["title"]) or it["day"] is None or not start <= it["day"] <= end:
                        continue
                    h = hashlib.sha1(key.encode("utf-8")).hexdigest()[:10]
                    slot = have.setdefault(it["day"].isoformat(), {"ids": []})
                    if h not in slot["ids"]:
                        slot["ids"].append(h)
                    if h not in shown:
                        shown.add(h)
                        outlets[it["source"]] = outlets.get(it["source"], 0) + 1
                        if len(examples) < 2:
                            examples.append({"title": it["title"], "url": it["url"]})
                ids |= {h for d in days for h in have.get(d.isoformat(), {}).get("ids", [])}
            regions[region][brand] = len(ids)
            top = sorted(outlets.items(), key=lambda kv: -kv[1])[:6]
            evidence[region][brand] = {"outlets": [o for o, _ in top], "examples": examples}
        store_path.parent.mkdir(parents=True, exist_ok=True)
        store_path.write_text(json.dumps(store, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    doc = {
        "date": date_str,
        "method": "symmetric-gnews-rss-7d-split",
        "window": f"{start.isoformat()}~{date_str} (최근 7일)",
        "material": "Google News RSS에 색인된 편집 기사(뉴스·리뷰·피처); 권역별 로컬 에디션",
        "criteria": [
            f"브랜드 {len(brands)}곳(Gucci + pool.json competitor_set {len(brands) - 1}곳)에 동일한 질의 템플릿 (\"영문명\" OR \"현지어명\")을 권역별 에디션마다 when:7d로 실행하고, 답이 100건에서 잘린 경우에만 날짜별로 다시 물어 7일치를 쌓음",
            "권역 에디션: NEA=KR/ko·JP/ja·HK/zh, SEA=TH/th·SG/en, NA=US/en, EU=GB/en·FR/fr·IT/it; 모든 브랜드에 같은 규칙 적용",
            f"발행일이 {start.isoformat()}~{date_str} 안에 확인되는 기사만 집계; 권역 안에서 제목 정규화로 중복 제거",
            "스크립트 집계(scripts/collect_sov.py) — 브랜드별 탐색 깊이가 구조적으로 동일하며, 집계 매체와 예시 링크를 evidence에 남김",
        ],
        "criteria_en": [
            f"Same query template (\"English name\" OR \"local alias\") per brand and edition, asked for the trailing 7 days and again by date only where the answer was cut off at 100, accumulated over runs, for {len(brands)} brands (Gucci + {len(brands) - 1} competitor_set houses)",
            "Editions: NEA=KR/ko, JP/ja, HK/zh; SEA=TH/th, SG/en; NA=US/en; EU=GB/en, FR/fr, IT/it; the same rule for every brand",
            f"Only articles dated {start.isoformat()} to {date_str}; de-duplicated by normalised title within a block",
            "Script-counted (scripts/collect_sov.py): search depth is identical per brand by construction; outlets and two example links kept as evidence",
        ],
        "editions": EDITIONS, "queries": queries, "errors": errors, "capped": capped,
        "regions": regions, "evidence": evidence,
    }
    out = root / "data" / "sov" / f"{date_str}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
    for region, counts in regions.items():
        top = sorted(counts.items(), key=lambda kv: -kv[1])
        rank = 1 + sum(1 for b, c in counts.items() if c > counts.get("Gucci", 0))
        print(f"{region}: top {top[0][0]} {top[0][1]}, {top[1][0]} {top[1][1]} | Gucci {counts.get('Gucci')} (rank {rank}/{len(counts)})")
    print(f"sov: {out} queries={queries} errors={len(errors)}")
    return 0


def main():
    if sys.stdout.encoding and sys.stdout.encoding.lower() not in ("utf-8", "utf8"):
        sys.stdout.reconfigure(encoding="utf-8")
    d = sys.argv[1] if len(sys.argv) > 1 else date.today().isoformat()
    sys.exit(run(d, "."))


if __name__ == "__main__":
    main()

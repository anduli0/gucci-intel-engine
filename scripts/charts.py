#!/usr/bin/env python
"""Charts inside reports: check the analysts' ```chart blocks, draw the index ones from data.

Format and when-to-use rules: .claude/style/charts.md. Rendered by app/ui/index.html (chartHtml).
1. A malformed chart, or a Korean/English pair whose numbers differ, is REMOVED, so a bad
   chart never reaches the site and never stops a publish.
2. The index-interpretation report gets two charts straight from data/index (no LLM):
   the 30-day global GMAI line and the positive/neutral/negative count per region.
Idempotent. Usage: python scripts/charts.py [--selftest]
"""
import csv
import datetime as dt
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
MARK = "<!-- ===== ENGLISH EDITION ===== -->"
BLOCK = re.compile(r"^```chart\r?\n(.*?)^```[ \t]*\r?\n?", re.M | re.S)
KEY = re.compile(r"^(type|title|unit|series|ref|note):\s*(.*)$")
NUM = re.compile(r"^[+-]?\d[\d,]*(\.\d+)?$")
ROWS = {"bar": (3, 10), "line": (4, 60), "stack": (2, 8)}
START = "2027-01-02"  # index reports from this date get the automatic charts
REGIONS = [("NEA", "동북아", "NEA"), ("SEA", "동남아", "SEA"), ("NA", "북미", "North America"), ("EU", "유럽", "Europe")]


def parse(block):
    meta, rows = {}, []
    for ln in block.splitlines():
        m = KEY.match(ln.strip())
        if m:
            meta[m.group(1)] = m.group(2).strip()
        elif "|" in ln:
            rows.append([c.strip() for c in ln.split("|")])
    return meta, rows


def problem(block, half):
    """None when the chart is fine, else the reason it is dropped."""
    meta, rows = parse(block)
    lo, hi = ROWS.get(meta.get("type"), (1, 0))
    if not lo <= len(rows) <= hi:
        return f"type={meta.get('type')} with {len(rows)} rows"
    if not meta.get("title") or not meta.get("unit"):
        return "title or unit missing"
    cols = len(meta.get("series", "").split("|")) if meta["type"] == "stack" else 1
    if cols > 3 or any(len(r) != cols + 1 or not r[0] or not all(NUM.match(v) for v in r[1:]) for r in rows):
        return "a row is not 'name | number'"
    cited = re.findall(r"\[(\d+)\]", meta.get("note", ""))
    if "GMAI" not in meta.get("note", "") and (
            not cited or any(not re.search(rf"^\[{n}\] ", half, re.M) for n in cited)):
        return "note has no [n] that resolves in the sources"
    return None


def numbers(block):
    return [r[1:] for r in parse(block)[1]]


def clean(text, name=""):
    halves = text.split(MARK)
    blocks = [BLOCK.findall(h) for h in halves]
    bad = [{i for i, b in enumerate(bs) if problem(b, h)} for bs, h in zip(blocks, halves)]
    for bs, h in zip(blocks, halves):
        for b in bs:
            if problem(b, h):
                print(f"{name}: chart removed ({problem(b, h)})")
    if len(halves) == 2:
        if len(blocks[0]) == len(blocks[1]):
            for i, (k, e) in enumerate(zip(*blocks)):
                if numbers(k) != numbers(e):
                    print(f"{name}: chart {i + 1} removed (KO and EN numbers differ)")
                    bad[0].add(i), bad[1].add(i)
        else:
            print(f"WARN {name}: {len(blocks[0])} KO charts, {len(blocks[1])} EN charts")
    out = []
    for h, drop in zip(halves, bad):
        n = iter(range(10**6))
        out.append(BLOCK.sub(lambda m: "" if next(n) in drop else m.group(0), h))
    return MARK.join(out)


def index_charts(date, en):
    day = json.loads((ROOT / "data/index" / f"{date}.json").read_text(encoding="utf-8"))
    since = (dt.date.fromisoformat(date) - dt.timedelta(days=29)).isoformat()
    with open(ROOT / "data/index/gmai_timeseries.csv", encoding="utf-8") as f:
        trend = [(r["date"], r["GMAI"]) for r in csv.DictReader(f) if r["region"] == "GLOBAL" and since <= r["date"] <= date]
    line = "\n".join(["```chart", "type: line", "title: " + ("Global GMAI, last 30 days" if en else "글로벌 GMAI, 최근 30일"),
                      "unit: " + ("points" if en else "점"), "ref: 50 " + ("average" if en else "보통"),
                      *(f"{d} | {v}" for d, v in trend), "note: " + ("Source: our GMAI calculation" if en else "자료: 자체 계산한 GMAI"), "```"])
    rows = [(e if en else k, day["regions"][r]["counts"]) for r, k, e in REGIONS if r in day["regions"]]
    stack = "\n".join(["```chart", "type: stack", "title: " + ("Mood of the items collected, by region" if en else "권역별로 모은 자료의 긍정·중립·부정"),
                       "unit: " + ("items" if en else "건"), "series: " + ("Positive | Neutral | Negative" if en else "긍정 | 중립 | 부정"),
                       *(f"{n} | {c['pos']} | {c['neu']} | {c['neg']}" for n, c in rows), "note: " + ("Source: items collected for the GMAI" if en else "자료: GMAI 계산에 쓴 수집 자료"), "```"])
    return [line, stack]


def add_index_charts(text, date):
    if BLOCK.search(text):
        return text
    halves = text.split(MARK)
    for i, h in enumerate(halves):
        for sec, chart in zip((1, 2), index_charts(date, en=i == 1)):  # at the end of sections 1 and 2
            h = re.sub(rf"(^## {sec}\. .*?\n)(?=^## )", lambda m: m.group(1).rstrip("\n") + "\n\n" + chart + "\n\n", h, count=1, flags=re.M | re.S)
        halves[i] = h
    return MARK.join(halves)


def selftest():
    good = "```chart\ntype: bar\ntitle: t\nunit: %\nA | -3.5\n*B | 2\nC | 1,200\nnote: x [1]\n```\n"
    ko, en = f"a\n{good}[1] p\n", f"b\n{good}[1] p\n"
    assert clean(ko + MARK + en) == ko + MARK + en
    assert "chart" not in clean(ko + MARK + en.replace("| 2", "| 3"))           # KO/EN mismatch
    assert "chart" not in clean(ko.replace("| 2", "| 약 2"))                     # not a number
    assert "chart" not in clean(ko.replace("[1] p", "[2] p"))                   # unresolved source
    assert "chart" not in clean(ko.replace("C | 1,200\n", ""))                  # too few rows
    print("selftest OK")


def main():
    for p in sorted((ROOT / "data/reports").glob("*/*.md")):
        text = p.read_text(encoding="utf-8")
        new, date = text, p.name[:10]
        if p.name.endswith("-index-interpretation.md") and date >= START and (ROOT / "data/index" / f"{date}.json").exists():
            new = add_index_charts(new, date)
        if "```chart" in new:
            new = clean(new, p.name)
        if new != text:
            p.write_text(new, encoding="utf-8")
            print(f"{p.relative_to(ROOT)}: charts updated")


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()

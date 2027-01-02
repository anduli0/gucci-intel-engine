#!/usr/bin/env python
"""Charts inside reports: check the analysts' ```chart blocks, draw the index ones from data.

Format and when-to-use rules: .claude/style/charts.md. Rendered by app/ui/index.html (chartHtml).
1. A malformed chart, or a Korean/English pair whose numbers differ, is REMOVED, so a bad
   chart never reaches the site and never stops a publish.
2. Charts drawn straight from our data (no LLM):
   index interpretation: 30-day global GMAI line, positive/neutral/negative count per region;
   business review: what the day's Gucci items were about; weekly review: both lines of that, for the week.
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
KEY = re.compile(r"^(type|title|unit|series|ref|read|note):\s*(.*)$")
NUM = re.compile(r"^[+-]?\d[\d,]*(\.\d+)?$")
ROWS = {"bar": (3, 10), "line": (4, 60), "stack": (2, 8)}
START = "2027-01-03"   # earlier reports keep the charts of their own day (older scoring method)  # reports from this date get the automatic charts
OWN = ("자료: 자체 집계", "Source: our own count")  # note of the topic chart; analysts never use it
# signal_tags are free words, so they are grouped by pattern. An item counts once per topic.
TOPICS = [("경영진 발언", "Executives' remarks", r"remark|insult|apolog|leak|executive|leadership|^ceo"),
          ("가격과 값어치", "Price and value", r"(?<!share_)(?<!stock_)pric|value|discount|markup"),
          ("품질", "Quality", r"quality|craft|durab"),
          ("실적과 주가", "Results and shares", r"earning|share_price|stock|sales|revenue|downgrade"),
          ("재고 처분과 환경", "Unsold stock, environment", r"sustainab|unsold|waste|destr|discard|environment"),
          ("법과 규제", "Law and regulation", r"regulat|legal|lawsuit|antitrust|court|privacy|data_breach"),
          ("앰버서더와 행사", "Ambassadors and events", r"activation|ambassador|celebrit|sponsor|^f1|partnership|campaign|fandom"),
          ("디자인과 컬렉션", "Design and collections", r"design|creative|collection|runway|aesthetic|debut")]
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
    if "GMAI" not in meta.get("note", "") and not meta.get("note", "").startswith(OWN) and (
            not cited or any(not re.search(rf"^\[{n}\] ", half, re.M) for n in cited)):
        return "note has no [n] that resolves in the sources"
    return None


def numbers(block):
    return [r[1:] for r in parse(block)[1]]


def joined(half, m):
    """True when prose stands right before the chart and right after it."""
    prose = lambda ln: bool(ln) and not ln.startswith(("#", "!", "|", "`", "<"))
    before, after = half[:m.start()].rstrip().split("\n")[-1], half[m.end():].lstrip().split("\n")[0]
    return prose(before) and (prose(after) or "read" in parse(m.group(1))[0])


def clean(text, name=""):
    halves = text.split(MARK)
    blocks = [BLOCK.findall(h) for h in halves]
    if any(not joined(h, m) for h in halves for m in BLOCK.finditer(h)):
        print(f"WARN {name}: a chart is not tied into the text (a paragraph right before and right after it)")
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


def ga(word):
    """Korean subject particle."""
    return word + ("이" if (ord(word[-1]) - 0xAC00) % 28 else "가")


def block(*lines):
    return "\n".join(["```chart", *lines, "```"])


def gmai_line(date, en):
    since = (dt.date.fromisoformat(date) - dt.timedelta(days=29)).isoformat()
    with open(ROOT / "data/index/gmai_timeseries.csv", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["region"] == "GLOBAL" and since <= r["date"] <= date]
    trend, err = [(r["date"], r["GMAI"]) for r in rows], float(rows[-1]["margin"])
    vals = [(float(v), d) for d, v in trend]
    (hi, hd), (lo, ld), now, gap = max(vals), min(vals), vals[-1][0], vals[-1][0] - vals[0][0]
    below = sum(v < 50 for v, _ in vals)
    day = lambda d: f"{int(d[5:7])}월 {int(d[8:])}일"
    read = (f"The score that day was {now:.2f}, {abs(gap):.2f} points {'above' if gap >= 0 else 'below'} the start of the period. "
            f"The high was {hi:.2f} ({hd[5:]}) and the low {lo:.2f} ({ld[5:]}). It was under the average of 50 on {'every day shown' if below == len(vals) else f'{below} of {len(vals)} days'}. "
            f"The daily error is about ±{err:.1f} points, so smaller moves mean little." if en else
            f"이날 점수는 {now:.2f}점으로 기간 첫날보다 {abs(gap):.2f}점 {'높다' if gap >= 0 else '낮다'}. 가장 높았던 날은 {day(hd)}({hi:.2f}점), "
            f"가장 낮았던 날은 {day(ld)}({lo:.2f}점)이다. {f'{len(vals)}일 내내' if below == len(vals) else f'{len(vals)}일 가운데 {below}일은'} 보통 수준인 50점을 밑돌았다. "
            f"하루 점수의 오차가 ±{err:.1f}점쯤이므로 그보다 작은 움직임은 의미를 두기 어렵다.")
    return block("type: line", "title: " + ("Global GMAI, last 30 days" if en else "글로벌 GMAI, 최근 30일"),
                 "unit: " + ("points" if en else "점"), "ref: 50 " + ("average" if en else "보통"),
                 *(f"{d} | {v}" for d, v in trend), "read: " + read, "note: " + ("Source: our GMAI calculation" if en else "자료: 자체 계산한 GMAI"))


def mood_stack(date, en):
    day = json.loads((ROOT / "data/index" / f"{date}.json").read_text(encoding="utf-8"))
    rows = [(e if en else k, day["regions"][r]["counts"]) for r, k, e in REGIONS if r in day["regions"]]
    share = sorted((c["neg"] / (sum(c.values()) or 1) * 100, n) for n, c in rows)
    (least, ln), (most, mn), pos = share[0], share[-1], sum(c["pos"] for _, c in rows)
    read = (f"Negative items make up the largest share in {mn} ({most:.0f}%) and the smallest in {ln} ({least:.0f}%). "
            f"There are {pos} positive items across all regions. A region with few items can swing a lot from day to day." if en else
            f"부정 비율은 {ga(mn)} {most:.0f}%로 가장 높고 {ga(ln)} {least:.0f}%로 가장 낮다. 긍정 자료는 모든 권역을 합쳐 {pos}건이다. "
            "모은 자료가 적은 권역은 하루 사이에도 비율이 크게 바뀔 수 있다.")
    return block("type: stack", "title: " + ("Mood of the items collected, by region" if en else "권역별로 모은 자료의 긍정·중립·부정"),
                 "unit: " + ("items" if en else "건"), "series: " + ("Positive | Neutral | Negative" if en else "긍정 | 중립 | 부정"),
                 *(f"{n} | {c['pos']} | {c['neu']} | {c['neg']}" for n, c in rows), "read: " + read, "note: " + ("Source: items collected for the GMAI" if en else "자료: GMAI 계산에 쓴 수집 자료"))


def topic_bar(date, en):
    """What the day's Gucci items were about; None when fewer than 3 topics have 3+ items."""
    items = [x for f in sorted((ROOT / "data/sentiment" / date).glob("*.json")) for x in json.loads(f.read_text(encoding="utf-8"))]
    hits = [{ko for ko, _, pat in TOPICS if any(re.search(pat, t) for t in x.get("signal_tags") or [])} for x in items]
    sorted_out = sum(map(bool, hits))
    rows = [(n, eng if en else ko) for ko, eng, _ in TOPICS if (n := sum(ko in h for h in hits)) >= 3]
    if len(rows) < 3:
        return None
    rows.sort(key=lambda r: -r[0])
    (a, an), (b, bn), (c, cn) = rows[:3]
    read = (f"The topic that came up most was '{an}': {a} items, or {a / sorted_out * 100:.0f}% of those with a clear topic. '{bn}' ({b}) and '{cn}' ({c}) follow. "
            "It shows how much a topic was discussed, not whether the talk was good or bad." if en else
            f"'{an}' 얘기가 {a}건으로 가장 많았다. 주제가 뚜렷한 자료의 {a / sorted_out * 100:.0f}%다. 그다음은 '{bn}' {b}건, '{cn}' {c}건이다. "
            "얼마나 많이 얘기됐는지를 보여 줄 뿐, 좋은 얘기인지 나쁜 얘기인지는 나타내지 않는다.")
    return block("type: bar", "title: " + ("What the Gucci items were about" if en else "구찌가 어떤 주제로 얘기됐나"), "unit: " + ("items" if en else "건"),
                 *(f"{name} | {n}" for n, name in rows), "read: " + read,
                 "note: " + (f"{OWN[1]} of the day's items with a clear topic ({sorted_out} of {len(items)}); one item can fall under several" if en
                             else f"{OWN[0]}, 이날 자료 {len(items)}건 중 주제가 뚜렷한 {sorted_out}건 기준. 한 건이 여러 주제에 들어갈 수 있다"))


# report file suffix -> (section number, chart) pairs. The writer gets them from offer() and works them into the
# text; place() is only the fallback for a chart the writer left out.
AUTO = {"-index-interpretation.md": [(1, gmai_line), (2, mood_stack)],
        "-gucci-business-review.md": [(1, topic_bar)],
        "-weekly-review.md": [(3, gmai_line)]}


def drop_read(chart):
    return re.sub(r"^read: .*\n", "", chart, flags=re.M)


def offer(date):
    """Write the day's automatic charts for the writers, before they draft."""
    out = [f"# Automatic charts for {date}", "Copy a block into the draft at the point of the argument it supports (rules: .claude/style/charts.md)."]
    for name, sec, make in (("index-interpretation, and section 3 of the Friday weekly review", 1, gmai_line),
                            ("index-interpretation", 2, mood_stack), ("gucci-business-review", 1, topic_bar)):
        for en in (False, True):
            chart = make(date, en)
            if chart:
                out.append(f"## {name}, section {sec}, {'English' if en else 'Korean'}\n\n{drop_read(chart)}")
    p = ROOT / "data/analysis" / f"{date}-auto-charts.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n\n".join(out) + "\n", encoding="utf-8")
    print(p.relative_to(ROOT))


def place(h, sec, chart):
    """Refresh the chart where the writer put it; if it is missing, add it after the section's opening text."""
    same = lambda m: chart.splitlines()[2] in m.group(0) or numbers(m.group(1)) == numbers(chart)
    old = next((m for m in BLOCK.finditer(h) if same(m)), None)
    if old:
        read = parse(old.group(1))[0].get("read")
        if not read:
            chart = drop_read(chart)
        elif numbers(old.group(1)) == numbers(chart):
            chart = re.sub(r"^read: .*$", lambda m: "read: " + read, chart, flags=re.M)
        return h[:old.start()] + chart + "\n" + h[old.end():]
    return re.sub(rf"(^## {sec}\. .*?\n)(?=!\[|## )", lambda m: m.group(1).rstrip("\n") + "\n\n" + chart + "\n\n", h, count=1, flags=re.M | re.S)


def add_auto(text, name):
    date = name[:10]
    halves = text.split(MARK)
    for i, h in enumerate(halves):
        for sec, make in next((v for k, v in AUTO.items() if name.endswith(k)), []):
            chart = make(date, i == 1)
            if chart:
                h = place(h, sec, chart)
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
    auto = block("type: bar", "title: new", "unit: %", "A | -3.5", "B | 2", "C | 1,200", "read: generated", "note: GMAI")
    h = f"## 1. s\nlead\n\n{good}\nso what\n\n## 2. t\n"
    assert place(h, 1, auto) == h.replace(good, drop_read(auto) + "\n")          # stays where the writer put it
    assert joined(h, BLOCK.search(h)) and not joined(h.replace("so what\n\n", ""), BLOCK.search(h.replace("so what\n\n", "")))
    assert place("## 1. s\nlead\n\n![p](u)\n## 2. t\n", 1, auto).index("generated") < 200
    print("selftest OK")


def main():
    for p in sorted((ROOT / "data/reports").glob("*/*.md")):
        text = p.read_text(encoding="utf-8")
        new = text
        if p.name[:10] >= START and (ROOT / "data/index" / f"{p.name[:10]}.json").exists():
            new = add_auto(new, p.name)
        if "```chart" in new:
            new = clean(new, p.name)
        if new != text:
            p.write_text(new, encoding="utf-8")
            print(f"{p.relative_to(ROOT)}: charts updated")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    elif "--offer" in sys.argv:
        offer(sys.argv[sys.argv.index("--offer") + 1])
    else:
        main()

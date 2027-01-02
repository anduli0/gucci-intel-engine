#!/usr/bin/env python
"""Daily-brief length gate (binding since 2026-10-31; tightened 2026-11-03 — a 3-minute read).

Usage: python scripts/report_len.py data/reports/daily/<DATE>-<kind>.md [...]
Exit 0 = every file within budget, 1 = at least one over.

The reading text is what is measured: from the title down to (not including)
`## 주석` / `## 출처` / `## 부록` in the Korean half and `## Notes` / `## Sources` /
`## Appendix` in the English half. Sources and the appendix are unlimited by design —
they are reference, not reading. Notes have their own small cap, in every report kind.
"""
import re
import sys

MARK = "<!-- ===== ENGLISH EDITION ===== -->"
KO_STOP = re.compile(r"^## (주석|출처|부록)", re.M)
EN_STOP = re.compile(r"^## (Notes|Sources|Appendix)", re.M)
# Korean reading text in characters (spaces included), English in words.
BUDGET = {
    "gucci-business-review": (1200, 230),
    "index-interpretation": (1200, 230),
    "luxury-brief": (1300, 250),
}
PER_CHART = (130, 40)   # extra room for the sentences that tie a chart into the text


# (KO characters, EN words, lines) for 주석 / Notes: daily kinds, then every other report.
NOTES_DAILY, NOTES_OTHER = (250, 70, 4), (450, 120, 6)


def notes(text):
    """(KO characters, EN words, most lines) of the notes sections."""
    ko, en = (re.search(rf"^## {h}[^\n]*\n(.*?)(?=^## |<!-- =|\Z)", text, re.M | re.S) for h in ("주석", "Notes"))
    ko, en = (re.sub(r"\[\d+\]", "", m.group(1)).strip() if m else "" for m in (ko, en))
    return len(ko), len(en.split()), max(sum(bool(x.strip()) for x in s.split("\n")) for s in (ko, en))


def body(text, stop):
    m = stop.search(text)
    return text[: m.start()] if m else text


def measure(path):
    t = open(path, encoding="utf-8").read()
    ko, en = (t.split(MARK) + [""])[:2]
    # photos and charts are layout, not reading text
    nofig = lambda s: re.sub(r"^```chart\n.*?^```\n?|^!\[[^\n]*\n?", "", s, flags=re.M | re.S)
    ko_b = re.sub(r"\[\d+\]", "", nofig(body(ko, KO_STOP)))
    en_b = re.sub(r"\[\d+\]", "", nofig(body(en, EN_STOP)))
    return len(ko_b.strip()), len(en_b.split())


def main():
    bad = 0
    for path in sys.argv[1:]:
        kind = next((k for k in BUDGET if k in path.replace("\\", "/")), None)
        ko_n, en_n = measure(path)
        cap, got = NOTES_DAILY if kind else NOTES_OTHER, notes(open(path, encoding="utf-8").read())
        if any(g > c for g, c in zip(got, cap)):
            bad += 1
            print(f"{path}: 주석/Notes KO {got[0]}/{cap[0]} chars, EN {got[1]}/{cap[1]} words, {got[2]}/{cap[2]} lines -> OVER (cut, do not move)")
        if not kind:
            print(f"{path}: KO {ko_n} chars / EN {en_n} words (no budget for this kind)")
            continue
        charts = len(re.findall(r"^```chart", open(path, encoding="utf-8").read().split(MARK)[0], re.M))
        ko_max, en_max = (b + c * charts for b, c in zip(BUDGET[kind], PER_CHART))
        ok = ko_n <= ko_max and en_n <= en_max
        bad += not ok
        print(f"{path}: KO {ko_n}/{ko_max} chars, EN {en_n}/{en_max} words -> {'OK' if ok else 'OVER'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

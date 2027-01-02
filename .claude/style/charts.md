# 도표 (charts) — binding since 2027-01-02

The reader asked for figures they can SEE, where seeing is easier than reading. A chart replaces a
sentence full of numbers; it is not decoration. On 2027-01-03 the reader asked for MORE of them: look
for chart data actively in every report, and use a chart whenever the numbers below exist.

## Look for the numbers first (binding)
Before drafting, go through the day's files and the cited sources and list every set of 3+ comparable
numbers. Good places: growth by division or region in one company's results; one company's last 4+
quarters or years; the same product's price in several countries or over several price rises; a ranking or
index with scores; export, tourist or card-spending statistics by month or year; share-price moves of
several houses over the same period in one article; survey answers. An older number (up to 12 months) is
fine when it is dated in the note and explains today's point. An agent with web tools opens the original
release when the article quotes only one number of a series.

Aim: luxury brief at least 1; weekly, special, CD dossier at least 2, spread over different sections.
The aim never lowers the bar below. When a report ends up with fewer, the writer names in its hand-off
summary the closest set it found and why it failed.

## Draw a chart only when ALL of these hold
1. At least 3 values (a line: at least 4 points).
2. Same unit, same period, same definition, same kind of source. Different bases are NOT comparable:
   a department-store figure and an all-card figure, a company result and a broker forecast, a Gucci
   figure and a Kering-group figure never share one chart.
3. Every number is in a cited source (or data/index). No estimates of your own, no interpolation,
   no "약", no ranges.
4. The comparison supports what that section says.

How many: daily at most 2; weekly, special, weekly review, CD dossier at most 6; event flash at most 2;
at most 2 in one section.
A chart and a table never show the same numbers.

## Tie the chart into the text (binding since 2027-01-03)
The reader rejected charts that merely sit between paragraphs: the text must lead into the chart and go on
from it, so that the section would lose a step without it. Every chart has
1. a paragraph right BEFORE it whose last sentence raises the question the chart answers;
2. a paragraph right AFTER it that starts from what the chart shows (its one or two telling numbers, in plain
   words) and carries the argument on to the next fact, cause or consequence. This is the explanation of the
   chart; there is no separate caption text.
Put the chart at the point of the argument where the reader needs it, splitting a paragraph there if needed. Never
put it at the end of a section, right after a table or heading, or next to a photo. Do not write "아래 그래프는",
"the chart below shows" or list all its numbers. A limit the reader must know goes in the note, or in one clause.

The link must be concrete: a person, event or fact already in the paragraph before, which the chart then measures.
"Let us look at the topics" is not a link; "how far his words have spread" is, when the paragraph is about his words.

Example. Before: "비판이 네 권역에서 모두 우세하다 — 그 중심에는 루카 데 메오 케링 CEO의 발언이 있다. 약 40년 된 고객은
데 메오가 CEO로 있는 동안 구찌를 사지 않겠다고 했고[2], ... 경영진의 말이 얼마나 크게 번졌는지는 이날 모은 자료를
주제별로 세어 보면 드러난다." [chart] After: "경영진 발언을 다룬 자료가 90건으로, 주제가 뚜렷한 자료의 60%다. ...
비판이 말에만 머문 것도 아니다. 북미와 유럽에서는 ... [4]."

Charts do not count toward the daily length cap, and each one adds room for the sentences around it (report_len.py).

## Format (one block per chart)

```chart
type: bar
title: 한국 카드결제 추정, 낙폭은 샤넬이 가장 작았다
unit: %
*루이 비통 | -37.9
에르메스 | -29.9
샤넬 | -10.9
note: 한경에이셀 추정, 전년 대비. 회사 발표가 아니다 [4]
```

- `type`: `bar` compares 3–10 items (largest first, or natural order such as months). `line` shows one
  series over time, 4–60 points, dates as YYYY-MM-DD when daily. `stack` is reserved for scripts/charts.py.
- `title`: what the chart shows, one line. `unit`: one unit for every row (`%`, `유로`, `억 달러`).
- rows: `name | number`. Plain numbers only (sign, comma, decimal point are fine; unit goes in `unit`).
- `*` before a name highlights that row and greys the rest. Use it for the one item the section is about.
- `ref: 50 보통` (line only, optional) draws a labelled reference line.
- `read`: written only by scripts/charts.py, when a writer left an automatic chart out. Writers never use it.
- `note`: basis and limits in one short sentence, with the source marker [n].
- English edition: the same chart in the same place, text translated, numbers identical.

## Automatic charts
`python scripts/charts.py --offer DATE` writes data/analysis/{DATE}-auto-charts.md before the reports are drafted:
the 30-day GMAI line (index interpretation section 1; Friday weekly review section 3), the mood by region (index
interpretation section 2) and "구찌가 어떤 주제로 얘기됐나" (business review section 1), each in Korean and English.
The writer copies the block unchanged to the right point and writes the text around it, as above; the English edition
uses the English block. These counts come from our own data and need no [n]. Notes that begin "자료: 자체 집계" /
"Source: our own count" are reserved for them.

`python scripts/charts.py` runs at the end of every pipeline. It removes a chart that breaks the format or whose Korean
and English numbers differ, refreshes the automatic charts where they stand, and adds one only if the writer left it
out, which reads worse.

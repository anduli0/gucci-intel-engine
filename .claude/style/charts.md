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
Put it right after the paragraph it supports, and do not repeat its numbers one by one in the prose:
the paragraph makes the point, and the chart's own `read` line explains the chart. A chart and a table never show the same numbers.
Charts do not count toward the daily length cap.

## Format (one block per chart)

```chart
type: bar
title: 한국 카드결제 추정, 낙폭은 샤넬이 가장 작았다
unit: %
*루이 비통 | -37.9
에르메스 | -29.9
샤넬 | -10.9
read: 세 브랜드가 모두 줄었지만 루이 비통은 샤넬의 세 배 넘게 줄었다. 값이 더 비싼 샤넬이 덜 줄었으므로, 비싼 브랜드부터 흔들린다고 보기는 어렵다.
note: 한경에이셀 추정, 전년 대비. 회사 발표가 아니다 [4]
```

- `type`: `bar` compares 3–10 items (largest first, or natural order such as months). `line` shows one
  series over time, 4–60 points, dates as YYYY-MM-DD when daily. `stack` is reserved for scripts/charts.py.
- `title`: what the chart shows, one line. `unit`: one unit for every row (`%`, `유로`, `억 달러`).
- rows: `name | number`. Plain numbers only (sign, comma, decimal point are fine; unit goes in `unit`).
- `*` before a name highlights that row and greys the rest. Use it for the one item the section is about.
- `ref: 50 보통` (line only, optional) draws a labelled reference line.
- `read` (required): 1–3 plain sentences under the chart that tell the reader what to see and what it means
  for the point of the section. Everyday words, no new figure that is not in the chart or the sources, no
  claim the chart does not support. Korean and English both.
- `note`: basis and limits in one short sentence, with the source marker [n].
- English edition: the same chart in the same place, text translated, numbers identical.

`python scripts/charts.py` runs in every pipeline. It removes a chart that breaks the format or whose
Korean and English numbers differ, and adds the automatic charts: two in the index-interpretation report
(the index-interpreter never writes charts itself), "구찌가 어떤 주제로 얘기됐나" in the business review
(section 1) and the 30-day GMAI line in the Friday weekly review (section 3). Never write those yourself.
Notes that begin "자료: 자체 집계" / "Source: our own count" are reserved for them.

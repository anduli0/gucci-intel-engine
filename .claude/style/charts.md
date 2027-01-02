# 도표 (charts) — binding since 2027-01-02

The reader asked for figures they can SEE, where seeing is easier than reading. A chart replaces a
sentence full of numbers; it is not decoration. Never force one.

## Draw a chart only when ALL of these hold
1. At least 3 values (a line: at least 4 points).
2. Same unit, same period, same definition, same kind of source. Different bases are NOT comparable:
   a department-store figure and an all-card figure, a company result and a broker forecast, a Gucci
   figure and a Kering-group figure never share one chart.
3. Every number is in a cited source (or data/index). No estimates of your own, no interpolation,
   no "약", no ranges.
4. The comparison is the point of that section.

If nothing qualifies, write no chart. That is a normal day.

How many: daily at most 1; weekly, special, weekly review, CD dossier at most 4; event flash at most 1.
Put it right after the paragraph it supports, and do not repeat its numbers one by one in the prose:
the paragraph says what the chart means. A chart and a table never show the same numbers.
Charts do not count toward the daily length cap.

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
- `note`: basis and limits in one short sentence, with the source marker [n].
- English edition: the same chart in the same place, text translated, numbers identical.

`python scripts/charts.py` runs in every pipeline. It removes a chart that breaks the format or whose
Korean and English numbers differ, and adds the two standard charts to the index-interpretation report
(the index-interpreter never writes charts itself).

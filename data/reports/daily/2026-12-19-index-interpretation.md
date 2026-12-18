# 늘어난 것은 언급, 나아지지 않은 것은 평판 — 글로벌 45.35(+9.14), 동남아 +32.67은 1건의 착시

2026-12-19 / 일간 / GUCCI INTELLIGENCE

자동 경보 1건(글로벌 변화 +9.14, 기준 7점) — /event-response 검토를 권고한다.

## 핵심 요약

점수를 올린 것은 언급량이지 평판이 아니다 — 글로벌 45.35점(50이 보통)은 9.14점 올라 중립 하단에 들었지만 그중 6.97점이 화제에서 나왔다. 즉 더 많이 이야기됐을 뿐 더 좋게 이야기된 것은 아니다. 다만 표본이 동북아 3건·동남아 1건·북미 14건·유럽 5건뿐이라 권역 숫자는 방향만 참고해야 한다.

## 1. 오늘의 숫자

동북아·북미는 중립 하한(45점)을 겨우 넘었고 유럽은 주의다 — 네 권역 화제가 모두 0.92~0.95(0.5가 평소)였다.

| 권역 | 점수 | 변화 | 구간 | 건수 |
|---|---|---|---|---|
| 글로벌 | 45.35 | +9.14 | 중립 | 23 |
| 동북아 | 45.83 | -0.60 | 중립 | 3 |
| 동남아 | 50.70 | +32.67 | 중립 | 1 |
| 북미 | 45.12 | +8.08 | 중립 | 14 |
| 유럽 | 42.66 | +12.19 | 주의 | 5 |

## 2. 왜 움직였나, 그리고 주의점

상승은 화제가 이끌었고 그 중심은 악재였다 — 해킹 그룹의 구찌 데이터 탈취 주장(미확인)과 럭셔리주 4년 최저 보도가 언급을 키웠을 개연성이 높다(가설)[1][2]. 북미에는 구찌만을 겨냥한 부정도 두 건 있었는데, 드 메오 CEO가 구찌 타운홀에서 직원을 질책했다는 FT 보도(제목만 확인, 미확인)[4]와 미국 가격 인하를 수요 약화로 읽은 분석(게시일이 오래돼 저가중)[5]이다. 슈프림 협업설 같은 중립 화제는 소수였고[3], 동남아 +32.67은 1건을 중립으로 매겨 감성이 0에서 0.5로 돌아온 착시이며, 북미 점유 2위는 경쟁사 4곳 집계 누락으로 부풀었다.

## 3. 내일 볼 것

내일의 기준은 화제가 식어도 중립이 남는가다 — 첫째, 글로벌 45점 유지, 둘째, 케링의 해킹 주장 확인 여부, 셋째, 실패한 점유 집계 11건 재실행 뒤의 북미 순위다. 미확인 해킹 주장에 이벤트 대응을 돌리면 과잉 대응이 될 수 있어, 확인된 뒤 돌리는 것이 합리적이라고 판단한다.

## 주석

1. GMAI(구찌 시장 매력도 지수) — 구찌가 한 권역에서 얼마나 좋게, 많이, 뜨겁게, 경쟁사 대비 자주 이야기되는지를 0~100점으로 매긴 성적표다. 50이 보통이고 높을수록 좋다. 감성 45%, 화제 20%, 참여 15%, 점유 20%를 합쳐 계산한다. 오늘 글로벌 45.35는 보통보다 조금 낮고, 중립 구간의 바닥(45)에서 0.35점 위다.
2. 글로벌 점수 — 네 권역 점수를 동북아 0.35, 유럽 0.28, 북미 0.25, 동남아 0.12의 비중으로 섞은 값이다. 그래서 동남아의 +32.67은 글로벌에 작게, 동북아의 작은 움직임은 크게 반영된다.
3. 구간(band) — 75~100 강한 매력, 60~74 우호, 45~59 중립, 30~44 주의, 0~29 경고다. 오늘 글로벌·북미는 주의에서 중립으로, 동남아는 경고에서 중립으로 올라섰고, 동북아는 중립, 유럽은 주의를 유지했다. 글로벌이 중립에 든 것은 2026년 9월 28일 이후 처음이다(data/index/gmai_timeseries.csv). 다만 10월 31일 점유 기준이 바뀌어 그 이전 점수 수준과의 비교는 근사치로만 읽어야 한다.
4. 전일 대비 변화(Δ, 변화 폭) — 직전 계산일(12월 18일) 대비 점수 변화다. 하루 간격이라 이틀치 변화가 하루치처럼 보이는 착시는 없고, 오늘 계산 방식의 변경도 없다. 다만 표본이 작은 권역은 하루 10~30점 출렁임이 흔하다. 동남아는 이번 주 -28.00, +23.39, -23.32, -0.70, +32.67을 오갔다.
5. 변화 기여(delta_attrib) — 변화 폭을 재료별로 나눈 값이다(compute_gmai.py 산출). 글로벌 +9.14는 감성 +2.22, 화제 +6.97, 참여 -0.33, 점유 +0.29다. 동북아 -0.60은 감성 -3.53, 화제 +2.64, 참여 -0.16, 점유 +0.46이다. 동남아 +32.67은 감성 +22.50, 화제 +9.94, 참여 +0.26, 점유 -0.04다. 북미 +8.08은 감성 -2.88, 화제 +10.96, 참여 -0.50, 점유 +0.50이다. 유럽 +12.19는 감성 +5.27, 화제 +7.54, 참여 -0.64, 점유 +0.02다. 즉 북미와 동북아는 감성이 나빠졌는데도 화제가 점수를 끌어올렸다.
6. 글로벌 감성 +2.22의 구성(본 분석의 단순 산술, 스크립트 산출값 아님) — 권역 감성 기여에 권역 비중을 곱하면 동남아 약 +2.7, 유럽 약 +1.5, 동북아 약 -1.2, 북미 약 -0.7이다. 즉 글로벌 감성 개선분은 사실상 동남아의 1건 판정에서 나왔고, 이를 빼면 글로벌 감성은 소폭 악화다.
7. NSS(순감성 점수, net sentiment score) — 기사·게시물의 좋고 나쁨을 신뢰도·최신성으로 가중 평균한 값으로, -1(전부 부정)~+1(전부 긍정), 0이 중립이다. 동북아 -0.1956(3건), 동남아 0.0(1건), 북미 -0.231(14건), 유럽 -0.3561(5건)로 네 권역 모두 중립이거나 부정 쪽이다.
8. 감성 재료(Sentiment) — 사람들이 좋게 말하는가다. NSS를 0~1로 옮긴 값이고 0.5가 보통이다. 동북아 0.4022(3건, 유효 2.8), 동남아 0.5(1건, 유효 1.0), 북미 0.3845(14건, 유효 9.0), 유럽 0.3219(5건, 유효 4.8)다. 글로벌 가중 감성은 0.387로 보통보다 낮다. 긍정 기사는 23건 중 1건(북미의 리세일 판매사 블로그, 홍보성 출처)뿐이다[6].
9. 북미 부정 4건의 구성 — 북미 14건 중 부정은 4건이다. 해킹 주장, 업종 약세·케링 목표가 하향, FT의 구찌 타운홀 보도, 가격 인하를 수요 약화로 읽은 분석이다(data/sentiment/2026-12-19/NA.json)[1][2][4][5]. 북미 부정 요인 순위에서는 미확인 태그(-3.75) 다음이 내부 갈등(internal_turmoil, -2.3)으로, FT 보도가 두 번째로 큰 부정 요인이다(data/index/2026-12-19.json drivers). 다만 FT 보도는 유료 기사의 제목만 확인됐고, 가격 인하 분석은 게시일이 11월로 추정돼 최신성 가중이 낮다.
10. 화제 재료(Buzz) — 뉴스·SNS·커뮤니티를 합쳐 얼마나 많이 이야기되는가다. 건수만 세며 좋아요·공유는 쓰지 않는다. 지난 30일 평소 양과 비교해 0~1로 나타내고 0.5가 평소 수준이다. 30일 기준선이 모두 쌓여 있어 측정값이다(v2.4 영향력 가중, 광역 스캔 동북아 712건·동남아 425건·북미 691건·유럽 813건 포함). 동북아 0.9215, 동남아 0.9321, 북미 0.9172, 유럽 0.9515로 네 권역 모두 30일 중 최상단이다. 화제는 말의 좋고 나쁨을 따지지 않으므로, 악재로 언급이 늘어도 점수가 오른다.
11. 참여 재료(Engagement) — 게시물 한 건당 반응이 얼마나 뜨거운가다. 좋아요·댓글·공유처럼 보고된 반응 수치만 쓰며 건수는 쓰지 않는다. 즉 화제는 '양', 참여는 '강도'이고 두 재료는 같은 수치를 나눠 쓰지 않는다. 오늘은 유튜브 검색·블루스카이·마스토돈·레딧의 외부 게시물로 측정했고(v2.3), 0.5는 해당 플랫폼의 평범한 반응이다. 동북아 0.5042(유효 66.9건), 동남아 0.5296(유효 33.0건), 북미 0.4933(유효 146.1건), 유럽 0.5151(유효 136.9건)로 네 권역 모두 평범하다. 구찌 자체 유튜브 반응(0.5643)은 참고용이며 지수에 넣지 않는다. 인스타그램 반응 지표는 오늘 파일에 없다.
12. 점유 재료(SOV, share of voice) — 구찌와 경쟁 브랜드 18곳, 모두 19개 브랜드의 최근 7일 기사 가운데 구찌의 몫이다. 같은 검색식으로 대칭 수집하고 소표본 보정을 거친다. 19개 브랜드가 똑같이 나눠 가지면 19분의 1이 기준이다. 오늘 동북아 0.0871, 동남아 0.0806, 북미 0.1035, 유럽 0.0711로 네 권역 모두 기준보다 높다. 2026년 10월 31일 경쟁사가 8곳에서 18곳으로 늘면서 기준이 9분의 1에서 19분의 1로 바뀌었으므로, 그날의 점유 하락은 시장 변화가 아니다. 그래서 날짜 간 비교는 순위로 한다. 오늘 구찌 순위는 동북아 4위, 동남아 4위, 북미 2위, 유럽 5위이고, 어제는 6위·3위·2위·6위였다(data/sov/2026-12-19.json, data/sov/2026-12-18.json 기사 수 기준).
13. 점유 집계의 결함 — 오늘 점유 검색 160회 중 11회가 접속 제한(HTTP 429)으로 실패했다. 북미는 단일 에디션이라 디올·셀린·펜디·아르마니가 0건으로 잡혔고, 감사 메모도 이 때문에 북미 2위가 부풀려졌다고 적고 있다(data/sov/2026-12-19.json audit_notes). 즉 실패한 것은 경쟁사 집계이므로, 북미 점유 0.1035는 실제보다 높게 나온 값이다. 같은 이유로 동북아·동남아·유럽의 구찌 순위도 실제보다 높을 수 있다. 다만 점유는 지수의 20%이고 오늘 점유의 변화 기여는 글로벌 +0.29로 작다.
14. 기사 수와 유효 표본(eff_n) — 기사 수는 감성을 매긴 기사·게시물 수이고, 유효 표본은 신뢰도·최신성 가중 뒤 실제로 결과를 떠받치는 건수다. 동북아 3건/유효 2.8, 동남아 1건/유효 1.0, 북미 14건/유효 9.0, 유럽 5건/유효 4.8이다. 유효 표본이 3 미만이면 근거 부족으로 표시하며, 오늘은 동북아와 동남아가 해당한다. 동북아 수집기는 네이버 카페·디시·X·인스타그램·웨이보·샤오홍슈 등 11곳을 확인했지만 새 글을 찾지 못했다.
15. 권역 격차 — 네 권역 모두 화제가 18.3~19.0점으로 비슷하게 점수를 받쳤으므로, 권역 간 격차는 거의 전부 감성, 곧 표본에 부정 기사가 몇 건 들어갔느냐에서 나왔다(data/index/2026-12-19.json contrib). 동남아가 유럽보다 약 8점 높은 것도 유럽 5건 중 2건이 해킹 주장·업종 약세 기사였고[1][2], 동남아 1건은 중립이었기 때문이다.
16. 경보(§3.5 트리거)와 원인 — 글로벌 변화 폭 7점 이상, 한 권역의 하루 10점 이상 하락, 경고 구간 진입 중 하나라도 생기면 원인 분석과 이벤트 대응 권고가 의무다. 오늘은 글로벌 +9.14 한 건이고, 하락 경보와 경고 구간은 없다. 원인은 세 겹이다. 첫째, 네 권역 화제가 동시에 최상단으로 올라 글로벌에 +6.97을 더했다. 둘째, 동남아 1건의 중립 판정이 글로벌 감성을 끌어올렸다(주석 6). 셋째, 북미 점유는 집계 결함으로 소폭 과대다(주석 13). 즉 이 경보는 '좋아졌다'는 신호가 아니라 '구찌가 악재로 많이 언급됐다'는 신호에 가깝다.
17. 동남아 착시의 상세 — 동남아의 유일한 기사는 해킹 주장을 다룬 로이터 기사이며, 분류기는 확신도 0.45로 '중립'을 매겼다(data/sentiment/2026-12-19/SEA.json). 같은 기사를 동북아·북미·유럽 분류기는 모두 '부정'으로 매겼다. 어제는 다른 1건이 '부정'이어서 감성이 0이었다. 따라서 +32.67 가운데 감성 +22.50은 시장 변화가 아니라 1건의 판정 차이다.
18. 권역 간 독립성 — 해킹 주장 기사 1건이 네 권역 표본에 모두 들어갔고, 럭셔리주 4년 최저 기사도 세 권역에 들어갔다[1][2]. 즉 오늘 네 권역의 움직임은 서로 독립된 신호가 아니라 같은 뉴스 두세 건의 반복이다.
19. 화제 측정의 한계 — 네 권역 화제의 동시 급등 일부는 구찌 언급이 아니라 광역 스캔 범위의 변동일 수 있다(가설, 미확인; data/buzz/2026-12-19/EU.json).
20. 이벤트 대응 실행의 비용 — 경보를 만든 것은 주로 화제와 1건 판정이며, 그 밑의 사건(해킹 주장)은 아직 확인되지 않았다. 지금 /event-response를 돌리면 미확인 주장에 과잉 대응하는 결과가 될 위험이 있다. 그래서 권고는 유지하되, 케링의 확인이나 고객 데이터 유출 범위 보도가 나오는 시점에 실행하는 것이 합리적이라고 판단한다.

## 출처

[1] Reuters(SRN News 게재) — 해커 그룹 Emperador가 구찌·프라다·로로피아나·쿠치넬리 데이터 탈취를 주장, 케링 즉각 논평 없음, 당일 관련주 2.6~6.2% 하락(주장 미확인) — https://srnnews.com/italys-brunello-cucinelli-investigates-reports-of-hacker-attack/
[2] Reuters(Investing.com 게재) — 유럽 럭셔리주 4년 최저, 모건스탠리 목표가 하향 뒤 케링 3% 넘게 하락 — https://www.investing.com/news/stock-market-news/european-luxury-stocks-hit-fouryear-lows-as-2027-recovery-hopes-fade-5090109
[3] Hypebeast — 뉴욕에 나붙은 포스터로 슈프림·구찌 협업설 확산, 양측 미확인 — https://hypebeast.com/?post=6836887
[4] Financial Times — 케링 드 메오 CEO가 구찌 타운홀에서 직원을 질책했다는 기사 제목(2026-12-18, 유료 기사로 제목만 확인, 미확인). 수집 파일에 기사 단위 URL이 없어 도메인 주소만 적는다 — https://www.ft.com
[5] Retail Insider — 구찌의 선별 가격 인하(20~30%)가 수요 약화와 업계의 더 큰 문제를 드러낸다는 분석(게시일 11월 추정, 저가중) — https://retail-insider.com/retail-insider/2026/11/guccis-price-cuts-expose-a-bigger-problem-for-luxury-fashion/
[6] Fashionphile — 2026년 미국 구찌 가격 인하와 중고가 비교(리세일 판매사 자체 블로그, 게시일 추정) — https://www.fashionphile.com/blogs/academy/the-2026-u-s-gucci-price-drop

<!-- ===== ENGLISH EDITION ===== -->

# What Rose Was Mentions, Not Reputation — Global 45.35 (+9.14), and the SEA +32.67 Is a One-Article Illusion

2026-12-19 / Daily / GUCCI INTELLIGENCE

One automatic alert (global change +9.14, threshold 7 points) — we recommend reviewing it with /event-response.

## Key Summary

Buzz, not reputation, lifted the score — global 45.35 (50 is average) rose 9.14 points, 6.97 of it from Buzz. Gucci was talked about more, not better. Samples are thin (3, 1, 14 and 5 articles by region), so regional figures show direction only.

## 1. Today's Numbers

NEA and NA barely cleared Neutral's floor (45); EU is in Caution.

## 2. Why It Moved

Bad news drove the buzz — a hacking group's claim to have stolen Gucci data (unverified) and a four-year luxury-stock low probably lifted mentions (hypothesis)[1][2]. Two Gucci-specific negatives hit NA: an FT report of de Meo scolding staff (headline only, unverified)[4] and a price-cut analysis (old, low weight)[5]. SEA's +32.67 is one article rated Neutral, moving sentiment from 0 to 0.5.

## 3. Tomorrow

The test is whether Neutral holds as buzz cools and whether Kering confirms the claim. Event response now would risk overreacting to an unverified claim; we judge waiting for confirmation reasonable.

## Notes

1. GMAI (Gucci Market Attractiveness Index) — a 0-to-100 scorecard of how favorably, how much, how intensely and how often Gucci is discussed relative to competitors in a region. 50 is average and higher is better. It combines Sentiment 45%, Buzz 20%, Engagement 15% and Share of Voice 20%. Today's global 45.35 is slightly below average, 0.35 points above the floor (45) of the Neutral band.
2. Global score — the four regional scores blended with weights of NEA 0.35, EU 0.28, NA 0.25 and SEA 0.12. SEA's +32.67 therefore counts little in the global figure, while small moves in NEA count a lot.
3. Band — 75-100 Strong, 60-74 Favorable, 45-59 Neutral, 30-44 Caution, 0-29 Alert. Today global and NA moved from Caution to Neutral and SEA from Alert to Neutral, while NEA stayed Neutral and EU stayed Caution. Global entering Neutral is the first time since September 28, 2026 (data/index/gmai_timeseries.csv). That said, the share-of-voice basis changed on October 31, so comparisons with scores before that date should be read as approximate.
4. Change from the previous day (delta) — the score change versus the previous calculation day (December 18). With a one-day gap there is no illusion of two days of change looking like one, and there was no change in calculation method today. Still, 10 to 30 point daily swings are common in small-sample regions. SEA moved -28.00, +23.39, -23.32, -0.70 and +32.67 this week.
5. Change attribution (delta_attrib) — the change split by component (output of compute_gmai.py). Global +9.14 is Sentiment +2.22, Buzz +6.97, Engagement -0.33, Share of Voice +0.29. NEA -0.60 is Sentiment -3.53, Buzz +2.64, Engagement -0.16, Share of Voice +0.46. SEA +32.67 is Sentiment +22.50, Buzz +9.94, Engagement +0.26, Share of Voice -0.04. NA +8.08 is Sentiment -2.88, Buzz +10.96, Engagement -0.50, Share of Voice +0.50. EU +12.19 is Sentiment +5.27, Buzz +7.54, Engagement -0.64, Share of Voice +0.02. In short, NA and NEA saw sentiment worsen yet Buzz still pulled their scores up.
6. Composition of global Sentiment +2.22 (this analysis's simple arithmetic, not a script output) — multiplying each region's sentiment contribution by its weight gives SEA about +2.7, EU about +1.5, NEA about -1.2 and NA about -0.7. Put differently, the global sentiment improvement came essentially from a single SEA judgment, and without it global sentiment worsens slightly.
7. NSS (Net Sentiment Score) — a weighted average of how positive or negative each article or post is, weighted by reliability and recency, from -1 (all negative) to +1 (all positive), with 0 neutral. NEA -0.1956 (3 articles), SEA 0.0 (1), NA -0.231 (14) and EU -0.3561 (5) — all four regions are neutral or negative.
8. Sentiment component — whether people speak well of Gucci. It is NSS rescaled to 0-1, with 0.5 average. NEA 0.4022 (3 articles, effective 2.8), SEA 0.5 (1, effective 1.0), NA 0.3845 (14, effective 9.0), EU 0.3219 (5, effective 4.8). The global weighted sentiment is 0.387, below average. Only 1 of 23 articles is positive (a resale seller's blog in NA, a promotional source)[6].
9. Composition of the 4 NA negatives — 4 of NA's 14 articles are negative: the hacking claim, sector weakness and a Kering target-price cut, the FT town hall report, and the analysis reading price cuts as weak demand (data/sentiment/2026-12-19/NA.json)[1][2][4][5]. Among NA negative drivers, the unverified tag (-3.75) is followed by internal turmoil (internal_turmoil, -2.3), making the FT report the second-largest negative driver (data/index/2026-12-19.json drivers). That said, only the headline of the FT paywalled article was confirmed, and the price-cut analysis is presumed to be from November, so its recency weight is low.
10. Buzz component — how much Gucci is being talked about across news, social media and communities. It counts items only and does not use likes or shares. It is expressed from 0 to 1 against the past 30 days' normal volume, with 0.5 as normal. The full 30-day baseline is in place, so this is a measured value (v2.4 influence weighting, including broad scans of NEA 712, SEA 425, NA 691 and EU 813 items). NEA 0.9215, SEA 0.9321, NA 0.9172 and EU 0.9515 put all four regions at the top of the past 30 days. Buzz does not judge whether what is said is good or bad, so the score rises even when mentions grow because of bad news.
11. Engagement component — how intense the reaction per post is. It uses only reported reaction figures such as likes, comments and shares, and does not use counts. Buzz is therefore the "volume" and Engagement the "intensity", and the two components do not share the same figures. Today it was measured on external posts from YouTube search, Bluesky, Mastodon and Reddit (v2.3), where 0.5 is an ordinary reaction on that platform. NEA 0.5042 (effective 66.9 items), SEA 0.5296 (effective 33.0), NA 0.4933 (effective 146.1) and EU 0.5151 (effective 136.9) — all four regions are ordinary. Gucci's own YouTube reaction (0.5643) is for reference and is not in the index. No Instagram reaction metric is in today's file.
12. Share of Voice (SOV) — Gucci's share of the past 7 days' articles among 19 brands, Gucci plus 18 competitors. It is collected symmetrically with the same query and adjusted for small samples. If all 19 brands split evenly the baseline is 1/19. Today NEA 0.0871, SEA 0.0806, NA 0.1035 and EU 0.0711 are all above the baseline. When competitors grew from 8 to 18 on October 31, the baseline moved from 1/9 to 1/19, so that day's SOV drop was not a market change. Comparisons across dates are therefore made by rank. Gucci's rank today is 4th in NEA, 4th in SEA, 2nd in NA and 5th in EU, versus 6th, 3rd, 2nd and 6th yesterday (data/sov/2026-12-19.json, data/sov/2026-12-18.json, by article count).
13. Defect in the SOV count — 11 of today's 160 SOV queries failed on access limits (HTTP 429). NA is a single edition, so Dior, Celine, Fendi and Armani were counted at 0, and the audit note itself says this inflated NA's second place (data/sov/2026-12-19.json audit_notes). The failures hit competitor counts, so NA's SOV of 0.1035 is higher than the real value. For the same reason Gucci's ranks in NEA, SEA and EU may also be higher than reality. That said, SOV is 20% of the index and its contribution to today's change is a small +0.29 globally.
14. Article count and effective sample (eff_n) — the article count is the number of articles and posts rated for sentiment, and the effective sample is the number that actually supports the result after reliability and recency weighting. NEA 3 articles/effective 2.8, SEA 1/1.0, NA 14/9.0, EU 5/4.8. An effective sample below 3 is flagged as insufficient evidence, which applies to NEA and SEA today. The NEA collector checked 11 sources including Naver Cafe, DC Inside, X, Instagram, Weibo and Xiaohongshu but found no new posts.
15. Regional gaps — Buzz supported the score by a similar 18.3 to 19.0 points in all four regions, so the gaps between regions came almost entirely from sentiment, that is, how many negative articles entered each sample (data/index/2026-12-19.json contrib). SEA being about 8 points above EU is also because 2 of EU's 5 articles were the hacking claim and the sector-weakness story[1][2], while SEA's single article was neutral.
16. Alert (§3.5 trigger) and cause — if any of a global change of 7 points or more, a one-day drop of 10 points or more in a region, or entry into the Alert band occurs, cause analysis and an event-response recommendation are mandatory. Today only one trigger fired, global +9.14, with no drop alert and no Alert-band entry. The cause has three layers. First, Buzz in all four regions rose to the top at once and added +6.97 to global. Second, one neutral judgment in SEA lifted global sentiment (Note 6). Third, NA's share of voice is slightly overstated by the counting defect (Note 13). In short, this alert is closer to a signal that "Gucci was heavily mentioned amid bad news" than a signal that "things improved".
17. Detail of the SEA illusion — SEA's only article is the Reuters piece on the hacking claim, which the classifier rated "neutral" with confidence 0.45 (data/sentiment/2026-12-19/SEA.json). The NEA, NA and EU classifiers all rated the same article "negative". Yesterday a different single article was "negative", so sentiment was 0. Of the +32.67, the sentiment +22.50 is therefore not a market change but the difference in one article's rating.
18. Independence across regions — the single hacking-claim article entered all four regional samples, and the four-year-low luxury stock article entered three[1][2]. Today's moves in the four regions are therefore not independent signals but repeats of the same two or three news items.
19. Limits of Buzz measurement — part of the simultaneous Buzz surge in all four regions may reflect a change in broad-scan coverage rather than Gucci mentions (hypothesis, unverified; data/buzz/2026-12-19/EU.json).
20. Cost of running event response — what produced the alert was mainly Buzz and one rating, and the underlying event (the hacking claim) is not yet confirmed. Running /event-response now risks overreacting to an unverified claim. We therefore keep the recommendation but judge it reasonable to run it when Kering confirms or reports on the scope of any customer-data leak appear.
21. Regional table (score / change / band / articles) — Global 45.35 / +9.14 / Neutral / 23; NEA 45.83 / -0.60 / Neutral / 3; SEA 50.70 / +32.67 / Neutral / 1; NA 45.12 / +8.08 / Neutral / 14; EU 42.66 / +12.19 / Caution / 5. NA's second place in share of voice was inflated by missing counts for four competitors (Note 13), and the 11 failed share-of-voice queries should be rerun before reading NA's ranking.

## Sources

[1] Reuters (carried by SRN News) — Hacker group Emperador claims to have stolen data from Gucci, Prada, Loro Piana and Cucinelli; Kering gave no immediate comment; related shares fell 2.6 to 6.2% that day (claim unverified) — https://srnnews.com/italys-brunello-cucinelli-investigates-reports-of-hacker-attack/
[2] Reuters (carried by Investing.com) — European luxury stocks hit four-year lows; Kering fell more than 3% after a Morgan Stanley target-price cut — https://www.investing.com/news/stock-market-news/european-luxury-stocks-hit-fouryear-lows-as-2027-recovery-hopes-fade-5090109
[3] Hypebeast — Posters in New York spread rumors of a Supreme x Gucci collaboration; neither side confirmed — https://hypebeast.com/?post=6836887
[4] Financial Times — Headline that Kering CEO de Meo scolded staff at a Gucci town hall (2026-12-18, paywalled, headline only confirmed, unverified). The collection file has no article-level URL, so only the domain is given — https://www.ft.com
[5] Retail Insider — Analysis that Gucci's selective price cuts (20 to 30%) expose weak demand and a bigger industry problem (publication date presumed November, low weight) — https://retail-insider.com/retail-insider/2026/11/guccis-price-cuts-expose-a-bigger-problem-for-luxury-fashion/
[6] Fashionphile — 2026 US Gucci price drop and resale price comparison (resale seller's own blog, publication date presumed) — https://www.fashionphile.com/blogs/academy/the-2026-u-s-gucci-price-drop

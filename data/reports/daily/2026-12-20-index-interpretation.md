# 빠진 것은 언급량, 평판은 제자리 — 글로벌 40.37(-4.98), 동남아 경고는 기사 1건의 판정

2026-12-20 / 일간 / GUCCI INTELLIGENCE

자동 경보 3건(동남아 -23.74·경고 구간, 유럽 -10.50) — /event-response 실행을 권고한다(자동 실행 안 함).

## 핵심 요약

점수를 끌어내린 것은 언급량의 되돌림이지 평판 악화가 아니다 — 글로벌 40.37점(50이 보통)은 4.98점 내려 주의 구간에 들었고, 그중 4.97점이 화제에서 나왔다. 다만 동남아(1건)·유럽(4건)은 표본이 매우 얇아 두 권역의 급락은 신뢰도가 낮다.

## 1. 오늘의 숫자

동북아만 중립에 남았다 — 변화는 어제(12월 19일) 대비다.

| 권역 | 점수 | 변화 | 구간 | 건수 |
|---|---|---|---|---|
| 글로벌 | 40.37 | -4.98 | 주의 | 31 |
| 동북아 | 49.78 | +3.95 | 중립 | 16 |
| 동남아 | 26.96 | -23.74 | 경고 | 1 |
| 북미 | 42.82 | -2.30 | 주의 | 10 |
| 유럽 | 32.16 | -10.50 | 주의 | 4 |

## 2. 왜 움직였나, 그리고 주의점

두 하락 경보는 시장보다 표본이 만든 몫이 크다 — 동남아 -23.74 중 감성 -22.50은 유일한 1건(동남아 내용이 없는 9일 전 로이터의 구찌 부진 분석)이 부정으로 매겨진 결과다[1]. 유럽 -10.50은 화제가 0.95에서 0.40으로 식은 몫(-11.07)이 전부이고, 미확인 해킹 주장과 업종 약세 기사가 그대로인 감성은 오히려 +0.78이었다[2][3]. 한편 동북아 +3.95는 감성(16건)이 이끌었으나 긍정 3건이 입문가·가격 매력 글이고 중국 매출 급감 보도도 함께 있으며[4], 동북아 점유 3위는 샤넬·프라다·생로랑 검색 실패(HTTP 429)로 부풀었다.

## 3. 내일 볼 것

내일의 판단 기준은 세 가지다 — 첫째, 동남아 표본이 늘어도 경고가 남는가, 둘째, 케링이 해킹 주장을 확인하는가, 셋째, 실패한 점유 검색 5회를 다시 돌린 뒤의 동북아 순위다. 다만 해킹 주장은 이틀째 유럽 표본의 중심이므로, 사실 확인용으로 /event-response를 돌릴 가치는 있다고 판단한다.

## 주석

1. GMAI(구찌 시장 매력도 지수) — 구찌가 한 권역에서 얼마나 좋게, 많이, 뜨겁게, 경쟁사 대비 자주 이야기되는지를 0~100점으로 매긴 성적표다. 50이 보통이고 높을수록 좋다. 감성 45%, 화제 20%, 참여 15%, 점유 20%를 합쳐 계산한다(scripts/compute_gmai.py). 오늘 글로벌 40.37은 보통보다 약 10점 낮고, 주의 구간(30~44)의 중간쯤이다.
2. 글로벌 점수 — 네 권역 점수를 동북아 0.35, 유럽 0.28, 북미 0.25, 동남아 0.12의 비중으로 섞은 값이다. 그래서 동남아의 -23.74는 글로벌에 작게 반영되고, 글로벌 -4.98은 주로 유럽·북미의 화제 되돌림에서 나왔다.
3. 구간(band) — 75~100 강한 매력, 60~74 우호, 45~59 중립, 30~44 주의, 0~29 경고다. 오늘 글로벌은 중립에서 주의로, 북미는 중립에서 주의로, 동남아는 중립에서 경고로 내려갔다. 동북아는 중립을 지켰고 유럽은 주의에 머물렀다. 즉 어제 하루 중립에 들었던 글로벌이 다시 주의로 돌아왔다는 뜻이다.
4. 전일 대비 변화(Δ, 변화 폭) — 직전 계산일(12월 19일) 대비 점수 변화다. 하루 간격이라 이틀치 변화가 하루치처럼 보이는 착시는 없고, 오늘 계산 방식의 변경도 없다. 다만 표본이 작은 권역은 하루 10~30점 출렁임이 흔하다. 동남아는 12월 15일부터 -28.00, +23.39, -23.32, -0.70, +32.67, -23.74를 오갔다(data/index/gmai_timeseries.csv). 즉 동남아 변화 폭은 지금 시장의 방향보다 그날 1건의 판정을 더 많이 반영한다.
5. 변화 기여(delta_attrib) — 변화 폭을 재료별로 나눈 값이다(compute_gmai.py 산출). 글로벌 -4.98은 감성 +0.10, 화제 -4.97, 참여 -0.05, 점유 -0.07이다. 동북아 +3.95는 감성 +3.71, 화제 +0.11, 참여 -0.09, 점유 +0.22다. 동남아 -23.74는 감성 -22.50, 화제 -1.45, 참여 +0.29, 점유 -0.07이다. 북미 -2.30은 감성 +5.14, 화제 -6.93, 참여 -0.01, 점유 -0.50이다. 유럽 -10.50은 감성 +0.78, 화제 -11.07, 참여 -0.18, 점유 -0.05다. 즉 글로벌 하락은 사실상 전부 화제에서 나왔고, 글로벌 감성은 제자리다.
6. NSS(순감성 점수, net sentiment score) — 기사·게시물의 좋고 나쁨을 신뢰도·최신성으로 가중 평균한 값으로, -1(전부 부정)~+1(전부 긍정), 0이 중립이다. 동북아 -0.0308(16건), 동남아 -1.0(1건), 북미 -0.0024(10건), 유럽 -0.3214(4건)다. 동북아·북미는 중립에 가깝고, 유럽은 부정 쪽이며, 동남아의 -1.0은 1건이 부정이라는 뜻일 뿐이다.
7. 감성 재료(Sentiment) — 사람들이 좋게 말하는가다. NSS를 0~1로 옮긴 값이고 0.5가 보통이다. 동북아 0.4846(16건, 유효 11.8), 동남아 0.0(1건, 유효 1.0, 근거 부족 표시), 북미 0.4988(10건, 유효 5.8), 유럽 0.3393(4건, 유효 3.7)이다. 글로벌 가중 감성은 0.3893으로 보통보다 낮다. 31건 중 긍정 3건, 중립 23건, 부정 5건이며 긍정 3건은 모두 동북아의 블로그·커뮤니티 글이다(data/sentiment/2026-12-20/NEA.json).
8. 화제 재료(Buzz) — 뉴스·SNS·커뮤니티를 합쳐 얼마나 많이 이야기되는가다. 건수만 세며 좋아요·공유는 쓰지 않는다. 지난 30일 평소 양과 비교해 0~1로 나타내고 0.5가 평소 수준이다. 30일 기준선이 모두 쌓인 측정값이다(v2.4 영향력 가중, 광역 스캔 동북아 731건·동남아 436건·북미 607건·유럽 642건 포함). 오늘 동북아 0.9268, 동남아 0.8594, 북미 0.5709, 유럽 0.3981이다. 어제는 네 권역 모두 0.92~0.95였다. 즉 유럽은 평소보다 조용해졌고 북미는 평소 수준으로 돌아왔으며, 아시아 두 권역은 여전히 많이 언급된다.
9. 참여 재료(Engagement) — 게시물 한 건당 반응이 얼마나 뜨거운가다. 좋아요·댓글·공유처럼 보고된 반응 수치만 쓰며 건수는 쓰지 않는다. 즉 화제는 '양', 참여는 '강도'이고 두 재료는 같은 수치를 나눠 쓰지 않는다. 오늘은 유튜브 검색·블루스카이·마스토돈·레딧의 외부 게시물로 측정했고(v2.3), 0.5는 해당 플랫폼의 평범한 반응이다. 동북아 0.4982(유효 70.5건), 동남아 0.5489(유효 35.0건), 북미 0.4924(유효 138.9건), 유럽 0.5033(유효 129.5건)로 네 권역 모두 평범하다. 구찌 자체 유튜브 반응(0.5643)은 참고용이며 지수에 넣지 않는다. 인스타그램 반응 지표는 오늘 파일에 없다.
10. 점유 재료(SOV, share of voice) — 구찌와 경쟁 브랜드 18곳, 모두 19개 브랜드의 최근 7일 기사 가운데 구찌의 몫이다. 같은 검색식으로 대칭 수집하고 소표본 보정을 거친다(data/sov/2026-12-20.json). 19개 브랜드가 똑같이 나눠 가지면 19분의 1(약 0.053)이 기준이다. 오늘 동북아 0.0981, 동남아 0.0771, 북미 0.0787, 유럽 0.0688로 네 권역 모두 기준보다 높고, 기준 대비 배수는 약 1.86, 1.46, 1.50, 1.31배다(본 분석의 단순 산술). 2026년 10월 31일 경쟁사가 8곳에서 18곳으로 늘면서 기준이 9분의 1에서 19분의 1로 바뀌었으므로, 그날의 점유 하락은 시장 변화가 아니다. 그래서 날짜 간 비교는 순위로 한다. 오늘 구찌 순위는 기사 수 기준으로 동북아 3위, 동남아 4위, 북미 2위, 유럽 7위이고, 어제는 4위·4위·2위·5위였다.
11. 점유 집계의 결함 — 오늘 점유 검색 166회 중 5회가 접속 제한(HTTP 429)으로 실패했고, 모두 동북아다. 샤넬(일본·홍콩), 프라다(한국·홍콩), 생로랑(홍콩) 검색이 빠져 세 브랜드의 동북아 기사 수가 43·66·42건으로 덜 잡혔다. 같은 날 유럽에서는 샤넬 177건, 프라다 143건, 생로랑 160건이었다. 즉 실패한 것은 경쟁사 집계이므로, 동북아 점유 0.0981과 3위는 실제보다 높게 나온 값이다. 재집계 뒤 순위가 얼마나 내려갈지는 미확인이다. 다만 점유는 지수의 20%이고, 오늘 동북아 점유의 변화 기여는 +0.22로 작다.
12. 기사 수와 유효 표본(eff_n) — 기사 수는 감성을 매긴 기사·게시물 수이고, 유효 표본은 신뢰도·최신성 가중 뒤 실제로 결과를 떠받치는 건수다. 동북아 16건/유효 11.8, 동남아 1건/유효 1.0, 북미 10건/유효 5.8, 유럽 4건/유효 3.7이다. 유효 표본이 3 미만이면 근거 부족으로 표시하며, 오늘은 동남아가 해당한다. 유럽은 기준을 겨우 넘었고, 4건 모두 뉴스이며 SNS·커뮤니티 글은 0건이다.
13. 권역 격차 — 권역별 재료 기여(contrib)를 빼 보면 격차의 출처가 갈린다(본 분석의 단순 산술, data/index/2026-12-20.json contrib). 동북아가 동남아보다 22.82점 높은데, 그중 21.81점이 감성이다. 즉 이 격차는 거의 전부 '사람들이 좋게 말하는가', 곧 동남아 1건의 부정 판정에서 나왔다[1]. 동북아가 유럽보다 17.62점 높은 차이는 화제 10.58점, 감성 6.54점으로 나뉜다. 유럽은 언급이 식은 데다 표본 절반이 부정이다[2][3]. 북미가 유럽보다 10.66점 높은 차이는 감성 7.18점, 화제 3.46점이다.
14. 경보(§3.5 트리거)와 원인 — 글로벌 변화 7점 이상, 한 권역의 하루 10점 이상 하락, 경고 구간 진입 중 하나라도 생기면 원인 분석과 이벤트 대응 권고가 의무다. 오늘은 세 건이다. 첫째, 동남아 -23.74는 감성 -22.50에서 나왔고, 원인은 유일한 표본 1건의 부정 판정이다. 그 1건은 12월 11일자 로이터 분석으로, 구찌 3분기 비교매출 -6%, 매장 방문 감소, 100곳 넘는 매장 폐쇄 추진을 다루지만 동남아 내용은 없다[1]. 수집기는 팬팁·하드웨어존·스트레이츠타임스 등 9곳에서 14일 안의 동남아 구찌 기사를 찾지 못했다(data/raw/2026-12-20/SEA.json). 어제는 다른 1건이 중립이어서 감성이 0.5였다. 둘째, 동남아 경고 구간 진입(26.96)은 첫째와 같은 원인이다. 감성을 제외한 화제·참여·점유가 26.96점을 모두 떠받치고 있으며 오늘 화제 0.8594는 평소보다 높다. 셋째, 유럽 -10.50은 화제 -11.07에서 나왔다. 어제 0.9515까지 올랐던 유럽 화제가 0.3981로 식은 것이다. 유럽 감성은 +0.78로 오히려 조금 올랐고, 감성 표본 4건 중 3건이 12월 15~16일의 미확인 해킹 주장 기사다[2][5][6]. 즉 오늘 새로 터진 유럽 사건은 표본에 없다.
15. 이벤트 대응 권고 — 세 경보 모두 얇은 표본이나 화제 되돌림으로 설명되므로, 시장이 하루 만에 나빠졌다는 증거는 아니다. 하지만 해킹 주장은 이틀째 유럽 표본의 중심이고, 케링의 확인 여부가 여전히 미확인이다[2]. 그래서 /event-response 실행을 권고하되, 범위는 해킹 주장의 사실 확인과 동남아 수집 공백 점검으로 좁히는 것이 합리적이라고 판단한다. 이 보고서는 명령을 자동 실행하지 않는다.
16. 동북아 상승의 단서 — 동북아 감성 +3.71의 긍정 요인은 가격 매력(value_perception, +0.78)과 구매 의향(purchase_intent, +0.63)이다(data/index/2026-12-20.json drivers). 긍정 3건은 100만 원대 18K 주얼리 블로그, 입문용 실비 지갑 사용 후기, 가격을 보고 향수 2개를 샀다는 커뮤니티 글이다. 즉 브랜드 열망보다 가격·입문가 수요의 신호에 가깝다. 반대로 부정 요인은 FT를 인용한 구찌 아태 연매출이 2021년 정점 대비 58% 줄었다는 보도다(-1.72)[4]. 이영애 앰버서더 선정, 진 화보 같은 활성화(activation) 커버리지는 평가 근거가 없어 중립으로 매겼고 감성을 올리지 않았다[7][8].
17. 동남아 수집 공백의 성격 — 수집기는 9곳에서 14일 안의 구찌 기사를 찾지 못했지만 같은 날 점유 집계는 최근 7일 동남아 구찌 기사 93건(19개 브랜드 중 4위)을 셌으므로(data/sov/2026-12-20.json), 동남아 표본이 1건인 것은 보도가 없어서가 아니라 수집기의 탐색 범위 문제다.

## 부록 — 오늘의 기타 신호

1. 북미 -2.30은 감성 +5.14와 화제 -6.93이 엇갈린 결과이며, 10건 중 부정 1건의 요인(가격 인하·수요 약화)은 최신성이 낮아 영향이 -0.05에 그쳤다(data/index/2026-12-20.json).
2. 유럽 해킹 주장은 랜섬웨어 그룹이 구찌·프라다·로로피아나·쿠치넬리를 유출 사이트에 올렸다는 내용이며, 보안 매체도 확인되지 않은 주장으로 다뤘다[5][6].
3. 동북아 표본에는 미국 가격 20~30% 인하와 중고가 비교를 다룬 리세일 판매사 글이 있으며, 양면적 내용이라 중립으로 매겼다[9].
4. 일본에서는 12월 16일 길일에 맞춘 소형 가죽 제품과 일본 한정 상품 출시가 있었으나, 상품·활성화 기사라 중립으로 매겼다[10].
5. 동북아 수집기는 네이버 카페·디시·웨이보·샤오홍슈·X·인스타그램 등 12곳에서 새 글을 찾지 못했고, 커뮤니티 글 일부는 도메인 주소만 남아 있다(data/raw/2026-12-20/NEA.json).

## 출처

[1] Reuters(코리아타임스 게재) — 드 메오 취임 1년이 넘도록 구찌 회복이 더디다는 분석, 구찌 3분기 비교매출 -6%, 매장 방문 감소, 100곳 넘는 매장 폐쇄 추진(2026-12-11, 동남아 내용 없음) — https://koreatimes.co.kr/world/20261211/more-than-a-year-in-kerings-de-meo-struggles-to-gain-traction-with-gucci
[2] Reuters(SRN News 게재) — 해커 그룹 Emperador가 구찌·프라다·로로피아나·쿠치넬리 데이터 탈취를 주장, 케링 즉각 논평 없음, 당일 관련주 2.6~6.2% 하락(주장 미확인) — https://srnnews.com/italys-brunello-cucinelli-investigates-reports-of-hacker-attack/
[3] Reuters(Investing.com 게재) — 유럽 럭셔리주 4년 최저, 2027년 회복 기대 후퇴, 모건스탠리 목표가 하향 뒤 케링 3% 넘게 하락 — https://www.investing.com/news/stock-market-news/european-luxury-stocks-hit-fouryear-lows-as-2027-recovery-hopes-fade-5090109
[4] 한국경제 — FT를 인용해 구찌 아태 연매출이 2021년 정점 대비 58% 줄었고 중국 부유층이 경험·로컬 브랜드로 옮겨 간다고 보도 — https://www.hankyung.com/article/202612162538i
[5] Cybersecurity360 — 랜섬웨어 Emperador가 이탈리아 럭셔리 4개 브랜드를 유출 사이트에 올렸으나 확인된 곳은 없다는 해설 — https://www.cybersecurity360.it/nuove-minacce/ransomware/ransomware-emperador-il-lusso-italiano-nel-mirino-il-rischio-nascosto-nei-sistemi-periferici/
[6] SOCRadar — 구찌 관련 Emperador 랜섬웨어 주장 분석, 확인 필요 항목 지적(페이지 접근 차단, 날짜는 검색 결과 기준) — https://socradar.io/data-breach/gucci-emperador-ransomware-2026/
[7] 연합뉴스(Google News 경유) — 구찌, 배우 이영애를 브랜드 앰버서더로 선정 — https://news.google.com/rss/articles/CBMiW0FVX3lxTE5xN1FKbFFnYUp3bElkbGJsd0dOT2VBTjFQY1k3LVBhTXFiUzZIMVdTbkRFcV9aX1FfNGI4dlVJSndpNFMxSXJWbXY4Tllwem1wVl82bHZIamNHS1HSAWBBVV95cUxOTFItUlJmdjRrTXQ0QVNqVG1aWGlic2sydEZzVExwa2stRjFLMmNsTV9vemVRU2dwd1RWN29XYi1ZZjhJZW1yZkxQZ0UxSXR5ZmN1V3h4NXBvb3JfM1V5SGI?oc=5
[8] Vogue Korea — 뎀나의 구찌를 입은 BTS 진의 청담 플래그십 화보 — https://www.vogue.co.kr/2026/12/18/%EB%8E%80%EB%82%98%EC%9D%98-%EA%B5%AC%EC%B0%8C-%EC%A7%84%EC%9D%98-%EC%83%88%EB%A1%9C%EC%9A%B4-%EC%96%BC%EA%B5%B4
[9] Fashionphile — 2026년 미국 구찌 가격 인하와 중고가 비교(리세일 판매사 자체 블로그, 게시일 미확인) — https://www.fashionphile.com/blogs/academy/the-2026-u-s-gucci-price-drop
[10] WWD Japan — 12월 16일 길일에 맞춘 구찌 소형 가죽 제품과 일본 한정 상품 출시 — https://www.wwdjapan.com/articles/2574886

<!-- ===== ENGLISH EDITION ===== -->

# Mentions Fell, Reputation Held — Global 40.37 (-4.98); SEA's Alert Is One Article

2026-12-20 / Daily / GUCCI INTELLIGENCE

Three alerts (SEA -23.74 and Alert band, EU -10.50) — we recommend /event-response (not auto-run).

## Key Summary

Fading buzz, not worse reputation, pulled the score down — global 40.37 (50 is average) fell 4.98 into Caution, 4.97 of it from Buzz. SEA (1 article) and EU (4) rest on thin samples, so drops are low-confidence.

## 1. Today's Numbers

Only NEA stayed Neutral (vs December 19): NEA 49.78 (+3.95), SEA 26.96 (-23.74, Alert), NA 42.82 (-2.30), EU 32.16 (-10.50).

## 2. Why It Moved

Both drops owe more to sampling than the market — 22.50 of SEA's fall is one nine-day-old Reuters analysis with no SEA content, rated Negative[1]. EU lost 11.07 as Buzz cooled from 0.95 to 0.40; its sentiment, still built on the unverified hacking claim and sector lows, rose 0.78[2][3]. NEA's gain came from sentiment, but its three positives are entry-price posts beside a China sales-slump report[4], and its SOV third place is inflated by failed Chanel, Prada and Saint Laurent queries.

## 3. Tomorrow

Tomorrow's tests: SEA's band on a larger sample, Kering's answer on the hacking claim, and NEA's rank after five failed queries are rerun. The claim has anchored EU's sample for two days, so we judge /event-response worth running to verify it.

## Notes

1. GMAI (Gucci Market Attractiveness Index) — a 0-to-100 scorecard of how favorably, how much, how intensely and how often Gucci is discussed relative to competitors in a region. 50 is average and higher is better. It combines Sentiment 45%, Buzz 20%, Engagement 15% and Share of Voice 20% (scripts/compute_gmai.py). Today's global 40.37 is about 10 points below average, roughly mid-way through the Caution band (30-44).
2. Global score — the four regional scores blended with weights of NEA 0.35, EU 0.28, NA 0.25 and SEA 0.12. SEA's -23.74 therefore counts little globally, and the global -4.98 came mainly from the Buzz giveback in EU and NA.
3. Band — 75-100 Strong, 60-74 Favorable, 45-59 Neutral, 30-44 Caution, 0-29 Alert. Today global and NA fell from Neutral to Caution and SEA from Neutral to Alert. NEA held Neutral and EU stayed in Caution. Put differently, global's one-day stay in Neutral has ended.
4. Change from the previous day (delta) — the score change versus the previous calculation day (December 19). With a one-day gap there is no illusion of two days of change looking like one, and there was no change in calculation method today. Still, 10 to 30 point daily swings are common in small-sample regions. Since December 15 SEA has moved -28.00, +23.39, -23.32, -0.70, +32.67 and -23.74 (data/index/gmai_timeseries.csv). In short, SEA's change reflects one day's single-article rating more than any market direction.
5. Change attribution (delta_attrib) — the change split by component (output of compute_gmai.py). Global -4.98 is Sentiment +0.10, Buzz -4.97, Engagement -0.05, Share of Voice -0.07. NEA +3.95 is Sentiment +3.71, Buzz +0.11, Engagement -0.09, Share of Voice +0.22. SEA -23.74 is Sentiment -22.50, Buzz -1.45, Engagement +0.29, Share of Voice -0.07. NA -2.30 is Sentiment +5.14, Buzz -6.93, Engagement -0.01, Share of Voice -0.50. EU -10.50 is Sentiment +0.78, Buzz -11.07, Engagement -0.18, Share of Voice -0.05. In short, the global decline came almost entirely from Buzz, and global sentiment was flat.
6. NSS (Net Sentiment Score) — a weighted average of how positive or negative each article or post is, weighted by reliability and recency, from -1 (all negative) to +1 (all positive), with 0 neutral. NEA -0.0308 (16 articles), SEA -1.0 (1), NA -0.0024 (10), EU -0.3214 (4). NEA and NA are near neutral, EU leans negative, and SEA's -1.0 only means its single article was negative.
7. Sentiment component — whether people speak well of Gucci. It is NSS rescaled to 0-1, with 0.5 average. NEA 0.4846 (16 articles, effective 11.8), SEA 0.0 (1, effective 1.0, flagged low evidence), NA 0.4988 (10, effective 5.8), EU 0.3393 (4, effective 3.7). The global weighted sentiment is 0.3893, below average. Of 31 articles, 3 are positive, 23 neutral and 5 negative, and all 3 positives are NEA blog and community posts (data/sentiment/2026-12-20/NEA.json).
8. Buzz component — how much Gucci is being talked about across news, social media and communities. It counts items only and does not use likes or shares. It is expressed from 0 to 1 against the past 30 days' normal volume, with 0.5 as normal. The full 30-day baseline is in place, so this is a measured value (v2.4 influence weighting, including broad scans of NEA 731, SEA 436, NA 607 and EU 642 items). Today NEA is 0.9268, SEA 0.8594, NA 0.5709 and EU 0.3981, against 0.92-0.95 in all four regions yesterday. Put differently, EU went quieter than usual, NA returned to normal, and the two Asian regions are still heavily discussed.
9. Engagement component — how intense the reaction per post is. It uses only reported reaction figures such as likes, comments and shares, and does not use counts. Buzz is therefore the "volume" and Engagement the "intensity", and the two components never share the same figures. Today it was measured on external posts from YouTube search, Bluesky, Mastodon and Reddit (v2.3), where 0.5 is an ordinary reaction on that platform. NEA 0.4982 (effective 70.5 items), SEA 0.5489 (effective 35.0), NA 0.4924 (effective 138.9) and EU 0.5033 (effective 129.5) — all four regions are ordinary. Gucci's own YouTube reaction (0.5643) is for reference and is not in the index. No Instagram reaction metric is in today's file.
10. Share of Voice (SOV) — Gucci's share of the past 7 days' articles among 19 brands, Gucci plus 18 competitors. It is collected symmetrically with the same query and adjusted for small samples (data/sov/2026-12-20.json). If all 19 brands split evenly the baseline is 1/19 (about 0.053). Today NEA 0.0981, SEA 0.0771, NA 0.0787 and EU 0.0688 are all above it, at roughly 1.86, 1.46, 1.50 and 1.31 times the baseline (this analysis's simple arithmetic). When competitors grew from 8 to 18 on October 31, the baseline moved from 1/9 to 1/19, so that day's SOV drop was not a market change, and comparisons across dates are made by rank. By article count Gucci ranks 3rd in NEA, 4th in SEA, 2nd in NA and 7th in EU today, versus 4th, 4th, 2nd and 5th yesterday.
11. Defect in the SOV count — 5 of today's 166 SOV queries failed on access limits (HTTP 429), all in NEA: Chanel (Japan, Hong Kong), Prada (Korea, Hong Kong) and Saint Laurent (Hong Kong). Their NEA counts were therefore understated at 43, 66 and 42, against 177, 143 and 160 in EU the same day. The failures hit competitor counts, so NEA's 0.0981 and third place are higher than the real values. How far the rank falls after a recount is unverified. That said, SOV is 20% of the index and its contribution to NEA's change today is a small +0.22.
12. Article count and effective sample (eff_n) — the article count is the number of articles and posts rated for sentiment, and the effective sample is the number that actually supports the result after reliability and recency weighting. NEA 16/effective 11.8, SEA 1/1.0, NA 10/5.8, EU 4/3.7. An effective sample below 3 is flagged as insufficient evidence, which applies to SEA today. EU barely clears the bar, and all 4 of its items are news, with no social or community posts.
13. Regional gaps — subtracting component contributions (contrib) shows where each gap comes from (this analysis's simple arithmetic, data/index/2026-12-20.json contrib). NEA is 22.82 points above SEA, and 21.81 of that is Sentiment — almost entirely SEA's single negative rating[1]. NEA's 17.62-point lead over EU splits into Buzz 10.58 and Sentiment 6.54: EU's conversation cooled and half its sample is negative[2][3]. NA's 10.66-point lead over EU is Sentiment 7.18 and Buzz 3.46.
14. Alert (§3.5 trigger) and cause — if any of a global change of 7 points or more, a one-day drop of 10 points or more in a region, or entry into the Alert band occurs, cause analysis and an event-response recommendation are mandatory. Three fired today. First, SEA's -23.74 came from Sentiment -22.50, caused by a Negative rating on its only article. That article is a December 11 Reuters analysis covering Gucci's -6% Q3 comparable sales, falling store visits and a push to close over 100 stores, with no SEA content[1]. The collector checked nine sources including Pantip, HardwareZone and the Straits Times and found no SEA Gucci item within 14 days (data/raw/2026-12-20/SEA.json). Yesterday a different single article was rated Neutral, leaving sentiment at 0.5. Second, SEA's entry into Alert (26.96) has the same cause; Buzz, Engagement and SOV carry all 26.96 points, and today's Buzz of 0.8594 is above normal. Third, EU's -10.50 came from Buzz -11.07, as EU Buzz cooled from yesterday's 0.9515 to 0.3981. EU sentiment actually edged up 0.78, and 3 of its 4 sentiment items are December 15-16 stories on the unverified hacking claim[2][5][6]. Put differently, no new EU event appears in today's sample.
15. Event-response recommendation — all three alerts are explained by thin samples or a Buzz giveback, so they are not evidence that the market worsened overnight. Still, the hacking claim has anchored EU's sample for two days and Kering's confirmation remains unverified[2]. We therefore recommend running /event-response, scoped to verifying the claim and checking the SEA collection gap. This report does not run any command automatically.
16. What lies under NEA's rise — the positive drivers of NEA's Sentiment +3.71 are value perception (+0.78) and purchase intent (+0.63) (data/index/2026-12-20.json drivers). The three positives are a blog on 18K fine jewelry around KRW 1 million, a user review recommending the Sylvie wallet as an entry purchase, and a community post about buying two perfumes on price. This is closer to a price- and entry-level-demand signal than to brand desire. On the negative side, a report citing the FT says Gucci's Asia-Pacific annual sales are 58% below their 2021 peak (-1.72)[4]. Activation coverage such as the Lee Young-ae ambassador appointment and the Jin pictorial carried no evaluative verdict, was rated Neutral and did not lift sentiment[7][8].
17. Nature of the SEA collection gap — the collector found no Gucci item within 14 days in nine sources, yet the same day's SOV count recorded 93 Gucci articles in SEA over 7 days (4th of 19 brands; data/sov/2026-12-20.json), so SEA's one-article sample reflects a collector coverage problem, not an absence of coverage.

## Appendix — Other Signals Today

1. NA's -2.30 is Sentiment +5.14 against Buzz -6.93, and its one negative item (price cuts, weak demand) had low recency, so its impact was only -0.05 (data/index/2026-12-20.json).
2. The EU hacking claim says a ransomware group listed Gucci, Prada, Loro Piana and Cucinelli on its leak site, and security outlets also treat it as unconfirmed[5][6].
3. The NEA sample includes a resale seller's piece on 20-30% US price cuts and resale prices, rated Neutral as two-sided[9].
4. Japan saw a lucky-day (December 16) launch of small leather goods and Japan-only items, rated Neutral as product and activation coverage[10].
5. The NEA collector found no new posts across 12 sources including Naver Cafe, DC Inside, Weibo, Xiaohongshu, X and Instagram, and some community items carry only domain-level URLs (data/raw/2026-12-20/NEA.json).

## Sources

[1] Reuters (carried by Korea Times) — Analysis that Gucci's recovery under de Meo is slow: Gucci Q3 comparable sales -6%, falling store visits, a push to close over 100 stores (2026-12-11, no SEA content) — https://koreatimes.co.kr/world/20261211/more-than-a-year-in-kerings-de-meo-struggles-to-gain-traction-with-gucci
[2] Reuters (carried by SRN News) — Hacker group Emperador claims to have stolen data from Gucci, Prada, Loro Piana and Cucinelli; Kering gave no immediate comment; related shares fell 2.6 to 6.2% that day (claim unverified) — https://srnnews.com/italys-brunello-cucinelli-investigates-reports-of-hacker-attack/
[3] Reuters (carried by Investing.com) — European luxury stocks hit four-year lows as 2027 recovery hopes fade; Kering fell more than 3% after a Morgan Stanley target-price cut — https://www.investing.com/news/stock-market-news/european-luxury-stocks-hit-fouryear-lows-as-2027-recovery-hopes-fade-5090109
[4] Korea Economic Daily — Citing the FT, Gucci's Asia-Pacific annual sales are 58% below the 2021 peak as wealthy Chinese shift to experiences and local brands — https://www.hankyung.com/article/202612162538i
[5] Cybersecurity360 — Ransomware group Emperador lists four Italian luxury brands on its leak site; none confirmed — https://www.cybersecurity360.it/nuove-minacce/ransomware/ransomware-emperador-il-lusso-italiano-nel-mirino-il-rischio-nascosto-nei-sistemi-periferici/
[6] SOCRadar — Analysis of the Emperador ransomware claim involving Gucci, flagging items that need verification (page fetch blocked; date from search context) — https://socradar.io/data-breach/gucci-emperador-ransomware-2026/
[7] Yonhap News (via Google News) — Gucci names actress Lee Young-ae brand ambassador — https://news.google.com/rss/articles/CBMiW0FVX3lxTE5xN1FKbFFnYUp3bElkbGJsd0dOT2VBTjFQY1k3LVBhTXFiUzZIMVdTbkRFcV9aX1FfNGI4dlVJSndpNFMxSXJWbXY4Tllwem1wVl82bHZIamNHS1HSAWBBVV95cUxOTFItUlJmdjRrTXQ0QVNqVG1aWGlic2sydEZzVExwa2stRjFLMmNsTV9vemVRU2dwd1RWN29XYi1ZZjhJZW1yZkxQZ0UxSXR5ZmN1V3h4NXBvb3JfM1V5SGI?oc=5
[8] Vogue Korea — BTS Jin in Demna-era Gucci, shot at the Cheongdam flagship — https://www.vogue.co.kr/2026/12/18/%EB%8E%80%EB%82%98%EC%9D%98-%EA%B5%AC%EC%B0%8C-%EC%A7%84%EC%9D%98-%EC%83%88%EB%A1%9C%EC%9A%B4-%EC%96%BC%EA%B5%B4
[9] Fashionphile — 2026 US Gucci price drop and resale price comparison (resale seller's own blog, publication date unverified) — https://www.fashionphile.com/blogs/academy/the-2026-u-s-gucci-price-drop
[10] WWD Japan — Gucci small leather goods and Japan-only items timed to the December 16 lucky day — https://www.wwdjapan.com/articles/2574886

# 글로벌 반등은 표본이 만든 숫자 — 38.80(+3.10), 북미 경고 이탈은 수집 보정의 결과

2026-12-14 / 일간 / GUCCI INTELLIGENCE

## 목차

1. 오늘의 숫자
2. 왜 움직였나, 그리고 주의점
3. 내일 볼 것

## 핵심 요약

오늘의 결론은 글로벌 반등이 시장 개선이 아니라 수집 보정과 얇은 표본이 만든 숫자라는 것이다. 글로벌 GMAI는 38.80점으로 100점 만점의 '주의' 구간이고 어제보다 3.10점 올랐는데, 오른 몫은 주로 북미·동남아의 감성(좋게 말하는 정도)에서 나왔다. 다만 트리거는 없었고, 북미가 첫 계산의 경고에서 주의로 바뀐 것도 같은 통신 기사의 중복 수집을 걸러낸 보정일 뿐 시장 변화가 아니다.

## 1. 오늘의 숫자

네 권역 중 셋이 '주의'이고, 저증거(low_evidence)가 아닌 곳은 유럽·북미뿐이며 유럽은 일부 미확인이다 — 괄호 안은 실질 기사 수다. 즉, 북미·동남아의 큰 변화 폭과 동북아 점수는 기사 몇 건 위에 선 값이라는 뜻이다.

|권역|GMAI|변화 폭|구간|기사(유효)|
|---|---|---|---|---|
|글로벌|38.80|+3.10|주의|18|
|북미|35.19|+9.39|주의|6(5.7)|
|유럽|34.47|-3.56|주의|9(6.4)|
|동북아|42.15|+1.45|주의|2(2.0)|
|동남아|46.66|+10.37|중립|1(1.0)|

## 2. 왜 움직였나, 그리고 주의점

본 분석의 판단은 오늘의 오름폭이 시장보다 표본 구성에서 나왔다는 것이다 — 북미는 중복 제거 뒤 중립 기사 6건만 남아 감성이 0.5(중립)로 돌아갔고 이 몫 10.42점이 화제 하락 1.28점을 덮었으며, 동남아 +10.37점 중 6.80점도 중립 기사 1건의 몫이다[2][3]. 다만 유럽 감성 0.3919(0.5가 중립)는 9건 중 6건이 개별 주소 미확인 항목 위에 선 값이고[9][10][11][13][14][17], 참여·점유는 글로벌 진폭에 거의 영향이 없다.

## 3. 내일 볼 것

내일의 기준은 북미 언급량과 유럽 부정 기사의 확인 여부다 — 첫째, 북미 화제가 0.1755에서 평소(0.5) 쪽으로 오르는지 본다. 둘째, 유럽 부정 3건 중 블룸버그·르피가로 2건은 주소 미확인이라, 주소가 확인된 부정 기사가 이어질 때만 하락을 신호로 읽는다. 셋째, 동북아·동남아는 기사가 3건 이상 모일 때까지 판단을 보류한다.

## 부록 — 오늘의 기타 신호

1. 트리거 점검 결과 오늘은 어떤 트리거도 발동하지 않았으며, 중복 제거 전 첫 계산 기록(data/index/2026-12-14-pre-dedupe.json)에서는 북미가 29.60점 경고, 글로벌이 33.18점 주의였지만, 출처 정책에 따라 여러 권역 풀에 중복 수집된 로이터 통신 기사와 그 재작성본을 걸러내고 재계산한 확정값(data/index/2026-12-14.json)에서 북미는 주의 구간(35.19)이 됐으므로, 이는 중복 기사가 부정 비중을 부풀린 것을 바로잡은 수집 보정이지 시장 변화가 아니다.
2. 북미는 12월 1~13일 가운데 5일(12-01, 12-03, 12-06, 12-09, 12-13)을 경고 구간에서 마쳤고, 오늘의 주의 구간은 부정 기사가 없는 중립 6건(NSS 0.0)에 기댄 값이라 저수준 국면이 끝났다고 보기는 어렵다.
3. 북미 중립 6건은 구찌 자체 활성화(activation) 보도인 토론토 단독 부티크 개장[2], 케링 주얼리 확대 목표[4], 윌리 차바리아 소수 지분 인수(본문 미확인)[5], 뎀나의 구찌를 '논쟁적'이라 평한 에디토리얼[6], 첫 구찌 뷰티 출시 시점 보도(본문 미확인)[7], 구찌를 비교 대상으로만 언급한 버버리 투자의견 상향 기사[8]다.
4. 북미의 화제 기여 3.51점은 네 권역 중 가장 낮아(동북아 11.56, 동남아 14.82, 유럽 6.52), 감성이 중립으로 돌아와도 북미 점수가 주의 구간 하단에 머무는 직접 원인이다.
5. 권역 격차 분해 하나: 동남아(46.66)와 북미(35.19)는 감성 기여(22.50)·참여(7.70 대 7.54)·점유(1.64 대 1.64)가 사실상 같아, 두 권역의 차이는 거의 전부 화제 기여(14.82 대 3.51)에서 나왔다.
6. 권역 격차 분해 둘: 북미(35.19)는 감성 기여에서 유럽(34.47)을 앞서지만(22.50 대 17.63), 유럽이 화제(6.52 대 3.51)와 참여(8.89 대 7.54)에서 대부분을 만회했다.
7. 권역 격차 분해 셋: 동북아(42.15)는 감성(22.50 대 17.63)·화제(11.56 대 6.52)·점유(1.61 대 1.43)에서 유럽을 앞서고 참여(6.48 대 8.89)에서 뒤지지만, 동북아 감성은 중립 기사 2건 위의 값이다.
8. 유럽 감성은 기사 9건(긍정 1, 중립 5, 부정 3) 위에 섰고, 부정 3건은 주소가 확인된 로이터의 구찌 반등 부진 분석(환율 조정 3분기 매출 -6%, 자체 매장 매출 -9%, 플레이서닷에이아이(Placer.ai) 표본 약 20개 매장의 방문 2025년 -21.9%·2026년 -17.3%)[1], 헤드라인만 확인된 블룸버그의 2027년 '블루 트렌드' 악재 기사(미확인)[11], 구찌 승마 부츠를 25유로 대체품과 비교한 르피가로 기사(미확인)[10]다.
9. 유럽의 유일한 긍정 기사는 아말 클루니의 구찌 뱀부 백을 '이탈리아식 우아함'으로 평한 보그 이탈리아 기사(미확인)[9]이며, 같은 바티칸 방문 착용을 다룬 WWD(미확인)[13]와 d 라 레푸블리카(미확인)[14] 기사는 묘사에 그쳐 중립으로 분류됐다.
10. 유럽의 그 밖의 중립 항목은 구찌 오스테리아가 언급된 라이프스타일 모음(미확인)[17], 발행일이 창 밖인 가격 인하 해설[15], 발행일이 창 밖(2026-11-08)인 중국 내 유럽 럭셔리 부진 커뮤니티 스레드[16]다.
11. 유럽 9건 가운데 6건(부정 2, 긍정 1, 중립 3)은 매체 첫 페이지 주소만 확보된 미확인 항목이라, 유럽 감성 0.3919와 변화 폭 -3.56점은 일부가 검증되지 않은 근거 위에 서 있다.
12. 동북아의 2건은 방탄소년단 진의 구찌 화보(앰배서더 활성화 보도)와 연예인의 빈티지 구찌백 판매 방송 기사로 둘 다 중립이며 개별 기사 주소가 확인되지 않았고(미확인)[12], 유효 표본 2.0으로 저증거(low_evidence) 판정을 받았다.
13. 동남아의 유일한 항목은 구찌가 패션위크 마무리 게시물에서 가장 많이 언급됐다는 집계 메모로, 해당 페이지 스스로 검증할 수 없다고 밝힌 데다 동남아 고유 신호도 아니다(미확인)[3].
14. 글로벌 변화 폭 +3.10점은 감성 +2.41, 화제 +0.90, 참여 -0.34, 점유 +0.13점의 합으로, 참여·점유의 글로벌 기여는 합쳐도 1점에 못 미친다.
15. 참여는 네 권역 모두 공개 게시물 반응을 실측한 값(v2.3)으로 유효 표본은 동북아 58.8, 동남아 32.5, 북미 79.1, 유럽 84.5이며, 구찌 자체 유튜브 반응(owned_engagement 0.5625)은 참고값일 뿐 GMAI에 들어가지 않는다.
16. 점유는 19개 브랜드에 같은 질의를 돌린 7일 실측(동북아 0.0804, 동남아 0.0821, 북미 0.0822, 유럽 0.0717)으로 네 권역 모두 중립값 1/19(약 0.053)을 웃돌지만, 권역별 변화 기여는 0.04~0.23점에 그쳤다.
17. 화제는 네 권역 모두 30일 기준선을 갖춘 실측값(v2.4 영향력 가중)이며, 뉴스 스캔 표본은 동북아 617건, 동남아 448건, 북미 535건, 유럽 606건이다.

## 주석

- 지수를 읽는 법: GMAI는 구찌의 하루 성적표이자 체온계로, 0~100점이며 50이 보통이고 높을수록 좋다. 네 가지 재료를 섞어 만든다.
- GMAI(구찌 시장 매력도 지수): 감성 45%, 화제 20%, 참여 15%, 점유 20%를 합친 0~100점 지수로, 오늘 글로벌 38.80점은 '보통(50)'보다 낮은 '주의' 수준이다.
- 글로벌 GMAI: 네 권역 점수를 동북아 35%, 유럽 28%, 북미 25%, 동남아 12% 비중으로 평균한 값이다.
- 구간(band): 75~100 강한 매력, 60~74 우호, 45~59 중립, 30~44 주의, 0~29 경고다. 오늘은 동남아만 중립이고 나머지 세 권역은 주의다.
- 변화 폭(Δ): 직전 계산일(2026-12-13)과의 점수 차이다. 오늘은 빠진 날이 없어 하루치 변화 그대로이며, 이틀치가 하루치처럼 보이는 착시는 없다.
- 변화 기여(delta_attrib): 변화 폭을 재료별로 나눈 값이다. 글로벌 +3.10점은 감성 +2.41, 화제 +0.90, 참여 -0.34, 점유 +0.13점의 합이다.
- 감성(Sentiment)과 NSS: 사람들이 구찌를 좋게 말하는가를 재는 재료다. NSS(순감성 점수, Net Sentiment Score)는 -1(전부 부정)~+1(전부 긍정)이고, 감성 = (NSS+1)/2라서 0.5가 중립이다. 오늘 동북아·동남아·북미의 NSS 0.0은 '좋다'는 뜻이 아니라 평가가 담긴 기사가 없었다는 뜻이고, 유럽 -0.2162는 다소 부정적이라는 뜻이다.
- 화제(Buzz): 뉴스·SNS·커뮤니티를 합쳐 구찌가 얼마나 많이 이야기되는가를 건수로만 잰다. 30일 평소 수준과 비교해 0~1로 바꾸며 0.5가 평소다. 북미 0.1755는 평소보다 언급이 뚜렷하게 적다는 뜻이다.
- 참여(Engagement): 게시물 한 건당 반응이 얼마나 뜨거운가를 좋아요·댓글·공유 같은 보고된 수치로만 잰다. 0.5가 그 플랫폼의 보통 게시물 수준이다. 화제는 '양', 참여는 '강도'라서 두 재료는 서로 섞이지 않는다.
- 점유(SOV, Share of Voice): 경쟁 18개 하우스를 포함한 19개 브랜드 기사 가운데 구찌의 몫이다. 경쟁군이 2026-10-31에 8곳에서 18곳으로 넓어져 중립값이 1/9에서 1/19로 바뀌었으므로, 그 날짜 전후의 점유 하락은 시장 변화가 아니라 계열 단절(series break)이다. 날짜를 넘는 비교는 순위나 중립값 대비 비율로만 한다.
- 기여(contrib): 각 재료가 그 권역 GMAI에 보탠 점수다. 네 값을 더하면 그 권역 GMAI가 된다.
- 유효 표본(eff_n): 기사 수에 신뢰도·최신성 가중치를 반영한 '실질 기사 수'다. 3 미만이면 저증거(low_evidence)로 표시하며, 오늘 동북아 2.0과 동남아 1.0이 이에 해당하고 북미 5.7도 얇은 편이다.
- 참여 유효 표본(engagement_n_eff): 참여 계산에 쓰인 공개 게시물의 실질 수다. 오늘은 32.5~84.5로, 기사 표본보다 훨씬 두텁다.
- 수집 보정(중복 제거): 같은 통신 기사가 여러 권역 풀이나 재작성본으로 겹쳐 잡히면 출처 정책에 따라 한 곳에만 남긴다. 오늘 로이터 기사는 유럽 풀에만 남겼고 지수는 그 뒤 다시 계산됐다. 중복 제거 전 첫 계산값(북미 29.60 경고, 글로벌 33.18 주의)은 data/index/2026-12-14-pre-dedupe.json에 기록돼 있으며, 확정값은 data/index/2026-12-14.json이다.
- 트리거: 글로벌 하루 7점 이상 변동, 한 권역 하루 10점 이상 하락, 경고 구간 진입 중 하나라도 해당하면 원인 분석과 /event-response 권고가 의무다. 오늘은 해당 없음이다.

## 출처

[1] Reuters(Korea Times 전재) — 드 메오 체제 1년, 구찌 반등 동력 부족 분석(환율 조정 3분기 매출 -6%, 자체 매장 매출 -9%, 플레이서닷에이아이(Placer.ai) 표본 약 20개 매장 방문 2025년 -21.9%·2026년 -17.3%) — https://koreatimes.co.kr/world/20261211/more-than-a-year-in-kerings-de-meo-struggles-to-gain-traction-with-gucci
[2] VITA Daily — 구찌 토론토 요크데일 첫 캐나다 단독 부티크 개장(브랜드 활성화 보도) — https://vitamagazine.com/2026/12/10/guccis-gorgeous-new-toronto-boutique-is-a-fashion-destination-in-itself/
[3] The Daily Scout — 구찌가 패션위크 마무리 게시물 최다 언급이라는 집계 메모(자체적으로 검증 불가 명시, 미확인) — https://thedailyscout.com/s/ft0FtCW2WgI
[4] Glossy — 케링 주얼리 2030년 두 배 확대 목표, 구찌 워치·주얼리 성장 계획 — https://www.glossy.co/fashion/luxury/luxury-briefing-luxury-fashion-new-owners-frasers-marc-jacobs/
[5] Business of Fashion — 케링의 윌리 차바리아 소수 지분 인수(헤드라인만 확인) — https://www.businessoffashion.com/news/luxury/why-kering-bought-minority-stake-willy-chavarria/
[6] ACHTUNG — 뎀나의 구찌를 논쟁적이라 평한 패션 에디토리얼 — https://www.achtung-mode.com/demnas-gucci/
[7] WWD Japan — 로레알, 첫 구찌 뷰티 출시를 2027년 말로 앞당김(헤드라인만 확인) — https://www.wwdjapan.com/articles/2570475
[8] Journal Arta — 골드만삭스의 버버리 투자의견 상향, 구찌는 비교 대상으로 언급 — https://journalarta.com/en/2026/12/09/burberry-shares-rise-2-2-after-goldman-sachs-upgrade-on-faster-product-reset/
[9] Vogue Italia — 아말 클루니의 구찌 뱀부 백과 로마 룩(매체 첫 페이지 주소만 확보, 개별 기사 미확인) — https://www.vogue.it
[10] Le Figaro — 구찌 승마 부츠의 25유로 대체품 소개(매체 첫 페이지 주소만 확보, 개별 기사 미확인) — https://www.lefigaro.fr
[11] Bloomberg — 2027년 블루 트렌드가 구찌에 악재라는 전망(헤드라인만, 매체 첫 페이지 주소만 확보, 미확인) — https://www.bloomberg.com
[12] 조선일보 — 방탄소년단 진 구찌 화보 및 연예인 빈티지 구찌백 판매 방송 기사(매체 첫 페이지 주소만 확보, 미확인) — https://www.chosun.com
[13] WWD — 아말 클루니의 뎀나 디자인 커스텀 구찌 바티칸 착용(매체 첫 페이지 주소만 확보, 미확인) — https://wwd.com
[14] d la Repubblica — 아말 클루니의 구찌 블랙 수트 바티칸 착용(매체 첫 페이지 주소만 확보, 미확인) — https://d.repubblica.it
[15] nss magazine — 드 메오 체제의 선택적 가격 인하 해설(발행일이 수집 창 밖) — https://www.nssmag.com/en/fashion/46529/is-gucci-really-lowering-its-prices
[16] Lemmy(lemy.nl) — 중국 내 유럽 럭셔리 브랜드 부진을 다룬 네덜란드어 커뮤니티 스레드(2026-11-08 게시, 수집 창 밖) — https://lemy.nl/post/5183054
[17] Madame Figaro — 구찌 오스테리아가 언급된 라이프스타일 모음(매체 첫 페이지 주소만 확보, 미확인) — https://madame.lefigaro.fr

<!-- ===== ENGLISH EDITION ===== -->

# Sampling Artifact, Not Recovery — Global 38.80 (+3.10), NA Alert Exit Is a Correction

2026-12-14 / Daily / GUCCI INTELLIGENCE

## Contents

1. Numbers
2. Why It Moved
3. Tomorrow
4. Appendix
5. Notes

## Key Summary

The global rebound is a collection correction on thin samples, not a better market. Global GMAI is 38.80 (50 is neutral), Caution, up 3.10. However, no trigger fired, and NA's exit from Alert only reflects removing duplicate wire captures.

## 1. Today's Numbers

Only SEA is Neutral, and NEA and SEA rest on one or two articles.

|Region|GMAI|Change|Band|Articles (effective)|
|---|---|---|---|---|
|Global|38.80|+3.10|Caution|18|
|North America|35.19|+9.39|Caution|6 (5.7)|
|Europe|34.47|-3.56|Caution|9 (6.4)|
|Northeast Asia|42.15|+1.45|Caution|2 (2.0)|
|Southeast Asia|46.66|+10.37|Neutral|1 (1.0)|

## 2. Why It Moved

The rise comes from sample composition: after deduplication NA kept six neutral articles, restoring sentiment to 0.5 (+10.42 points) against a 1.28-point buzz drop, and 6.80 of SEA's +10.37 is one article[2][3]. However, EU sentiment of 0.3919 rests on nine items, six with unverified URLs (unverified)[9][10][11][13][14][17].

## 3. Tomorrow

Tomorrow's test is whether NA buzz rises from 0.1755 toward 0.5 and EU negatives recur with verified URLs; hold NEA and SEA judgment until three articles accumulate.

## Appendix — Other Signals Today

1. No trigger fired today. The first calculation before deduplication (data/index/2026-12-14-pre-dedupe.json) put North America at 29.60 (Alert) and Global at 33.18 (Caution); after removing a Reuters wire story captured in several regional pools, and its rewrites, under source-pool policy, the final figures (data/index/2026-12-14.json) put North America in Caution at 35.19, so this is a collection correction that fixes inflated negatives, not a market change.
2. North America ended five days between 12-01 and 12-13 in the Alert band (12-01, 12-03, 12-06, 12-09, 12-13), and today's Caution rests on six neutral items with no negatives (NSS 0.0), so it is hard to say the low-level phase is over.
3. The six North American neutral items are Gucci's own activation coverage of the Toronto standalone boutique opening[2], Kering's jewelry expansion target[4], the Willy Chavarria minority stake (body unverified)[5], an editorial calling Demna's Gucci "contentious"[6], reporting on the timing of the first Gucci beauty launch (body unverified)[7], and a Burberry upgrade note that mentions Gucci only as a comparison[8].
4. North America's buzz contribution of 3.51 is the lowest of the four regions (Northeast Asia 11.56, Southeast Asia 14.82, Europe 6.52), which is the direct reason its score stays at the low end of Caution even with sentiment back to neutral.
5. Gap decomposition one: Southeast Asia (46.66) and North America (35.19) have practically identical sentiment contribution (22.50), engagement (7.70 vs 7.54) and share of voice (1.64 vs 1.64), so nearly all of the gap comes from buzz contribution (14.82 vs 3.51).
6. Gap decomposition two: North America (35.19) leads Europe (34.47) on sentiment contribution (22.50 vs 17.63), but Europe made up most of it through buzz (6.52 vs 3.51) and engagement (8.89 vs 7.54).
7. Gap decomposition three: Northeast Asia (42.15) leads Europe on sentiment (22.50 vs 17.63), buzz (11.56 vs 6.52) and share of voice (1.61 vs 1.43) and trails on engagement (6.48 vs 8.89), but its sentiment rests on two neutral articles.
8. Europe's sentiment rests on nine articles (1 positive, 5 neutral, 3 negative); the three negatives are Reuters' verified analysis of Gucci's weak rebound (currency-adjusted Q3 sales -6%, own-store sales -9%, visits at about 20 Placer.ai sample stores -21.9% in 2025 and -17.3% in 2026)[1], a Bloomberg piece on the 2027 "blue trend" as a headwind, confirmed by headline only (unverified)[11], and a Le Figaro article comparing Gucci riding boots with a 25-euro alternative (unverified)[10].
9. Europe's only positive article is Vogue Italia calling Amal Clooney's Gucci bamboo bag "Italian elegance" (unverified)[9], while WWD (unverified)[13] and D la Repubblica (unverified)[14] pieces on the same Vatican visit were descriptive and classified neutral.
10. Europe's other neutral items are a lifestyle roundup mentioning Gucci Osteria (unverified)[17], a price-cut explainer published outside the window[15], and a Dutch community thread on European luxury's weakness in China, dated 2026-11-08 and outside the window[16].
11. Six of Europe's nine items (2 negative, 1 positive, 3 neutral) are unverified entries with only a publication front-page URL, so Europe's sentiment of 0.3919 and the -3.56 change partly rest on unverified grounds.
12. The two Northeast Asia items are an article on BTS Jin's Gucci pictorial (ambassador activation coverage) and one on a celebrity's vintage Gucci bag sales broadcast, both neutral, with no verified article URLs (unverified)[12]; effective sample 2.0 earned a low_evidence flag.
13. Southeast Asia's only item is a tally note saying Gucci was most mentioned in Fashion Week wrap-up posts; the page itself says it cannot be verified, and the signal is not specific to Southeast Asia (unverified)[3].
14. The global +3.10 is the sum of sentiment +2.41, buzz +0.90, engagement -0.34 and share of voice +0.13; engagement and share of voice together contribute under one point.
15. Engagement is measured from public post reactions in all four regions (v2.3), with effective samples of 58.8 (Northeast Asia), 32.5 (Southeast Asia), 79.1 (North America) and 84.5 (Europe); Gucci's own YouTube reaction (owned_engagement 0.5625) is a reference value and is not in GMAI.
16. Share of voice is a seven-day measurement running the same query across 19 brands (Northeast Asia 0.0804, Southeast Asia 0.0821, North America 0.0822, Europe 0.0717); all four exceed the neutral value 1/19 (about 0.053), but regional contributions to the change were only 0.04 to 0.23 points.
17. Buzz is a measured value with a 30-day baseline in all four regions (v2.4 influence-weighted), and news scan samples are 617 (Northeast Asia), 448 (Southeast Asia), 535 (North America) and 606 (Europe).

## Notes

- How to read the index: GMAI is Gucci's daily report card and thermometer, on a 0-100 scale where 50 is normal and higher is better. It blends four ingredients.
- GMAI (Gucci Market Attractiveness Index): a 0-100 index combining sentiment 45%, buzz 20%, engagement 15% and share of voice 20%; today's global 38.80 is a Caution level, below the "normal" 50.
- Global GMAI: the average of the four regional scores weighted Northeast Asia 35%, Europe 28%, North America 25%, Southeast Asia 12%.
- Band: 75-100 Strong, 60-74 Favorable, 45-59 Neutral, 30-44 Caution, 0-29 Alert. Today only Southeast Asia is Neutral and the other three regions are Caution.
- Change (delta): the score difference from the previous calculation date (2026-12-13). No days were skipped, so it is exactly one day of change, with no illusion of two days looking like one.
- Change attribution (delta_attrib): the change split by ingredient. Global +3.10 is the sum of sentiment +2.41, buzz +0.90, engagement -0.34 and share of voice +0.13.
- Sentiment and NSS: sentiment measures whether people speak well of Gucci. NSS (Net Sentiment Score) runs from -1 (all negative) to +1 (all positive), and sentiment = (NSS+1)/2, so 0.5 is neutral. Today's NSS of 0.0 in Northeast Asia, Southeast Asia and North America does not mean "good" but that no article carried an evaluation, and Europe's -0.2162 means somewhat negative.
- Buzz: how much Gucci is talked about across news, social and community, counted by volume only. It is converted to 0-1 against the 30-day norm, where 0.5 is usual. North America's 0.1755 means clearly fewer mentions than usual.
- Engagement: how intense the reaction to each post is, measured only from reported likes, comments and shares. 0.5 is a typical post on that platform. Buzz is "volume" and engagement is "intensity", so the two never mix.
- Share of Voice (SOV): Gucci's share of articles across 19 brands including 18 competing houses. The peer set widened from 8 to 18 on 2026-10-31, moving the neutral value from 1/9 to 1/19, so share-of-voice drops across that date are a series break, not a market change. Compare across the date only by rank or as a ratio to the neutral value.
- Contribution (contrib): the points each ingredient adds to that region's GMAI. The four values sum to the regional GMAI.
- Effective sample (eff_n): the "real article count" after reliability and recency weights. Below 3 it is flagged low_evidence; today that is Northeast Asia 2.0 and Southeast Asia 1.0, and North America's 5.7 is also thin.
- Engagement effective sample (engagement_n_eff): the real count of public posts used in the engagement calculation. Today it is 32.5 to 84.5, much thicker than the article samples.
- Collection correction (deduplication): when the same wire story overlaps across regional pools or as rewrites, source-pool policy keeps it in one place only. Today's Reuters story was kept in the Europe pool only and the index was recalculated afterward. The pre-deduplication first calculation (North America 29.60 Alert, Global 33.18 Caution) is recorded in data/index/2026-12-14-pre-dedupe.json, and the final values are in data/index/2026-12-14.json.
- Trigger: if any of a global move of 7 points or more in a day, a regional drop of 10 points or more in a day, or entry into the Alert band applies, a cause analysis and an /event-response recommendation are mandatory. None applied today.

## Sources

[1] Reuters (reprinted by Korea Times) — analysis of Gucci's lack of rebound momentum a year into de Meo's tenure (currency-adjusted Q3 sales -6%, own-store sales -9%, visits at about 20 Placer.ai sample stores -21.9% in 2025 and -17.3% in 2026) — https://koreatimes.co.kr/world/20261211/more-than-a-year-in-kerings-de-meo-struggles-to-gain-traction-with-gucci
[2] VITA Daily — Gucci opens its first standalone Canadian boutique in Toronto's Yorkville (brand activation coverage) — https://vitamagazine.com/2026/12/10/guccis-gorgeous-new-toronto-boutique-is-a-fashion-destination-in-itself/
[3] The Daily Scout — tally note that Gucci was the most mentioned in Fashion Week wrap-up posts (page states it cannot verify, unverified) — https://thedailyscout.com/s/ft0FtCW2WgI
[4] Glossy — Kering target to double jewelry by 2030, Gucci watch and jewelry growth plans — https://www.glossy.co/fashion/luxury/luxury-briefing-luxury-fashion-new-owners-frasers-marc-jacobs/
[5] Business of Fashion — Kering's minority stake in Willy Chavarria (headline only confirmed) — https://www.businessoffashion.com/news/luxury/why-kering-bought-minority-stake-willy-chavarria/
[6] ACHTUNG — fashion editorial calling Demna's Gucci contentious — https://www.achtung-mode.com/demnas-gucci/
[7] WWD Japan — L'Oreal moves the first Gucci beauty launch up to late 2027 (headline only confirmed) — https://www.wwdjapan.com/articles/2570475
[8] Journal Arta — Goldman Sachs upgrade of Burberry, Gucci mentioned as a comparison — https://journalarta.com/en/2026/12/09/burberry-shares-rise-2-2-after-goldman-sachs-upgrade-on-faster-product-reset/
[9] Vogue Italia — Amal Clooney's Gucci bamboo bag and Rome look (only the publication front-page URL obtained, individual article unverified) — https://www.vogue.it
[10] Le Figaro — Gucci riding boots and a 25-euro alternative (only the publication front-page URL obtained, individual article unverified) — https://www.lefigaro.fr
[11] Bloomberg — outlook that the 2027 blue trend is a headwind for Gucci (headline only, front-page URL only, unverified) — https://www.bloomberg.com
[12] Chosun Ilbo — BTS Jin Gucci pictorial and celebrity vintage Gucci bag sales broadcast (only the publication front-page URL obtained, unverified) — https://www.chosun.com
[13] WWD — Amal Clooney wearing a Demna-designed custom Gucci at the Vatican (only the publication front-page URL obtained, unverified) — https://wwd.com
[14] D la Repubblica — Amal Clooney wearing a Gucci black suit at the Vatican (only the publication front-page URL obtained, unverified) — https://d.repubblica.it
[15] nss magazine — explainer on de Meo's selective price cuts (published outside the collection window) — https://www.nssmag.com/en/fashion/46529/is-gucci-really-lowering-its-prices
[16] Lemmy (lemy.nl) — Dutch-language community thread on the weakness of European luxury brands in China (posted 2026-11-08, outside the collection window) — https://lemy.nl/post/5183054
[17] Madame Figaro — lifestyle roundup mentioning Gucci Osteria (only the publication front-page URL obtained, unverified) — https://madame.lefigaro.fr

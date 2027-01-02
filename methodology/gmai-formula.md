# GMAI Index Contract — Gucci Market Attractiveness Index (v3.0)

GMAI is a 0–100 index, computed per region block plus a global composite.
Region blocks: NEA (Northeast Asia), SEA (Southeast Asia), NA (North America), EU (Europe).
DETERMINISTIC: same inputs must always yield same outputs. All math is done by
`scripts/compute_gmai.py` — never by LLM arithmetic.

CHANGELOG v3.0 (2027-01-03, requested by the owner): Buzz and SOV were blind to direction, so the Kering CEO
scandal of 2026-12-31 RAISED the index from 33 to 39 while negative items rose to 90%. Changes: directed Buzz,
SOV scaled to the fair share and discounted when the talk is negative (§3.2e), shrinkage of thin sentiment samples,
unlabelled items left out, blocked outlets filled from the previous scan, and an error margin on every score
(§3.2f). Weights and bands are unchanged. The whole series was re-scored with `compute_gmai.py --rebuild`; the old
series is kept in data/index/gmai_timeseries_v2.csv. Checks: on 12 region-days with full access, hiding the 17
outlets blocked on 2026-12-30 misstates volume by 43% on average, and by 8% after filling; shrinkage (K=3, 7-day
mean) cuts the error in predicting next day's NSS from 0.153 to 0.142 (56 region-days).

CHANGELOG v2.1 (2026-07-05, same-day patch): recency half-life relaxed from
0.6^d (~1.4 days) to 0.5^(d/3) (3 days). The v2 curve collapsed all weights to
~0 whenever the pool skewed older than a few days, silently handing a region's
entire index to its single freshest item (observed: NEA 07-05 effectively
decided by 1 of 12 items). v2.1 also enriches the snapshot with marketer-facing
diagnostics — none of which change the score itself:
- sentiment_coverage: share of pooled items that actually received a sentiment
  label (detects classifier output failures, which zeroed NEA on 07-05),
- eff_n ((Σw)²/Σw²) and low_evidence (eff_n < 3): how many items REALLY carry
  the weighted result; the UI must disclose thin evidence,
- buzz_known/baseline_days, engagement_known: which components are live vs
  held neutral at 0.5,
- drivers: per-region top ± signal_tags with their sentiment-point impact
  (100·0.45·(Σ_tag w·s·mag / Σw)/2) — "which themes moved the needle",
- delta_attrib: day-over-day index-point change split by component (exact per
  region from the prior CSV row; global = region-weighted aggregate, exact
  when the region set is unchanged).
Sentiment-file robustness: the loader accepts a bare list, {"items":[...]},
or a list wrapping {"items":[...]} blocks. The classifier contract remains
"one flat JSON array of records, each carrying the item id".

CHANGELOG v2 (2026-07-05): strict separation of Buzz (conversation VOLUME) and
Engagement (interaction DEPTH), which v1 conflated three ways: reach sat inside
the per-item weight (contaminating Sentiment and Buzz), Buzz inherited tier and
reach (so it measured credibility-weighted attention, not volume), and unknown
engagement items were averaged in at 0.5 (pinning Engagement to ~0.5 forever).
v2 also makes Buzz explicitly MULTI-CHANNEL: news + SNS + community, not news
only. The volume baseline was reset at the switch (only 2 v1 days existed;
Buzz correctly holds 0.5 until 5 v2 days accumulate). Deltas that straddle the
switch date carry a small formula-change component — interpret with care once.

SEPARATION PRINCIPLE (binding): Buzz answers "HOW MUCH is Gucci being talked
about" and may only consume item COUNTS (channel- and recency-weighted) — never
likes/comments/shares/reach. Engagement answers "HOW STRONGLY do people react
per piece of content" and may only consume per-item interaction metrics — never
item counts. No metric may feed both components.

## 3.1 Per-item evidence weight (used for Sentiment and for weighting
## metric-bearing items inside Engagement — nothing else)

w_i = tier_weight × recency_weight

- tier_weight: T1 = 1.0, T2 = 0.7, T3 = 0.4 (source credibility)
- recency_weight = 0.5^(d/3), where d = whole days since published (today = 0
  → 1.0; 3 days → 0.5; 1 week → ~0.2; 1 month → ~0.001). Unknown date is
  treated as 1 day old.
- reach/likes/comments/shares do NOT enter w_i (v1 did; that double-counted
  interaction into every component).

## 3.2 Four components per region (each normalized to 0–1)

(a) Net Sentiment
- s_i ∈ {+1, 0, −1}, magnitude mag_i ∈ {0.5, 1.0}
- NSS_r = Σ(w_i · s_i · mag_i) / Σ(w_i) ∈ [−1, +1]
- Sentiment_r = (NSS_r + 1) / 2

(b) Buzz — multi-channel conversation volume
- Every item carries source_type ∈ {news, sns, community}.
  news = editorial media (T1/T2 press, official releases); sns = public posts
  on X/Instagram/TikTok/YouTube/Weibo etc.; community = forums & boards
  (Reddit, PurseForum, Naver cafe/blog, 디시 등).
  Fallback when source_type is missing (legacy items): T1/T2 → news, T3 → community.
- Channel reliability weights (bot/spam dampening): news 1.0, sns 0.8, community 0.6.
- V_today = Σ channel_weight(source_type_i) × recency_weight_i over today's pool
  (NO tier weight, NO reach — pure reliability-adjusted volume).
- vs 30-day rolling baseline of V_today: z = (V_today − μ_30d) / (σ_30d + ε)
- Buzz_r = 1 / (1 + e^(−z))
- If fewer than 5 baseline days exist: Buzz_r = 0.5 (withhold judgment)
- The snapshot records channel_mix (item counts per channel) for transparency.

- v2.4 (2026-10-29) source influence + broad scan:
  * Source registry data/sources/buzz_registry.json scores every news / SNS /
    community source per region on R reach, S parent scale, H heritage,
    A accreditation (1-5); I = 0.40R + 0.20S + 0.25H + 0.15A; source weight
    = 0.5 + (I-1)/4 (0.5-1.5), unlisted 0.7. Priority A (I >= 3.8) sources are
    checked by the collectors every run.
  * scripts/collect_buzz.py scans every registry news domain via Google News
    RSS (7-day window); earned SNS posts from collect_engagement.py are added.
    Scan hits feed Buzz volume ONLY; a hit without the brand in its title
    counts 0.3 (≈90% of hits are body/sidebar mentions).
  * V_w = Σ channel_w · source_w · relevance · recency over pool + scan items
    (title-deduped). The weighted series is compared only with its own
    history (baseline key REGION@w); until 5 weighted days exist Buzz keeps
    the v2.1 count series (buzz_method v2.1-count -> v2.4-influence-weighted).
  * Separation principle: reports (business review, luxury brief, special)
    use only the curated, credibility-tiered pool (data/raw) — precision
    matters for claims. Index volume uses the broad scan — recall and sample
    size matter for measuring how widely Gucci is discussed.

(c) Engagement depth — interaction per piece of content, metric-bearing items ONLY
- An item is metric-bearing iff reach > 0 AND at least one of likes/comments/
  shares is reported by the source. All other items are EXCLUDED (v1 averaged
  them in at 0.5, which buried the signal).
- ratio_i = min(1.0, (likes + 2·comments + 3·shares) / reach × 50)
- Engagement_r = Σ(w_i · ratio_i) / Σ(w_i) over metric-bearing items only
- If no metric-bearing items exist: Engagement_r = 0.5 (withhold judgment) and
  the snapshot flags engagement_known = false.
- Metric source (v2.2, 2026-10-29): news collection carries no interaction
  metrics, so scripts/collect_engagement.py writes metric-only items to
  data/engagement/{DATE}/{REGION}.json, fed into Engagement ONLY (never
  Sentiment/Buzz/SOV). Bluesky public search by post language (NEA ko/ja/zh,
  SEA th/id/vi/ms/tl, NA en, EU fr/de/it/es/nl; tier T3; reach = author
  followers, comments = replies, shares = reposts + quotes) plus the official
  Gucci YouTube RSS (all regions; tier T2; reach = views, likes). Same w_i and
  ratio_i as above. Fail-soft: no file -> previous behavior.
- v2.3 estimator (2026-10-29) for collected items — replaces the ×50 ratio,
  which saturated (≈30% of posts at 1.0, ≈40% at 0) and was not comparable
  across platforms or audience sizes:
  1. x_i = likes + 2·comments + 3·shares (effort hierarchy: affective <
     cognitive < behavioral), n_i = exposure (followers; views for video).
  2. Empirical-Bayes shrinkage of the rate: fit Beta(α, β) by method of
     moments per (platform, media, follower band <100/<1k/<10k/≥10k) over the
     trailing 30 days pooled across regions; r̃_i = (x_i + α)/(n_i + α + β).
     Small accounts' noisy 0/1-like rates move toward their group mean.
  3. u_i = mid-rank empirical CDF of r̃_i within that group (platform pool when
     a band has <20 items). 0.5 = a typical post for that platform and audience
     size, removing the platform and follower-size biases.
  4. Earned media only (public posts: Bluesky, Mastodon #gucci tag timelines).
     Brand-owned content (Gucci YouTube) is NOT regional audience reaction; it
     is reported as owned_engagement (diagnostic, not in GMAI).
  5. Max 3 most recent posts per author per region (bot/spam control).
  6. S_r = Σ w_i·u_i / Σ w_i (w_i = tier × recency as §3.1);
     n_eff = (Σw)²/Σw²; Engagement_r = (n_eff·S_r + 5·0.5)/(n_eff + 5).
  Snapshot fields: engagement_method (v2.3-eb-percentile | v2.1-ratio),
  engagement_n_eff, engagement_sources, owned_engagement. Without a collection
  file the v2.1 ratio over raw items applies (the §3.6 selftest path).
- Region assignment (v2.5, 2026-10-29), chosen by an empirical test
  (scripts/analyze_region_assignment.py; ground truth = uploader channel
  country; data/analysis/region-assignment-2026-10-29.json). For YouTube
  search the regionCode + relevanceLanguage rule had precision 0.299 (26/87,
  Wilson 95% CI 0.21–0.40; below the majority-class baseline 0.51), 64.4% of
  videos duplicated across regions, Cramér's V 0.24: regional differences were
  largely artificial. Adopted rule E:
  channel country -> its region; else title script (Hangul/Kana/Han -> NEA,
  Thai -> SEA; 7/7 correct on known-country videos); else split 1/k over the
  k regions whose search returned it. Estimated overall precision 0.64 (MAR assumption), duplication 0.
  Reddit engagement source (since 2026-10-31): the official Data API was not
  granted, so per-post score and num_comments come from the Arctic Shift
  research archive (public mirror used in academic work; no auth), per
  subreddit of the regional list, newest 300 posts per block member inside
  the window, brand terms matched locally, and only posts at least 36 h old
  (the archive's metrics are placeholders before that). Reach = subreddit
  subscribers. Unauthenticated Reddit RSS feeds discovery for Buzz only.
  Geo-less English posts (Bluesky/Mastodon 'en', Reddit, Lemmy) are split
  NA/EU by a Beta prior (NA 0.73, strength 10; English-social traffic
  geography), updated by geo-identified posts where available. Every item
  carries alloc = its weight in that region, applied to Engagement and Buzz.
  Instagram blend is ON since 2026-10-30 (v2.6 regional, below).
- Instagram heat v2.6 (regional; active when IG_ACCESS_TOKEN/IG_USER_ID
  exist, else absent). Source: Meta Graph API Business Discovery (no
  scraping) on (i) official accounts of Gucci + competitor_set and (ii) the
  ambassador roster data/sources/ig_ambassadors.json (handle, audience block,
  aliases; accounts under min_followers or with a non-matching name are
  dropped and logged). Instagram exposes no audience geography, so a post is
  placed in a block by three methods, mixed:
  Method 1 - ambassador baseline: for each roster account, every Gucci post
    (caption matches gucci|구찌|グッチ|古驰|กุชชี่) gets its mid-rank ECDF
    percentile among ALL of that account's posts in the 30-day window
    (same account => follower size and audience held constant; needs >= 5
    posts and at least one non-Gucci post). The pair (u, recency weight)
    goes to the person's block; 'global' accounts fall through to method 2.
  Method 2 - caption assignment of @gucci posts: ambassador alias > city /
    market word (Seoul, Milano, Bangkok, New York, ...) > title script
    (Hangul/Kana/Han -> NEA, Thai -> SEA); k hits split 1/k (rule E). u is
    the post's mid-rank ECDF among peer-brand posts after EB shrinkage
    (Beta prior over all peer posts), x = likes + 2·comments, n = followers,
    hidden likes imputed by the per-account likes/comments median ratio
    (pooled peer median as fallback; imputed share reported). Unassigned
    (global) posts are not used.
  Method 3 - no borrowing: a block with no pair from methods 1-2 gets no
    Instagram term that day.
  Block heat = (n_eff·s + 5·0.5)/(n_eff + 5) over the block's pairs (Kish
  n_eff). Engagement_r = 0.7·Engagement_r + 0.3·heat_r only for blocks with
  heat_r; snapshot field instagram_heat per block (heat, n_eff, amb_posts,
  brand_posts, imputed_share, method = v2.6-regional). Validation so far is
  the synthetic selftest (compute_gmai.py --selftest); empirical checks
  (ambassador vs caption agreement, heat-vs-engagement correlation) are
  scheduled once 30 days of real data exist.

(d) Share of Voice
- Competitor set: data/sources/pool.json competitor_set — 18 houses since
  2026-10-31: Louis Vuitton, Dior, Chanel, Prada, Bottega Veneta, Saint Laurent,
  Balenciaga, Burberry, Hermès, Loewe, Miu Miu, Celine, Fendi, Valentino,
  Givenchy, Versace, Armani, Dolce & Gabbana (8 houses before that date).
  Localized names for symmetric queries live in pool.json brand_aliases.
  MEASUREMENT (since 2026-10-31): scripts/collect_sov.py — for each brand and
  block the identical Google News RSS query ("English" OR "local alias")
  when:7d in the block's editions (NEA KR/JP/HK, SEA TH/SG, NA US, EU
  GB/FR/IT), one page each (≤100 items), articles dated inside the 7-day
  window, deduped by normalised title within the block; outlets and two
  example links kept as evidence. The former LLM web-search count is
  retired: its tool had no date filter, so counts were not comparable.
  SERIES BREAK: v0 moves from 1/9 to 1/19 and Gucci's share mechanically
  falls; the index-interpreter must not read the 10-31 SOV drop as a market
  move, and cross-date SOV comparisons use Gucci's rank or share/v0.
  COUNTING BEYOND 100 (since 2027-01-04): one RSS answer holds at most 100 articles, which cut every large house at
  the same height (2027-01-02, US edition: 83 Gucci articles counted, 328 found by day-sized queries). Where the 7-day
  answer is full, the same query is repeated by date; titles accumulate in data/sov_articles/store.json. Same rule
  for every brand. Titles about a namesake (Celine Dion, Valentino Rossi, towns called Saint-Laurent, the Armani
  basketball team, The Devil Wears Prada) are left out by a fixed list in the script. SERIES BREAK: shares before and after 2027-01-04 are not comparable.
- SOV_r = Gucci_mentions / (Gucci + Σ peers)
- If no counts available → neutral 1/(1 + |competitor_set|)
- v2.2 (2026-10-29): small-sample shrinkage SOV_r = (Gucci + K·neutral) /
  (total + K), K = 10, because symmetric counts are typically 5-20 per region
  and one article swung the raw ratio 0↔1. Raw-pool mention_counts are NO
  LONGER used as a fallback (they read ~1.0 and inflated GMAI by up to 18 pts);
  a region without data/sov counts gets neutral and sov_source=missing-neutral.
- COUNTING RULE (bias control): SOV counts MUST come from SYMMETRIC collection —
  the same neutral query template run once per brand ("<brand> news/coverage",
  same period, same outlet universe), counting distinct relevant articles per
  brand. Counts derived from Gucci-targeted collection pools are structurally
  inflated toward Gucci and are NOT used, not even as a fallback: a region
  without data/sov/{DATE}.json gets the neutral value (sov_source=missing-neutral).

## 3.2e Components that enter the score (v3)

- NSS' = (eff_n·NSS + 3·T) / (eff_n + 3), T = the region's mean NSS over its previous 7 days (≥ 3 needed, else NSS' = NSS).
  Items without a label are left out of NSS.
- Sentiment = (NSS' + 1) / 2
- Buzz = 0.5 + 0.5·V·NSS', V = Buzz_r of §3.2b (direction-blind volume, snapshot field `volume`). Loud and bad
  lowers, loud and good raises, quiet or balanced talk is neutral.
- Engagement = Engagement_r of §3.2c
- SOV: rel = SOV_r / (SOV_r + v0), v0 = 1/(number of houses), so a fair share is 0.5. Above 0.5:
  0.5 + (rel − 0.5)·min(1, 1 + NSS'). Snapshot field `sov_share` keeps SOV_r.
- A brand with balanced talk, a typical reaction and a fair share scores exactly 50 (v2: 41).
- Blocked outlets: a source the scan could not reach (HTTP 429 etc.) after one retry is filled with what the latest
  of the 3 previous days' scans saw there; recency weights use today's date (buzz_blocked_sources, buzz_filled_items).

## 3.2f Error margin (v3)

margin = 1.96·sqrt(variance of the score), per region; global = the region-weighted root of squares. Sources:
1. sentiment sampling: variance of the weighted mean with items of one outlet treated as one cluster;
2. labelling: the share of items a second blind labelling scored differently (`label_disagreement`, 40 items a day,
   scripts/label_check.py); without it, 1 − the classifier's own confidence. Both readings come from the same kind of model,
   so this measures consistency, not truth;
3. engagement sample size; 4. SOV counting error.
Not covered: outlets and platforms we do not see at all. `delta_clear` is true when |Δ| exceeds the combined margin
of both days; a smaller move must not be presented as a change. Rows before 2026-12-19 have no margin (raw data not kept).

## 3.2g Consumer comments (v3, since 2027-01-04)

Reddit refuses access (API application declined, feeds answer 404) and its research archive is down. Public YouTube
comments, read through the official Data API, take its place as consumer opinion: scripts/collect_comments.py, comments
naming the brand under the week's most commented earned videos, at most 2 per video and 12 per region, no author
data. They join data/raw as T3 community items and are labelled like any other item.

## 3.3 Region sub-index and global composite

GMAI_r = 100 × (0.45·Sentiment + 0.20·Buzz + 0.15·Engagement + 0.20·SOV)

with the four components of §3.2e.

Global: region_weight = {NEA: 0.35, EU: 0.28, NA: 0.25, SEA: 0.12},
renormalized over available blocks.
GMAI_global = Σ region_weight_r × GMAI_r

## 3.4 Interpretation bands

- 75–100 강한 매력
- 60–74 우호
- 45–59 중립
- 30–44 주의
- 0–29 경고

## 3.5 Triggers (business-reviewer MUST act on these)

Any of:
- |Δ global| ≥ 7 pt
- any block dropping ≥ 10 pt (requires prior block rows)
- any block in 경고 band

→ root-cause analysis is mandatory and the report header flags a recommendation
to run /event-response.

## 3.6 Regression example (self-test; if not reproduced, the pipeline is buggy)

NEA, 3 items:
- i1: T1 news (source_type news), sentiment +1 × mag 1.0, published today
  → w = 1.0 × 1.0 = 1.0
- i2: T3 community post (source_type community), sentiment −1 × mag 0.5,
  published 1 day ago, reach 50,000, likes 300, comments 20, shares 10
  → w = 0.4 × 0.5^(1/3) ≈ 0.3175
- i3: T2 news (source_type news), sentiment 0, no metrics, published today
  → w = 0.7 × 1.0 = 0.7

NSS = (1.0·1·1.0 + 0.3175·(−1)·0.5 + 0.7·0·0.5) / (1.0 + 0.3175 + 0.7)
    = 0.8413 / 2.0175 ≈ 0.4170 → Sentiment ≈ 0.7085

Buzz volume: V_today = 1.0·1.0 (i1) + 1.0·1.0 (i3) + 0.6·0.7937 (i2) ≈ 2.4762
(baseline < 5 days in the example, so the composite below takes Buzz as given)

Engagement: only i2 is metric-bearing.
ratio_i2 = min(1, (300 + 2·20 + 3·10)/50,000 × 50) = min(1, 0.37) = 0.37
Engagement = 0.37

With V = 0.62 (given), SOV_r = 0.18, v0 = 1/9 and no history: Buzz = 0.5 + 0.5·0.62·0.4170 = 0.6293,
SOV = 0.18/(0.18 + 0.1111) = 0.6183 → GMAI_NEA
= 100 × (0.45·0.7085 + 0.20·0.6293 + 0.15·0.37 + 0.20·0.6183) ≈ 62.38 (우호)

`python scripts/compute_gmai.py --selftest` must reproduce NSS ≈ 0.4170 (±0.005),
V_today ≈ 2.4762 (±0.01), Engagement = 0.37 (±0.005), GMAI_NEA ≈ 62.38 (±0.2).

#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""GMAI — Gucci Market Attractiveness Index calculator.

Implements methodology/gmai-formula.md exactly. Deterministic: same inputs
always yield same outputs. All file I/O is UTF-8 (Windows cp949 locale must
never leak in).

CLI:
    python scripts/compute_gmai.py YYYY-MM-DD [--root .]
    python scripts/compute_gmai.py --selftest
"""

import argparse
import bisect
import csv
import json
import re
import math
import sys
import urllib.parse
from datetime import date, datetime, timedelta
from pathlib import Path

REGIONS = ["NEA", "SEA", "NA", "EU"]
REGION_WEIGHTS = {"NEA": 0.35, "EU": 0.28, "NA": 0.25, "SEA": 0.12}
TIER_WEIGHTS = {"T1": 1.0, "T2": 0.7, "T3": 0.4}
W_SENT, W_BUZZ, W_ENG, W_SOV = 0.45, 0.20, 0.15, 0.20
EPS = 1e-9
BASELINE_MIN_DAYS = 5
BASELINE_WINDOW = 30
# NSS, Buzz and SOV keep the measured values (one unbroken series); Sentiment, BuzzEff
# and SOVEff are the v3 components that enter the score; margin = ± points (95%).
CSV_HEADER = ["date", "region", "GMAI", "NSS", "Buzz", "Engagement", "SOV", "delta", "band",
              "Sentiment", "BuzzEff", "SOVEff", "margin"]

# v3 (§3.2e)
NSS_SHRINK_K = 3.0       # pseudo-items at the region's own trailing mean (thin samples)
NSS_TREND_DAYS = 7
SOV_COMPARABLE_FROM = "2026-10-31"   # symmetric counts start; older shares are not usable


def shrink_nss(nss, eff_n, trend):
    """Pull a thin day toward the region's trailing mean; no history -> unchanged."""
    return nss if trend is None else (eff_n * nss + NSS_SHRINK_K * trend) / (eff_n + NSS_SHRINK_K)


def buzz_effect(volume, nss):
    """Volume amplifies the direction of the talk: loud + bad lowers, loud + good raises,
    quiet or balanced talk stays at the neutral 0.5."""
    return 0.5 + 0.5 * volume * nss


def sov_effect(share, neutral, nss):
    """Share relative to the fair share (equal share = 0.5). The part above fair share
    counts less the more negative the talk is, so a scandal cannot buy share points."""
    rel = share / (share + neutral)
    return rel if rel <= 0.5 else 0.5 + (rel - 0.5) * min(1.0, 1.0 + nss)


def score(nss, volume, engagement, share, neutral):
    """The four 0-1 components and the 0-100 score."""
    c = {"sentiment": (nss + 1.0) / 2.0, "buzz": buzz_effect(volume, nss),
         "engagement": engagement, "sov": sov_effect(share, neutral, nss)}
    return c, 100.0 * (W_SENT * c["sentiment"] + W_BUZZ * c["buzz"] + W_ENG * c["engagement"] + W_SOV * c["sov"])


def band_of(score):
    if score >= 75:
        return "강한 매력"
    if score >= 60:
        return "우호"
    if score >= 45:
        return "중립"
    if score >= 30:
        return "주의"
    return "경고"


def parse_day(value):
    """Parse a date or ISO datetime string to a date; None if unparseable."""
    if not value:
        return None
    s = str(value).strip()
    try:
        return date.fromisoformat(s[:10])
    except ValueError:
        pass
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")).date()
    except ValueError:
        return None


def recency_weight(published_at, ref_day):
    """v2.1: half-life 3 days (0.5^(d/3)). The v2 curve (0.6^d, half-life
    ~1.4d) collapsed every weight to ~0 whenever the pool skewed older than a
    few days, silently handing the whole region index to its single freshest
    item. 3 days keeps the index reactive to today's news while letting the
    trailing week provide statistical ballast."""
    pub = parse_day(published_at)
    if pub is None:
        return 0.5 ** (1.0 / 3.0)  # unknown date: assume 1 day old
    d = max(0, (ref_day - pub).days)
    return 0.5 ** (d / 3.0)


def item_weight(item, ref_day):
    """v2 evidence weight: credibility x freshness ONLY (§3.1).
    reach/likes/comments/shares never enter w_i — interaction data lives
    exclusively in the Engagement component."""
    tier = str(item.get("tier", "T3")).upper()
    tw = TIER_WEIGHTS.get(tier, 0.4)
    return tw * recency_weight(item.get("published_at"), ref_day)


# §3.2b Buzz channels: reliability-adjusted multi-channel volume.
CHANNEL_WEIGHTS = {"news": 1.0, "sns": 0.8, "community": 0.6}
CHANNEL_ALIASES = {
    "news": "news", "press": "news", "media": "news", "editorial": "news",
    "sns": "sns", "social": "sns", "x": "sns", "instagram": "sns",
    "tiktok": "sns", "youtube": "sns", "weibo": "sns",
    "community": "community", "forum": "community", "board": "community",
    "reddit": "community", "cafe": "community", "blog": "community",
}


def source_channel(item):
    """source_type -> channel; legacy fallback: T1/T2 -> news, T3 -> community."""
    st = str(item.get("source_type", "") or "").strip().lower()
    if st in CHANNEL_ALIASES:
        return CHANNEL_ALIASES[st]
    tier = str(item.get("tier", "T3")).upper()
    return "news" if tier in ("T1", "T2") else "community"


def engagement_ratio(item):
    """§3.2c: interaction depth for METRIC-BEARING items; None when the item
    carries no reported metrics (v1 returned 0.5, diluting the component)."""
    reach = item.get("reach")
    likes, comments, shares = item.get("likes"), item.get("comments"), item.get("shares")
    if reach in (None, 0) or all(v is None for v in (likes, comments, shares)):
        return None
    try:
        num = float(likes or 0) + 2.0 * float(comments or 0) + 3.0 * float(shares or 0)
        return min(1.0, num / float(reach) * 50.0)
    except (TypeError, ValueError, ZeroDivisionError):
        return None


def sigmoid(z):
    z = max(-30.0, min(30.0, z))
    return 1.0 / (1.0 + math.exp(-z))


def load_raw(path):
    """Accept either a bare list of items or {"items": [...], "mention_counts": {...}}."""
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, list):
        return data, {}
    return data.get("items", []), data.get("mention_counts", {}) or {}


def load_sentiment(path):
    """Accept every classifier output shape ever observed: a bare list of
    records, {"items": [...]}, or a list wrapping one or more {"items": [...]}
    blocks (output drift that silently zeroed a whole region on 2026-07-05)."""
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict):
        data = data.get("items", [])
    elif isinstance(data, list) and data and isinstance(data[0], dict) and "items" in data[0]:
        merged = []
        for block in data:
            if isinstance(block, dict):
                merged.extend(block.get("items", []) or [])
        data = merged
    return {str(rec.get("id")): rec for rec in data if rec.get("id") is not None}


def sov_neutral(root=None):
    """Neutral SOV = 1/(1+len(competitor_set)); falls back to 1/8."""
    try:
        pool = Path(root or ".") / "data" / "sources" / "pool.json"
        with open(pool, "r", encoding="utf-8") as f:
            n = len(json.load(f).get("competitor_set") or [])
        if n > 0:
            return 1.0 / (1 + n)
    except (OSError, json.JSONDecodeError):
        pass
    return 0.125


# §3.2c v2.3 Engagement estimator for collected interaction metrics.
ENG_REF_DAYS = 30                    # trailing reference window
ENG_SIZE_EDGES = (100, 1000, 10000)  # follower-size bands (ER falls with audience size)
ENG_MIN_GROUP = 20                   # smaller (platform, band) groups use the platform pool
ENG_AUTHOR_CAP = 3                   # max posts per author per region (bot/spam control)
ENG_SHRINK_K = 5.0                   # pseudo-items at 0.5 for thin regional samples


def eng_counts(it):
    """(effort-weighted interactions, exposure) or None. Same like/comment/share
    weights (1/2/3) as the v2.1 ratio; exposure = reach (followers or views)."""
    n = it.get("reach")
    vals = (it.get("likes"), it.get("comments"), it.get("shares"))
    if not n or all(v is None for v in vals):
        return None
    try:
        x = float(vals[0] or 0) + 2.0 * float(vals[1] or 0) + 3.0 * float(vals[2] or 0)
        return min(x, float(n)), float(n)
    except (TypeError, ValueError):
        return None


def size_band(n):
    return sum(n >= e for e in ENG_SIZE_EDGES)


def fit_beta(pairs):
    """Method-of-moments Beta prior on per-item rates (empirical Bayes)."""
    rates = [x / n for x, n in pairs]
    m = sum(rates) / len(rates)
    v = sum((r - m) ** 2 for r in rates) / len(rates)
    if m <= 0 or m >= 1 or v <= EPS or v >= m * (1 - m):
        m = min(max(m, 1e-4), 1 - 1e-4)
        return m * 2.0, (1 - m) * 2.0          # weak prior when moments degenerate
    c = m * (1 - m) / v - 1.0
    return m * c, (1 - m) * c


def build_eng_reference(root, date_str):
    """Pool every collected item of the trailing window (all regions; latest
    metrics per id) into (platform, media, band) groups -> Beta prior + sorted
    posterior rates for the empirical CDF."""
    end = date.fromisoformat(date_str)
    latest = {}
    for k in range(ENG_REF_DAYS - 1, -1, -1):
        day_dir = Path(root) / "data" / "engagement" / (end - timedelta(days=k)).isoformat()
        for p in sorted(day_dir.glob("*.json")) if day_dir.exists() else []:
            for it in load_raw(p)[0]:
                if eng_counts(it):
                    latest[it.get("id")] = it
    groups = {}
    for it in latest.values():
        x, n = eng_counts(it)
        key = (it.get("platform"), it.get("media", "earned"))
        groups.setdefault(key + (size_band(n),), []).append((x, n))
        groups.setdefault(key + (None,), []).append((x, n))
    ref = {}
    for key, pairs in groups.items():
        a, b = fit_beta(pairs)
        ref[key] = (a, b, sorted((x + a) / (n + a + b) for x, n in pairs))
    return ref


def eb_percentile(it, ref):
    """Mid-rank empirical-CDF position of the item's shrunk rate within its
    platform/band reference: 0.5 = typical, comparable across platforms."""
    c = eng_counts(it)
    if not c:
        return None
    x, n = c
    key = (it.get("platform"), it.get("media", "earned"))
    g = ref.get(key + (size_band(n),))
    if not g or len(g[2]) < ENG_MIN_GROUP:
        g = ref.get(key + (None,))
    if not g or len(g[2]) < 2:
        return None
    a, b, post = g
    r = (x + a) / (n + a + b)
    lo, hi = bisect.bisect_left(post, r), bisect.bisect_right(post, r)
    return (lo + 0.5 * (hi - lo)) / len(post)


# §3.2b source influence (data/sources/buzz_registry.json): reach, parent scale,
# heritage, accreditation -> per-source weight on Buzz volume.
BUZZ_UNLISTED = 0.7
BUZZ_BODY_ONLY = 0.3   # scan hit without the brand in its title (~90% of hits; noisy)


def load_buzz_registry(root):
    """region -> [(domains, lowercase name, weight)]; global outlets included
    in every region. Empty dict when the registry file is absent."""
    try:
        with open(Path(root) / "data" / "sources" / "buzz_registry.json", "r", encoding="utf-8") as f:
            reg = json.load(f)
    except (OSError, json.JSONDecodeError):
        return {}

    def entries(lst):
        out = []
        for e in lst:
            infl = 0.40 * e["R"] + 0.20 * e["S"] + 0.25 * e["H"] + 0.15 * e["A"]
            out.append((tuple(d.lower() for d in e.get("domains", [])), e["name"].lower(),
                        0.5 + (infl - 1.0) / 4.0))
        return out
    glob = entries(reg.get("global", []))
    return {r: glob + entries(lst) for r, lst in reg.get("regions", {}).items()}


def source_weight(item, sources):
    """Influence weight of the item's source: URL domain match first, then
    source-name match; unlisted sources get BUZZ_UNLISTED."""
    host = urllib.parse.urlparse(str(item.get("url") or "")).netloc.lower()
    host = host[4:] if host.startswith("www.") else host
    name = str(item.get("source") or "").lower()
    best = None
    for domains, nm, w in sources:
        if host and any(host == d or host.endswith("." + d) for d in domains):
            return w
        if best is None and nm and (nm == name or (len(nm) > 3 and nm in name)):
            best = w
    return best if best is not None else BUZZ_UNLISTED


IG_ENABLED = True      # regional design (methods 1+2+3) live 2026-10-30; inert until instagram.json exists
IG_BLEND = 0.30        # share of THAT region's Instagram heat in its Engagement (regions without a signal: no blend)
IG_SHRINK_K = 5.0      # pseudo-posts at 0.5 for a thin Gucci sample


IG_GUCCI_RE = re.compile(r"gucci|구찌|グッチ|古驰|古馳|กุชชี่", re.I)
IG_CITY_REGION = {   # method 2: caption place/market words -> GMAI block (lower-cased substring match)
    "NEA": ["seoul", "서울", "tokyo", "東京", "도쿄", "osaka", "kyoto", "shanghai", "上海", "beijing", "北京",
            "hong kong", "香港", "taipei", "台北", "chengdu", "shenzhen", "macau", "korea", "japan", "china",
            "taiwan", "한국", "일본", "중국"],
    "SEA": ["bangkok", "กรุงเทพ", "singapore", "jakarta", "manila", "kuala lumpur", "hanoi", "ho chi minh",
            "thailand", "indonesia", "philippines", "vietnam", "malaysia", "bali"],
    "NA": ["new york", "nyc", "los angeles", "beverly hills", "rodeo drive", "miami", "las vegas", "chicago",
           "toronto", "san francisco", "wooster"],
    "EU": ["milan", "milano", "paris", "london", "rome", "roma", "florence", "firenze", "venice", "venezia",
           "berlin", "munich", "madrid", "cannes", "amsterdam", "zurich", "montenapoleone", "bond street"],
}
IG_SCRIPT_REGION = [(re.compile(r"[가-힣぀-ヿ一-鿿]"), "NEA"), (re.compile(r"[฀-๿]"), "SEA")]


def ig_caption_regions(caption, amb_aliases):
    """Method 2 assignment of one caption. Priority: ambassador name -> city/market
    word -> title script. Several hits split 1/k (rule E); none -> {} (global,
    diagnostic only - method 3: never borrowed by a region)."""
    c = (caption or "").lower()
    hit = {r for alias, r in amb_aliases if alias in c}
    if not hit:
        hit = {r for r, words in IG_CITY_REGION.items() if any(w in c for w in words)}
    if not hit:
        hit = {r for rx, r in IG_SCRIPT_REGION if rx.search(c)}
    return {r: 1.0 / len(hit) for r in hit}


def _ig_rate(m, n, ratios, pooled):
    """x = min(likes + 2*comments, n) with hidden likes imputed by the ratio estimator."""
    c = m.get("comments")
    if not n or c is None:
        return None, False
    likes, imputed = m.get("likes"), False
    if likes is None:
        rs = ratios or pooled
        if not rs:
            return None, False
        likes, imputed = c * rs[len(rs) // 2], True
    return min(likes + 2.0 * c, n), imputed


def _ig_pool(us_ws):
    sw = sum(w for _, w in us_ws)
    sw2 = sum(w * w for _, w in us_ws)
    n_eff = sw * sw / sw2 if sw2 > EPS else 0.0
    s = sum(w * u for u, w in us_ws) / sw
    return (n_eff * s + IG_SHRINK_K * 0.5) / (n_eff + IG_SHRINK_K), n_eff


def ig_heat_from(brands, ambassadors, end):
    """Regional Instagram heat (§3.2c-ig, v2.6) from the parsed 30-day window.
    brands: {brand: {followers, posts{id: post}}}; ambassadors: [{region, followers, posts{id: post}, aliases}].
    Method 1 - ambassador: each Gucci post's mid-rank percentile among ALL of that
      account's posts in the window (same account => follower size controlled);
      region = the person's audience block ('global' -> caption).
    Method 2 - brand: Gucci's official posts ranked among peer-brand posts (EB-shrunk
      rates), assigned to blocks by caption; unassigned posts are not used.
    Method 3 - a block with no pair gets no entry (caller blends nothing).
    Returns {region: {heat, n_eff, amb_posts, brand_posts, imputed_share}}."""
    amb_aliases = [(al.lower(), a["region"]) for a in ambassadors for al in a.get("aliases", [])
                   if a.get("region") in REGION_WEIGHTS]
    pairs = {r: [] for r in REGION_WEIGHTS}
    cnt = {r: [0, 0, 0] for r in REGION_WEIGHTS}   # amb, brand, imputed

    def add(regions, u, w, kind, imputed):
        for r, share in regions.items():
            if r in pairs:
                pairs[r].append((u, w * share))
                cnt[r][kind] += 1
                cnt[r][2] += int(imputed)

    # ---- method 1: ambassadors
    for a in ambassadors:
        n = a.get("followers")
        posts = list(a.get("posts", {}).values())
        ratios = sorted(m["likes"] / m["comments"] for m in posts if m.get("likes") is not None and m.get("comments"))
        rates = []
        for m in posts:
            x, imp = _ig_rate(m, n, ratios, ratios)
            if x is not None:
                rates.append((x / n, m, imp))
        if len(rates) < 5 or not any(IG_GUCCI_RE.search(m.get("caption", "")) for _, m, _ in rates):
            continue
        allr = sorted(r for r, _, _ in rates)
        if all(IG_GUCCI_RE.search(m.get("caption", "")) for _, m, _ in rates):
            continue   # no own baseline to compare against
        for r, m, imp in rates:
            if not IG_GUCCI_RE.search(m.get("caption", "")):
                continue
            lo, hi = bisect.bisect_left(allr, r), bisect.bisect_right(allr, r)
            u = (lo + 0.5 * (hi - lo)) / len(allr)
            regions = {a["region"]: 1.0} if a.get("region") in REGION_WEIGHTS else ig_caption_regions(m.get("caption"), amb_aliases)
            add(regions, u, recency_weight(m.get("published_at"), end), 0, imp)

    # ---- method 2: official brand posts
    if "Gucci" in brands and len(brands) >= 3:
        ratios = {b: sorted(m["likes"] / m["comments"] for m in a["posts"].values()
                            if m.get("likes") is not None and m.get("comments")) for b, a in brands.items()}
        pooled = sorted(r for rs in ratios.values() for r in rs)
        rows = []
        for b, a in brands.items():
            for m in a["posts"].values():
                x, imp = _ig_rate(m, a.get("followers"), ratios.get(b), pooled)
                if x is not None:
                    rows.append((b, m, x, a["followers"], imp))
        if rows:
            al, be = fit_beta([(x, n) for _, _, x, n, _ in rows])
            post = sorted((x + al) / (n + al + be) for _, _, x, n, _ in rows)
            for b, m, x, n, imp in rows:
                if b != "Gucci":
                    continue
                regions = ig_caption_regions(m.get("caption"), amb_aliases)
                if not regions:
                    continue
                r = (x + al) / (n + al + be)
                lo, hi = bisect.bisect_left(post, r), bisect.bisect_right(post, r)
                add(regions, (lo + 0.5 * (hi - lo)) / len(post), recency_weight(m.get("published_at"), end), 1, imp)

    out = {}
    for r, pr in pairs.items():
        if not pr:
            continue   # method 3
        heat, n_eff = _ig_pool(pr)
        k = cnt[r][0] + cnt[r][1]
        out[r] = {"heat": round(heat, 4), "n_eff": round(n_eff, 1), "amb_posts": cnt[r][0],
                  "brand_posts": cnt[r][1], "imputed_share": round(cnt[r][2] / k, 3)}
    return out


def ig_heat(root, date_str):
    """Load the 30-day instagram.json window (latest metrics per post win) and
    compute regional heat. None when no Instagram data exists at all."""
    end = date.fromisoformat(date_str)
    brands, ambs, seen_amb = {}, {}, False
    roster_aliases = {}
    rp = Path(root) / "data" / "sources" / "ig_ambassadors.json"
    if rp.exists():
        with open(rp, "r", encoding="utf-8") as fh:
            roster_aliases = {a["handle"]: a.get("aliases", []) for a in json.load(fh).get("accounts", [])}
    for k in range(ENG_REF_DAYS - 1, -1, -1):
        f = Path(root) / "data" / "engagement" / (end - timedelta(days=k)).isoformat() / "instagram.json"
        if not f.exists():
            continue
        with open(f, "r", encoding="utf-8") as fh:
            d = json.load(fh) or {}
        for brand, a in (d.get("accounts") or {}).items():
            b = brands.setdefault(brand, {"followers": None, "posts": {}})
            b["followers"] = a.get("followers") or b["followers"]
            for m in a.get("posts", []):
                b["posts"][m["id"]] = m
        for a in d.get("ambassadors") or []:
            seen_amb = True
            e = ambs.setdefault(a["handle"], {"region": a.get("region"), "followers": None, "posts": {},
                                              "aliases": roster_aliases.get(a["handle"], [])})
            e["followers"] = a.get("followers") or e["followers"]
            for m in a.get("posts", []):
                e["posts"][m["id"]] = m
    if not brands and not seen_amb:
        return None
    return ig_heat_from(brands, list(ambs.values()), end)

SOV_PRIOR = 10  # pseudo-mentions at the neutral share (small-sample shrinkage, §3.2d)


def compute_sov(mention_counts, neutral=0.125):
    """Shrunk share: (gucci + K·neutral) / (total + K). With the typical 5-20
    symmetric mentions per region, a raw ratio swings 0↔1 on one article; the
    prior pulls thin days toward neutral and lets real volume dominate."""
    if not mention_counts:
        return neutral, False
    gucci = mention_counts.get("Gucci")
    if gucci is None:
        return neutral, False
    peers = sum(v or 0 for k, v in mention_counts.items() if k != "Gucci")
    total = (gucci or 0) + peers
    if total <= 0:
        return neutral, False
    return ((gucci or 0) + SOV_PRIOR * neutral) / (total + SOV_PRIOR), True


def compute_region(items, sent_by_id, mention_counts, ref_day, baseline_v, neutral=0.125,
                   eng_items=None, buzz_sources=None, baseline_w=None, buzz_items=None,
                   trend=None, disagree=None):
    """Return the full component breakdown for one region (§3.1-3.3 v2).
    eng_items: metric-only items (collect_engagement.py) that feed Engagement
    and nothing else. trend: trailing mean NSS of the region; disagree: measured
    share of items a second blind labelling scored differently (§3.2f)."""
    weights, wsm = [], 0.0
    scored_items = []                        # (weight, value, outlet, label confidence)
    weng_num, weng_den = 0.0, 0.0            # metric-bearing items only
    v_today = 0.0                            # multi-channel volume (Buzz input)
    v_today_w = 0.0                          # same, source-influence weighted (§3.2b v2.4)
    channel_mix = {"news": 0, "sns": 0, "community": 0}
    buzz_listed = 0                          # items matched in buzz_registry.json
    counts = {"pos": 0, "neu": 0, "neg": 0}
    matched = 0                              # items with a sentiment record
    tag_impact = {}                          # signal_tag -> Σ(w·s·mag)
    for it in items:
        w = item_weight(it, ref_day)
        rec = sent_by_id.get(str(it.get("id")), {})
        if rec:
            matched += 1
        s = rec.get("sentiment", 0) or 0
        mag = rec.get("magnitude", 0.5) or 0.5
        s = 1 if s > 0 else (-1 if s < 0 else 0)
        counts["pos" if s > 0 else ("neg" if s < 0 else "neu")] += 1
        if rec:                              # an unlabelled item says nothing about mood
            weights.append(w)
            scored_items.append((w, s * mag, str(it.get("source") or it.get("id")), rec.get("confidence")))
        wsm += w * s * mag
        if s != 0:
            for tag in rec.get("signal_tags") or []:
                tag_impact[tag] = tag_impact.get(tag, 0.0) + w * s * mag
        ratio = engagement_ratio(it)
        if ratio is not None:
            weng_num += w * ratio
            weng_den += w
        ch = source_channel(it)
        channel_mix[ch] += 1
        sw = source_weight(it, buzz_sources) if buzz_sources is not None else 1.0
        buzz_listed += sw != BUZZ_UNLISTED
        rw = CHANNEL_WEIGHTS[ch] * recency_weight(it.get("published_at"), ref_day)
        v_today += rw
        v_today_w += rw * sw

    # §3.2b v2.4 broad scan: registry-wide news scan + earned SNS posts add to
    # the weighted volume only (reports never read them).
    seen = {str(it.get("title", "")).strip().lower() for it in items}
    buzz_scan_n = 0
    for it in buzz_items or []:
        key = str(it.get("title", "")).strip().lower()
        if key and key in seen:
            continue
        seen.add(key)
        rel = 1.0 if it.get("title_match", True) else BUZZ_BODY_ONLY
        rel *= float(it.get("alloc", 1.0))  # fractional region allocation (collect_buzz.allocate)
        sw = source_weight(it, buzz_sources) if buzz_sources is not None else 1.0
        v_today_w += CHANNEL_WEIGHTS[source_channel(it)] * sw * rel * recency_weight(it.get("published_at"), ref_day)
        buzz_scan_n += 1

    # v2.3 (§3.2c): earned-media items scored by eb_percentile() replace the
    # v2.1 ratio whenever present; raw-pool ratios stay as the no-data fallback.
    eng_sources, eng_method, eng_n_eff = {}, "v2.1-ratio", None
    scored = [it for it in (eng_items or []) if it.get("u") is not None]
    if scored:
        by_author = {}
        for it in sorted(scored, key=lambda x: str(x.get("published_at", "")), reverse=True):
            by_author.setdefault(it.get("author") or it.get("id"), []).append(it)
        kept = [it for posts in by_author.values() for it in posts[:ENG_AUTHOR_CAP]]
        ws = [item_weight(it, ref_day) * float(it.get("alloc", 1.0)) for it in kept]  # alloc: region share
        sw, sw2 = sum(ws), sum(w * w for w in ws)
        eng_n_eff = (sw * sw / sw2) if sw2 > EPS else 0.0
        s = sum(w * it["u"] for w, it in zip(ws, kept)) / sw if sw > EPS else 0.5
        # thin samples are pulled toward neutral 0.5 (k pseudo-items)
        weng_num = eng_n_eff * s + ENG_SHRINK_K * 0.5
        weng_den = eng_n_eff + ENG_SHRINK_K
        eng_method = "v2.3-eb-percentile"
        for it in kept:
            src = it.get("platform", "other")
            eng_sources[src] = eng_sources.get(src, 0) + 1

    total_w = sum(weights)
    if total_w <= EPS:
        nss = 0.0
    else:
        nss = wsm / total_w
    # Effective sample size: how many items REALLY carry today's sentiment
    # once recency/tier weighting is applied ((Σw)²/Σw²). eff_n≈1 means one
    # item decides the region — the UI must say so instead of implying breadth.
    sum_w2 = sum(w * w for w in weights)
    eff_n = (total_w * total_w / sum_w2) if sum_w2 > EPS else 0.0
    engagement_known = weng_den > EPS
    engagement = (weng_num / weng_den) if engagement_known else 0.5

    # The weighted series is compared only with its own history: switch to it
    # once BASELINE_MIN_DAYS weighted days exist (no unweighted/weighted mixing).
    hist_w = [v for _, v in (baseline_w or [])]
    weighted = buzz_sources is not None and len(hist_w) >= BASELINE_MIN_DAYS
    history = hist_w if weighted else [v for _, v in baseline_v]
    v_cmp = v_today_w if weighted else v_today
    if len(history) < BASELINE_MIN_DAYS:
        buzz = 0.5
    else:
        mu = sum(history) / len(history)
        var = sum((v - mu) ** 2 for v in history) / len(history)
        sigma = math.sqrt(var)
        buzz = sigmoid((v_cmp - mu) / (sigma + EPS))

    sov, sov_known = compute_sov(mention_counts, neutral)
    nss_adj = shrink_nss(nss, eff_n, trend)
    comp, gmai = score(nss_adj, buzz, engagement, sov, neutral)

    # §3.2f error margin: how far the score could move with an equally good sample.
    var = 0.0
    if total_w > EPS:
        groups = {}
        for w, y, outlet, _ in scored_items:    # items of one outlet are not independent
            groups[outlet] = groups.get(outlet, 0.0) + w * (y - nss)
        m = len(groups)
        v_nss = sum(g * g for g in groups.values()) / total_w ** 2 * (m / (m - 1)) if m > 1 else 1.0
        v_nss += sum(w * w * (disagree if disagree is not None else 1.0 - float(c if c is not None else 0.5))
                     for w, _, _, c in scored_items) / total_w ** 2   # labelling error
        if trend is not None:
            v_nss *= (eff_n / (eff_n + NSS_SHRINK_K)) ** 2
        h = 0.01
        slope = (score(nss_adj + h, buzz, engagement, sov, neutral)[1]
                 - score(nss_adj - h, buzz, engagement, sov, neutral)[1]) / (2 * h)
        var += slope ** 2 * min(v_nss, 1.0)
    else:
        var += (100.0 * W_SENT / 2.0) ** 2
    var += (100.0 * W_ENG) ** 2 / 12.0 / ((eng_n_eff or 0.0) + ENG_SHRINK_K)
    n_sov = sum((mention_counts or {}).values()) + SOV_PRIOR
    d_sov = math.sqrt(sov * (1 - sov) / n_sov)
    var += ((score(nss_adj, buzz, engagement, sov + d_sov, neutral)[1] - gmai)) ** 2
    margin = 1.96 * math.sqrt(var)

    # Marketer-facing driver attribution: each signal tag's contribution to the
    # sentiment component, expressed in index POINTS (Σ over tags of one item's
    # tags each get the full item impact; overlapping tags are a feature — the
    # question answered is "which themes moved the needle", not partitioning).
    tag_pts = []
    if total_w > EPS and tag_impact:
        for tag, imp in tag_impact.items():
            pts = 100.0 * W_SENT * (imp / total_w) / 2.0
            tag_pts.append([tag, round(pts, 2)])
        tag_pts.sort(key=lambda x: x[1])
    drivers = {
        "neg": [p for p in tag_pts if p[1] < 0][:4],
        "pos": [p for p in tag_pts if p[1] > 0][::-1][:4],
    }
    return {
        "GMAI": round(gmai, 2),
        "band": band_of(gmai),
        "margin": round(margin, 2),           # ± points, 95%
        "NSS": round(nss, 4),
        "NSS_adj": round(nss_adj, 4),
        "components": {k: round(v, 4) for k, v in comp.items()},
        "volume": round(buzz, 4),             # how much talk vs the last 30 days, direction-blind
        "sov_share": round(sov, 4),
        # point contribution of each component to the 0-100 index
        # (sums to GMAI; the deterministic basis for regional-gap decomposition)
        "contrib": {
            "sentiment": round(100.0 * W_SENT * comp["sentiment"], 2),
            "buzz": round(100.0 * W_BUZZ * comp["buzz"], 2),
            "engagement": round(100.0 * W_ENG * comp["engagement"], 2),
            "sov": round(100.0 * W_SOV * comp["sov"], 2),
        },
        "sov_known": sov_known,
        "engagement_known": engagement_known,
        "engagement_sources": eng_sources,
        "engagement_method": eng_method,
        "engagement_n_eff": round(eng_n_eff, 1) if eng_n_eff is not None else None,
        "buzz_known": len(history) >= BASELINE_MIN_DAYS,
        "baseline_days": len(history),
        "sentiment_coverage": round(matched / len(items), 3) if items else None,
        "eff_n": round(eff_n, 1),
        "low_evidence": eff_n < 3.0,
        "drivers": drivers,
        "channel_mix": channel_mix,
        "buzz_registry_share": round(buzz_listed / len(items), 3) if (items and buzz_sources is not None) else None,
        "counts": counts,
        "n_items": len(items),
        "v_today": round(v_today, 4),
        "v_today_w": round(v_today_w, 4),
        "buzz_method": "v2.4-influence-weighted" if weighted else "v2.1-count",
        "buzz_weighted_baseline_days": len(hist_w),
        "buzz_scan_items": buzz_scan_n,
    }


def load_baseline(path):
    if not path.exists():
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def prior_gmai(csv_path, region, ref_date_str):
    """Most recent GMAI for region strictly before ref_date_str."""
    if not csv_path.exists():
        return None
    best_day, best_val = None, None
    with open(csv_path, "r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if row.get("region") != region or not row.get("date"):
                continue
            if row["date"] >= ref_date_str:
                continue
            if best_day is None or row["date"] > best_day:
                try:
                    best_day, best_val = row["date"], float(row["GMAI"])
                except (TypeError, ValueError):
                    continue
    return best_val


def prior_components(csv_path, region, ref_date_str):
    """Most recent component row (as 0-1 values) strictly before ref_date_str."""
    if not csv_path.exists():
        return None
    best = None
    with open(csv_path, "r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if row.get("region") != region or not row.get("date"):
                continue
            if row["date"] >= ref_date_str:
                continue
            if best is None or row["date"] > best["date"]:
                best = row
    if not best:
        return None
    try:
        return {"sentiment": float(best["Sentiment"]), "buzz": float(best["BuzzEff"]),
                "engagement": float(best["Engagement"]), "sov": float(best["SOVEff"])}
    except (KeyError, TypeError, ValueError):
        return None


def prior_rows(csv_path, region, ref_date_str, n):
    """The region's last n rows strictly before ref_date_str, oldest first."""
    if not csv_path.exists():
        return []
    with open(csv_path, "r", encoding="utf-8", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r.get("region") == region and "" < (r.get("date") or "") < ref_date_str]
    return sorted(rows, key=lambda r: r["date"])[-n:]


def nss_trend(csv_path, region, date_str):
    vals = [float(r["NSS"]) for r in prior_rows(csv_path, region, date_str, NSS_TREND_DAYS) if r["NSS"]]
    return sum(vals) / len(vals) if len(vals) >= 3 else None


def label_disagreement(root, date_str):
    """Share of a blind second labelling that differs from the first (§3.2f), or None."""
    path = root / "data" / "label_check" / f"{date_str}.json"
    if not path.exists():
        return None
    first = {}
    for region in REGIONS:
        p = root / "data" / "sentiment" / date_str / f"{region}.json"
        if p.exists():
            first.update(load_sentiment(p))
    try:
        second = load_sentiment(path)
    except (ValueError, AttributeError, TypeError):
        return None
    both = [i for i in second if i in first and second[i].get("sentiment") in (-1, 0, 1)]
    if len(both) < 20:
        return None
    return sum(first[i].get("sentiment") != second[i]["sentiment"] for i in both) / len(both)


def fill_blocked_sources(root, date_str, region):
    """A source the scan could not reach today (e.g. HTTP 429) is not silence: reuse what the
    latest of the 3 previous days' 7-day scans saw there. Recency weights still use today's date."""
    def doc(day):
        p = root / "data" / "buzz" / day / f"{region}.json"
        return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}

    def blocked(d):
        return {e.split(":")[0].strip() for e in d.get("errors", []) if re.match(r"[\w.-]+\.\w+:", e)}

    def host(it):
        h = urllib.parse.urlparse(it.get("url") or "").netloc.lower()
        return h[4:] if h.startswith("www.") else h

    today = doc(date_str)
    todo, filled = blocked(today), []
    n_blocked = len(todo)
    for back in range(1, 4):
        if not todo:
            break
        prev = doc((date.fromisoformat(date_str) - timedelta(days=back)).isoformat())
        if not prev:
            continue
        ok = todo - blocked(prev)
        filled += [it for it in prev.get("items", []) if any(host(it) == d or host(it).endswith("." + d) for d in ok)]
        todo -= ok
    return filled, n_blocked, len(todo)


def run(date_str, root):
    root = Path(root)
    ref_day = date.fromisoformat(date_str)
    raw_dir = root / "data" / "raw" / date_str
    sent_dir = root / "data" / "sentiment" / date_str
    index_dir = root / "data" / "index"
    index_dir.mkdir(parents=True, exist_ok=True)
    baseline_path = index_dir / "baseline_30d.json"
    csv_path = index_dir / "gmai_timeseries.csv"

    # Objective SOV file (symmetric per-brand counts) takes precedence over
    # mention_counts derived from Gucci-targeted collection, which are biased.
    sov_path = root / "data" / "sov" / f"{date_str}.json"
    sov_override = {}
    if sov_path.exists():
        with open(sov_path, "r", encoding="utf-8") as f:
            sov_override = (json.load(f) or {}).get("regions", {})

    baseline = load_baseline(baseline_path)
    eng_ref = build_eng_reference(root, date_str)
    buzz_reg = load_buzz_registry(root)
    ig = ig_heat(root, date_str) if IG_ENABLED else None
    disagree = label_disagreement(root, date_str)
    results, missing = {}, []
    for region in REGIONS:
        raw_path = raw_dir / f"{region}.json"
        if not raw_path.exists():
            missing.append(region)
            continue
        items, _ = load_raw(raw_path)
        # Only symmetric counts are valid SOV input. Raw-pool mention_counts come
        # from Gucci-targeted collection and read ~1.0 (Gucci always "wins"), so
        # a region without a symmetric count gets neutral SOV, not that fallback.
        mention_counts = sov_override.get(region) or {}
        sent_path = sent_dir / f"{region}.json"
        sent_by_id = load_sentiment(sent_path) if sent_path.exists() else {}
        history = [(d, v) for d, v in baseline.get(region, []) if d < date_str][-BASELINE_WINDOW:]
        eng_path = root / "data" / "engagement" / date_str / f"{region}.json"
        eng_items = load_raw(eng_path)[0] if eng_path.exists() else []
        buzz_path = root / "data" / "buzz" / date_str / f"{region}.json"
        buzz_items = load_raw(buzz_path)[0] if buzz_path.exists() else []
        filled, n_blocked, n_open = fill_blocked_sources(root, date_str, region)
        buzz_items += filled
        buzz_items += [it for it in eng_items if it.get("media", "earned") == "earned"]
        owned_u = []
        for it in eng_items:
            u = eb_percentile(it, eng_ref)
            if it.get("media", "earned") == "earned":
                it["u"] = u
            elif u is not None:
                owned_u.append(u)   # brand-owned: diagnostic only, not regional reaction
        results[region] = compute_region(items, sent_by_id, mention_counts, ref_day, history,
                                         neutral=sov_neutral(root), eng_items=eng_items,
                                         buzz_sources=buzz_reg.get(region),
                                         baseline_w=[(d, v) for d, v in baseline.get(region + "@w", [])
                                                     if d < date_str][-BASELINE_WINDOW:],
                                         buzz_items=buzz_items,
                                         trend=nss_trend(csv_path, region, date_str), disagree=disagree)
        results[region]["buzz_blocked_sources"] = n_blocked
        results[region]["buzz_filled_items"] = len(filled)
        results[region]["buzz_unfilled_sources"] = n_open
        results[region]["sov_source"] = "objective" if mention_counts else "missing-neutral"
        results[region]["owned_engagement"] = round(sum(owned_u) / len(owned_u), 4) if owned_u else None
        if ig and region in ig:          # method 3: blend only where THIS block has an Instagram signal
            res = results[region]
            e = (1 - IG_BLEND) * res["components"]["engagement"] + IG_BLEND * ig[region]["heat"]
            res["components"]["engagement"] = round(e, 4)
            res["contrib"]["engagement"] = round(100.0 * W_ENG * e, 2)
            res["GMAI"] = round(sum(res["contrib"].values()), 2)
            res["band"] = band_of(res["GMAI"])
            res["engagement_known"] = True
            res["instagram_heat"] = {**ig[region], "blend": IG_BLEND, "method": "v2.6-regional"}

    if not results:
        print(f"ERROR: no region data found under {raw_dir}", file=sys.stderr)
        return 1

    # Global composite over available blocks, weights renormalized.
    wsum = sum(REGION_WEIGHTS[r] for r in results)
    global_gmai = sum(REGION_WEIGHTS[r] / wsum * results[r]["GMAI"] for r in results)
    global_gmai = round(global_gmai, 2)
    global_margin = round(math.sqrt(sum((REGION_WEIGHTS[r] / wsum * results[r]["margin"]) ** 2 for r in results)), 2)

    # Deltas vs most recent prior rows (before touching the CSV).
    deltas = {}
    for region in list(results) + ["GLOBAL"]:
        cur = global_gmai if region == "GLOBAL" else results[region]["GMAI"]
        prev = prior_gmai(csv_path, region, date_str)
        deltas[region] = None if prev is None else round(cur - prev, 2)

    # A move smaller than the combined error of both days is not a move the data can show.
    clear = {}
    for region in deltas:
        prev = prior_rows(csv_path, region, date_str, 1)
        pm = float(prev[0].get("margin") or 0) if prev else 0
        m = global_margin if region == "GLOBAL" else results[region]["margin"]
        clear[region] = abs(deltas[region]) > math.hypot(m, pm) if pm and deltas[region] is not None else None

    # Delta attribution: how many index points each component contributed to
    # today's move (exact per region; global = region-weighted aggregate,
    # exact when the same region set exists on both days).
    comp_w = {"sentiment": W_SENT, "buzz": W_BUZZ, "engagement": W_ENG, "sov": W_SOV}
    for region, res in results.items():
        prev_c = prior_components(csv_path, region, date_str)
        res["delta_attrib"] = None if prev_c is None else {
            k: round(100.0 * comp_w[k] * (res["components"][k] - prev_c[k]), 2)
            for k in comp_w}
    global_attrib = None
    if all(res.get("delta_attrib") for res in results.values()):
        global_attrib = {
            k: round(sum(REGION_WEIGHTS[r] / wsum * results[r]["delta_attrib"][k]
                         for r in results), 2)
            for k in comp_w}

    # Triggers per §3.5 — structured (for the app to localize) + legacy text.
    triggers, triggers_v2 = [], []
    if deltas["GLOBAL"] is not None and abs(deltas["GLOBAL"]) >= 7:
        triggers.append(f"GLOBAL |Δ| ≥ 7pt (Δ={deltas['GLOBAL']:+.2f})")
        triggers_v2.append({"code": "global_delta", "delta": deltas["GLOBAL"]})
    for region, res in results.items():
        if deltas.get(region) is not None and deltas[region] <= -10:
            triggers.append(f"{region} dropped ≥ 10pt (Δ={deltas[region]:+.2f})")
            triggers_v2.append({"code": "region_drop", "region": region, "delta": deltas[region]})
        if res["band"] == "경고":
            triggers.append(f"{region} in 경고 band (GMAI={res['GMAI']})")
            triggers_v2.append({"code": "band_alert", "region": region, "gmai": res["GMAI"]})

    # Rewrite CSV: keep prior rows for other dates, replace today's (idempotent re-run).
    rows = []
    if csv_path.exists():
        with open(csv_path, "r", encoding="utf-8", newline="") as f:
            rows = [r for r in csv.DictReader(f) if r.get("date") != date_str]
    for region in REGIONS:
        if region not in results:
            continue
        res = results[region]
        rows.append({
            "date": date_str, "region": region, "GMAI": f"{res['GMAI']:.2f}",
            "NSS": f"{res['NSS']:.4f}", "Buzz": f"{res['volume']:.4f}",
            "Engagement": f"{res['components']['engagement']:.4f}",
            "SOV": f"{res['sov_share']:.4f}",
            "delta": "" if deltas[region] is None else f"{deltas[region]:+.2f}",
            "band": res["band"],
            "Sentiment": f"{res['components']['sentiment']:.4f}", "BuzzEff": f"{res['components']['buzz']:.4f}",
            "SOVEff": f"{res['components']['sov']:.4f}", "margin": f"{res['margin']:.2f}",
        })
    global_sent = sum(REGION_WEIGHTS[r] / wsum * results[r]["components"]["sentiment"] for r in results)
    rows.append({
        "date": date_str, "region": "GLOBAL", "GMAI": f"{global_gmai:.2f}",
        "NSS": "", "Buzz": "", "Engagement": "", "SOV": "",
        "delta": "" if deltas["GLOBAL"] is None else f"{deltas['GLOBAL']:+.2f}",
        "band": band_of(global_gmai), "margin": f"{global_margin:.2f}",
    })
    rows.sort(key=lambda r: (r["date"], r["region"] == "GLOBAL", r["region"]))
    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_HEADER)
        writer.writeheader()
        writer.writerows(rows)

    # Update 30-day baseline (replace today's entry if re-run, trim window).
    for region, res in results.items():
        entries = [e for e in baseline.get(region, []) if e[0] != date_str]
        entries.append([date_str, res["v_today"]])
        entries.sort(key=lambda e: e[0])
        baseline[region] = entries[-(BASELINE_WINDOW * 2):]
        if res.get("v_today_w") is not None and res.get("buzz_registry_share") is not None:
            wk = region + "@w"
            went = [e for e in baseline.get(wk, []) if e[0] != date_str] + [[date_str, res["v_today_w"]]]
            baseline[wk] = sorted(went, key=lambda e: e[0])[-(BASELINE_WINDOW * 2):]
    with open(baseline_path, "w", encoding="utf-8") as f:
        json.dump(baseline, f, ensure_ascii=False, indent=2)

    # Snapshot.
    snapshot = {
        "date": date_str,
        "method": "v3.0",
        "label_disagreement": None if disagree is None else round(disagree, 3),
        "regions": {
            r: {**{k: v for k, v in res.items() if k != "v_today"}, "delta": deltas[r], "delta_clear": clear[r]}
            for r, res in results.items()
        },
        "global": {
            "GMAI": global_gmai,
            "band": band_of(global_gmai),
            "margin": global_margin,
            "delta": deltas["GLOBAL"],
            "delta_clear": clear["GLOBAL"],
            "delta_attrib": global_attrib,
            "sentiment_weighted": round(global_sent, 4),
        },
        "missing_blocks": missing,
        "triggers": triggers,
        "triggers_v2": triggers_v2,
        "region_weights_used": {r: round(REGION_WEIGHTS[r] / wsum, 4) for r in results},
    }
    snap_path = index_dir / f"{date_str}.json"
    with open(snap_path, "w", encoding="utf-8") as f:
        json.dump(snapshot, f, ensure_ascii=False, indent=2)

    # Compact results table.
    print(f"GMAI {date_str}")
    print(f"{'region':<8}{'GMAI':>8}{'NSS':>9}{'Buzz':>7}{'Eng':>7}{'SOV':>7}{'delta':>8}{'±':>6}  band")
    for region in REGIONS:
        if region not in results:
            continue
        res, c = results[region], results[region]["components"]
        d = "-" if deltas[region] is None else f"{deltas[region]:+.2f}"
        print(f"{region:<8}{res['GMAI']:>8.2f}{res['NSS']:>9.4f}{c['buzz']:>7.3f}"
              f"{c['engagement']:>7.3f}{c['sov']:>7.3f}{d:>8}{res['margin']:>6.1f}  {res['band']}")
    dg = "-" if deltas["GLOBAL"] is None else f"{deltas['GLOBAL']:+.2f}"
    print(f"{'GLOBAL':<8}{global_gmai:>8.2f}{'':>9}{'':>7}{'':>7}{'':>7}{dg:>8}{global_margin:>6.1f}  {band_of(global_gmai)}")
    if missing:
        print(f"missing blocks (weights renormalized): {', '.join(missing)}")
    if triggers:
        print("TRIGGERS:")
        for t in triggers:
            print(f"  - {t}")
    else:
        print("triggers: none")
    print(f"snapshot: {snap_path}")
    return 0


def rebuild(root):
    """Re-score the whole series with the current formula. Rows older than the kept raw
    data are converted from their measured columns; the rest is recomputed from the files."""
    root = Path(root)
    csv_path = root / "data" / "index" / "gmai_timeseries.csv"
    with open(csv_path, "r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    full = sorted(d.name for d in (root / "data" / "raw").iterdir() if (root / "data" / "sentiment" / d.name).exists())
    last, out = {}, []
    for day in sorted({r["date"] for r in rows if r["date"] not in full}):
        today = {r["region"]: r for r in rows if r["date"] == day and r["region"] != "GLOBAL"}
        vals = {}
        for region, r in today.items():
            nss, vol, eng, share = (float(r[k]) for k in ("NSS", "Buzz", "Engagement", "SOV"))
            neutral = 1.0 / 19
            if day < SOV_COMPARABLE_FROM:
                share = neutral                      # those counts were not comparable
            comp, val = score(nss, vol, eng, share, neutral)   # sample size not kept: no shrinkage, no margin
            vals[region] = round(val, 2)
            r.update(GMAI=f"{val:.2f}", band=band_of(val), Sentiment=f"{comp['sentiment']:.4f}",
                     BuzzEff=f"{comp['buzz']:.4f}", SOVEff=f"{comp['sov']:.4f}", margin="")
        ws = sum(REGION_WEIGHTS[x] for x in vals)
        g = sum(REGION_WEIGHTS[x] / ws * v for x, v in vals.items())
        vals["GLOBAL"] = round(g, 2)
        today["GLOBAL"] = {"date": day, "region": "GLOBAL", "GMAI": f"{g:.2f}", "band": band_of(g)}
        for region, r in today.items():
            r["delta"] = f"{vals[region] - last[region]:+.2f}" if region in last else ""
            out.append(r)
        last.update(vals)
    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CSV_HEADER, restval="", extrasaction="ignore")
        w.writeheader()
        w.writerows(out)
    for day in full:
        run(day, root)
    return 0


def selftest():
    """Reproduce methodology §3.6 (v3). PASS → exit 0, FAIL → exit 2."""
    ref = date(2026, 1, 2)
    items = [
        {"id": "i1", "tier": "T1", "source_type": "news", "published_at": "2026-01-02"},
        {"id": "i2", "tier": "T3", "source_type": "community", "published_at": "2026-01-01",
         "reach": 50000, "likes": 300, "comments": 20, "shares": 10},
        {"id": "i3", "tier": "T2", "source_type": "news", "published_at": "2026-01-02"},
    ]
    sent = {
        "i1": {"sentiment": 1, "magnitude": 1.0},
        "i2": {"sentiment": -1, "magnitude": 0.5},
        "i3": {"sentiment": 0, "magnitude": 0.5},
    }
    total_w = wsm = 0.0
    weng_num = weng_den = 0.0
    v_today = 0.0
    for it in items:
        w = item_weight(it, ref)
        rec = sent[it["id"]]
        total_w += w
        wsm += w * rec["sentiment"] * rec["magnitude"]
        ratio = engagement_ratio(it)
        if ratio is not None:
            weng_num += w * ratio
            weng_den += w
        v_today += CHANNEL_WEIGHTS[source_channel(it)] * recency_weight(it.get("published_at"), ref)
    nss = wsm / total_w
    engagement = weng_num / weng_den
    _, gmai = score(nss, 0.62, engagement, 0.18, 1.0 / 9)

    checks = [
        ("NSS", nss, 0.4170, 0.005),
        ("V_today", v_today, 2.4762, 0.01),
        ("Engagement", engagement, 0.37, 0.005),
        ("GMAI_NEA", gmai, 62.38, 0.2),
        ("neutral brand", score(0, 0.5, 0.5, 1 / 19, 1 / 19)[1], 50, 1e-6),
        ("loud scandal minus quiet scandal", min(0, score(-0.7, 0.95, 0.5, 0.15, 1 / 19)[1] - score(-0.7, 0.2, 0.5, 0.15, 1 / 19)[1]), -5.25, 0.01),
        ("loud praise minus quiet praise", score(0.7, 0.95, 0.5, 0.05, 1 / 19)[1] - score(0.7, 0.2, 0.5, 0.05, 1 / 19)[1], 5.25, 0.01),
        ("thin-sample shrinkage", shrink_nss(-1.0, 1.0, -0.2), -0.4, 1e-9),
    ]
    ok_all = True
    for name, got, target, tol in checks:
        ok = abs(got - target) <= tol
        ok_all = ok_all and ok
        print(f"selftest §3.6 v3: {name}={got:.4f} (target {target}±{tol}) {'ok' if ok else 'MISMATCH'}")
    # §3.2c-ig regional Instagram fixture: a Korean ambassador whose Gucci post out-performs
    # her own baseline (NEA up), @gucci posts captioned Milan vs Seoul, nothing for SEA/NA.
    end = date(2026, 1, 2)
    mk = lambda i, likes, c, cap, d="2026-01-01": {"id": i, "likes": likes, "comments": c, "caption": cap, "published_at": d}
    amb = [{"region": "NEA", "followers": 1_000_000, "aliases": ["ningning"], "posts": {f"a{i}": mk(f"a{i}", 20000 + 1000 * i, 500, "daily") for i in range(6)}}]
    amb[0]["posts"]["g1"] = mk("g1", 60000, 2000, "with #Gucci in Seoul")
    brands = {b: {"followers": 50_000_000, "posts": {f"{b}{i}": mk(f"{b}{i}", 200000, 3000, "look") for i in range(5)}}
              for b in ("Louis Vuitton", "Prada")}
    brands["Gucci"] = {"followers": 50_000_000, "posts": {"m1": mk("m1", 400000, 9000, "Milano show"),
                                                          "s1": mk("s1", 350000, 6000, "Seoul pop-up"),
                                                          "x1": mk("x1", 300000, 5000, "new campaign")}}
    ig = ig_heat_from(brands, amb, end)
    ig_ok = (set(ig) == {"NEA", "EU"} and ig["NEA"]["heat"] > 0.5 and ig["EU"]["heat"] > 0.5
             and ig["NEA"]["amb_posts"] == 1 and ig["NEA"]["brand_posts"] == 1 and ig["EU"]["brand_posts"] == 1)
    ok_all = ok_all and ig_ok
    print(f"selftest §3.2c-ig regional: {ig} {'ok' if ig_ok else 'MISMATCH'}")
    print("PASS" if ok_all else "FAIL")
    return 0 if ok_all else 2


def main():
    if sys.stdout.encoding and sys.stdout.encoding.lower() not in ("utf-8", "utf8"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Compute the GMAI index (methodology/gmai-formula.md).")
    parser.add_argument("date", nargs="?", help="YYYY-MM-DD")
    parser.add_argument("--root", default=".", help="project root (default: current directory)")
    parser.add_argument("--selftest", action="store_true", help="reproduce the §3.6 regression example")
    parser.add_argument("--rebuild", action="store_true", help="re-score the whole time series")
    args = parser.parse_args()

    if args.selftest:
        sys.exit(selftest())
    if args.rebuild:
        sys.exit(rebuild(args.root))
    if not args.date:
        parser.error("date is required unless --selftest")
    try:
        date.fromisoformat(args.date)
    except ValueError:
        parser.error(f"invalid date: {args.date}")
    sys.exit(run(args.date, args.root))


if __name__ == "__main__":
    main()

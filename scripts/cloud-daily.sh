#!/usr/bin/env bash
# Gucci Intelligence — cloud daily cycle (GitHub Actions, Ubuntu).
# Mirrors scripts/daily-update.bat: news -> daily-gucci -> daily-brief,
# Mondays add products + weekly, then retention + static export.
set -uo pipefail
cd "$(dirname "$0")/.."

# Pin the cycle date at START. A run that crosses midnight (KST) must validate
# against the date the brief was generated for, not the wall-clock date at gate
# time — otherwise the honesty gate below false-fails and aborts a good cycle.
START_DAY=${CYCLE_DAY:-$(date +%F)}
# Two phases so that PUBLISHING never waits on optional work:
#   core   - news, daily-gucci, daily-brief, figures, gate, export  (must succeed)
#   extras - cd-watch, weekly-review, special, products, weekly-luxury (time-boxed,
#            run AFTER core has been published; failure/timeout cannot hurt the site)
# On 2026-11-11 the single-phase version finished core at 08:37 KST, then the
# optional steps ran into the 170-min job timeout and nothing was published.
PHASE=${1:-core}

# methodology/ ships in the repository (public, as originally). Fail loudly if a checkout lacks it.
if [ ! -f methodology/gmai-formula.md ]; then
  echo "ERROR: methodology/gmai-formula.md missing from the checkout" >&2
  exit 1
fi

# CORE steps must succeed. A failure here (e.g. a revoked/expired auth token
# returning "401 OAuth access token has been revoked") is fatal: we mark the
# run FAILED so the job goes red and the owner is alerted, instead of silently
# republishing yesterday's data as if the cycle succeeded.
CORE_FAILED=0
run_core() {
  echo "===== $1 ($(date +'%F %T')) ====="
  timeout 150m claude -p "$1" --dangerously-skip-permissions || echo "::warning::CORE step exited non-zero: $1"
}

# A core desk only counts as done when its OUTPUT FILES exist. On 2026-12-02
# /daily-gucci ended its turn "waiting on a background re-collection", exited 0,
# and wrote nothing; the cycle published a brief with no index report. Now the
# desk is re-run once when its files are missing, and still-missing = core failure.
#   desk "<command>" <file>...
desk() {
  local cmd=$1; shift
  local try f missing
  for try in 1 2 3; do
    missing=""
    for f in "$@"; do [ -s "$f" ] || missing="$missing $f"; done
    if [ -z "$missing" ]; then
      [ "$try" = 1 ] && echo "skip $cmd (outputs exist)"
      return 0
    fi
    [ "$try" = 3 ] && break
    [ "$try" = 2 ] && echo "::warning::$cmd finished without:$missing — re-running once"
    run_core "$cmd"
  done
  echo "::error::CORE desk produced no output: $cmd (missing:$missing)"
  CORE_FAILED=1
}

export_site() {
  pip install --quiet pillow numpy >/dev/null 2>&1 || true
  python scripts/add_figures.py || echo "WARN: figures failed"
  python scripts/charts.py || echo "WARN: charts failed"
  python app/server.py --port 8790 &
  SRV=$!
  sleep 3
  EXPORT_OUT="$PWD/site_out" python scripts/export_static.py
  kill "$SRV" 2>/dev/null || true
}

# Optional desk, at most once per day: a marker records success so a later run
# (any cron slot) resumes only what is still missing; 3 failed tries give up.
#   run_once <marker-name> <minutes> <command>
EX="data/.extras/$START_DAY"
PENDING=0
run_once() {
  [ -f "$EX/$1.done" ] && { echo "skip $3 (done today)"; return; }
  tries=$(cat "$EX/$1.try" 2>/dev/null || echo 0)
  [ "$tries" -ge 3 ] && { echo "::warning::giving up on $3 after 3 tries today"; return; }
  echo $((tries + 1)) > "$EX/$1.try"
  echo "===== $3 ($(date +'%F %T'), try $((tries + 1))) ====="
  if timeout "${2}m" claude -p "$3" --dangerously-skip-permissions; then
    touch "$EX/$1.done"
  else
    echo "::warning::optional step failed or timed out: $3"
    [ "$tries" -lt 2 ] && PENDING=1
  fi
}

if [ "$PHASE" = "extras" ]; then
  mkdir -p "$EX"
  find data/.extras -mindepth 1 -maxdepth 1 ! -name "$START_DAY" -exec rm -rf {} +
  DOW=$(date -d "$START_DAY" +%u)

  # Mondays (KST): the weekly luxury trend report + product board come FIRST —
  # they are the scheduled deliverables; the rolling desks below can wait.
  if [ "$DOW" = "1" ]; then
    run_once weekly-luxury 100 "/weekly-luxury"
    run_once gucci-products 45 "/gucci-products"
  fi

  # Fridays (KST): the full WEEKLY REVIEW — the dailies are short reads since 2026-10-31.
  if [ "$DOW" = "5" ]; then
    run_once weekly-review 100 "/weekly-review"
  fi

  run_once cd-watch 40 "/cd-watch"

  # Special/Event desk cadence guard: a fresh deep-dive at least every 3 days.
  # Content dates (see special_age.py), NOT os.path.getmtime — a fresh checkout
  # resets every mtime, so an mtime-based age would always read ~0 and never fire.
  if ! python scripts/special_age.py; then
    run_once gucci-special 45 "/gucci-special auto"
  fi

  # all.done = nothing left to retry today (the workflow guard reads it).
  [ "$PENDING" = "0" ] && touch "$EX/all.done"
  export_site
  echo "cloud extras phase complete ($(date +'%F %T'), pending=$PENDING)"
  exit 0
fi

# Resume: a retry after a partial failure skips desks whose output already exists
# (the workflow saves partial data even when core fails).
D=data/reports/daily/$START_DAY
desk "/news-scrap" "data/news/$START_DAY.json"
# Engagement metrics: plain script, never left to an LLM step (which may skip it).
python scripts/collect_engagement.py "$START_DAY" || echo "WARN: engagement collection failed"
python scripts/collect_comments.py "$START_DAY" || echo "WARN: comment collection failed"
python scripts/collect_buzz.py "$START_DAY" || echo "WARN: buzz scan failed"
python scripts/collect_sov.py "$START_DAY" || echo "WARN: sov scan failed"
# Methodology monitoring (writes data/analysis, never touches the index)
pip install --quiet scipy >/dev/null 2>&1 || true
python scripts/analyze_interaction_weights.py "$START_DAY" >/dev/null || echo "WARN: interaction-weight analysis failed"
desk "/daily-gucci" "$D-index-interpretation.md" "$D-gucci-business-review.md" "data/index/$START_DAY.json"
# Integrity gate: when engagement data exists, the index MUST carry the v2.3
# estimator. If the LLM step skipped/used a stale computation, recompute
# deterministically (same inputs -> idempotent) and flag it in the log.
if [ -d "data/engagement/$START_DAY" ] && [ -f "data/index/$START_DAY.json" ]; then
  if ! python -c "import json,sys; d=json.load(open(sys.argv[1],encoding='utf-8'))['regions']; sys.exit(0 if all(r.get('engagement_method')=='v2.3-eb-percentile' for r in d.values()) else 1)" "data/index/$START_DAY.json"; then
    echo "WARN: index lacked engagement v2.3 - recomputing deterministically"
    python scripts/compute_gmai.py "$START_DAY" || echo "WARN: recompute failed"
  fi
fi
desk "/daily-brief" "$D-luxury-brief.md"
# Magazine layout: one photo per section in every report (deterministic, hotlinked og:image).
pip install --quiet pillow numpy >/dev/null 2>&1 || true
python scripts/add_figures.py || echo "WARN: figures failed"
python scripts/charts.py || echo "WARN: charts failed"

# Honesty gate: the cycle only "succeeded" if today's daily brief was actually
# produced. This is the same artifact daily.yml's guard checks. If it is missing
# (auth failure, crash, etc.) abort BEFORE export/publish so the live site is
# never overwritten with stale data under a green checkmark.
START_BRIEF="data/reports/daily/${START_DAY}-luxury-brief.md"
NOW_BRIEF="data/reports/daily/$(date +%F)-luxury-brief.md"
if [ "$CORE_FAILED" != "0" ] || { [ ! -s "$START_BRIEF" ] && [ ! -s "$NOW_BRIEF" ]; }; then
  echo "::error::daily cycle did NOT complete — core_failed=$CORE_FAILED, missing/empty brief (${START_DAY} or $(date +%F)). Aborting before publish."
  exit 1
fi

python scripts/retention_cleanup.py || true

# Static export pulls from a live local server
python app/server.py --port 8790 &
SRV=$!
sleep 3
EXPORT_OUT="$PWD/site_out" python scripts/export_static.py
kill "$SRV" 2>/dev/null || true

echo "cloud daily cycle complete ($(date +'%F %T'))"

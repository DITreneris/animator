#!/usr/bin/env bash
# Rebuild and check Dinner for Two in order; stops at the first failure.
# Steps that need the G3b masters in baseline/ are skipped when those files are absent.
# --release also runs the series gate hoodyz/qa.py, which fails until the five lines are voiced.
set -euo pipefail
cd "$(dirname "$0")"
PY=${PYTHON:-python3}
step(){ echo "== $*"; "$@"; }
skip(){ echo "-- SKIP $1: $2"; }

step "$PY" tools/sums.py --check --skip qa/
{ "$PY" -c 'import sys,cairo,numpy,PIL;print("python",sys.version.split()[0],"| pycairo",cairo.version,"| numpy",numpy.__version__,"| pillow",PIL.__version__)'
  ffmpeg -version | sed -n 1p; echo "node $(node --version)"; } > qa/env.log
cat qa/env.log
step "$PY" tools/check_plan.py --self-test
step "$PY" tools/check_trace.py --self-test
step "$PY" render.py --jobs "${JOBS:-5}"
step "$PY" measure.py
step "$PY" sound.py
step "$PY" audit.py
step "$PY" sheets.py
if [[ -f baseline/Dinner_for_Two_G3b.mp4 && -f baseline/Dinner_for_Two_G3b_clean.mp4 ]]; then
  step "$PY" tools/compare.py
  step "$PY" tools/compare_encoded.py
  step "$PY" pack_inspector.py
  step node tools/test_monitor.js
else
  skip "G3b comparison and inspector" "baseline/ G3b masters are not in git"
fi
step node tools/test_survey.js
step "$PY" tools/grade.py
step "$PY" tools/region_proof.py
if [[ "${1:-}" == --release ]]; then
  step "$PY" ../qa.py review/Dinner_for_Two_G4_1.mp4 504 data/lines.json
else
  skip "series gate ../qa.py" "G5 is open, five lines unvoiced (use --release)"
fi
echo "== tracked files this run rewrote (encoder-dependent files differ between machines):"
git status --short -- . || true

#!/bin/sh
# Umbrella smoke: this repo has no package.blood, so there is no
# blood check/test to run here. What runs: docs/link/median/bench
# gate, python syntax of bench collector, SHA256SUMS verify, and
# (when blood is on PATH) the pinned toolchain version check.
set -eu
cd "$(dirname "$0")"
python3 scripts/docs_check.py
python3 -m py_compile bench/collect.py scripts/docs_check.py scripts/release_gate.py
if [ -f SHA256SUMS ]; then sha256sum --check --strict SHA256SUMS; fi
if command -v blood >/dev/null 2>&1; then
  v="$(blood --version)"
  echo "blood: $v"
  case "$v" in *0.0.28*) ;; *) echo "FAIL: expected Blood 0.0.28" >&2; exit 1;; esac
else
  echo "blood not on PATH; toolchain version unverified in this run"
fi
echo "ci-smoke: 0 failure(s)"

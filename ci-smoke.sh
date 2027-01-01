#!/bin/sh
# Umbrella smoke: the umbrella root has no package.blood, so there
# is no root blood check/test; the one Blood package in-tree,
# tools/release-signing, is checked and tested here. What runs:
# docs/link/median/bench gate, python syntax of bench collector,
# SHA256SUMS completeness + verify, script executable bits, the
# pinned Blood toolchain version check, and blood check/test of
# tools/release-signing. Fail-closed: a missing SHA256SUMS, an
# incomplete manifest, a non-executable gate script, a
# missing/wrong Blood toolchain, or a red signing-tool check/test
# fails the run (no warn-and-continue).
set -eu
cd "$(dirname "$0")"
for s in ci-smoke.sh release-gate.sh; do
  if [ ! -x "$s" ]; then
    echo "FAIL: $s is not executable (workflow invokes ./$s)" >&2
    exit 1
  fi
done
python3 scripts/docs_check.py
python3 -m py_compile bench/collect.py scripts/docs_check.py scripts/release_gate.py
if [ ! -f SHA256SUMS ]; then
  echo "FAIL: SHA256SUMS absent" >&2
  exit 1
fi
python3 - <<'PYEOF'
import os, re, sys
listed = []
for line in open("SHA256SUMS", encoding="utf-8"):
    m = re.fullmatch(r"([0-9a-f]{64})  (.+)" + chr(10), line)
    if not m:
        print(f"FAIL: malformed SHA256SUMS line {line!r}", file=sys.stderr); sys.exit(1)
    listed.append(m.group(2))
if len(listed) != len(set(listed)):
    print("FAIL: SHA256SUMS has duplicate entries", file=sys.stderr); sys.exit(1)
ondisk = []
for dp, dns, fns in os.walk("."):
    dns[:] = [d for d in dns if d not in (".git", "__pycache__")]
    for fn in fns:
        p = os.path.relpath(os.path.join(dp, fn), ".")
        if p != "SHA256SUMS":
            ondisk.append(p)
missing = sorted(set(ondisk) - set(listed))
extra = sorted(set(listed) - set(ondisk))
if missing or extra:
    print(f"FAIL: SHA256SUMS incomplete missing={missing} extra={extra}", file=sys.stderr)
    sys.exit(1)
for required in ("SECURITY.md", "DECISIONS.md"):
    if required not in listed:
        print(f"FAIL: {required} not listed in SHA256SUMS", file=sys.stderr); sys.exit(1)
print(f"SHA256SUMS completeness: {len(listed)} file(s), SECURITY.md+DECISIONS.md listed")
PYEOF
sha256sum --check --strict SHA256SUMS
if ! command -v blood >/dev/null 2>&1; then
  echo "FAIL: blood not on PATH; pinned toolchain unverified" >&2
  exit 1
fi
v="$(blood --version)"
echo "blood: $v"
case "$v" in *0.0.28*) ;; *) echo "FAIL: expected Blood 0.0.28" >&2; exit 1;; esac
(cd tools/release-signing && blood check . && blood test .)
echo "ci-smoke: 0 failure(s)"

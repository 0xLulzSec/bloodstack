#!/usr/bin/env python3
"""Tag-only release gate for the umbrella repo (no package.blood):
tag vX.Y.Z must have a CHANGELOG entry naming X.Y.Z and the tested
Blood toolchain, and SHA256SUMS must verify. Fail-closed."""
import os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def main(tag):
    m = re.fullmatch(r"v(\d+\.\d+\.\d+)", tag or "")
    if not m:
        print(f"FAIL: tag {tag!r} is not vX.Y.Z"); return 1
    ver = m.group(1)
    changelog = open(os.path.join(ROOT, "CHANGELOG.md"), encoding="utf-8").read()
    sec = re.search(rf"^## \[?{re.escape(ver)}\]?.*?(?=^## |\Z)", changelog, re.M | re.S)
    if not sec:
        print(f"FAIL: CHANGELOG.md has no {ver} entry"); return 1
    if "Blood 0.0.28" not in sec.group(0):
        print(f"FAIL: CHANGELOG {ver} entry does not state tested toolchain Blood 0.0.28"); return 1
    if not os.path.exists(os.path.join(ROOT, "SHA256SUMS")):
        print("FAIL: SHA256SUMS absent"); return 1
    r = subprocess.run(["sha256sum", "--check", "--strict", "SHA256SUMS"],
                       cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        print("FAIL: SHA256SUMS does not verify\n" + r.stdout + r.stderr); return 1
    print(f"release-gate: tag {tag} ok (changelog+toolchain+SHA256SUMS)")
    return 0
if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else ""))

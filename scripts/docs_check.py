#!/usr/bin/env python3
"""Umbrella docs/bench gate. No package.blood here: this checks what
actually exists in this repo (links, status claims, benchmark
medians recomputed from raw logs, bench schema consistency, CI pins).
Fail-closed: any mismatch exits 1."""
import json, os, re, statistics, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fails = []
def check(cond, msg):
    print(("ok  " if cond else "FAIL") + " " + msg)
    if not cond: fails.append(msg)
def read(p): return open(os.path.join(ROOT, p), encoding="utf-8").read()

# --- median recompute from raw logs (BLOODSTACK-01/02/05) ---
def rounds(path, key):
    vals = [int(x) for x in re.findall(key + r"=(\d+)", read(path))]
    return vals[0::2], vals[1::2]  # blood, comparator interleaved
b, j = rounds("benchmarks/results-2026-12-31-template-fix.md", "fresh_ns_per_render")
check(len(b) == len(j) and len(b) > 0, f"template rounds paired blood={len(b)} jinja={len(j)}")
check(statistics.median(b) == 39277, f"template fresh median {statistics.median(b)} == 39277")
check(statistics.median(j) == 1067127, f"jinja fresh median {statistics.median(j)} == 1067127")
lines = read("benchmarks/results-2026-12-31-machine2.md").splitlines()[138:]
def tuned(key):
    vals = [int(re.search(key + r"=(\d+)", l).group(1)) for l in lines if key + "=" in l]
    return vals[0::2], vals[1::2]
b, c = tuned("pbkdf2_10k_ns_per_hash")
check(len(b) == len(c) and len(b) > 0, f"pbkdf2 rounds paired blood={len(b)} comparator={len(c)}")
check(statistics.median(c) == 1228364, f"pbkdf2 hashlib median {statistics.median(c)} == 1228364")
check(round(statistics.median([x/y for x, y in zip(b, c)]), 2) == 4.48, "pbkdf2 median per-round ratio 4.48")
b, c = tuned("sha256_64k_ns_per_hash")
check(len(b) == len(c) and len(b) > 0, f"sha256-64k rounds paired blood={len(b)} comparator={len(c)}")
check(round(statistics.median([x/y for x, y in zip(b, c)]), 2) == 6.37, "sha256-64k median per-round ratio 6.37 (not ratio-of-medians 6.43)")
b, c = tuned("sha256_64b_ns_per_hash")
check(len(b) == len(c) and len(b) > 0, f"sha256-64b rounds paired blood={len(b)} comparator={len(c)}")
check(round(statistics.median([x/y for x, y in zip(b, c)]), 3) == 1.584, "sha256-64b median per-round ratio 1.584")

# --- local links ---
broken = []
for dp, dns, fns in os.walk(ROOT):
    dns[:] = [d for d in dns if d not in (".git", "__pycache__")]
    for fn in fns:
        if not fn.endswith((".md", ".html")): continue
        p = os.path.join(dp, fn); t = open(p, encoding="utf-8").read()
        for m in re.finditer(r'\[[^\]\n]{0,200}\]\(([^)\s]{1,300})\)|(?:href|src)="([^"\n]{1,300})"', t):
            u = (m.group(1) or m.group(2)).split()[0].strip("<>")
            if u.startswith(("http", "mailto:", "#", "data:")): continue
            rel = u.split("#")[0]
            if rel and not os.path.exists(os.path.normpath(os.path.join(dp, rel))):
                broken.append(f"{os.path.relpath(p, ROOT)} -> {u}")
check(not broken, f"local links resolve {broken}")

# --- status claims ---
site = read("site/index.html")
core = {"blood-security","bloodstack-auth","bloodstack-i18n","bloodstack-mail",
        "bloodstack-orm","bloodstack-queue","bloodstack-template"}
bad = [m.group(1) for line in site.splitlines()
       for m in [re.search(r"github\.com/0xLulzSec/([a-z0-9-]+)\">", line)]
       if m and "📦 published (pre-release)" in line
       and m.group(1) not in core and m.group(1) != "bloodstack-reference-app"]
check(not bad, f"site published cards only core+reference {bad}")
check("reference-app</a> <span class=\"tag wip\">📦 published (pre-release) 0.1.0" not in site,
      "site reference-app has no invented 0.1.0")
alldocs = ""
for dp, dns, fns in os.walk(ROOT):
    dns[:] = [d for d in dns if d not in (".git", "__pycache__")]
    for fn in fns:
        if os.path.join(dp, fn) == os.path.join(ROOT, "scripts", "docs_check.py"):
            continue  # this gate contains the banned patterns as data
        if fn.endswith((".md", ".html", ".yml", ".yaml", ".sh", ".json", ".txt", ".py", ".blood")):
            alldocs += open(os.path.join(dp, fn), encoding="utf-8").read()
for pat, why in [
    (r"curl[^\n]*" + chr(92)+chr(124) + r"\s*(" + "s"+"h" + chr(124) + "ba"+"sh)", "no pipe-to-shell install"),
    (r"actions/checkout@v\d", "checkout SHA-pinned"),
    (r"github\.com/0xLulzSec/Blood/releases", "no 404 Blood asset URL as download (mentions in prose ok only if not a download)"),
    (r"✅ Shipped packages", "no shipped-packages claim"),
    (r"\b\d+\s+of\s+\d+\b[^\n]{0,40}✅\s*Shipped", "no N-of-M shipped claim"),
    (r"\b\d+\s+(?:listed\s+)?packages?\s+(?:are\s+)?✅\s*Shipped", "no N-packages shipped claim"),
    (r"Shipped gate:\s*\d+", "no shipped-gate count claim"),
    (r"\|\s*`(?:blood-security|bloodstack-[a-z0-9-]+)`[^\n]*\|\s*✅ Shipped\s*\|", "no package-row shipped label"),
    (r"[1-9]\d*\s+QC_PASSED", "no nonzero QC_PASSED count claim"),
    (r"QC_PASSED\s*[:=]\s*[1-9]", "no nonzero QC_PASSED assignment claim"),
    (r"(?i)\b[1-9]\d*\s+of\s+\d+\b[^\n]{0,40}\bshipped\b", "no N-of-M shipped claim (any case)"),
    (r"(?i)\b[1-9]\d*\s+(?:listed\s+)?packages?\s+(?:are\s+)?shipped\b", "no N-packages shipped claim (any case)"),
    (r"(?i)\b[1-9]\d*\s+shipped\b", "no nonzero shipped count claim"),
    (r"(?i)shipped\s*[:=]\s*[1-9]", "no nonzero shipped assignment claim"),
    (r"13 pass", "no stale 13-pass CI snapshot"),
    (r"blood pkg add bloodstack_\w+\s*\n", "no short-name pkg add command"),
]:
    hits = re.findall(pat, alldocs)
    # prose mentioning the 404 asset / checkout@v4 as the problem is allowed
    if "404" in why or "checkout" in why:
        hits = [h for h in hits if "uses:" in h or "curl" in h]
        check("uses: actions/checkout@v" not in alldocs and "0xLulzSec/Blood/releases/download" not in
              read(".github/workflows/ci.yml"), why)
    else:
        check(not hits, f"{why} {hits[:3]}")
check(os.path.exists(os.path.join(ROOT, "benchmarks/compare.py")) or
      "compare.py` does not exist" in alldocs, "compare.py existence matches claim")
check("namespace blood_security" not in read("benchmarks/hash/bench_hash.blood"),
      "hash harness namespace is not blood_security (ERR-002)")
check("hash_unwrap_bytes(blood_security.pbkdf2_sha256" in read("benchmarks/hash/bench_hash.blood"),
      "hash harness unwraps 0.4.0 Result KDF API")

# --- bench schema consistency ---
sys.path.insert(0, os.path.join(ROOT, "bench"))
import importlib.util
spec = importlib.util.spec_from_file_location("collect", os.path.join(ROOT, "bench/collect.py"))
collect = importlib.util.module_from_spec(spec); spec.loader.exec_module(collect)
readme = read("bench/README.md")
for name, meta in collect.WORKLOADS.items():
    check(f"`{name}`" in readme and str(meta["expected_samples"]) != "300",
          f"bench README/collect agree on {name} samples={meta['expected_samples']}")
check(collect.WORKLOADS["sha256_64b"]["batch"] == 100 and "batch=100" in readme,
      "sha256_64b batch=100 in collect and README")
res = json.load(open(os.path.join(ROOT, "bench/results.json")))
check(res.get("schema") == 1 and "historical" in readme,
      "committed results.json labeled historical schema-1")
# collect exact-checksum gate: masked error sample must refuse
try:
    collect.parse_run("correctness " + " ".join(
        f"{k}={v}" for k, v in collect.EXPECTED_CORRECTNESS.items()) +
        "\nsample workload=template_cached_render batch=1 ns=100 checksum=0\n")
    check(False, "collect refuses checksum=0 sample")
except SystemExit:
    check(True, "collect refuses checksum=0 sample")

# --- LIMITS arithmetic ---
t = read("LIMITS.md")
rows = [l for l in t.splitlines() if re.match(r"\| \d+ \|", l)]
check(len(rows) == 216 and "open limits are 197" in t, f"LIMITS rows={len(rows)}, open=197 stated")

# --- CI workflow pins ---
ci = read(".github/workflows/ci.yml")
for needle in ["actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4.4.0",
               "ubuntu-24.04", "anomalyco/blood/releases/download/v0.0.28/blood-0.0.28-linux-x86_64.tar.gz",
               "6722f48ec0407017595c0539682077132385607710f1657e3766884a6483365b",
               "persist-credentials: false", "ci-smoke.sh"]:
    check(needle in ci, f"ci.yml contains {needle[:50]}")
check("blood check" not in ci and "blood test" not in ci,
      "ci.yml does not fake blood check/test on umbrella (no package.blood)")

# --- QC cycle-2 gates: honest counts, DECISIONS/SECURITY, sums, exec bits ---
for doc in ("README.md", "STATE.md", "DECISIONS.md"):
    body = read(doc)
    check("0 shipped" in body and "0 QC_PASSED" in body,
          f"{doc} states 0 shipped, 0 QC_PASSED until Luna QC PASS")
check(os.path.exists(os.path.join(ROOT, "DECISIONS.md")), "DECISIONS.md exists")
check(os.path.exists(os.path.join(ROOT, "SECURITY.md")), "SECURITY.md exists")
sums_path = os.path.join(ROOT, "SHA256SUMS")
check(os.path.exists(sums_path), "SHA256SUMS exists (fail-closed, not skippable)")
if os.path.exists(sums_path):
    listed = []
    malformed = []
    for line in read("SHA256SUMS").splitlines(True):
        m = re.fullmatch(r"([0-9a-f]{64})  (.+)\n", line)
        if m: listed.append(m.group(2))
        else: malformed.append(line[:60])
    check(not malformed, f"SHA256SUMS lines well-formed {malformed[:3]}")
    check(len(listed) == len(set(listed)), "SHA256SUMS has no duplicate entries")
    ondisk = []
    for dp, dns, fns in os.walk(ROOT):
        dns[:] = [d for d in dns if d not in (".git", "__pycache__")]
        for fn in fns:
            rel = os.path.relpath(os.path.join(dp, fn), ROOT)
            if rel != "SHA256SUMS": ondisk.append(rel)
    check(sorted(listed) == sorted(ondisk),
          f"SHA256SUMS completeness listed={len(listed)} ondisk={len(ondisk)} "
          f"missing={sorted(set(ondisk)-set(listed))[:5]} extra={sorted(set(listed)-set(ondisk))[:5]}")
    for required in ("SECURITY.md", "DECISIONS.md"):
        check(required in listed, f"{required} listed in SHA256SUMS")
for script in ("ci-smoke.sh", "release-gate.sh"):
    mode = os.stat(os.path.join(ROOT, script)).st_mode
    check(bool(mode & 0o111) and os.access(os.path.join(ROOT, script), os.X_OK),
          f"{script} executable (workflow invokes ./{script})")
uses = [l.strip().lstrip("- ") for l in ci.splitlines() if l.strip().lstrip("- ").startswith("uses:")]
check(bool(uses) and all(re.fullmatch(r"uses: [^@\s]+@[0-9a-f]{40}(\s+#.*)?", u) for u in uses),
      f"every workflow uses: pinned to 40-char SHA {uses}")
check("./ci-smoke.sh" in ci and "./release-gate.sh" in ci,
      "ci.yml invokes ./ci-smoke.sh and ./release-gate.sh")
smoke = read("ci-smoke.sh")
check("SHA256SUMS absent" in smoke and "blood not on PATH" in smoke
      and "unverified in this run" not in smoke,
      "ci-smoke fail-closed on missing SHA256SUMS/toolchain (no warn-and-continue)")

print(f"\ndocs_check: {len(fails)} failure(s)")
sys.exit(1 if fails else 0)

#!/usr/bin/env python3
"""Fair comparison runner/collector for the Bloodstack benchmark suite.

Builds the Blood harnesses (template/, hash/) in --release mode against
sibling template/security package checkouts, runs both sides interleaved
round by round (side order alternates each round so load drift does not
systematically favour whoever runs first), and computes per-op
p50/p95/p99 (nearest-rank over raw samples), mean, and throughput per
workload, per side, per round -- plus the median across rounds, the
full range, and the median per-round Blood/Python ratio.

Fairness is enforced mechanically, not by convention: each harness emits
a `meta` line per workload and this collector refuses to accept a run
unless both sides report exactly the PROTOCOL below (same warm-up ops,
same sample count, same batch size, monotonic clock on both sides:
Blood std.perf.now_ns, Python time.perf_counter_ns). Correctness lines
must match known-good values and per-sample checksums must be identical
across sides, or no timings are written.

Default output is /tmp, deliberately: a run on a shared/loaded machine
verifies the harness and publishes nothing. A canonical run on a quiet
dedicated machine passes --out explicitly into the repository together
with its raw samples (kept in the JSON).

Standard library only (Jinja2 is needed by the template Python harness
itself, not by this collector).
"""

import argparse
import datetime
import json
import os
import platform
import re
import shutil
import statistics
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

# workload -> suite, warmup_ops, samples, batch. THE protocol: both
# harness sides must report exactly this in their meta lines.
PROTOCOL = {
    "template_cached_render": ("template", 200, 1000, 1),
    "template_fresh_parse_render": ("template", 50, 1000, 1),
    "sha256_64kib": ("hash", 20, 1000, 1),
    "sha256_64b": ("hash", 2000, 1000, 100),
    "sha256_32b": ("hash", 2000, 1000, 100),
    "hmac_sha256_32b": ("hash", 2000, 1000, 100),
    "pbkdf2_sha256_10k": ("hash", 10, 1000, 1),
    "scrypt_n1024": ("hash", 10, 1000, 1),
}

EXPECTED_CORRECTNESS = {
    "template_sample_len": "2922",
    "template_sample_fnv": "718559575",
    "sha256_abc": "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
    "sha256_empty": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "sha256_64k": "4b640d85ab3ba30fd02c9fc9db4a8928f416322ad27022ea58a65aaee68a4df2",
    "sha256_32b": "630dcd2966c4336691125448bbb25b4ff412a49c732db2c8abc1b8581bd710dd",
    "hmac_sha256_32b": "e8499be4f1980d68f13222a418df5cbd97d53fddf590c2108e22d40005b70713",
    "pbkdf2_10k": "56a384014ad36808cc0fab21f7526f986b5b0fe60d1a75cd31b7c80f1823d3de",
    "scrypt_n1024": "ec09f322cc31c048a7a70cfe9edc9d9dd61f5473ef3800a65fd56fa3c84ed6a3",
}

CLOCKS = {"blood": "std.perf.now_ns", "python": "time.perf_counter_ns"}


def percentile_nearest_rank(sorted_values, pct):
    """Nearest-rank percentile: the ceil(pct/100 * n)-th smallest value."""
    n = len(sorted_values)
    rank = max(1, -(-pct * n // 100))  # ceil
    return sorted_values[min(rank, n) - 1]


def parse_run(stdout, side, suites):
    """Parse one harness process output; fail closed on any mismatch."""
    meta, correctness = {}, {}
    samples = {w: [] for w, (s, *_rest) in PROTOCOL.items() if s in suites}
    checksums = {w: [] for w in samples}
    for line in stdout.splitlines():
        parts = line.split()
        if not parts:
            continue
        fields = {}
        for tok in parts[1:]:
            if "=" in tok:
                k, v = tok.split("=", 1)
                fields[k] = v
        if parts[0] == "meta":
            meta[fields["workload"]] = fields
        elif parts[0] == "correctness":
            correctness.update(fields)
        elif parts[0] == "sample":
            name = fields["workload"]
            if name not in samples:
                raise SystemExit(f"{side}: unknown workload {name!r}")
            batch = int(fields["batch"])
            if batch != PROTOCOL[name][3]:
                raise SystemExit(
                    f"{side} {name}: batch {batch} != protocol {PROTOCOL[name][3]}")
            ns = int(fields["ns"])
            if ns <= 0:
                raise SystemExit(
                    f"{side} {name}: non-positive sample ns={ns} "
                    "(monotonic clock must never go backwards or read zero)")
            samples[name].append(ns / batch)  # ns per op
            checksums[name].append(int(fields["checksum"]))
    for name in samples:
        _suite, warmup, want_samples, batch = PROTOCOL[name]
        m = meta.get(name)
        if m is None:
            raise SystemExit(f"{side} {name}: missing meta line")
        got = (int(m["warmup_ops"]), int(m["samples"]), int(m["batch"]))
        if got != (warmup, want_samples, batch):
            raise SystemExit(
                f"{side} {name}: meta warmup/samples/batch {got} != "
                f"protocol {(warmup, want_samples, batch)}; refusing timings")
        if m.get("clock") != CLOCKS[side]:
            raise SystemExit(
                f"{side} {name}: clock {m.get('clock')!r} != {CLOCKS[side]!r}")
        if len(samples[name]) != want_samples:
            raise SystemExit(
                f"{side} {name}: {len(samples[name])} samples, "
                f"expected {want_samples}")
    for key, expected in EXPECTED_CORRECTNESS.items():
        if key in correctness and correctness[key] != expected:
            raise SystemExit(
                f"{side}: correctness {key}={correctness[key]!r}, "
                f"expected {expected!r}; refusing timings")
    return correctness, samples, checksums


def stats_for(per_op_ns, batch):
    ordered = sorted(per_op_ns)
    total_ops = len(per_op_ns) * batch
    total_ns = sum(per_op_ns) * batch
    return {
        "samples": len(per_op_ns),
        "batch": batch,
        "total_ops": total_ops,
        "mean_ns_per_op": round(statistics.fmean(per_op_ns), 1),
        "min_ns_per_op": round(ordered[0], 1),
        "p50_ns_per_op": round(percentile_nearest_rank(ordered, 50), 1),
        "p95_ns_per_op": round(percentile_nearest_rank(ordered, 95), 1),
        "p99_ns_per_op": round(percentile_nearest_rank(ordered, 99), 1),
        "max_ns_per_op": round(ordered[-1], 1),
        "throughput_ops_per_sec": round(total_ops / (total_ns / 1e9), 1),
    }


def find_blood(explicit):
    if explicit:
        return explicit
    if os.environ.get("BLOOD"):
        return os.environ["BLOOD"]
    found = shutil.which("blood")
    if found:
        return found
    candidate = os.path.expanduser("~/.blood/bin/blood")
    if os.access(candidate, os.X_OK):
        return candidate
    raise SystemExit("error: blood binary not found; set BLOOD=/path/to/blood")


def package_version(path):
    try:
        with open(os.path.join(path, "package.blood")) as fh:
            text = fh.read()
    except OSError:
        return None
    m = re.search(r'version:\s*"([^"]+)"', text)
    return m.group(1) if m else None


def toolchain_pin(blood_version):
    """Workspace pin for the toolchain actually measured.

    Derived from `blood --version` (e.g. "blood 0.0.30 (#...)") so the
    harness workspace always pins the binary that builds it; a stale
    hardcoded pin is refused by newer toolchains and would silently
    mislabel the run. Unparseable version output refuses the run.
    """
    m = re.match(r"blood\s+(\d+\.\d+\.\d+)\b", blood_version or "")
    if not m:
        raise SystemExit(
            f"error: cannot parse Blood version from {blood_version!r}; "
            "refusing to guess the workspace toolchain pin")
    return m.group(1)


def build_blood_harnesses(blood, blood_version, template_dir, security_dir,
                          suites, build_dir):
    """Copy packages verbatim into a temp workspace; originals untouched."""
    for src, name in ((template_dir, "bloodstack-template"),
                      (security_dir, "blood-security")):
        if not os.path.isfile(os.path.join(src, "package.blood")):
            raise SystemExit(
                f"error: package not found at {src} (no package.blood); "
                "clone as a sibling checkout or set the --*-dir flag")
        dest = os.path.join(build_dir, name)
        os.makedirs(dest)
        for fn in os.listdir(src):
            if fn.endswith(".blood") and fn != "workspace.blood":
                shutil.copy(os.path.join(src, fn), os.path.join(dest, fn))
        # In a workspace, `toolchain` is root-only: strip from the copy.
        pkg = os.path.join(dest, "package.blood")
        with open(pkg) as fh:
            text = fh.read()
        with open(pkg, "w") as fh:
            fh.write(re.sub(r"(?m)^[ \t]*toolchain:.*\n", "", text))

    members = ["bloodstack-template", "blood-security"]
    harness_defs = {
        "template": ("tpl-bench", "tpl_bench", "bloodstack_template",
                     "../bloodstack-template",
                     os.path.join(HERE, "template", "bench_template.blood")),
        "hash": ("hash-bench", "hash_bench", "blood_security",
                 "../blood-security",
                 os.path.join(HERE, "hash", "bench_hash.blood")),
    }
    bins = {}
    for suite in suites:
        member, namespace, dep_name, dep_path, main_src = harness_defs[suite]
        members.append(member)
        hdir = os.path.join(build_dir, member)
        os.makedirs(hdir)
        shutil.copy(main_src, os.path.join(hdir, "main.blood"))
        with open(os.path.join(hdir, "package.blood"), "w") as fh:
            fh.write(
                "Package {\n"
                f'    name: "{namespace}"\n'
                '    version: "0.1.0"\n'
                f'    entry: "{namespace}.main"\n'
                "    caps: [.Stdio]\n"
                "    deps: [\n"
                f'        Dep {{ name: "{dep_name}", '
                f'source: .Path {{ path: "{dep_path}" }}, caps: [] }}\n'
                "    ]\n"
                "}\n")
    with open(os.path.join(build_dir, "workspace.blood"), "w") as fh:
        fh.write("Workspace {\n"
                 f'    toolchain: "{toolchain_pin(blood_version)}"\n'
                 f"    members: {json.dumps(members)}\n"
                 "}\n")
    for suite in suites:
        member = harness_defs[suite][0]
        out_bin = os.path.join(build_dir, f"{suite}-bin")
        proc = subprocess.run([blood, "build", "--release", "-o", out_bin],
                              cwd=os.path.join(build_dir, member),
                              capture_output=True, text=True)
        if proc.returncode != 0:
            sys.stderr.write(proc.stdout)
            sys.stderr.write(proc.stderr)
            raise SystemExit(f"blood build failed for {suite} harness")
        bins[suite] = out_bin
    return bins


def run_side(cmd, side, suites):
    correctness, samples, checksums = {}, {}, {}
    for suite in suites:
        proc = subprocess.run(cmd[suite], capture_output=True, text=True)
        if proc.returncode != 0:
            sys.stderr.write(proc.stdout)
            sys.stderr.write(proc.stderr)
            raise SystemExit(f"{side} {suite} harness exited {proc.returncode}")
        c, s, chk = parse_run(proc.stdout, side, {suite})
        correctness.update(c)
        samples.update(s)
        checksums.update(chk)
    return correctness, samples, checksums


def aggregate(rounds, workloads):
    agg = {}
    for name in workloads:
        _suite, warmup, want_samples, batch = PROTOCOL[name]
        entry = {"warmup_ops": warmup, "samples_per_round": want_samples,
                 "batch": batch, "sides": {}}
        for side in ("blood", "python"):
            side_agg = {}
            for key in ("mean_ns_per_op", "p50_ns_per_op", "p95_ns_per_op",
                        "p99_ns_per_op", "throughput_ops_per_sec"):
                values = [r["sides"][side][name][key] for r in rounds]
                side_agg[f"median_{key}"] = round(statistics.median(values), 1)
                side_agg[f"range_{key}"] = [min(values), max(values)]
            entry["sides"][side] = side_agg
        for key in ("mean_ns_per_op", "p50_ns_per_op", "p95_ns_per_op"):
            ratios = [r["sides"]["blood"][name][key]
                      / r["sides"]["python"][name][key] for r in rounds]
            entry[f"median_ratio_blood_over_python_{key}"] = round(
                statistics.median(ratios), 4)
            entry[f"range_ratio_blood_over_python_{key}"] = [
                round(min(ratios), 4), round(max(ratios), 4)]
        agg[name] = entry
    return agg


def cpu_model():
    try:
        with open("/proc/cpuinfo") as fh:
            for line in fh:
                if line.lower().startswith("model name"):
                    return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def self_test():
    """Synthetic checks of stats/parsing gates; no timing, no numbers."""
    assert toolchain_pin("blood 0.0.30 (#b47e811c, store vintage #0a10e4f8)") == "0.0.30"
    vals = [float(i) for i in range(1, 1001)]
    assert percentile_nearest_rank(vals, 50) == 500
    assert percentile_nearest_rank(vals, 95) == 950
    assert percentile_nearest_rank(vals, 99) == 990
    # A side that warms up less / runs fewer ops must be refused.
    bad = ("meta workload=sha256_64b warmup_ops=0 samples=1000 batch=100 "
           "clock=time.perf_counter_ns\n"
           + "sample workload=sha256_64b batch=100 ns=1000 checksum=1\n" * 1000)
    try:
        parse_run(bad, "python", {"hash"})
    except SystemExit:
        pass
    else:
        raise AssertionError("unequal warm-up was not refused")
    print("self-test ok: nearest-rank percentiles, protocol gate refuses "
          "unequal warm-up/samples/batch/clock")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--rounds", type=int, default=7,
                    help="interleaved rounds (default 7; side order alternates)")
    ap.add_argument("--suite", choices=("all", "template", "hash"),
                    default="all")
    ap.add_argument("--out", default="/tmp/bloodstack-comparison-results.json",
                    help="results JSON (default /tmp: local check, publishes "
                         "nothing; canonical runs pass a repo path explicitly)")
    ap.add_argument("--blood", default=None)
    ap.add_argument("--python", default=sys.executable)
    ap.add_argument("--template-dir",
                    default=os.environ.get(
                        "BLOODSTACK_TEMPLATE_DIR",
                        os.path.join(HERE, "..", "..", "bloodstack-template")))
    ap.add_argument("--security-dir",
                    default=os.environ.get(
                        "BLOODSTACK_SECURITY_DIR",
                        os.path.join(HERE, "..", "..", "blood-security")))
    ap.add_argument("--quiet-summary", action="store_true",
                    help="print verification only, no numeric table "
                         "(for shared-machine harness checks)")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        self_test()
        return
    if args.rounds < 1:
        raise SystemExit("--rounds must be >= 1")
    suites = ["template", "hash"] if args.suite == "all" else [args.suite]
    workloads = [w for w, (s, *_r) in PROTOCOL.items() if s in suites]
    blood = find_blood(args.blood)
    template_dir = os.path.abspath(args.template_dir)
    security_dir = os.path.abspath(args.security_dir)
    blood_version = subprocess.run([blood, "--version"], capture_output=True,
                                   text=True).stdout.strip()

    load_before = list(os.getloadavg())
    rounds = []
    correctness = {}
    with tempfile.TemporaryDirectory(prefix="bloodstack-compare-") as build_dir:
        bins = build_blood_harnesses(blood, blood_version, template_dir,
                                     security_dir, suites, build_dir)
        cmds = {
            "blood": {s: [bins[s]] for s in suites},
            "python": {
                "template": [args.python,
                             os.path.join(HERE, "template", "bench_template.py")],
                "hash": [args.python,
                         os.path.join(HERE, "hash", "bench_hash.py")],
            },
        }
        for i in range(args.rounds):
            order = ["blood", "python"] if i % 2 == 0 else ["python", "blood"]
            round_data = {"round": i + 1, "side_order": order, "sides": {}}
            per_side = {}
            for side in order:
                c, samples, checksums = run_side(cmds[side], side, suites)
                correctness.setdefault(side, c)
                if correctness[side] != c:
                    raise SystemExit(f"{side}: correctness changed between rounds")
                per_side[side] = (samples, checksums)
                round_data["sides"][side] = {}
                for name in workloads:
                    entry = stats_for(samples[name], PROTOCOL[name][3])
                    entry["samples_ns_per_op"] = [round(v, 1)
                                                  for v in samples[name]]
                    round_data["sides"][side][name] = entry
            for name in workloads:
                if per_side["blood"][1][name] != per_side["python"][1][name]:
                    raise SystemExit(
                        f"round {i + 1} {name}: per-sample checksums differ "
                        "across sides; sides did not do the same work")
            rounds.append(round_data)
            print(f"round {i + 1}/{args.rounds} done "
                  f"(order: {' then '.join(order)})", file=sys.stderr)
    load_after = list(os.getloadavg())

    try:
        import jinja2
        jinja2_version = jinja2.__version__
    except ImportError:
        jinja2_version = None

    result = {
        "suite": "bloodstack-comparison",
        "schema": 1,
        "generated_at_utc": datetime.datetime.now(datetime.timezone.utc)
        .strftime("%Y-%m-%dT%H:%M:%SZ"),
        "method": {
            "rounds": args.rounds,
            "side_order": "interleaved, alternating each round",
            "protocol": {w: {"warmup_ops": PROTOCOL[w][1],
                             "samples_per_round": PROTOCOL[w][2],
                             "batch": PROTOCOL[w][3]} for w in workloads},
            "protocol_enforcement": "harness meta lines must match the "
                                    "protocol table exactly on both sides",
            "clocks": "monotonic both sides: Blood std.perf.now_ns, "
                      "Python time.perf_counter_ns",
            "percentile": "nearest-rank over per-op samples within one "
                          "round (1000 samples/workload/round; batched "
                          "workloads are per-op means of batch=100, so "
                          "their p95/p99 smooth intra-batch tail latency)",
            "aggregate": "median across rounds with full range; ratio is "
                         "the median per-round Blood/Python ratio",
            "correctness": correctness,
            "checksums": "per-sample checksums identical across sides, "
                         "verified every round",
        },
        "environment": {
            "blood_version": blood_version,
            "build": "blood build --release",
            "python_version": platform.python_version(),
            "jinja2_version": jinja2_version,
            "os": platform.platform(),
            "arch": platform.machine(),
            "cpu_model": cpu_model(),
            "cpu_count": os.cpu_count(),
            "loadavg_1_5_15_before": [round(v, 2) for v in load_before],
            "loadavg_1_5_15_after": [round(v, 2) for v in load_after],
            "template_package_version": package_version(template_dir),
            "security_package_version": package_version(security_dir),
        },
        "aggregate_median_of_rounds": aggregate(rounds, workloads),
        "rounds": rounds,
    }
    with open(args.out, "w") as fh:
        json.dump(result, fh, indent=2)
        fh.write("\n")
    print(f"wrote {args.out}")
    print(f"verified: {len(workloads)} workloads x 2 sides x {args.rounds} "
          "round(s), protocol/correctness/checksum gates passed")
    if not args.quiet_summary:
        agg = result["aggregate_median_of_rounds"]
        print(f"{'workload':32} {'blood p50':>12} {'python p50':>12} "
              f"{'blood p95':>12} {'python p95':>12} {'p50 ratio':>10}")
        for name in workloads:
            b = agg[name]["sides"]["blood"]
            p = agg[name]["sides"]["python"]
            print(f"{name:32} {b['median_p50_ns_per_op']:>12,.0f} "
                  f"{p['median_p50_ns_per_op']:>12,.0f} "
                  f"{b['median_p95_ns_per_op']:>12,.0f} "
                  f"{p['median_p95_ns_per_op']:>12,.0f} "
                  f"{agg[name]['median_ratio_blood_over_python_p50_ns_per_op']:>10.3f}")


if __name__ == "__main__":
    main()

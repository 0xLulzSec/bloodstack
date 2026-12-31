#!/usr/bin/env python3
"""Collect Bloodstack own-workload benchmark samples into results JSON.

Runs the compiled harness (bench/harness/main.blood) N times, verifies
its correctness lines against known-good values, and computes
p50/p95/p99 latency (nearest-rank over per-op samples) plus throughput
(total ops / total measured time) per workload, per run and as the
median across runs. Raw per-op samples are kept in the JSON so every
percentile can be recomputed independently.

Standard library only. No comparison side: this suite measures
Bloodstack's own template and security workloads only.
"""

import argparse
import datetime
import json
import os
import platform
import re
import statistics
import hashlib
import subprocess
import sys

EXPECTED_CORRECTNESS = {
    "template_sample_len": "2922",
    "template_sample_fnv": "718559575",
    "sha256_abc": "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
    "sha256_empty": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "sha256_64k": "4b640d85ab3ba30fd02c9fc9db4a8928f416322ad27022ea58a65aaee68a4df2",
    "pbkdf2_10k": "56a384014ad36808cc0fab21f7526f986b5b0fe60d1a75cd31b7c80f1823d3de",
}

# Exact per-sample checksum the harness must emit; anything else
# (including the old masked-.Err 0, or a wrong-length render) refuses
# the run instead of publishing a timing for a failed operation.
EXPECTED_CHECKSUM = {
    "template_cached_render": 2922,
    "template_fresh_parse_render": 2922,
    "sha256_64kib": 0x4B + 1,          # first digest byte + 1
    "sha256_64b": 253 * 100 + 1,  # sum of first bytes, batch 100, + 1
    "pbkdf2_sha256_10k": 0x56 + 1,     # first dk byte + 1
}

WORKLOADS = {
    "template_cached_render": {
        "description": "Registered base+page templates (inheritance, 50-user loop, "
                       "conditionals, upper/length filters, autoescaping; "
                       "2,922-byte output), render only",
        "unit": "renders",
        "expected_samples": 1000,
        "batch": 1,
        "warmup_ops": 200,
    },
    "template_fresh_parse_render": {
        "description": "New engine, register base+page, render the same "
                       "50-user page, per op",
        "unit": "renders",
        "expected_samples": 1000,
        "batch": 1,
        "warmup_ops": 50,
    },
    "sha256_64kib": {
        "description": "SHA-256 of a 64 KiB deterministic pattern (byte i = i % 251)",
        "unit": "hashes",
        "expected_samples": 1000,
        "batch": 1,
        "warmup_ops": 20,
        "payload_bytes": 65536,
    },
    "sha256_64b": {
        "description": "SHA-256 of a 64-byte deterministic pattern; timed in "
                       "batches of 100 because a single op is ~100-600 ns and "
                       "clock overhead would dominate a per-op sample",
        "unit": "hashes",
        "expected_samples": 1000,
        "batch": 100,
        "warmup_ops": 2000,
        "payload_bytes": 64,
    },
    "pbkdf2_sha256_10k": {
        "description": "PBKDF2-HMAC-SHA256, 10,000 iterations, 32-byte output",
        "unit": "hashes",
        "expected_samples": 1000,
        "batch": 1,
        "warmup_ops": 10,
    },
}


def percentile_nearest_rank(sorted_values, pct):
    """Nearest-rank percentile: the ceil(pct/100 * n)-th smallest value."""
    n = len(sorted_values)
    rank = max(1, -(-pct * n // 100))  # ceil
    return sorted_values[min(rank, n) - 1]


def parse_run(stdout):
    correctness = {}
    samples = {name: [] for name in WORKLOADS}
    batches = {}
    for line in stdout.splitlines():
        parts = line.split()
        if not parts:
            continue
        fields = {}
        for tok in parts[1:]:
            if "=" in tok:
                k, v = tok.split("=", 1)
                fields[k] = v
        if parts[0] == "error":
            raise SystemExit(f"harness reported an error, refusing timings: {line}")
        elif parts[0] == "correctness":
            correctness.update(fields)
        elif parts[0] == "sample":
            name = fields["workload"]
            if name not in samples:
                raise SystemExit(f"unknown workload in harness output: {name}")
            batch = int(fields["batch"])
            batches.setdefault(name, batch)
            if batches[name] != batch:
                raise SystemExit(f"inconsistent batch for {name}")
            # A masked render/KDF error must never become a timing:
            # the harness emits error lines, and checksum=0 (the old
            # .Err(_) mask) is refused here as a second gate.
            if int(fields.get("checksum", "0")) != EXPECTED_CHECKSUM[name]:
                raise SystemExit(
                    f"{name}: checksum {fields.get('checksum')!r} != "
                    f"expected {EXPECTED_CHECKSUM[name]} "
                    "(masked error or wrong result; refusing timings)")
            ns = int(fields["ns"])
            if ns <= 0:
                raise SystemExit(
                    f"{name}: non-positive sample ns={ns} "
                    "(monotonic clock must never go backwards or read zero)")
            samples[name].append(ns)  # raw batch ns, full precision
    for key, expected in EXPECTED_CORRECTNESS.items():
        got = correctness.get(key)
        if got != expected:
            raise SystemExit(
                f"correctness check failed: {key}={got!r}, expected {expected!r}; "
                "refusing to publish timings"
            )
    for name, meta in WORKLOADS.items():
        if len(samples[name]) != meta["expected_samples"]:
            raise SystemExit(
                f"{name}: got {len(samples[name])} samples, "
                f"expected {meta['expected_samples']}"
            )
        if batches.get(name) != meta["batch"]:
            raise SystemExit(f"{name}: batch {batches.get(name)} != {meta['batch']}")
    return correctness, samples


def stats_for(batch_ns, meta):
    per_op_ns = [ns / meta["batch"] for ns in batch_ns]
    ordered = sorted(per_op_ns)
    total_ops = len(per_op_ns) * meta["batch"]
    total_ns = sum(per_op_ns) * meta["batch"]
    out = {
        "samples": len(per_op_ns),
        "batch": meta["batch"],
        "total_ops": total_ops,
        "mean_ns_per_op": round(statistics.fmean(per_op_ns), 1),
        "min_ns_per_op": round(ordered[0], 1),
        "p50_ns_per_op": round(percentile_nearest_rank(ordered, 50), 1),
        "p95_ns_per_op": round(percentile_nearest_rank(ordered, 95), 1),
        "p99_ns_per_op": round(percentile_nearest_rank(ordered, 99), 1),
        "max_ns_per_op": round(ordered[-1], 1),
        "throughput_ops_per_sec": round(total_ops / (total_ns / 1e9), 1),
    }
    if "payload_bytes" in meta:
        out["throughput_mib_per_sec"] = round(
            total_ops * meta["payload_bytes"] / (total_ns / 1e9) / (1024 * 1024), 2
        )
    return out


def cpu_model():
    try:
        with open("/proc/cpuinfo") as fh:
            for line in fh:
                if line.lower().startswith("model name"):
                    return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def mem_total_gib():
    try:
        with open("/proc/meminfo") as fh:
            for line in fh:
                if line.startswith("MemTotal:"):
                    return round(int(line.split()[1]) / (1024 * 1024), 1)
    except (OSError, ValueError, IndexError):
        pass
    return None


def package_version(path):
    try:
        with open(os.path.join(path, "package.blood")) as fh:
            text = fh.read()
    except OSError:
        return None
    m = re.search(r'version:\s*"([^"]+)"', text)
    t = re.search(r'toolchain:\s*"([^"]+)"', text)
    if t is None:
        # Since the workspace layout, toolchain is root-only and
        # lives in workspace.blood, not package.blood (reading only
        # package.blood recorded toolchain: null).
        try:
            with open(os.path.join(path, "workspace.blood")) as fh:
                t = re.search(r'toolchain:\s*"([^"]+)"', fh.read())
        except OSError:
            pass
    return {
        "version": m.group(1) if m else None,
        "toolchain": t.group(1) if t else None,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--bin", required=True, help="compiled harness binary")
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "results.json"))
    ap.add_argument("--blood-version", default="unknown")
    ap.add_argument("--template-dir", default="")
    ap.add_argument("--security-dir", default="")
    ap.add_argument("--harness", default="")
    ap.add_argument("--timeout", type=float, default=600.0,
                    help="per-run harness timeout in seconds (fail-closed)")
    args = ap.parse_args()
    if args.runs < 1:
        raise SystemExit("--runs must be >= 1")

    load_before = list(os.getloadavg())
    runs = []
    correctness = None
    for i in range(args.runs):
        try:
            proc = subprocess.run([args.bin], capture_output=True, text=True,
                                  timeout=args.timeout)
        except subprocess.TimeoutExpired:
            raise SystemExit(f"harness run {i + 1} timed out after "
                             f"{args.timeout}s; refusing timings")
        if proc.returncode != 0:
            sys.stderr.write(proc.stdout)
            sys.stderr.write(proc.stderr)
            raise SystemExit(f"harness run {i + 1} exited {proc.returncode}")
        correctness, samples = parse_run(proc.stdout)
        run = {"run": i + 1, "workloads": {}}
        for name, meta in WORKLOADS.items():
            entry = stats_for(samples[name], meta)
            entry["samples_batch_ns"] = samples[name]
            entry["samples_ns_per_op"] = [ns / entry["batch"] for ns in samples[name]]
            run["workloads"][name] = entry
        runs.append(run)
        print(f"run {i + 1}/{args.runs} done", file=sys.stderr)
    load_after = list(os.getloadavg())

    aggregate = {}
    for name, meta in WORKLOADS.items():
        agg = {"description": meta["description"], "unit": meta["unit"],
               "batch": meta["batch"], "warmup_ops": meta["warmup_ops"],
               "samples_per_run": meta["expected_samples"]}
        for key in ("mean_ns_per_op", "p50_ns_per_op", "p95_ns_per_op",
                    "p99_ns_per_op", "max_ns_per_op", "throughput_ops_per_sec",
                    "throughput_mib_per_sec"):
            values = [r["workloads"][name][key] for r in runs
                      if key in r["workloads"][name]]
            if values:
                agg[f"median_{key}"] = round(statistics.median(values), 1)
                agg[f"range_{key}"] = [min(values), max(values)]
        aggregate[name] = agg

    result = {
        "suite": "bloodstack-own-workload",
        "schema": 2,
        "generated_at_utc": datetime.datetime.now(datetime.timezone.utc)
        .strftime("%Y-%m-%dT%H:%M:%SZ"),
        "method": {
            "runs": args.runs,
            "aggregate": "median across runs; per-run stats and raw samples included",
            "percentile": "nearest-rank over per-op samples within one run",
            "throughput": "total ops / total measured time, warm-up excluded",
            "timing": "in-process monotonic clock (std.perf.now_ns) per batch; process start-up excluded; "
                      "samples interleaved round-robin across workloads",
            "sample_note": "1000 samples/workload/run: p95 has 50 samples "
                           "above it; p99 has 10 and stays unstable, "
                           "report it with its range",
            "batching_note": "batch=1 except sha256_64b (batch=100); batching "
                             "smooths intra-batch tail latency for that workload",
            "correctness": correctness,
        },
        "provenance": {
            "collector_sha256": hashlib.sha256(
                open(__file__, "rb").read()).hexdigest(),
            "harness_sha256": (hashlib.sha256(
                open(args.harness, "rb").read()).hexdigest()
                if args.harness and os.path.exists(args.harness) else None),
            "template_dir": os.path.basename(args.template_dir.rstrip("/")) or None,
            "security_dir": os.path.basename(args.security_dir.rstrip("/")) or None,
            "note": "package versions/toolchain below are read from the "
                    "sibling checkouts at run time; heads are not recorded "
                    "here and must not be inferred",
        },
        "environment": {
            "blood_version": args.blood_version,
            "build": "blood build --release",
            "os": platform.platform(),
            "arch": platform.machine(),
            "cpu_model": cpu_model(),
            "cpu_count": os.cpu_count(),
            "mem_total_gib": mem_total_gib(),
            "loadavg_1_5_15_before": [round(v, 2) for v in load_before],
            "loadavg_1_5_15_after": [round(v, 2) for v in load_after],
            "python_version": platform.python_version(),
            "template_package": package_version(args.template_dir) if args.template_dir else None,
            "security_package": package_version(args.security_dir) if args.security_dir else None,
        },
        "aggregate_median_of_runs": aggregate,
        "runs": runs,
    }
    with open(args.out, "w") as fh:
        json.dump(result, fh, indent=2)
        fh.write("\n")

    print(f"wrote {args.out}")
    print(f"{'workload':28} {'p50 ns/op':>14} {'p95 ns/op':>14} "
          f"{'p99 ns/op':>14} {'ops/sec':>14}")
    for name, agg in aggregate.items():
        print(f"{name:28} {agg['median_p50_ns_per_op']:>14,.0f} "
              f"{agg['median_p95_ns_per_op']:>14,.0f} "
              f"{agg['median_p99_ns_per_op']:>14,.0f} "
              f"{agg['median_throughput_ops_per_sec']:>14,.0f}")


if __name__ == "__main__":
    main()

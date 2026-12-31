# Own-workload benchmark suite

Tail-latency and throughput measurements for Bloodstack's own template
and security workloads. This suite has no comparison side: it exists so
regressions in p50/p95/p99 and throughput are visible run over run, on
the same workload definitions as the comparison harnesses in
[../benchmarks/](../benchmarks/README.md). Summary and status:
[../BENCHMARKS.md](../BENCHMARKS.md).

## Run it

Prerequisites: Blood 0.0.28 (`blood` on PATH, `~/.blood/bin/blood`, or
`BLOOD=/path/to/blood`), Python 3 (standard library only), and checkouts
of the template and security packages as siblings of this repository
(`../../bloodstack-template`, `../../blood-security` relative to this
directory), or pointed to by `BLOODSTACK_TEMPLATE_DIR` /
`BLOODSTACK_SECURITY_DIR`.

```bash
./bench/run.sh            # 3 runs, writes bench/results.json
RUNS=5 ./bench/run.sh     # more runs; aggregate is the median across runs
OUT=/tmp/r.json ./bench/run.sh
```

`run.sh` copies the two packages' library `*.blood` sources (excluding workspace/test modules) into a
temporary Blood workspace (path dependencies must resolve to workspace
members; the copies have their root-only `toolchain:` line stripped,
declared once in the generated `workspace.blood`), builds
`harness/main.blood` with `blood build --release`, and runs it. The
original checkouts are never modified. `collect.py` verifies the
harness's correctness lines against known-good values and refuses to
write results if any check fails — a fast wrong answer is a failed run.

## Workloads

| Workload | Definition | Warm-up | Samples/run | Batch |
|---|---|---:|---:|---:|
| `template_cached_render` | Registered base+page templates: inheritance, 50-user loop, conditionals, `upper`/`length` filters, autoescaping; 2,922-byte output; render only | 200 | 1,000 | 1 |
| `template_fresh_parse_render` | New engine, register base+page, render the same page, per op | 50 | 1,000 | 1 |
| `sha256_64kib` | SHA-256 of a 64 KiB deterministic pattern (byte *i* = *i* % 251) | 20 | 1,000 | 1 |
| `sha256_64b` | SHA-256 of a 64-byte pattern | 2,000 | 1,000 | 100 |
| `pbkdf2_sha256_10k` | PBKDF2-HMAC-SHA256, 10,000 iterations, 32-byte output | 10 | 1,000 | 1 |

Correctness gates, checked before any timing is accepted: template
sample length 2,922 and checksum, SHA-256 of `abc`, of the empty
string, and of the 64 KiB pattern, and the PBKDF2 output — all against
published/known values recorded in `collect.py`.

## How the numbers are computed

- Timing is in-process monotonic clock (std.perf.now_ns) per batch; process start-up and
  warm-up are excluded. Samples are interleaved round-robin across
  workloads, so a load spike lands on every workload's tail rather
  than on whichever workload happened to run during it. One sample is one batch; per-op latency is
  batch time ÷ batch size.
- `sha256_64b` is batched (batch=100, 100 ops/sample) because a single op is
  ~1 µs and clock overhead would dominate a per-op sample. Batching
  smooths intra-batch tail latency, so its p95/p99 are lower bounds on
  the true per-op tail, not exact per-op percentiles. Every other
  workload is batch=1, i.e. true per-op samples.
- Percentiles are nearest-rank over the samples of one run
  (p99 of 1,000 samples is the 990th smallest; 10 samples above it, unstable — report with range). Throughput is total ops
  ÷ total measured time. The aggregate in `results.json` and in
  BENCHMARKS.md is the median across runs, with the full range kept.
- `results.json` keeps every raw per-op sample, the environment
  (Blood version, package versions, CPU, memory, OS, load average
  before/after), and the method, so any percentile can be recomputed
  and any run can be challenged.

## Reading the numbers honestly

Tail latency on a shared or loaded machine measures the machine as
much as the code. `results.json` records load average before and
after; if it is high relative to CPU count, p95/p99 (and throughput)
say so, and the run should be repeated on a quieter machine before
any claim is made from it. Per the exit criteria in
[../BENCHMARKS.md](../BENCHMARKS.md), a metric is claimed only after
reproduction on a second machine or by a second person.

## Committed results.json is historical

The `results.json` in this repository is schema 1 (2026-12-31T06:17Z):
300 samples/workload/run (200 for PBKDF2), batch=200 for SHA-256 64 B,
wall-clock timing, template/security 0.2.0, load average 12.2→16.8 on
4 vCPUs (contention-bound). It does not describe the current
harness/collector (schema 2) and no number from it is a current claim.
New runs record provenance (collector/harness SHA-256, package
versions/toolchain, Blood version, environment) and keep raw batch
nanoseconds at full precision.

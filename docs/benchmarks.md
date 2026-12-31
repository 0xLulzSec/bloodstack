# Benchmark Guide

| | |
|---|---|
| Status | 🔨 In progress — template ~6× claim retired; canonical template 0.4.0 cached render wins 0.09× (12,738 vs Jinja2 136,025 ns) and fresh wins 0.04×, both preliminary (single machine, exit criteria not yet cleared); SHA-256 (security 0.3.0) loses 4.08× at 64 KiB, wins 0.84× at 64 B preliminary (not a general win); wider suite pending |
| Evidence | [BENCHMARKS.md](../BENCHMARKS.md), harnesses and raw output under [benchmarks/](../benchmarks/README.md) |
| Rule | A metric is claimed only after it clears its exit criteria. Until then it is labeled a target, never presented as a result |

Bloodstack's target is unambiguous: the strongest application stack
available — fastest under real workloads, safest by default,
smallest to ship, and the best to build with. That is a target, not
a measured result; no stack-wide "fastest" claim is made, and every
number below is scoped to its stated workload, versions, and
machines. Leadership is a target with evidence, not a slogan. This guide explains what is measured,
how a result earns the right to be claimed, and where the numbers
stand today — wins and losses alike.

## Principles

1. **Reproducible or it did not happen.** Every published number
   ships with the exact code, commands, versions, hardware, and raw
   output needed for anyone to rerun it and get a comparable result.
2. **Losses are published too.** A benchmark table that only shows
   wins is marketing. Ours shows every metric in the suite,
   including the ones where another stack is ahead, with the gap
   stated plainly.
3. **Same work, same conditions.** Comparisons run the same workload,
   the same data, the same payload sizes, and the same correctness
   checks on the same machine, in the same session where practical.
4. **No tuned-against-the-test tricks.** No special-casing benchmark
   inputs, no disabling safety features to win a number, no comparing
   a release build against a debug build. If a configuration choice
   affects a result, it is disclosed next to the result.
5. **Claims follow evidence.** A metric is claimed only after it
   clears the exit criteria below, on a stated Blood toolchain
   version, with results committed to the repository.

## What is measured

### Performance

| Metric | Workload | Why it matters |
|---|---|---|
| HTTP throughput | Small JSON response, keep-alive, fixed concurrency | The common case for APIs |
| HTTP latency | p50 / p95 / p99 under sustained load | Tail latency is user-visible |
| Template rendering | Representative page: layout, loops, filters, escaping | Server-rendered pages are the default |
| Static build | Fixed content set, cold and incremental | Developer feedback loop |
| Database round-trip | Indexed read + write, pooled connections | Real applications wait on data |
| Cold start | Process start to first successful response | Deploys, scaling, serverless-style runs |

### Security

Security is measured as properties, not vibes: safe defaults on by
default, declared capability surface per package, dependency
exposure count, secrets kept out of repositories and logs (verified
by scan in CI), disclosure readiness, and audit honesty wherever
cryptography or TLS is involved. The [security guide](security.md)
states each property and its test.

### Developer experience and footprint

Time to first page from a clean machine, clean and incremental
build time, error quality on deliberately broken inputs, and the
real cost of upgrading one Blood toolchain version. Footprint:
release binary size as shipped, idle and loaded memory, and what
must exist on the target machine besides the binary.

## Methodology

Every benchmark run records, at minimum:

- Blood toolchain version and Bloodstack package versions
- Comparable stack name and version, with its configuration
- Hardware: CPU, cores used, memory, storage, operating system
- Workload definition: routes, payloads, data set, concurrency,
  duration, warm-up, and correctness checks
- Raw output files, committed alongside the summary
- Date of the run

Rules for a fair run: release builds on every side with documented
production settings; warm-up before measurement, with cold start
reported separately; multiple runs reporting median and spread, not
the single best run; correctness verified during the run — a fast
wrong answer is a failed run; and the harness committed by whoever
ran it, so anyone can challenge the setup and rerun it.

Known limitations of the current suite (full audit in
[BENCHMARKS.md](../BENCHMARKS.md)): comparison figures are the median
of seven round **means**, not per-operation percentiles (no p95/p99
on the comparison side; tail latency is own-workload only, n=300, so
p99 is unstable); hash loops other than 64 KiB have no warm-up and
the Python comparator runs 10× the iterations per round; Blood times
with a wall clock, Python with a monotonic clock; fresh template
mode is not identical work (Blood re-registers base+page, Jinja2
recompiles only the page — conservative for Blood, still not "same
work"); small-input hash wins partly measure Python `hashlib` call
overhead, not core speed (at 64 KiB Blood loses 4.08× to SHA-NI);
and shared/loaded-VM numbers measure contention, not code — a
2026-12-31 shared-VM check at load ~10–16 on 4 vCPUs inflated even
the comparator ~10× and published nothing. The canonical figures, wins and losses alike, are
single-machine (template 0.4.0 for the template rows, security
0.3.0 for the hash rows) and have not cleared the second-machine
exit criterion, so every canonical figure below — cached and fresh
template and the losses included — is **preliminary** and there is **no headline
performance claim**. The template figures describe local 0.4.0,
not the public 0.3.0 head (whose cached render was a 4.54× loss);
local security 0.4.0 figures are not canonical until rerun with
raw rounds and reproduced, so the hash rows still describe
security 0.3.0.

## Exit criteria per metric

A metric may be claimed publicly only when all of the following
hold:

| Metric family | Exit criteria |
|---|---|
| Performance | Harness and raw output committed; median of at least three runs; correctness checks pass; result reproduced on a second machine or by a second person |
| Security | Property covered by an automated test in the package suite; test named in the release notes; limitations stated next to the claim |
| Developer experience | Timed from a clean environment by someone following only public documentation; every manual step counted |
| Footprint | Measured on the shipped artifact, not a specially trimmed build; measurement command published |

Until then, the metric's status is **target**, and the documents say
so. Targets are ambitions with a plan, never presented as results.

## Current status

| Area | Status | Evidence |
|---|---|---|
| Performance suite | 🔨 In progress | Canonical rerun 2026-12-31: template 0.4.0 fixes the 0.3.0 cached-render regression (4.54× loss); dedicated rerun cached 12,738 ns vs Jinja2 136,025 (0.09×), fresh 39,277 vs 1,067,127 (0.04×), preliminary, stated workload only; ~6× claim retired; hash rows security 0.3.0; SHA-256 loses 4.08× at 64 KiB and wins 0.84× at 64 B, preliminary |
| Security properties | 🔨 In progress | Safe defaults in the template and security pre-release packages; automated property tests expanding |
| Developer experience | 🔨 In progress | Quickstart published; clean-machine timing pending |
| Footprint | 🗓️ Planned | Single-binary deploy shape exists; measured table pending |

## Canonical results — 2026-12-31

One canonical figure per metric, from the dedicated-machine
canonical rerun (AMD EPYC, 4 vCPUs, 8 GiB RAM; Blood 0.0.28
release builds; template 0.4.0, security 0.3.0; Python 3.13.5,
Jinja2 3.1.6; seven interleaved rounds, fresh comparator each
round). Full detail, harnesses, and raw output:
[BENCHMARKS.md](../BENCHMARKS.md) and
[benchmarks/results-2026-12-31-template-fix.md](../benchmarks/results-2026-12-31-template-fix.md) (template) and [benchmarks/results-2026-12-31-canonical-rerun.md](../benchmarks/results-2026-12-31-canonical-rerun.md) (hash).
Template workload: 466-byte base+page source, 50-user context,
2,922-byte output, byte-identical both sides; cached =
compile-once/render-many, fresh = parse+render every iteration.

| Metric (median ns/op) | Blood | Comparator | Verdict |
|---|---:|---:|---|
| Template cached render | 12,738 | Jinja2 136,025 | Win, 0.09× (preliminary; about 10.7×, this workload only) |
| Template fresh parse+render | 39,277 | Jinja2 1,067,127 | Win, 0.04× (preliminary; about 27×, this workload only) |
| SHA-256, 64 KiB | 125,925 | hashlib 31,087 | Loss, 4.08× (preliminary) |
| SHA-256, 64 B | 249 | hashlib 297 | Win, 0.84× (preliminary) |
| SHA-256, 32 B | 126 | hashlib 277 | Win, 0.45× (preliminary) |
| HMAC-SHA256, 32 B | 597 | hashlib 1,091 | Win, 0.55× (preliminary) |
| PBKDF2-HMAC-SHA256, 10k iterations | 2,416,193 | hashlib 1,226,073 | Loss, 1.96× (preliminary) |
| scrypt, n=1024, r=8, p=1 | 1,051,239 | hashlib 1,381,596 | Win, 0.76× (preliminary) |

**Retired/withdrawn template claims:** the ~6× figure from the
provisional tuning round is retired (carried-over comparator
median), and the earlier 1.9× cached / 14× fresh figures describe
the package version measured then. Template 0.3.0's 4.54×
cached-render loss was a deep-clone regression, fixed in 0.4.0
(1,308 → 50 allocations per cached render). Do not quote the
retired figures for the current package.

**Hashing, exactly:** SHA-256 loses 4.08× at 64 KiB and wins
0.84× at 64 B, both preliminary (losses included — no figure here
is a settled or stack-wide result). The 64 B figure is a measured-scope
small-input result on that machine/versions, partly Python call
overhead on the comparator side, not a general
"hashing is faster" claim. Large-input SHA-256 and PBKDF2 lose
structurally: OpenSSL uses SHA-NI hardware instructions; the
[security package](guides/security.md) implementation is
portable scalar code with no FFI, until a pinned, documented
standard-library or FFI crypto bridge ships.

Earlier first-run, second-machine, and tuning-round numbers are
historical/provisional records in BENCHMARKS.md, labeled as such;
they are not current results.

## How to rerun

The harnesses live under [benchmarks/](../benchmarks/README.md) with
the exact commands, versions, and hardware notes for each run.
Rerun on your machine, compare medians and per-round ratios rather
than single runs, and check the correctness sample before trusting
any number — including ours.

## Challenging a result

Found a flaw in a harness, a configuration, or a comparison? Open an
issue with the rerun that shows it. A corrected benchmark that moves
a number against us is a contribution we credit by name.

## License

MIT. Back to the [documentation index](README.md) or
[getting started](getting-started.md).

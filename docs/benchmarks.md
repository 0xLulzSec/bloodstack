# Benchmark Guide

| | |
|---|---|
| Status | 🔨 In progress — template rendering ✅ claimed with evidence for one measured workload only; hashing losses published; wider suite pending |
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
| Performance suite | 🔨 In progress | Template + hashing reproduced on a second machine 2026-12-31; template rendering clears its exit criteria for the measured workload below, hashing still loses at the measured sizes and says so |
| Security properties | 🔨 In progress | Safe defaults shipped in the template and security packages; automated property tests expanding |
| Developer experience | 🔨 In progress | Quickstart published; clean-machine timing pending |
| Footprint | 🗓️ Planned | Single-binary deploys shipped; measured table pending |

## Results so far — 2026-12-31

Full detail, harnesses, and raw output:
[BENCHMARKS.md](../BENCHMARKS.md),
[benchmarks/results-2026-12-31.md](../benchmarks/results-2026-12-31.md),
[benchmarks/results-2026-12-31-machine2.md](../benchmarks/results-2026-12-31-machine2.md).

Template rendering — the exact measured workload, and the limit of
the claim: identical base template (197 bytes) and page template
(269 bytes; 466 bytes of source total), identical 50-user context,
layout inheritance, a 50-item loop with `loop.index`, per-user
conditionals, `upper`/`length` filters, and autoescaping;
2,922-byte output, byte-identical on both sides. "Cached" is
compile-once, render-many on both sides (Blood compiles on
`Engine.add` registration; Jinja2 reuses its compiled template,
autoescape on); "fresh" is parse/compile plus render every
iteration. Blood 0.0.28 release builds against Jinja2 3.1.6
(Python 3.12.3 on the first machine, 3.13.5 on the second), seven
interleaved rounds per side, medians reported. First run on a
shared Linux VM (AMD EPYC 9D25, 4 vCPUs), reproduced with the same
verdict on a second, dedicated machine (AMD EPYC, 4 vCPUs, 7.8 GiB
RAM, load average under 0.3):

| Metric (median ns/op, second machine) | Blood | Jinja2 | Verdict |
|---|---:|---:|---|
| Template cached render | 73,918 | 140,012 | ✅ Win, 0.53× per round |
| Template fresh parse+render | 78,127 | 1,105,138 | ✅ Win, 0.07× per round |

Template rendering on that workload clears the performance exit
criteria: harness and raw output committed, median of seven rounds,
correctness checks pass, reproduced on a second machine with the
same verdict. Scoped claim (second machine, versions and workload
as above): the [template package](guides/template.md) measured
about 1.9× faster cached (73,918 vs 140,012 ns/render median) and
about 14× faster fresh (78,127 vs 1,105,138 ns/render median) than
Jinja2 3.1.6 on that workload only — not a claim about other
templates, context sizes, feature mixes, configurations, or
machines. Historical scope: a canonical rerun against template
0.3.0 on the second machine (seven interleaved rounds, fresh
comparator each round) found cached rendering regressed to
615,431 vs 135,536 ns/render median — a 4.54× loss — so the
cached win claim is withdrawn for the current package and the
1.9× figure must not be quoted for 0.3.0. Fresh parse+render
still wins on that workload, about 1.7× (627,400 vs 1,049,736
ns/render median), not the earlier 14×. Detail in BENCHMARKS.md.
The first
run had lost the cached case (2.04× slower) before the engine
learned to compile each template once on registration; that loss,
and the fix, are recorded in BENCHMARKS.md.

Hashing: pure-Blood SHA-256 / PBKDF2-HMAC-SHA256 against Python
`hashlib` (OpenSSL), outputs identical including test vectors:

| Metric (median ns/op, second machine) | Blood | hashlib | Verdict |
|---|---:|---:|---|
| SHA-256, 64 KiB | 196,183 | 33,065 | ❌ Loss, 6.03× per round |
| SHA-256, 64 B | 481 | 305 | ❌ Loss, 1.55× per round |
| PBKDF2-HMAC-SHA256, 10k iterations | 5,500,552 | 1,227,348 | ❌ Loss, 4.48× per round |

The PBKDF2 loss was chased before publishing: HMAC pad states are
now absorbed once, halving its time (8.84× → 4.48×), with tests
19/19 green and outputs unchanged; a later tuning round on the same
second machine narrowed it further to about 1.96× (SHA-256 64 KiB
to about 4.06×) — still losses, recorded with their scope in
BENCHMARKS.md. The remaining gap is structural:
OpenSSL uses SHA-NI hardware instructions; the
[security package](guides/security.md) implementation is portable
scalar code with no FFI. The honest options are a standard-library
or FFI crypto bridge (pinned and documented, per the security
standard) or accepting the portability trade-off — and until one
ships, this table keeps showing the loss.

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

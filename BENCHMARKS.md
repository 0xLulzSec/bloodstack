# Benchmarks

Bloodstack is built to lead: faster, safer, smaller, and easier to build
with than comparable application stacks — and to prove it in public.

Leadership is a target with evidence, not a slogan. This document defines
what we measure, how we measure it, and the bar each metric must clear
before we claim it. Until a metric clears its bar, its status says so.

## Principles

1. **Reproducible or it did not happen.** Every published number ships
   with the exact code, commands, versions, hardware, and raw output
   needed for anyone to rerun it and get a comparable result.
2. **Losses are published too.** A benchmark table that only shows wins
   is marketing. Ours shows every metric in the suite, including the
   ones where another stack is ahead, with the gap stated plainly.
3. **Same work, same conditions.** Comparisons run the same workload,
   the same data, the same payload sizes, and the same correctness
   checks on the same machine, in the same session where practical.
4. **No tuned-against-the-test tricks.** No special-casing benchmark
   inputs, no disabling safety features to win a number, no comparing a
   release build against a debug build. If a configuration choice
   affects a result, it is disclosed next to the result.
5. **Claims follow evidence.** A metric is claimed only after it clears
   its exit criteria below, on a stated Blood toolchain version, with
   results committed to the repository.

## What we measure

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

Security is measured as properties, not vibes:

| Property | How it is checked |
|---|---|
| Safe defaults | Autoescaping, CSRF, rate limiting, and strict headers on by default; disabling each is an explicit, documented choice |
| Capability surface | Declared capabilities per package; a package reaching beyond its declaration fails review |
| Dependency exposure | Count of third-party dependencies and pinned native bridges per package; fewer, pinned, and replaceable wins |
| Secret handling | Secrets never in repositories or logs; verified by scan in CI |
| Disclosure readiness | Private reporting path, credited reporters, fix + changelog published together |
| Audit honesty | Unaudited cryptography and TLS are labeled as such wherever used; standard algorithms only |

### Developer experience

| Metric | How it is measured |
|---|---|
| Time to first page | Clean machine to a served page, following only the quickstart |
| Build time | Clean build and one-file-change rebuild of a representative app |
| Error quality | Deliberately broken inputs; does the error name the file, line, and fix? |
| Upgrade cost | Time and manual steps to move one Blood toolchain version forward |

### Footprint

| Metric | How it is measured |
|---|---|
| Binary size | Release binary for a representative app, stripped as shipped |
| Idle memory | Resident memory serving no traffic |
| Memory under load | Resident memory at a stated request rate |
| Runtime dependencies | What must exist on the target machine besides the binary |

## Methodology

Every benchmark run records, at minimum:

- Blood toolchain version and Bloodstack package versions
- Comparable stack name and version, with its configuration
- Hardware: CPU, cores used, memory, storage, operating system
- Workload definition: routes, payloads, data set, concurrency, duration,
  warm-up, and correctness checks
- Raw output files, committed alongside the summary
- Date of the run

Rules for a fair run:

- Release builds on every side, with each stack's documented production
  settings.
- Warm-up before measurement; report steady-state, and report cold
  start separately rather than hiding it.
- Multiple runs; report median and spread, not the single best run.
- Correctness is verified during the run — a fast wrong answer is a
  failed run.
- The person running the benchmark commits the harness, so anyone can
  challenge the setup and rerun it.

## Exit criteria per metric

A metric may be claimed publicly only when all of the following hold:

| Metric family | Exit criteria |
|---|---|
| Performance | Harness and raw output committed; median of at least three runs; correctness checks pass; result reproduced on a second machine or by a second person |
| Security | Property covered by an automated test in the package suite; test named in the release notes; limitations stated next to the claim |
| Developer experience | Timed from a clean environment by someone following only public documentation; every manual step counted |
| Footprint | Measured on the shipped artifact, not a specially trimmed build; measurement command published |

Until then, the metric's status is **target**, and this document says so.
Targets are ambitions with a plan, never presented as results.

## Current status

| Area | Status | Evidence |
|---|---|---|
| Performance suite | 🔨 In progress | Template + hashing reproduced on a second machine 2026-12-31 (below); template rendering clears its exit criteria, hashing still loses and says so |
| Security properties | 🔨 In progress | Safe defaults shipped in the template and framework layers; automated property tests expanding |
| Developer experience | 🔨 In progress | Quickstart published; clean-machine timing pending |
| Footprint | 🗓️ Planned | Single-binary deploys shipped; measured table pending |

This table is updated with every benchmark run. When a number appears
here, its harness, hardware, versions, and raw output appear with it —
wins and losses alike.

## First results — 2026-12-31

Harnesses and raw output: [benchmarks/](benchmarks/README.md),
[benchmarks/results-2026-12-31.md](benchmarks/results-2026-12-31.md).
Shared Linux VM (AMD EPYC 9D25, 4 vCPUs), Blood 0.0.28 release builds,
Python 3.12.3, Jinja2 3.1.6. Seven interleaved rounds per side, warm-up
first, in-process timing, correctness sample byte-identical on both
sides. Machine load varied during the run, so read the per-round ratios
alongside the medians.

Template rendering: identical base/page templates and 50-user context
(layout inheritance, loop, conditionals, filters, autoescaping;
2,922-byte output) in the Blood template package and in Jinja2.

| Metric (median ns/render) | Blood before tuning | Blood after tuning | Jinja2 | Verdict |
|---|---:|---:|---:|---|
| Cached template render | 1,460,645 | 278,222 | 665,798 | Lost before (2.04× slower per round); wins after (0.42×) |
| Fresh parse + render | 1,383,637 | 298,688 | 6,064,851 | Win before and after (0.05× after) |

The loss was chased, not filed away: the engine re-parsed template
source on every render. It now compiles each template once on
registration into a node tree with pre-parsed expressions and renders
by walking the tree (package tests 18/18 green before and after, output
unchanged). Cached rendering improved about 5× and moved ahead of
Jinja2 on this workload.

Hashing: pure-Blood SHA-256 / PBKDF2-HMAC-SHA256 against Python
`hashlib` (OpenSSL), outputs identical including test vectors.

| Metric (median ns/hash) | Blood | hashlib | Verdict |
|---|---:|---:|---|
| SHA-256, 64 KiB | 605,069 | 74,033 | Loss, 5.68× per round |
| SHA-256, 64 B | 1,128 | 784 | Loss, 1.52× per round |
| PBKDF2-HMAC-SHA256, 10k iterations | 27,276,350 | 5,700,235 | Loss, 6.29× per round |

This loss is structural, with evidence: OpenSSL uses SHA-NI hardware
instructions (present on this CPU); the Blood implementation is
portable scalar code with no FFI. Constant-factor tuning cannot close
a hardware gap. The honest options are a standard-library or FFI crypto
bridge (pinned and documented, per our rules) or accepting the
portability trade-off — and until one ships, this table keeps showing
the loss.

These were first-run numbers on one shared machine, reproduced below
on a second, dedicated machine before any metric was claimed.

## Second machine — 2026-12-31

Raw output: [benchmarks/results-2026-12-31-machine2.md](benchmarks/results-2026-12-31-machine2.md).
Dedicated Linux machine (AMD EPYC, 4 vCPUs, 7.8 GiB RAM, `sha_ni`
present), Blood 0.0.28 release builds, Python 3.13.5, Jinja2 3.1.6.
Load average under 0.3; seven interleaved rounds, same harnesses,
correctness samples byte-identical on both sides.

| Metric (median ns/op) | Blood | Comparator | Verdict |
|---|---:|---:|---|
| Template cached render | 73,918 | Jinja2 140,012 | Win, 0.53× per round |
| Template fresh parse+render | 78,127 | Jinja2 1,105,138 | Win, 0.07× per round |
| SHA-256, 64 KiB | 196,183 | hashlib 33,065 | Loss, 6.03× per round |
| SHA-256, 64 B | 481 | hashlib 305 | Loss, 1.55× per round |
| PBKDF2-HMAC-SHA256, 10k iters | 11,144,467 | hashlib 1,260,397 | Loss, 8.84× per round |

Template rendering now clears the performance exit criteria: harness
and raw output committed, median of seven rounds, correctness checks
pass, reproduced on a second machine with the same verdict. On this
workload the Blood template package renders about 1.9× faster cached
and about 14× faster fresh than Jinja2.

The PBKDF2 loss was chased on this machine before publishing: HMAC
pad blocks were re-hashed every iteration. The security package now
absorbs the pad states once, halving the blocks per iteration
(tests 19/19 green, outputs unchanged):

| Metric (median ns/op) | Blood before | Blood after | Comparator | Verdict |
|---|---:|---:|---:|---|
| PBKDF2-HMAC-SHA256, 10k iters | 11,144,467 | 5,500,552 | hashlib 1,227,348 | Loss, 4.48× per round |

The remaining hash gap is structural, as on the first machine:
OpenSSL uses SHA-NI hardware instructions; the Blood implementation
is portable scalar code with no FFI. The honest options are a
standard-library or FFI crypto bridge (pinned and documented, per our
rules) or accepting the portability trade-off — and until one ships,
this table keeps showing the loss.

## Challenging a result

Found a flaw in a harness, a configuration, or a comparison? Open an
issue with the rerun that shows it. A corrected benchmark that moves a
number against us is a contribution we credit by name.

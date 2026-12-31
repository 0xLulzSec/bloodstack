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
| Performance suite | 🗓️ Planned | Harness definition above; first committed run pending |
| Security properties | 🔨 In progress | Safe defaults shipped in the template and framework layers; automated property tests expanding |
| Developer experience | 🔨 In progress | Quickstart published; clean-machine timing pending |
| Footprint | 🗓️ Planned | Single-binary deploys shipped; measured table pending |

This table is updated with every benchmark run. When a number appears
here, its harness, hardware, versions, and raw output appear with it —
wins and losses alike.

## Challenging a result

Found a flaw in a harness, a configuration, or a comparison? Open an
issue with the rerun that shows it. A corrected benchmark that moves a
number against us is a contribution we credit by name.

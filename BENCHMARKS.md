# Benchmarks

Bloodstack's target is to lead comparable application stacks on speed,
safety, size, and ease of building — and to prove any such claim in
public, workload by workload. That is a target, not a measured result:
no stack-wide "fastest" claim is made here. The only performance claims
below are the specific measured workloads stated next to each number,
with the losses kept in the same tables.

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

### Honest methodology and known limitations (audit, 2026-12-31)

What the harnesses that produced the published numbers actually did,
including the parts that weaken those numbers — read this before
quoting any figure. The harness flaws below were fixed 2026-12-31
(new protocol bullet after them); every number published before that
fix was measured under the old protocol and keeps these limitations
and its preliminary label until a new-protocol canonical rerun
replaces it.

- **Warm-up and sample size (old protocol, published numbers).**
  Template: 200 cached / 50 fresh warm-up iterations, then 3,000
  cached / 1,000 fresh timed iterations per round, both sides.
  Hashing: only the 64 KiB workload warmed up (5 iterations); the
  64 B / 32 B / HMAC / PBKDF2 / scrypt loops had **no warm-up**.
  Iterations per round differed by side: Blood 200 / 20,000 / 20,000 /
  20,000 / 20 / 20 vs Python 2,000 / 200,000 / 200,000 / 200,000 /
  200 / 200 (64 KiB / 64 B / 32 B / HMAC / PBKDF2 / scrypt) — the
  comparator ran 10× the iterations, so each round's two means covered
  different wall-clock windows and load drift did not hit both sides
  equally inside a round. Seven interleaved rounds mitigated, not
  eliminated, this.
- **Statistic reported (old protocol).** Each round was one
  in-process mean (total time ÷ iterations); the published figure is
  the **median of seven round means**, with the range and the median
  per-round ratio. There was **no per-operation p50/p95/p99** in the
  comparison suite — tail latency was only measured by the
  own-workload suite (`bench/`, then 300 samples/workload/run, 200
  for PBKDF2; at n=300 the p99 is the 3rd-worst sample and is
  unstable run to run).
- **Clocks differed (old protocol).** Blood harnesses timed with
  `std.sys.Clock.wall()` (wall clock, can step); Python used
  `time.perf_counter_ns()` (monotonic). A clock step inside a Blood
  round would corrupt that round's mean. No CPU pinning or
  frequency-governor control is used on either side, then or now.
- **New protocol (implemented 2026-12-31, no canonical numbers yet).**
  `benchmarks/compare.py` now runs both sides under one enforced
  protocol table: every workload warms up (template 200/50, SHA-256
  64 KiB 20, small-input hash 2,000 ops, PBKDF2/scrypt 10), both
  sides run the same 1,000 samples/round at the same batch size
  (batch=100 for 64 B/32 B/HMAC, where a single op is ~100–600 ns;
  batching smooths intra-batch tail latency and results must state
  it), and each harness emits raw per-batch samples plus a `meta`
  line the collector checks against the protocol — unequal warm-up,
  iterations, batch, or clock refuses the run. The statistic is
  per-op p50/p95 (nearest-rank, n=1,000, so p95 has 50 samples above
  it; p99 has 10 and stays unstable — report with range, never as a
  headline), median across seven interleaved rounds with alternating
  side order, full ranges, and median per-round ratios. Clocks are
  monotonic on both sides (Blood `std.perf.now_ns()`, Python
  `time.perf_counter_ns()`); non-positive samples refuse the run.
  The own-workload suite (`bench/`) moved to the same shape: 1,000
  samples/workload/run, aligned warm-up, batch=100 for SHA-256 64 B,
  monotonic clock. The new harness was verified locally on a shared
  VM only (build, correctness, protocol, and checksum gates; output
  to `/tmp`, **no numbers published or claimed**). It still needs a
  canonical rerun on a quiet dedicated machine and second-machine
  reproduction before any win clears the exit criteria; until then
  every canonical figure — win or loss — stays preliminary and there is no headline
  claim. Protocol detail: [benchmarks/README.md](benchmarks/README.md).
- **Baseline fairness, template.** Cached mode is like-for-like
  (compile once, render many, autoescape on, byte-identical output).
  Fresh mode is **not** identical work: Blood builds a new engine and
  registers both base and page templates every iteration, while
  Jinja2 `from_string` recompiles only the page and serves the base
  from its loader. Blood does more work there, so the fresh ratio is
  conservative for Blood — but it must not be described as "same
  work". Context types also differ (prebuilt Blood `Map<str, Value>`
  vs Python `dict`); context construction is excluded on both sides.
- **Baseline fairness, hashing.** The comparator is Python `hashlib`,
  i.e. OpenSSL **plus Python call/object overhead per operation**,
  against an in-process native loop. At 32–64 B that overhead is a
  large share of the comparator's ~277–297 ns, so the small-input
  "wins" measure API overhead at least as much as hash speed and are
  not evidence the SHA-256 core is faster — at 64 KiB, where overhead
  is negligible, Blood loses 4.08× to SHA-NI. The same caution applies
  to HMAC-SHA256 32 B and scrypt at n=1024. A fair core comparison
  needs a native OpenSSL harness, which does not exist here yet.
- **Shared-VM caveat.** Absolute numbers from a shared or loaded VM
  measure contention, not code. Evidence: the own-workload first run
  (load 12.2→16.8 on 4 vCPUs) produced p99s 10–200× its p50s, and a
  2026-12-31 local reproducibility check on a shared VM at load
  ~10–16 (4 vCPUs) inflated even the Python comparator ~10× versus
  the dedicated-machine canonical run (SHA-256 64 B: ~3,505 vs
  297 ns/op). That check verified correctness gates only; **no number
  from it is published or claimed**. Canonical figures come from the
  dedicated machine at load 0.02–0.15; anything measured above
  load ≈ CPU count should be treated as contention-bound.
- **Exit criteria are not yet met for the canonical figures.** The
  canonical reruns are one machine and one session each: template
  0.4.0 for the template rows (rerun after the regression fix) and
  security 0.3.0 for the hash rows. The second-machine reproduction
  below covered an earlier package version, so by the exit criteria
  in the next section every canonical figure — **wins** (cached
  and fresh template, SHA-256 64 B/32 B, HMAC-SHA256, scrypt) and
  **losses** (SHA-256 64 KiB 4.08×, PBKDF2-HMAC-SHA256 1.96×)
  alike — is **preliminary**: measured, scoped, and labeled as
  such, not a claimed headline. Losses carry the same preliminary
  label as wins; neither is published as a settled figure. There
  is currently **no headline performance claim** this project can honestly make; the strongest honest
  statement is the scoped table itself, losses included.
- **Local versions versus the canonical versions.** The canonical
  template rows now describe local template 0.4.0 (public head
  still 0.3.0, whose cached render was the 4.54× loss) — do not
  quote the 0.4.0 cached/fresh figures for the public package.
  Local security is also 0.4.0 (public head 0.3.0) and now routes
  SHA-256/HMAC/PBKDF2 through the standard-library implementation,
  but it has not had a canonical rerun, so the canonical hash rows
  still describe security 0.3.0 — do not quote them for 0.4.0
  until the canonical harness is rerun against security 0.4.0 on a
  quiet dedicated machine and reproduced. The harnesses were
  updated 2026-12-31 for the 0.4.0
  `Result`-returning PBKDF2/scrypt APIs (unwrap + 32-byte clone inside
  the timed loop; negligible against millisecond KDFs, disclosed
  here) and re-verified for correctness locally; that check produced
  no publishable numbers (shared VM, above).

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
| Performance suite | 🔨 In progress | Canonical rerun 2026-12-31: the template 0.3.0 cached-render regression (4.54× loss, deep-cloning the context and loop items every render) is fixed in template 0.4.0 — dedicated-machine rerun measures cached 12,738 ns vs Jinja2 136,025 ns (0.09×) and fresh 39,277 (corrected median) vs 1,067,127 (0.04×) on the stated workload, preliminary (single machine, local template 0.4.0 without public SHA, exit criteria not yet cleared — see methodology limitations). The template ~6× tuning-round claim stays retired and must not be quoted. SHA-256 loses 4.08× at 64 KiB and wins 0.84× at 64 B, preliminary — not a general hashing win; PBKDF2 still loses and says so. Own-workload p50/p95/p99 suite added 2026-12-31 (`bench/`); first run was contention-bound and is labeled as such, not claimed |
| Security properties | 🔨 In progress | Safe defaults present in the template and framework pre-release layers (no package is Shipped yet); automated property tests expanding |
| Developer experience | 🔨 In progress | Quickstart published; clean-machine timing pending |
| Footprint | 🗓️ Planned | Single-binary deploy shape exists in pre-release packages; no measured footprint table yet, and no Shipped artifact to measure |

This table is updated with every benchmark run. When a number appears
here, its harness, hardware, versions, and raw output appear with it —
wins and losses alike.

### Canonical numbers (one figure per metric)

The single canonical figure for each metric below is the median from
the dedicated-machine canonical rerun of 2026-12-31 (AMD EPYC,
4 vCPUs, 8 GiB RAM, load average 0.02–0.15; Blood 0.0.28 release
builds; template 0.4.0 (template rows, rerun after the regression fix), security 0.3.0 (hash rows); Python 3.13.5, Jinja2 3.1.6;
seven interleaved rounds, fresh comparator each round; workload
definitions in the canonical rerun section). Every other number in
this document is historical or provisional and is labeled as such in
its section heading; do not quote a historical figure as the current
result. When a new dedicated-machine rerun lands, this table and the
canonical rerun section change together and the previous canonical
run becomes historical. Template rows describe template 0.4.0;
hash rows describe security 0.3.0 (security 0.4.0 not yet
benchmarked, do not quote hash numbers for it).

| Metric (median ns/op) | Blood | Comparator | Verdict |
|---|---:|---:|---|
| Template cached render (466-byte source, 50-user context, 2,922-byte output) | 12,738 | Jinja2 136,025 | Win, 0.09× (preliminary) |
| Template fresh parse+render (same workload) | 39,277 | Jinja2 1,067,127 | Win, 0.04× (preliminary) |
| SHA-256, 64 KiB | 125,925 | hashlib 31,087 | Loss, 4.08× (preliminary) |
| SHA-256, 64 B | 249 | hashlib 297 | Win, 0.84× (preliminary) |
| SHA-256, 32 B | 126 | hashlib 277 | Win, 0.45× (preliminary) |
| HMAC-SHA256, 32 B | 597 | hashlib 1,091 | Win, 0.55× (preliminary) |
| PBKDF2-HMAC-SHA256, 10k iterations | 2,416,193 | hashlib 1,226,073 | Loss, 1.96× (preliminary) |
| scrypt, n=1024, r=8, p=1 | 1,051,239 | hashlib 1,381,596 | Win, 0.76× (preliminary) |

Verdict ratios are the median per-round Blood/comparator ratio, not
the ratio of the two medians in the table (dividing the medians can
differ in the second decimal, e.g. SHA-256 64 KiB and PBKDF2).

## Historical: first results — 2026-12-31 (superseded)

Harnesses and raw output: [benchmarks/](benchmarks/README.md),
[benchmarks/results-2026-12-31.md](benchmarks/results-2026-12-31.md).
Shared Linux VM (AMD EPYC 9D25, 4 vCPUs), Blood 0.0.28 release builds,
Python 3.12.3, Jinja2 3.1.6. Seven interleaved rounds per side, warm-up
first, in-process timing, correctness sample byte-identical on both
sides. Machine load varied during the run, so read the per-round ratios
alongside the medians.

Template rendering — the exact measured workload, and the limit of
every template claim in this document: identical base template
(197 bytes) and page template (269 bytes; 466 bytes of source total)
and an identical 50-user context on both sides. The page extends the
base layout, applies `upper`/`length` filters, loops over the 50 users
with `loop.index`, a per-user conditional, and autoescaped fields;
output is 2,922 bytes, byte-identical on both sides. "Cached" means
compile-once, render-many on both sides: Blood compiles each template
once on `Engine.add` registration and reuses the node tree, Jinja2
reuses its compiled template object (autoescape on). "Fresh" means
parse/compile plus render on every iteration: Blood builds a new
engine and registers both templates each time; Jinja2 calls
`from_string` for the page each time with the base template served
from its loader. Ratios from this workload describe this template,
this context size, and these feature paths only — not template
rendering in general, and not other template sizes or feature mixes.

| Metric (median ns/render) | Blood before tuning | Blood after tuning | Jinja2 | Verdict |
|---|---:|---:|---:|---|
| Cached template render | 1,460,645 | 278,222 | 665,798 | Lost before (2.04× slower per round); wins after (0.42×) (historical) |
| Fresh parse + render | 1,383,637 | 298,688 | 6,064,851 | Win before and after (0.05× after) (historical) |

The loss was chased, not filed away: the engine re-parsed template
source on every render. It now compiles each template once on
registration into a node tree with pre-parsed expressions and renders
by walking the tree (package tests 18/18 green before and after, output
unchanged). Cached rendering improved about 5× and moved ahead of
Jinja2 3.1.6 on this workload, on this first machine (median
278,222 vs 665,798 ns/render, about 2.4× by median; fresh about
20× by median). Those first-machine ratios were not the headline
claim, and the second-machine reproduction below has since been
withdrawn for the current package (see its banner).

Hashing: pure-Blood SHA-256 / PBKDF2-HMAC-SHA256 against Python
`hashlib` (OpenSSL), outputs identical including test vectors.

| Metric (median ns/hash) | Blood | hashlib | Verdict |
|---|---:|---:|---|
| SHA-256, 64 KiB | 605,069 | 74,033 | Loss, 5.68× per round (historical) |
| SHA-256, 64 B | 1,128 | 784 | Loss, 1.52× per round (historical) |
| PBKDF2-HMAC-SHA256, 10k iterations | 27,276,350 | 5,700,235 | Loss, 6.29× per round (historical) |

This loss is structural, with evidence: OpenSSL uses SHA-NI hardware
instructions (present on this CPU); the Blood implementation is
portable scalar code with no FFI. Constant-factor tuning cannot close
a hardware gap. The honest options are a standard-library or FFI crypto
bridge (pinned and documented, per our rules) or accepting the
portability trade-off — and until one ships, this table keeps showing
the loss.

These were first-run numbers on one shared machine, reproduced below
on a second, dedicated machine before any metric was claimed.

## Historical: second machine — 2026-12-31 (superseded)

> Historical only. The 1.9× cached / 14× fresh figures below
> describe the package version measured then; both are withdrawn
> for template 0.3.0, as is the later provisional ~6× tuning
> figure. Current figures are the canonical table above.

Raw output: [benchmarks/results-2026-12-31-machine2.md](benchmarks/results-2026-12-31-machine2.md).
Dedicated Linux machine (AMD EPYC, 4 vCPUs, 7.8 GiB RAM, `sha_ni`
present), Blood 0.0.28 release builds, Python 3.13.5, Jinja2 3.1.6.
Load average under 0.3; seven interleaved rounds, same harnesses,
correctness samples byte-identical on both sides.

| Metric (median ns/op) | Blood | Comparator | Verdict |
|---|---:|---:|---|
| Template cached render | 73,918 | Jinja2 140,012 | Win, 0.53× per round (historical) |
| Template fresh parse+render | 78,127 | Jinja2 1,105,138 | Win, 0.07× per round (historical) |
| SHA-256, 64 KiB | 196,183 | hashlib 33,065 | Loss, 6.03× per round (historical) |
| SHA-256, 64 B | 481 | hashlib 305 | Loss, 1.55× per round (historical) |
| PBKDF2-HMAC-SHA256, 10k iters | 11,144,467 | hashlib 1,260,397 | Loss, 8.84× per round (historical) |

Template rendering on the workload defined above was then reported
as clearing the performance exit criteria: harness and raw output
committed, median of seven interleaved rounds, correctness checks
pass, and the same win/loss verdict reproduced on a second machine
(the ratios differ by machine; the verdict did not). That scoped
claim — withdrawn for the current package, per the banner above —
was, second machine only
(dedicated AMD EPYC, 4 vCPUs, 7.8 GiB RAM, load under 0.3; Blood
0.0.28 release build; Python 3.13.5, Jinja2 3.1.6, autoescape on):
for the 466-byte base+page source, 50-user context, 2,922-byte
output workload, median cached compile-once render was 73,918 vs
140,012 ns/render — about 1.9× faster than Jinja2 3.1.6 on that
workload — and median fresh parse+render was 78,127 vs 1,105,138
ns/render, about 14× faster on that workload. No claim is made for
other templates, context sizes, feature mixes, Jinja2 versions or
configurations, or machines. Historical scope: this describes the
package version measured in this run. A later canonical rerun
against template 0.3.0 (below) found cached rendering regressed
and withdrew the cached win claim for the current package; do not
quote the 1.9× figure for 0.3.0.

The PBKDF2 loss was chased on this machine before publishing: HMAC
pad blocks were re-hashed every iteration. The security package now
absorbs the pad states once, halving the blocks per iteration
(tests 19/19 green, outputs unchanged):

| Metric (median ns/op) | Blood before | Blood after | Comparator | Verdict |
|---|---:|---:|---:|---|
| PBKDF2-HMAC-SHA256, 10k iters | 11,144,467 | 5,500,552 | hashlib 1,228,364 | Loss, 4.48× per round (historical) |

The remaining hash gap is structural, as on the first machine:
OpenSSL uses SHA-NI hardware instructions; the Blood implementation
is portable scalar code with no FFI. The honest options are a
standard-library or FFI crypto bridge (pinned and documented, per our
rules) or accepting the portability trade-off — and until one ships,
this table keeps showing the loss.

## Historical: tuning round — 2026-12-31 (provisional, superseded)

> **Retired claim:** the template ~6× figure (6.3× cached, 39×
> fresh below) is retired. Superseded first by the canonical
> rerun below (merged feature set, template/security 0.3.0,
> cached-render loss) and then, for the template rows, by the
> template 0.4.0 regression-fix rerun (canonical table above,
> preliminary): the
> provisional template ratios in this section did not survive
> the merge, used a carried-over comparator median, and must
> not be quoted as current results in any summary. Kept only
> as the record of that round.

Same dedicated machine and protocol as the second-machine run above
(AMD EPYC, 4 vCPUs, `sha_ni` present, Blood 0.0.28 release builds,
Python 3.13.5, Jinja2 3.1.6). This round chased the losses and the
template gap with constant-factor work only: no safety feature was
disabled, no benchmark input was special-cased, and correctness
samples stayed byte-identical on both sides. Package tests were green
throughout the round (security 22/22, template 46/46 at bench time;
26/26 and 68/68 at publish time after concurrent feature work merged
into both packages, so the template numbers below are provisional
until the harness is rerun against the merged feature set).

Template rendering, same 466-byte base+page, 50-user, 2,922-byte
output workload as above, cached = compile-once on registration.
These tuning-round ratios are provisional and are not the headline
claim: they come from this one machine, the Jinja2 column repeats
the previous run's medians exactly rather than a fresh interleaved
comparator run in this round, and (as noted above) the harness must
be rerun against the merged feature set and reproduced on a second
machine before any larger ratio replaces the scoped 1.9× cached /
14× fresh second-machine claim above:

| Metric (median ns/render) | Blood before | Blood after | Jinja2 | Verdict |
|---|---:|---:|---:|---|
| Cached template render | 70,207 | 22,071 | 140,012 | **Retired** — provisional ratio of medians about 6.3× vs the carried-over Jinja2 median above; do not quote |
| Fresh parse + render | 74,995 | 28,339 | 1,105,138 | **Retired** — provisional ratio of medians about 39× vs the carried-over Jinja2 median above; do not quote |

Hashing and key derivation against Python `hashlib`:

| Metric (median ns/op) | Blood before | Blood after | hashlib | Verdict |
|---|---:|---:|---:|---|
| SHA-256, 64 KiB | 194,579 | 124,628 | 30,648 | Loss, 6.33× → 4.06× (provisional, superseded) |
| PBKDF2-HMAC-SHA256, 10k iterations | 5,891,024 | 2,401,137 | 1,227,593 | Loss, 4.86× → 1.96× (provisional, superseded) |
| SHA-256, 32 B | — | ~150 | 228 | Win (provisional, superseded) |
| HMAC-SHA256, 32 B | — | ~577 | 1,010 | Win (provisional, superseded) |
| scrypt, n=1024 | — | ~1,017,000 | 1,368,134 | Win (provisional, superseded) |

Small-input hashing flipped from loss to win at the measured sizes
only: at 32 B the per-call overhead dominates, and the tuned Blood
path measured ahead of the comparator there, as did HMAC-SHA256 at
32 B and scrypt at n=1024, on this machine in this round (values
marked ~ are approximate). That is not a general "hashing is faster"
claim. The two remaining losses are large-input SHA-256 (64 KiB,
still about 4.06× behind) and PBKDF2-HMAC-SHA256 at 10k iterations
built on it (gap narrowed across rounds, 8.84× → 4.48× → 1.96×,
still a loss). That gap is
structural, with evidence from this round: the scalar compression
loop measures about 6.07 cycles per byte, which is the practical
floor for portable scalar code, while the comparator runs SHA-NI
hardware instructions. Closing the rest needs a standard-library or
FFI crypto bridge (pinned and documented, per our rules) or accepting
the portability trade-off — and until one ships, this table keeps
showing the loss at its honest size.

### Next tuning targets

Recorded from this round's profiling, not yet fixed:

- **Internationalization catalog lookup** clones the catalog on the
  hot path; removing the clone was estimated in profiling as a large
  opportunity on that operation. That estimate is unmeasured — no
  harness, baseline, or sample size backs a numeric multiple, so no
  figure is claimed here until a before/after run exists.
- **ORM row grouping** (`group_rows_by`) is O(n²) in the number of
  rows; a hash-indexed grouping pass removes the quadratic term.
- **Queue operations** scan linearly, O(n) per operation; an indexed
  structure removes the scan from the hot path.

Each target gets the same treatment as this round: harness first,
before/after numbers on a stated machine, tests green, losses
published alongside wins.

## Canonical template rerun — 2026-12-31 (regression fix, template 0.4.0)

Raw output: [benchmarks/results-2026-12-31-template-fix.md](benchmarks/results-2026-12-31-template-fix.md).
Same dedicated machine (AMD EPYC, 4 vCPUs, 8 GiB RAM, load average
0.08–0.41), Blood 0.0.28 release build, template package 0.4.0
(tests 108/108), Python 3.13.5, Jinja2 3.1.6. Seven interleaved
rounds, fresh comparator each round, same canonical harness and
workload (466-byte source, 50-user context, 2,922-byte output,
byte-identical sample, fnv 718559575).

Root cause of the 0.3.0 regression: every cached render
deep-cloned the host context (50 user maps), the loop list twice
(`|length` and the `for`), and each loop item twice — 1,308 heap
allocations per render. The fix threads the context as a borrow,
borrows loop items and binds the loop variable by index, and
reads paths in place for output/conditions/`is defined`/leading
`|length`: 50 allocations per render, semantics and output
unchanged.

| Metric (median ns/op) | Blood | Comparator | Verdict |
|---|---:|---:|---|
| Template cached render | 12,738 (12,340–13,576) | Jinja2 136,025 (134,076–136,580) | Win, 0.09× (preliminary) |
| Template fresh parse+render | 39,277 (38,790–45,209) | Jinja2 1,067,127 (1,042,496–1,084,660) | Win, 0.04× (preliminary) |

Scoped to this template, context size, feature mix, versions, and
machine; single-machine, so preliminary until reproduced on a
second machine. Hash rows in the canonical table are unchanged
(security 0.3.0, section below, now historical for template).

## Historical: canonical rerun — 2026-12-31 (merged feature set, template 0.3.0, superseded for template)

Raw output:
[benchmarks/results-2026-12-31-canonical-rerun.md](benchmarks/results-2026-12-31-canonical-rerun.md).
This rerun replaces the tuning round's provisional numbers: same
dedicated machine (AMD EPYC, 4 vCPUs, 8 GiB RAM, `sha_ni` present,
load average 0.02–0.15 before the run), Blood 0.0.28 release builds,
template package 0.3.0 and security package 0.3.0 (the merged feature
set; tests template 68/68, security 26/26), Python 3.13.5, Jinja2
3.1.6, MarkupSafe 3.0.4. Seven interleaved rounds with a fresh
comparator run in every round — no comparator median is carried over
from an earlier run. Correctness byte-identical on both sides in
every round: the full 2,922-byte template sample, and every SHA-256 /
HMAC-SHA256 / PBKDF2 / scrypt output including test vectors. The hash
harness was extended with SHA-256 32 B, HMAC-SHA256 32 B (32-byte key
and data), and scrypt (n=1024, r=8, p=1, 32-byte output) so the
tuning round's small-input claims could be checked the same way;
the canonical metrics are unchanged.

| Metric (median ns/op) | Blood | Comparator | Verdict (median per-round ratio) |
|---|---:|---:|---|
| Template cached render | 615,431 | Jinja2 135,536 | **Loss, 4.54×** (historical, template 0.3.0) |
| Template fresh parse+render | 627,400 | Jinja2 1,049,736 | Win, 0.60× (preliminary) |
| SHA-256, 64 KiB | 125,925 | hashlib 31,087 | Loss, 4.08× (preliminary) |
| SHA-256, 64 B | 249 | hashlib 297 | Win, 0.84× (preliminary) |
| SHA-256, 32 B | 126 | hashlib 277 | Win, 0.45× (preliminary) |
| HMAC-SHA256, 32 B | 597 | hashlib 1,091 | Win, 0.55× (preliminary) |
| PBKDF2-HMAC-SHA256, 10k iterations | 2,416,193 | hashlib 1,226,073 | Loss, 1.96× (preliminary) |
| scrypt, n=1024, r=8, p=1 | 1,051,239 | hashlib 1,381,596 | Win, 0.76× (preliminary) |

Template: **the cached-render win claim was withdrawn for template
0.3.0** (superseded for template rows by the preliminary 0.4.0
regression-fix rerun above; the hash rows below remain canonical,
preliminary). Cached rendering regressed in the merged feature set —
615,431 ns/render against 73,918 in the second-machine run and the
provisional 22,071 in the tuning round, on the same workload and
machine (the pre-merge binary still measures about 73k ns/render on
this machine, so the regression is in the current template code, not
the harness or the machine). The scoped 1.9× cached claim above
described the package version measured then; it does not describe
template 0.3.0 and must not be quoted for it. Fresh parse+render
still wins on this workload, preliminary, by 0.60× per round
(about 1.7×), not the earlier 0.07×. Single-machine 0.3.0 result;
not a headline claim until reproduced on a second machine. Profiling and fixing the merged-feature
render regression, then rerunning this harness, is the next tuning
target; that rerun has since happened (template 0.4.0, preliminary,
canonical table above), so no cached-render claim is made for
0.3.0.

Hashing: SHA-256 loses 4.08× at 64 KiB and wins 0.84× at 64 B,
preliminary — as are the 32 B, HMAC-SHA256, and scrypt wins in the
table (single machine; small-input figures also partly measure
Python `hashlib` call overhead, see methodology limitations). The
small-input figures reproduce interleaved
against a fresh comparator and are published at their measured
scope only — on this machine, Blood 0.0.28, security 0.3.0:
SHA-256 at 64 B and 32 B, HMAC-SHA256 at 32 B, and scrypt at
n=1024/r=8/p=1 measured ahead of Python `hashlib`. That is not
a general "hashing is faster" claim and must not be summarized
as one.
Large-input SHA-256 (64 KiB, 4.08× behind) and PBKDF2-HMAC-SHA256 at
10k iterations (1.96× behind) still lose, for the structural reason
already stated: OpenSSL runs SHA-NI hardware instructions, the Blood
implementation is portable scalar code with no FFI. Until a pinned,
documented standard-library or FFI crypto bridge ships, those rows
keep showing the loss at its honest size.

## Historical: own-workload tail latency — 2026-12-31 (contention-bound, not claimed)

Suite: [bench/](bench/README.md) — harness
([bench/harness/main.blood](bench/harness/main.blood)), reproducible
runner ([bench/run.sh](bench/run.sh)), collector
([bench/collect.py](bench/collect.py)), raw samples and environment
([bench/results.json](bench/results.json)). This suite has no
comparison side; it tracks Bloodstack's own template and security
workloads so tail-latency and throughput regressions are visible run
over run, using the same workload definitions as above.

Method: Blood 0.0.28 release build, template package 0.2.0, security
package 0.2.0, shared Linux VM (AMD EPYC 9D25, 4 vCPUs, 7.8 GiB RAM).
Three runs; 300 samples per workload per run (200 for PBKDF2),
samples interleaved round-robin across workloads, warm-up excluded,
in-process wall-clock timing, nearest-rank percentiles, throughput =
total ops ÷ total measured time. Correctness gates (template sample
length/checksum, SHA-256 and PBKDF2 known values) passed before any
timing was accepted. `sha256_64b` is timed in batches of 200 because a
single op is ~1 µs; batching smooths its intra-batch tail, so its
p95/p99 are lower bounds. Every other workload is per-op samples.
Values below are the median across the three runs.

| Workload | p50 ns/op | p95 ns/op | p99 ns/op | Throughput ops/sec |
|---|---:|---:|---:|---:|
| Template cached render (50-user page) | 106,179 | 185,158 | 1,798,329 | 2,710 |
| Template fresh parse + render | 113,130 | 275,564 | 24,134,849 | 1,158 |
| SHA-256, 64 KiB | 297,556 | 2,294,484 | 8,652,364 | 980 (61.2 MiB/sec) |
| SHA-256, 64 B (batch=200) | 634 | 2,057 | 19,098 | 495,280 |
| PBKDF2-HMAC-SHA256, 10k iterations | 20,113,995 | 99,312,689 | 165,722,500 | 26 |

Read this run honestly: **the tail numbers measure machine contention
more than code.** Load average was 12.2 before and 16.8 after on a
4-vCPU shared VM — several times oversubscribed — and it shows. The
p50s were stable across runs (cached render 101,392–107,381 ns;
SHA-256 64 KiB 296,385–300,170 ns; SHA-256 64 B 624–635 ns; PBKDF2
the exception at 15.6–25.6 ms), while p99 ranges spanned one to two
orders of magnitude (cached render 761,623–67,142,231 ns; fresh parse
9,641,639–56,017,976 ns) and throughput swung with it (cached render
577–7,999 ops/sec). A p99 of 24 ms for a ~0.11 ms median render is a
scheduling pause, not template work.

So this first run proves the suite end to end — harness, correctness
gates, percentiles, throughput, raw samples, reproducible script — and
gives a stable p50 baseline on this machine. It does **not** clear
the performance exit criteria for tail latency: that needs a rerun on
a quiet machine and reproduction on a second machine, after which
this section's table gets replaced with those numbers and the ranges
to match. Until then, no p95/p99 claim is made from this run.

## New-protocol rerun attempt — 2027-01-01 (noise-rejected, preliminary)

Raw output and full report:
[benchmarks/results-2027-01-01-canonical-machine1.md](benchmarks/results-2027-01-01-canonical-machine1.md),
raw JSON for all three attempts and
[benchmarks/attempt-log.jsonl](benchmarks/attempt-log.jsonl)
committed alongside. Same dedicated machine (AMD EPYC, 4 vCPUs,
7.8 GiB RAM; governor unreadable in the VM, attested and stated in
the report), Blood 0.0.28 release builds, template 0.4.0 (tests
210/210) and security 0.4.0 (tests 67/67), Python 3.13.5,
Jinja2 3.1.6, new protocol (identical warm-up/samples/batch both
sides, monotonic clocks, per-op p50/p95). **All three attempts
were rejected by the accept gate** — attempt 1 hard-rejected (an
accept.py checker bug comparing bench package dicts to bare pins,
since fixed, plus p95 noise), attempts 2–3 noise-rejected (one
single-round p95 spike each) — so **no figure below is canonical**
and the canonical table above is unchanged. Verdict direction was
identical across attempts; attempt 3 medians:

| Metric (median ns/op) | Blood | Comparator | Verdict |
|---|---:|---:|---|
| Template cached render | 14,211 | Jinja2 134,953 | Win, 0.106× (preliminary) |
| Template fresh parse+render | 148,172 | Jinja2 1,022,225 | Win, 0.145× (preliminary) |
| SHA-256, 64 KiB | 30,265 | hashlib 30,626 | Win, 0.987× (preliminary; attempt 2 inconclusive, range crossed 1.0) |
| SHA-256, 64 B (batch=100) | 86 | hashlib 273 | Win, 0.317× (preliminary) |
| SHA-256, 32 B (batch=100) | 56 | hashlib 246 | Win, 0.230× (preliminary) |
| HMAC-SHA256, 32 B (batch=100) | 132 | hashlib 1,055 | Win, 0.125× (preliminary) |
| PBKDF2-HMAC-SHA256, 10k iterations | 1,441,754 | hashlib 1,215,705 | **Loss, 1.182× (preliminary)** |
| scrypt, n=1024, r=8, p=1 | 1,210,828 | hashlib 1,373,513 | Win, 0.882× (preliminary) |

What changed since the canonical table: security 0.4.0 routes
SHA-256/HMAC through the standard library, and the large-input
SHA-256 loss (4.08×, security 0.3.0 scalar code vs SHA-NI) closed
to roughly parity — that is the pinned standard-library bridge
this document named as the honest option, now measured, still
preliminary. PBKDF2 still loses (1.182× attempt 3; 1.48×/1.23× in
attempts 1–2, Blood median unstable across attempts while the
comparator held ~1.21M ns): one stdlib HMAC call plus allocation
per iteration from Blood code against a single C loop. Template
fresh parse+render regressed in absolute terms (148,172 vs
39,277 ns canonical) because the contextual-encoding lint is paid
per fresh registration; it still wins, and that lint cost is the
next template tuning target. The run also caught a real template
bug before any timing counted: a block slot inside `<title>`
double-escaped its data (`&amp;amp;`); fixed with a regression
test, sample byte-identical again. Small-input hash rows still
partly measure Python call overhead (see methodology limitations);
the 64 KiB row is the honest core comparison and it is parity,
not a rout. A quiet accepted run plus second-machine reproduction
are still required before any of these figures replace the
canonical table or lose the preliminary label.

## Daily tuning run — 2027-01-02 (preliminary)

Raw output and full report:
[benchmarks/results-2027-01-02-tuning.md](benchmarks/results-2027-01-02-tuning.md),
with baseline and final raw-sample JSON committed alongside. Same
dedicated machine (AMD EPYC, 4 vCPUs, 8 GiB RAM; load 0.09 before the
baseline run, 0.41 before the final run), Blood 0.0.30 release builds,
template 0.4.2 (tests 210/210) and security 0.4.2 plus the tuning
below (tests 67/67), Python 3.13.5, Jinja2 3.1.6, new protocol
(7 interleaved rounds). Single machine, no second-machine
reproduction: **preliminary**, canonical table above unchanged. The
canonical preflight/accept pins still name Blood 0.0.28 and
template/security 0.4.0; updating them is a separate deliberate
change. `compare.py` now derives its harness workspace toolchain pin
from `blood --version` (Blood 0.0.30 refuses the old hardcoded
0.0.28 pin).

PBKDF2, the sole remaining loss, had worsened under Blood 0.0.30
(baseline 2,142,156 vs hashlib 1,229,295 ns, 1.740x). The inner loop
allocated a `Vec<u8>` per iteration; chaining values now stay in
fixed `[u8; 32]` arrays through package-internal array forms of the
same canonical `std.crypto` HMAC (wiping preserved), and
`vec_of_32` allocates with capacity. Final medians:

| Metric (median ns/op) | Blood | Comparator | Verdict |
|---|---:|---:|---|
| Template cached render | 12,669 | Jinja2 138,488 | Win, 0.091x (preliminary) |
| Template fresh parse+render | 155,343 | Jinja2 1,074,393 | Win, 0.146x (preliminary) |
| SHA-256, 64 KiB | 31,097 | hashlib 31,357 | Parity, 0.997x, range crosses 1.0 (preliminary) |
| SHA-256, 64 B (batch=100) | 63 | hashlib 262 | Win, 0.241x (preliminary) |
| SHA-256, 32 B (batch=100) | 50 | hashlib 238 | Win, 0.212x (preliminary) |
| HMAC-SHA256, 32 B (batch=100) | 108 | hashlib 1,068 | Win, 0.101x (preliminary) |
| PBKDF2-HMAC-SHA256, 10k iterations | 1,297,928 | hashlib 1,252,029 | **Loss, 1.047x (preliminary)** |
| scrypt, n=1024, r=8, p=1 | 1,056,526 | hashlib 1,408,875 | Win, 0.749x (preliminary) |

The verdict set is unchanged from 2027-01-01; PBKDF2 narrowed from
1.740x (today's baseline) to 1.047x. The remaining gap is structural
(one standard-library HMAC call per iteration, key padding redone
per call, against a single C loop reusing pad states) and needs a
standard-library PBKDF2 or HMAC-state entry point. Template fresh
parse+render (~150k ns, contextual-encoding lint per registration)
remains the next template target. Small-input hash rows still partly
measure Python call overhead.

## Challenging a result

Found a flaw in a harness, a configuration, or a comparison? Open an
issue with the rerun that shows it. A corrected benchmark that moves a
number against us is a contribution we credit by name.

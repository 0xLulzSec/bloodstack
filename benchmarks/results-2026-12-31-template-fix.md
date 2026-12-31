# Raw results, canonical template rerun (regression fix) — 2026-12-31

Environment: dedicated Linux machine (instabox `bloodstack`, AMD EPYC,
4 vCPUs, 8 GiB RAM), Blood 0.0.28 (`blood build --release`), template
package 0.4.0 (tests 108/108), Python 3.13.5, Jinja2 3.1.6. Load
average 0.08–0.41 during the run; seven interleaved rounds, sides
interleaved round by round, same canonical harnesses as
[results-2026-12-31-canonical-rerun.md](results-2026-12-31-canonical-rerun.md)
(`template/bench_template.blood`, `template/bench_template.py`).

Workload: 466-byte base+page source with layout inheritance, 50-user
context, `upper`/`length` filters, loop with `loop.index`, per-user
conditional, autoescaping; 2,922-byte output. Correctness: sample
byte-identical on both sides in every round (`sample_len=2922`,
`sample_fnv=718559575`, matching the canonical rerun).

Root cause of the template 0.3.0 regression (cached 615,431 ns,
4.54× loss): every cached render deep-cloned the host context, the
loop list twice, and each loop item twice — 1,308 heap allocations
per render. Fix in 0.4.0: context threaded as a borrow, loop items
borrowed with the loop variable bound by index, path reads in place
for output/conditions/`is defined`/leading `|length` — 50
allocations per render, semantics and output unchanged.

```text
load_before: 0.08 0.37 0.26
== round1 blood
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=13576 total_len=8766000
fresh_ns_per_render=45209 total_len=2922000
== round1 jinja
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=136580 total_len=8766000
fresh_ns_per_render=1081796 total_len=2922000
== round2 blood
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=13280 total_len=8766000
fresh_ns_per_render=40262 total_len=2922000
== round2 jinja
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=136204 total_len=8766000
fresh_ns_per_render=1084660 total_len=2922000
== round3 blood
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=13010 total_len=8766000
fresh_ns_per_render=40953 total_len=2922000
== round3 jinja
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=136025 total_len=8766000
fresh_ns_per_render=1067127 total_len=2922000
== round4 blood
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=12738 total_len=8766000
fresh_ns_per_render=39277 total_len=2922000
== round4 jinja
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=135629 total_len=8766000
fresh_ns_per_render=1068060 total_len=2922000
== round5 blood
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=12437 total_len=8766000
fresh_ns_per_render=38790 total_len=2922000
== round5 jinja
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=136137 total_len=8766000
fresh_ns_per_render=1048189 total_len=2922000
== round6 blood
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=12340 total_len=8766000
fresh_ns_per_render=39066 total_len=2922000
== round6 jinja
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=135838 total_len=8766000
fresh_ns_per_render=1042496 total_len=2922000
== round7 blood
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=12464 total_len=8766000
fresh_ns_per_render=38883 total_len=2922000
== round7 jinja
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=134076 total_len=8766000
fresh_ns_per_render=1044138 total_len=2922000
load_after: 0.29 0.41 0.27
```

Medians (ns per render), ranges, and ratio vs Jinja2 (ratio < 1 is a Blood win; ratios below are rounded — median per-round ratios recompute to 0.094 cached / 0.037 fresh, ratios of medians to 0.094 / 0.037; `scripts/docs_check.py` gates the medians):

| Metric | Blood median (range) | Jinja2 median (range) | Ratio |
|---|---:|---:|---:|
| Template cached render | 12,738 (12,340–13,576) | 136,025 (134,076–136,580) | 0.09 (win) |
| Template fresh parse+render | 39,277 (38,790–45,209) | 1,067,127 (1,042,496–1,084,660) | 0.04 (win) |

Correction (audit 2026-12-31): the fresh median is 39,277 (4th of
7 sorted samples 38,790/38,883/39,066/39,277/40,262/40,953/45,209),
not 39,066. Raw samples above are unchanged.

Scoped to this template, context size, feature mix, versions, and
machine. Single-machine result: preliminary until reproduced on a
second machine. Hash metrics were not rerun; their canonical
figures remain the security 0.3.0 rows in
[../BENCHMARKS.md](../BENCHMARKS.md).

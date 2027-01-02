# Daily tuning run — 2027-01-02 (preliminary)

Raw output: `results-2027-01-02-tuning-baseline.json` (before tuning,
sha256 e64ab2da7bcc0e171a0db30c362d6dcec08ac4314e2670b08acead6ef9a78b28)
and `results-2027-01-02-tuning.json` (after tuning, sha256
a991cc28a475dafb07fde0e98d1846d97916ab00b9e33072ae98cb99903d6d9b),
committed alongside this file. Both are full raw-sample JSON from
`compare.py` (7 interleaved rounds, 1,000 samples/workload/round/side,
batch=100 for small-input hash, monotonic clocks, correctness and
per-sample checksum gates passed every round).

Machine: dedicated instabox `bloodstack`, AMD EPYC, 4 vCPUs, 8 GiB RAM.
Load average before/after: baseline 0.09/0.70, final 0.41/0.74
(1-minute; the final run started at 0.41, so its absolute medians carry
more noise than the baseline's — ranges are in the JSON).
Blood 0.0.30 (#b47e811c), template 0.4.2, security 0.4.2 (plus the
tuning below, unreleased), Python 3.13.5, Jinja2 3.1.6, release builds
both sides. Tests: template 210/210, security 67/67 on Blood 0.0.30.

This is a daily tuning run, not a canonical claim: single machine, no
second-machine reproduction yet, so every figure is preliminary and
the canonical table in BENCHMARKS.md is unchanged. The canonical
preflight/accept pins (Blood 0.0.28, template/security 0.4.0) no
longer match the current packages; updating those pins is a separate
deliberate change, not done here. `compare.py` now derives its harness
workspace toolchain pin from `blood --version` instead of hardcoding
0.0.28 (which Blood 0.0.30 refuses as below its minimum checkout pin).

## What was tuned

PBKDF2-HMAC-SHA256 was the only loss, and it had worsened under
Blood 0.0.30: baseline median 2,142,156 ns vs hashlib 1,229,295 ns
(1.740x), against 1.182x measured 2027-01-01 on Blood 0.0.28.
Profiling pointed at the inner loop allocating a `Vec<u8>` per
iteration (`vec_of_32` push loop, plus a clone and wipes). Two
constant-factor changes, each re-benchmarked before keeping:

1. PBKDF2 chaining values stay in fixed `[u8; 32]` arrays via
   package-internal array HMAC forms in `primitives.blood` (same
   canonical `std.crypto.hmac_sha256`; wiping preserved). After this
   change alone: PBKDF2 1,272,551 ns vs 1,234,373 ns (1.036x).
2. `vec_of_32` allocates with capacity 32 instead of growing.
   Small-input hash medians improved (SHA-256 64 B 87 -> 63 ns,
   HMAC-SHA256 32 B 133 -> 108 ns in the final run); PBKDF2 was
   unchanged within noise, as expected since it no longer uses it
   per iteration.

No safety feature was disabled, no benchmark input special-cased,
correctness samples byte-identical on both sides in every round.

## Final medians (median of 7 round p50s, ns/op)

| Metric | Blood | Comparator | Median per-round ratio | Verdict |
|---|---:|---:|---:|---|
| Template cached render | 12,669 | Jinja2 138,488 | 0.091x | Win (preliminary) |
| Template fresh parse+render | 155,343 | Jinja2 1,074,393 | 0.146x | Win (preliminary) |
| SHA-256, 64 KiB | 31,097 | hashlib 31,357 | 0.997x (range 0.970-1.031) | Parity; range crosses 1.0, no win claimed from this run |
| SHA-256, 64 B (batch=100) | 63 | hashlib 262 | 0.241x | Win (preliminary) |
| SHA-256, 32 B (batch=100) | 50 | hashlib 238 | 0.212x | Win (preliminary) |
| HMAC-SHA256, 32 B (batch=100) | 108 | hashlib 1,068 | 0.101x | Win (preliminary) |
| PBKDF2-HMAC-SHA256, 10k iterations | 1,297,928 | hashlib 1,252,029 | 1.047x (range 1.006-1.070) | **Loss (preliminary)** |
| scrypt, n=1024, r=8, p=1 | 1,056,526 | hashlib 1,408,875 | 0.749x | Win (preliminary) |

Verdict set versus 2027-01-01 is unchanged: the same seven wins
(SHA-256 64 KiB at parity, counted as before) and PBKDF2 the sole
loss, narrowed from 1.182x (2027-01-01, Blood 0.0.28) and 1.740x
(today's pre-tuning baseline, Blood 0.0.30) to 1.047x. The remaining
PBKDF2 gap is structural: one `std.crypto` HMAC call per iteration
from Blood code (key padding redone per call) against a single C
loop in the comparator that reuses pad states. Closing it needs a
standard-library PBKDF2 or HMAC-state entry point; that is the next
honest target, not a constant-factor tweak. Template fresh
parse+render remains ~150k ns (contextual-encoding lint per fresh
registration, noted 2027-01-01); it still wins and remains the next
template tuning target. Small-input hash rows still partly measure
Python call overhead (see BENCHMARKS.md methodology limitations).

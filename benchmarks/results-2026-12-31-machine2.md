# Raw results, second machine — 2026-12-31

Environment: dedicated Linux machine (AMD EPYC, 4 vCPUs, 7.8 GiB RAM,
`sha_ni` CPU flag present), Blood 0.0.28 (`blood build --release`),
Python 3.13.5, Jinja2 3.1.6, MarkupSafe 3.0.4. Load average stayed
under 0.3 during the run; sides interleaved round by round, seven
rounds, same harnesses as [results-2026-12-31.md](results-2026-12-31.md).

Correctness: template sample byte-identical on both sides in every
round (2,922 bytes, checksum 718559575). SHA-256 and PBKDF2 outputs
identical to the Python side, including the `abc` and empty-string
vectors.

```text
== round 1 blood-template
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=72024 total_len=8766000
fresh_ns_per_render=77104 total_len=2922000
== round 1 jinja2
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=155634 total_len=8766000
fresh_ns_per_render=1239049 total_len=2922000
== round 1 blood-security
sha256_64k_ns_per_hash=195161 acc=15000
sha256_64b_ns_per_hash=453 acc=5060000
pbkdf2_10k_ns_per_hash=10953146 acc=1720
== round 1 python-hashlib
sha256_64k_ns_per_hash=33065 acc=150000
sha256_64b_ns_per_hash=298 acc=50600000
pbkdf2_10k_ns_per_hash=1243859 acc=17200
== round 2 blood-template
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=72301 total_len=8766000
fresh_ns_per_render=77146 total_len=2922000
== round 2 jinja2
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=136879 total_len=8766000
fresh_ns_per_render=1088451 total_len=2922000
== round 2 blood-security
sha256_64k_ns_per_hash=191260 acc=15000
sha256_64b_ns_per_hash=458 acc=5060000
pbkdf2_10k_ns_per_hash=11275007 acc=1720
== round 2 python-hashlib
sha256_64k_ns_per_hash=31734 acc=150000
sha256_64b_ns_per_hash=305 acc=50600000
pbkdf2_10k_ns_per_hash=1260397 acc=17200
== round 3 blood-template
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=73918 total_len=8766000
fresh_ns_per_render=78256 total_len=2922000
== round 3 jinja2
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=140012 total_len=8766000
fresh_ns_per_render=1108702 total_len=2922000
== round 3 blood-security
sha256_64k_ns_per_hash=202412 acc=15000
sha256_64b_ns_per_hash=505 acc=5060000
pbkdf2_10k_ns_per_hash=11388158 acc=1720
== round 3 python-hashlib
sha256_64k_ns_per_hash=33040 acc=150000
sha256_64b_ns_per_hash=305 acc=50600000
pbkdf2_10k_ns_per_hash=1258687 acc=17200
== round 4 blood-template
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=77441 total_len=8766000
fresh_ns_per_render=79738 total_len=2922000
== round 4 jinja2
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=143354 total_len=8766000
fresh_ns_per_render=1109435 total_len=2922000
== round 4 blood-security
sha256_64k_ns_per_hash=229251 acc=15000
sha256_64b_ns_per_hash=517 acc=5060000
pbkdf2_10k_ns_per_hash=11882460 acc=1720
== round 4 python-hashlib
sha256_64k_ns_per_hash=52703 acc=150000
sha256_64b_ns_per_hash=491 acc=50600000
pbkdf2_10k_ns_per_hash=1328771 acc=17200
== round 5 blood-template
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=74742 total_len=8766000
fresh_ns_per_render=78131 total_len=2922000
== round 5 jinja2
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=136975 total_len=8766000
fresh_ns_per_render=1095440 total_len=2922000
== round 5 blood-security
sha256_64k_ns_per_hash=207251 acc=15000
sha256_64b_ns_per_hash=494 acc=5060000
pbkdf2_10k_ns_per_hash=11144467 acc=1720
== round 5 python-hashlib
sha256_64k_ns_per_hash=33352 acc=150000
sha256_64b_ns_per_hash=307 acc=50600000
pbkdf2_10k_ns_per_hash=1276617 acc=17200
== round 6 blood-template
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=74717 total_len=8766000
fresh_ns_per_render=76743 total_len=2922000
== round 6 jinja2
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=139811 total_len=8766000
fresh_ns_per_render=1105138 total_len=2922000
== round 6 blood-security
sha256_64k_ns_per_hash=192657 acc=15000
sha256_64b_ns_per_hash=481 acc=5060000
pbkdf2_10k_ns_per_hash=11052504 acc=1720
== round 6 python-hashlib
sha256_64k_ns_per_hash=34911 acc=150000
sha256_64b_ns_per_hash=311 acc=50600000
pbkdf2_10k_ns_per_hash=1296694 acc=17200
== round 7 blood-template
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=73484 total_len=8766000
fresh_ns_per_render=78127 total_len=2922000
== round 7 jinja2
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=142691 total_len=8766000
fresh_ns_per_render=1093886 total_len=2922000
== round 7 blood-security
sha256_64k_ns_per_hash=196183 acc=15000
sha256_64b_ns_per_hash=471 acc=5060000
pbkdf2_10k_ns_per_hash=11063651 acc=1720
== round 7 python-hashlib
sha256_64k_ns_per_hash=32479 acc=150000
sha256_64b_ns_per_hash=303 acc=50600000
pbkdf2_10k_ns_per_hash=1252191 acc=17200
```

Medians (ns per operation) and median per-round ratio vs the comparator:

| Metric | Blood | Comparator | Ratio |
|---|---:|---:|---:|
| Template cached render | 73,918 | Jinja2 140,012 | 0.53 (win) |
| Template fresh parse+render | 78,127 | Jinja2 1,105,138 | 0.07 (win) |
| SHA-256, 64 KiB | 196,183 | hashlib 33,065 | 6.03 (loss) |
| SHA-256, 64 B | 481 | hashlib 305 | 1.55 (loss) |
| PBKDF2-HMAC-SHA256, 10k iters | 11,144,467 | hashlib 1,260,397 | 8.84 (loss) |

## Chasing the PBKDF2 loss

The PBKDF2 gap was wider here than on the first machine, so it was
chased before publishing: HMAC pad blocks were being re-hashed on
every iteration (four compression blocks per iteration). The security
package now absorbs the inner/outer pad states once and continues
from them, so each iteration costs two blocks. Package tests stay
19/19 green, outputs unchanged. Re-run on this machine, same protocol:

```text
== round 1 blood-security-tuned
sha256_64k_ns_per_hash=202012 acc=15000
sha256_64b_ns_per_hash=473 acc=5060000
pbkdf2_10k_ns_per_hash=5531392 acc=1720
== round 1 python-hashlib
sha256_64k_ns_per_hash=31180 acc=150000
sha256_64b_ns_per_hash=291 acc=50600000
pbkdf2_10k_ns_per_hash=1228364 acc=17200
== round 2 blood-security-tuned
sha256_64k_ns_per_hash=200429 acc=15000
sha256_64b_ns_per_hash=480 acc=5060000
pbkdf2_10k_ns_per_hash=5517002 acc=1720
== round 2 python-hashlib
sha256_64k_ns_per_hash=31728 acc=150000
sha256_64b_ns_per_hash=303 acc=50600000
pbkdf2_10k_ns_per_hash=1224919 acc=17200
== round 3 blood-security-tuned
sha256_64k_ns_per_hash=195466 acc=15000
sha256_64b_ns_per_hash=478 acc=5060000
pbkdf2_10k_ns_per_hash=5489000 acc=1720
== round 3 python-hashlib
sha256_64k_ns_per_hash=31241 acc=150000
sha256_64b_ns_per_hash=293 acc=50600000
pbkdf2_10k_ns_per_hash=1231146 acc=17200
== round 4 blood-security-tuned
sha256_64k_ns_per_hash=197652 acc=15000
sha256_64b_ns_per_hash=475 acc=5060000
pbkdf2_10k_ns_per_hash=5499434 acc=1720
== round 4 python-hashlib
sha256_64k_ns_per_hash=31232 acc=150000
sha256_64b_ns_per_hash=290 acc=50600000
pbkdf2_10k_ns_per_hash=1227348 acc=17200
== round 5 blood-security-tuned
sha256_64k_ns_per_hash=204728 acc=15000
sha256_64b_ns_per_hash=473 acc=5060000
pbkdf2_10k_ns_per_hash=5464546 acc=1720
== round 5 python-hashlib
sha256_64k_ns_per_hash=31014 acc=150000
sha256_64b_ns_per_hash=301 acc=50600000
pbkdf2_10k_ns_per_hash=1230790 acc=17200
== round 6 blood-security-tuned
sha256_64k_ns_per_hash=202607 acc=15000
sha256_64b_ns_per_hash=477 acc=5060000
pbkdf2_10k_ns_per_hash=5500552 acc=1720
== round 6 python-hashlib
sha256_64k_ns_per_hash=30893 acc=150000
sha256_64b_ns_per_hash=304 acc=50600000
pbkdf2_10k_ns_per_hash=1222420 acc=17200
== round 7 blood-security-tuned
sha256_64k_ns_per_hash=196722 acc=15000
sha256_64b_ns_per_hash=469 acc=5060000
pbkdf2_10k_ns_per_hash=5506449 acc=1720
== round 7 python-hashlib
sha256_64k_ns_per_hash=30870 acc=150000
sha256_64b_ns_per_hash=302 acc=50600000
pbkdf2_10k_ns_per_hash=1252191 acc=17200
```

| Metric | Blood before tuning | Blood after tuning | Comparator | Ratio after |
|---|---:|---:|---:|---:|
| PBKDF2-HMAC-SHA256, 10k iters | 11,144,467 | 5,500,552 | hashlib 1,228,364 | 4.48 (loss, median per-round ratio; ratio of medians 4.48) |
| SHA-256, 64 KiB | 196,183 | 200,429 | hashlib 31,180 | 6.37 (loss, median per-round ratio) |
Correction (audit 2026-12-31): the PBKDF2 hashlib median above is
1,228,364 (4th of 7 sorted samples), not 1,227,348, and the
SHA-256 64 KiB ratio is the median per-round ratio 6.37, not the ratio of medians 6.43. All ratios in this table are median per-round ratios (recomputed from the raw rounds by `scripts/docs_check.py`); where the ratio of medians differs it is stated.
Raw samples above are unchanged.

| SHA-256, 64 B | 481 | 475 | hashlib 301 | 1.58 (loss, median per-round ratio 1.584; ratio of medians 1.578) |

PBKDF2 improved about 2x. The remaining hash gap is structural:
the comparator runs OpenSSL with SHA-NI hardware instructions; the
Blood implementation is portable scalar code with no FFI. Closing it
needs a hardware or standard-library crypto bridge, pinned and
documented — until then this table keeps showing the loss.

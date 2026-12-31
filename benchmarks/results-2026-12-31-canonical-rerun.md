# Raw results, canonical rerun — 2026-12-31

Environment: dedicated Linux machine (instabox `bloodstack`, AMD EPYC,
4 vCPUs, 8 GiB RAM, `sha_ni` CPU flag present), Blood 0.0.28
(`blood build --release`), template package 0.3.0, security package
0.3.0, Python 3.13.5, Jinja2 3.1.6, MarkupSafe 3.0.4. Load average
0.02–0.15 before the run (quiet check first); seven interleaved rounds,
sides interleaved round by round, same canonical harnesses as
[results-2026-12-31-machine2.md](results-2026-12-31-machine2.md), with
the hash harness extended by SHA-256 32 B, HMAC-SHA256 32 B
(32-byte key and data, same deterministic pattern), and scrypt
(n=1024, r=8, p=1, 32-byte output, same password/salt as PBKDF2) so
the tuning round's small-input claims could be checked interleaved
against a fresh comparator run. Package tests: template 68/68,
security 26/26.

Correctness: template sample byte-identical on both sides in every
round (2,922 bytes, checksum 718559575, full `sample=` lines compared
with `cmp`). SHA-256, HMAC-SHA256, PBKDF2, and scrypt outputs
byte-identical to the Python side in every round, including the `abc`
and empty-string vectors (correctness lines compared with `cmp`).

```text
load_before: 0.15 0.14 0.09 1/173 13926
== round 1 blood-template
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=614136 total_len=8766000
fresh_ns_per_render=627400 total_len=2922000
== round 1 jinja2
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=134511 total_len=8766000
fresh_ns_per_render=1049736 total_len=2922000
template_sample_byte_identical=yes
== round 1 blood-security
sha256_abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
sha256_empty=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
sha256_64k=4b640d85ab3ba30fd02c9fc9db4a8928f416322ad27022ea58a65aaee68a4df2
sha256_64k_ns_per_hash=125925 acc=15000
sha256_64b_ns_per_hash=248 acc=5060000
pbkdf2_10k=56a384014ad36808cc0fab21f7526f986b5b0fe60d1a75cd31b7c80f1823d3de
pbkdf2_10k_ns_per_hash=2409578 acc=1720
sha256_32b=630dcd2966c4336691125448bbb25b4ff412a49c732db2c8abc1b8581bd710dd
sha256_32b_ns_per_hash=126 acc=1980000
hmac_sha256_32b=e8499be4f1980d68f13222a418df5cbd97d53fddf590c2108e22d40005b70713
hmac_sha256_32b_ns_per_hash=597 acc=4640000
scrypt_n1024=ec09f322cc31c048a7a70cfe9edc9d9dd61f5473ef3800a65fd56fa3c84ed6a3
scrypt_n1024_ns_per_hash=1051239 acc=4720
== round 1 python-hashlib
sha256_abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
sha256_empty=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
sha256_64k=4b640d85ab3ba30fd02c9fc9db4a8928f416322ad27022ea58a65aaee68a4df2
sha256_64k_ns_per_hash=30842 acc=150000
sha256_64b_ns_per_hash=300 acc=50600000
pbkdf2_10k=56a384014ad36808cc0fab21f7526f986b5b0fe60d1a75cd31b7c80f1823d3de
pbkdf2_10k_ns_per_hash=1223782 acc=17200
sha256_32b=630dcd2966c4336691125448bbb25b4ff412a49c732db2c8abc1b8581bd710dd
sha256_32b_ns_per_hash=295 acc=19800000
hmac_sha256_32b=e8499be4f1980d68f13222a418df5cbd97d53fddf590c2108e22d40005b70713
hmac_sha256_32b_ns_per_hash=1091 acc=46400000
scrypt_n1024=ec09f322cc31c048a7a70cfe9edc9d9dd61f5473ef3800a65fd56fa3c84ed6a3
scrypt_n1024_ns_per_hash=1381596 acc=47200
hash_outputs_byte_identical=yes
load_after_round_1: 0.22 0.16 0.09 1/173 13941
== round 2 blood-template
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=618771 total_len=8766000
fresh_ns_per_render=637996 total_len=2922000
== round 2 jinja2
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=135210 total_len=8766000
fresh_ns_per_render=1100849 total_len=2922000
template_sample_byte_identical=yes
== round 2 blood-security
sha256_abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
sha256_empty=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
sha256_64k=4b640d85ab3ba30fd02c9fc9db4a8928f416322ad27022ea58a65aaee68a4df2
sha256_64k_ns_per_hash=127057 acc=15000
sha256_64b_ns_per_hash=250 acc=5060000
pbkdf2_10k=56a384014ad36808cc0fab21f7526f986b5b0fe60d1a75cd31b7c80f1823d3de
pbkdf2_10k_ns_per_hash=2432031 acc=1720
sha256_32b=630dcd2966c4336691125448bbb25b4ff412a49c732db2c8abc1b8581bd710dd
sha256_32b_ns_per_hash=126 acc=1980000
hmac_sha256_32b=e8499be4f1980d68f13222a418df5cbd97d53fddf590c2108e22d40005b70713
hmac_sha256_32b_ns_per_hash=596 acc=4640000
scrypt_n1024=ec09f322cc31c048a7a70cfe9edc9d9dd61f5473ef3800a65fd56fa3c84ed6a3
scrypt_n1024_ns_per_hash=1064947 acc=4720
== round 2 python-hashlib
sha256_abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
sha256_empty=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
sha256_64k=4b640d85ab3ba30fd02c9fc9db4a8928f416322ad27022ea58a65aaee68a4df2
sha256_64k_ns_per_hash=31015 acc=150000
sha256_64b_ns_per_hash=310 acc=50600000
pbkdf2_10k=56a384014ad36808cc0fab21f7526f986b5b0fe60d1a75cd31b7c80f1823d3de
pbkdf2_10k_ns_per_hash=1237849 acc=17200
sha256_32b=630dcd2966c4336691125448bbb25b4ff412a49c732db2c8abc1b8581bd710dd
sha256_32b_ns_per_hash=285 acc=19800000
hmac_sha256_32b=e8499be4f1980d68f13222a418df5cbd97d53fddf590c2108e22d40005b70713
hmac_sha256_32b_ns_per_hash=1091 acc=46400000
scrypt_n1024=ec09f322cc31c048a7a70cfe9edc9d9dd61f5473ef3800a65fd56fa3c84ed6a3
scrypt_n1024_ns_per_hash=1385685 acc=47200
hash_outputs_byte_identical=yes
load_after_round_2: 0.28 0.17 0.10 2/173 13956
== round 3 blood-template
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=615854 total_len=8766000
fresh_ns_per_render=627434 total_len=2922000
== round 3 jinja2
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=137063 total_len=8766000
fresh_ns_per_render=1054946 total_len=2922000
template_sample_byte_identical=yes
== round 3 blood-security
sha256_abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
sha256_empty=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
sha256_64k=4b640d85ab3ba30fd02c9fc9db4a8928f416322ad27022ea58a65aaee68a4df2
sha256_64k_ns_per_hash=125709 acc=15000
sha256_64b_ns_per_hash=249 acc=5060000
pbkdf2_10k=56a384014ad36808cc0fab21f7526f986b5b0fe60d1a75cd31b7c80f1823d3de
pbkdf2_10k_ns_per_hash=2427805 acc=1720
sha256_32b=630dcd2966c4336691125448bbb25b4ff412a49c732db2c8abc1b8581bd710dd
sha256_32b_ns_per_hash=125 acc=1980000
hmac_sha256_32b=e8499be4f1980d68f13222a418df5cbd97d53fddf590c2108e22d40005b70713
hmac_sha256_32b_ns_per_hash=595 acc=4640000
scrypt_n1024=ec09f322cc31c048a7a70cfe9edc9d9dd61f5473ef3800a65fd56fa3c84ed6a3
scrypt_n1024_ns_per_hash=1061663 acc=4720
== round 3 python-hashlib
sha256_abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
sha256_empty=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
sha256_64k=4b640d85ab3ba30fd02c9fc9db4a8928f416322ad27022ea58a65aaee68a4df2
sha256_64k_ns_per_hash=30900 acc=150000
sha256_64b_ns_per_hash=300 acc=50600000
pbkdf2_10k=56a384014ad36808cc0fab21f7526f986b5b0fe60d1a75cd31b7c80f1823d3de
pbkdf2_10k_ns_per_hash=1221507 acc=17200
sha256_32b=630dcd2966c4336691125448bbb25b4ff412a49c732db2c8abc1b8581bd710dd
sha256_32b_ns_per_hash=280 acc=19800000
hmac_sha256_32b=e8499be4f1980d68f13222a418df5cbd97d53fddf590c2108e22d40005b70713
hmac_sha256_32b_ns_per_hash=1100 acc=46400000
scrypt_n1024=ec09f322cc31c048a7a70cfe9edc9d9dd61f5473ef3800a65fd56fa3c84ed6a3
scrypt_n1024_ns_per_hash=1374871 acc=47200
hash_outputs_byte_identical=yes
load_after_round_3: 0.34 0.18 0.10 1/173 13971
== round 4 blood-template
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=607869 total_len=8766000
fresh_ns_per_render=621699 total_len=2922000
== round 4 jinja2
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=135536 total_len=8766000
fresh_ns_per_render=1047504 total_len=2922000
template_sample_byte_identical=yes
== round 4 blood-security
sha256_abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
sha256_empty=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
sha256_64k=4b640d85ab3ba30fd02c9fc9db4a8928f416322ad27022ea58a65aaee68a4df2
sha256_64k_ns_per_hash=124809 acc=15000
sha256_64b_ns_per_hash=249 acc=5060000
pbkdf2_10k=56a384014ad36808cc0fab21f7526f986b5b0fe60d1a75cd31b7c80f1823d3de
pbkdf2_10k_ns_per_hash=2394651 acc=1720
sha256_32b=630dcd2966c4336691125448bbb25b4ff412a49c732db2c8abc1b8581bd710dd
sha256_32b_ns_per_hash=126 acc=1980000
hmac_sha256_32b=e8499be4f1980d68f13222a418df5cbd97d53fddf590c2108e22d40005b70713
hmac_sha256_32b_ns_per_hash=599 acc=4640000
scrypt_n1024=ec09f322cc31c048a7a70cfe9edc9d9dd61f5473ef3800a65fd56fa3c84ed6a3
scrypt_n1024_ns_per_hash=1037832 acc=4720
== round 4 python-hashlib
sha256_abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
sha256_empty=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
sha256_64k=4b640d85ab3ba30fd02c9fc9db4a8928f416322ad27022ea58a65aaee68a4df2
sha256_64k_ns_per_hash=31087 acc=150000
sha256_64b_ns_per_hash=297 acc=50600000
pbkdf2_10k=56a384014ad36808cc0fab21f7526f986b5b0fe60d1a75cd31b7c80f1823d3de
pbkdf2_10k_ns_per_hash=1226073 acc=17200
sha256_32b=630dcd2966c4336691125448bbb25b4ff412a49c732db2c8abc1b8581bd710dd
sha256_32b_ns_per_hash=277 acc=19800000
hmac_sha256_32b=e8499be4f1980d68f13222a418df5cbd97d53fddf590c2108e22d40005b70713
hmac_sha256_32b_ns_per_hash=1112 acc=46400000
scrypt_n1024=ec09f322cc31c048a7a70cfe9edc9d9dd61f5473ef3800a65fd56fa3c84ed6a3
scrypt_n1024_ns_per_hash=1374408 acc=47200
hash_outputs_byte_identical=yes
load_after_round_4: 0.39 0.20 0.11 1/173 13986
== round 5 blood-template
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=613891 total_len=8766000
fresh_ns_per_render=620896 total_len=2922000
== round 5 jinja2
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=135040 total_len=8766000
fresh_ns_per_render=1040952 total_len=2922000
template_sample_byte_identical=yes
== round 5 blood-security
sha256_abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
sha256_empty=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
sha256_64k=4b640d85ab3ba30fd02c9fc9db4a8928f416322ad27022ea58a65aaee68a4df2
sha256_64k_ns_per_hash=126944 acc=15000
sha256_64b_ns_per_hash=247 acc=5060000
pbkdf2_10k=56a384014ad36808cc0fab21f7526f986b5b0fe60d1a75cd31b7c80f1823d3de
pbkdf2_10k_ns_per_hash=2416193 acc=1720
sha256_32b=630dcd2966c4336691125448bbb25b4ff412a49c732db2c8abc1b8581bd710dd
sha256_32b_ns_per_hash=126 acc=1980000
hmac_sha256_32b=e8499be4f1980d68f13222a418df5cbd97d53fddf590c2108e22d40005b70713
hmac_sha256_32b_ns_per_hash=599 acc=4640000
scrypt_n1024=ec09f322cc31c048a7a70cfe9edc9d9dd61f5473ef3800a65fd56fa3c84ed6a3
scrypt_n1024_ns_per_hash=1047028 acc=4720
== round 5 python-hashlib
sha256_abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
sha256_empty=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
sha256_64k=4b640d85ab3ba30fd02c9fc9db4a8928f416322ad27022ea58a65aaee68a4df2
sha256_64k_ns_per_hash=31110 acc=150000
sha256_64b_ns_per_hash=292 acc=50600000
pbkdf2_10k=56a384014ad36808cc0fab21f7526f986b5b0fe60d1a75cd31b7c80f1823d3de
pbkdf2_10k_ns_per_hash=1233995 acc=17200
sha256_32b=630dcd2966c4336691125448bbb25b4ff412a49c732db2c8abc1b8581bd710dd
sha256_32b_ns_per_hash=273 acc=19800000
hmac_sha256_32b=e8499be4f1980d68f13222a418df5cbd97d53fddf590c2108e22d40005b70713
hmac_sha256_32b_ns_per_hash=1087 acc=46400000
scrypt_n1024=ec09f322cc31c048a7a70cfe9edc9d9dd61f5473ef3800a65fd56fa3c84ed6a3
scrypt_n1024_ns_per_hash=1384398 acc=47200
hash_outputs_byte_identical=yes
load_after_round_5: 0.49 0.23 0.12 1/173 14001
== round 6 blood-template
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=618930 total_len=8766000
fresh_ns_per_render=629364 total_len=2922000
== round 6 jinja2
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=136222 total_len=8766000
fresh_ns_per_render=1054312 total_len=2922000
template_sample_byte_identical=yes
== round 6 blood-security
sha256_abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
sha256_empty=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
sha256_64k=4b640d85ab3ba30fd02c9fc9db4a8928f416322ad27022ea58a65aaee68a4df2
sha256_64k_ns_per_hash=130906 acc=15000
sha256_64b_ns_per_hash=249 acc=5060000
pbkdf2_10k=56a384014ad36808cc0fab21f7526f986b5b0fe60d1a75cd31b7c80f1823d3de
pbkdf2_10k_ns_per_hash=2438842 acc=1720
sha256_32b=630dcd2966c4336691125448bbb25b4ff412a49c732db2c8abc1b8581bd710dd
sha256_32b_ns_per_hash=126 acc=1980000
hmac_sha256_32b=e8499be4f1980d68f13222a418df5cbd97d53fddf590c2108e22d40005b70713
hmac_sha256_32b_ns_per_hash=589 acc=4640000
scrypt_n1024=ec09f322cc31c048a7a70cfe9edc9d9dd61f5473ef3800a65fd56fa3c84ed6a3
scrypt_n1024_ns_per_hash=1056118 acc=4720
== round 6 python-hashlib
sha256_abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
sha256_empty=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
sha256_64k=4b640d85ab3ba30fd02c9fc9db4a8928f416322ad27022ea58a65aaee68a4df2
sha256_64k_ns_per_hash=31088 acc=150000
sha256_64b_ns_per_hash=292 acc=50600000
pbkdf2_10k=56a384014ad36808cc0fab21f7526f986b5b0fe60d1a75cd31b7c80f1823d3de
pbkdf2_10k_ns_per_hash=1228921 acc=17200
sha256_32b=630dcd2966c4336691125448bbb25b4ff412a49c732db2c8abc1b8581bd710dd
sha256_32b_ns_per_hash=276 acc=19800000
hmac_sha256_32b=e8499be4f1980d68f13222a418df5cbd97d53fddf590c2108e22d40005b70713
hmac_sha256_32b_ns_per_hash=1091 acc=46400000
scrypt_n1024=ec09f322cc31c048a7a70cfe9edc9d9dd61f5473ef3800a65fd56fa3c84ed6a3
scrypt_n1024_ns_per_hash=1384310 acc=47200
hash_outputs_byte_identical=yes
load_after_round_6: 0.53 0.24 0.12 1/173 14016
== round 7 blood-template
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=615431 total_len=8766000
fresh_ns_per_render=623231 total_len=2922000
== round 7 jinja2
sample_len=2922 sample_fnv=718559575
cached_ns_per_render=137147 total_len=8766000
fresh_ns_per_render=1039442 total_len=2922000
template_sample_byte_identical=yes
== round 7 blood-security
sha256_abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
sha256_empty=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
sha256_64k=4b640d85ab3ba30fd02c9fc9db4a8928f416322ad27022ea58a65aaee68a4df2
sha256_64k_ns_per_hash=124899 acc=15000
sha256_64b_ns_per_hash=247 acc=5060000
pbkdf2_10k=56a384014ad36808cc0fab21f7526f986b5b0fe60d1a75cd31b7c80f1823d3de
pbkdf2_10k_ns_per_hash=2400319 acc=1720
sha256_32b=630dcd2966c4336691125448bbb25b4ff412a49c732db2c8abc1b8581bd710dd
sha256_32b_ns_per_hash=125 acc=1980000
hmac_sha256_32b=e8499be4f1980d68f13222a418df5cbd97d53fddf590c2108e22d40005b70713
hmac_sha256_32b_ns_per_hash=599 acc=4640000
scrypt_n1024=ec09f322cc31c048a7a70cfe9edc9d9dd61f5473ef3800a65fd56fa3c84ed6a3
scrypt_n1024_ns_per_hash=1037965 acc=4720
== round 7 python-hashlib
sha256_abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
sha256_empty=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
sha256_64k=4b640d85ab3ba30fd02c9fc9db4a8928f416322ad27022ea58a65aaee68a4df2
sha256_64k_ns_per_hash=31105 acc=150000
sha256_64b_ns_per_hash=289 acc=50600000
pbkdf2_10k=56a384014ad36808cc0fab21f7526f986b5b0fe60d1a75cd31b7c80f1823d3de
pbkdf2_10k_ns_per_hash=1224305 acc=17200
sha256_32b=630dcd2966c4336691125448bbb25b4ff412a49c732db2c8abc1b8581bd710dd
sha256_32b_ns_per_hash=271 acc=19800000
hmac_sha256_32b=e8499be4f1980d68f13222a418df5cbd97d53fddf590c2108e22d40005b70713
hmac_sha256_32b_ns_per_hash=1078 acc=46400000
scrypt_n1024=ec09f322cc31c048a7a70cfe9edc9d9dd61f5473ef3800a65fd56fa3c84ed6a3
scrypt_n1024_ns_per_hash=1374509 acc=47200
hash_outputs_byte_identical=yes
load_after_round_7: 0.57 0.25 0.13 1/173 14031
```

Medians (ns per operation), ranges, and median per-round ratio vs the
comparator (ratio < 1 is a Blood win):

| Metric | Blood median (range) | Comparator median (range) | Ratio |
|---|---:|---:|---:|
| Template cached render | 615,431 (607,869–618,930) | Jinja2 135,536 (134,511–137,147) | 4.54 (loss) |
| Template fresh parse+render | 627,400 (620,896–637,996) | Jinja2 1,049,736 (1,039,442–1,100,849) | 0.60 (win) |
| SHA-256, 64 KiB | 125,925 (124,809–130,906) | hashlib 31,087 (30,842–31,110) | 4.08 (loss) |
| SHA-256, 64 B | 249 (247–250) | hashlib 297 (289–310) | 0.84 (win) |
| SHA-256, 32 B | 126 (125–126) | hashlib 277 (271–295) | 0.45 (win) |
| HMAC-SHA256, 32 B | 597 (589–599) | hashlib 1,091 (1,078–1,112) | 0.55 (win) |
| PBKDF2-HMAC-SHA256, 10k iters | 2,416,193 (2,394,651–2,438,842) | hashlib 1,226,073 (1,221,507–1,237,849) | 1.96 (loss) |
| scrypt, n=1024, r=8, p=1 | 1,051,239 (1,037,832–1,064,947) | hashlib 1,381,596 (1,374,408–1,385,685) | 0.76 (win) |

Template cached rendering regressed in the merged feature set: the
pre-merge binary still measures about 73k ns/render on this same
machine, the current 0.3.0 package measures 615,431. The earlier
cached-render win claim does not hold for the current package and is
withdrawn in [../BENCHMARKS.md](../BENCHMARKS.md) until the regression
is profiled and fixed and this harness is rerun. Fresh parse+render
still wins, by 0.60x per round rather than the earlier 0.07x.

Hashing: the small-input wins from the tuning round reproduce
interleaved (SHA-256 64 B and 32 B, HMAC-SHA256 32 B, scrypt
n=1024). Large-input SHA-256 (64 KiB) and PBKDF2-HMAC-SHA256 at 10k
iterations still lose; that gap is structural (OpenSSL SHA-NI vs
portable scalar Blood, no FFI) and stays published as a loss.

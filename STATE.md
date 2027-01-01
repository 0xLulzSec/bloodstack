# Bloodstack — State

Consolidated tracking file for every package and blocker.
[ROADMAP.md](ROADMAP.md) is the plan; this file is the snapshot of
where things actually stand. Labels follow evidence:
**✅ Shipped** only when the full gate in
[docs/RELEASE-GATE.md](docs/RELEASE-GATE.md) holds (tag matching the
manifest version, green public CI on the tagged commit,
`SHA256SUMS` checksums manifest, honest README, changelog and
release in agreement); **📦 Published (pre-release)** only for the seven core repositories
verified in [BASELINE.json](BASELINE.json); the 26 non-core listings
are **listed, head unverified** ([docs/FREEZE.md](docs/FREEZE.md)) —
Published is publication state, 🔨 **In progress** is gate state;
**⚠️ Experimental** qualifies an API/feature whose behavior may
change without notice (it is not a package label);
**🗓️ Planned** for roadmap items with no package yet.

- **Snapshot:** 2026-12-31, Blood toolchain 0.0.28 (pre-alpha, no
  compatibility guarantee; upstream cryptography and TLS unaudited).
- **Audit sync (2026-12-31 ~21:05 WIB, supersedes the 18:49 WIB snapshot and stale lines below):** Public CI update (audit 2026-12-31 ~21:05 WIB, superseding the 18:49 WIB snapshot): all 35 public repos (umbrella + 33 listed packages + reference app) carry `.github/workflows/ci.yml`; 15 pass (`blood check` + `blood test` only) and 20 fail at the *Install Blood* step because their workflow downloads a non-existent `0xLulzSec/Blood` release asset (HTTP 404), so check/test were skipped there — a red install step is not a test result. Upstream workflows still float `actions/checkout@v4` (not SHA-pinned). No package has a tag, release, or green CI on a tagged commit, so none is Shipped. Local `hardening/qc-pass` fixes for other repos are **IN_QC** (not pushed/merged, not public CI evidence); `bloodstack-pdf` and `bloodstack-wasm` are **BLOCKED** on code tickets. Do not quote IN_QC/BLOCKED work as QC_PASSED, published, or shipped. Benchmark medians corrected earlier the same day (template fresh 39,277, PBKDF2 hashlib 1,228,364, SHA-256 64 KiB median per-round ratio 6.37; raw samples in the benchmark files, recomputed by `scripts/docs_check.py`). Heads/versions in the table below are the historical BASELINE snapshot, stale and unverified as current.
- **Rebase note (2027-01-01):** upstream umbrella main 8730f76 (ci: fix Blood 0.0.28 docs check workflow) fixed the umbrella workflow asset to the pinned anomalyco/blood tarball with checksum and a docs-only check; it still floats actions/checkout@v4 on ubuntu-latest and runs no docs/link/SHA256SUMS gate, so the hardening workflow supersedes it. The 15-pass/20-fail public-CI counts in the 2026-12-31 ~21:05 WIB audit sync predate that commit and other upstream CI commits since; treat them as that dated snapshot, not a current recount.
- **QC update (2027-01-01, Luna QC cycle 2):** 0 shipped, 0 QC_PASSED** until Luna QC returns PASS and the full shipped gate in [docs/RELEASE-GATE.md](docs/RELEASE-GATE.md) is publicly checkable per package. Umbrella `main` commit `1c719ba` claims 31-of-33 packages through the shipped gate; that claim is **not adopted here** — it was not re-verified in this umbrella lane (other repositories were not touched) and it contradicts the Luna QC cycle-2 verdict, so no package is labeled Shipped or QC_PASSED in this tree. The 15-pass/20-fail public-CI counts are the dated 2026-12-31 ~21:05 WIB snapshot, not a current recount: Luna QC cycle 2 reported the public-CI count as 27/13 against that snapshot, and that recount was not independently re-verified in this lane, so neither count is quoted as current. See [DECISIONS.md](DECISIONS.md).
- **Shipped:** none yet. Seven core packages are verified public
  pre-releases; 26 listed packages are head-unverified; the
  reference app is counted separately, public pre-release
  (🔨 gate not met; public CI red at install step, audit sync above). The exact pending tag list is recorded in
  [docs/RELEASE-GATE.md](docs/RELEASE-GATE.md); landing workflow
  files and creating tags are owner actions (connector identity
  refused with 403 on workflow files, verified 2026-12-31).

## Listed packages — 7 verified core, 26 head-unverified, all 🔨 In progress

Core rows are 📦 Published (pre-release) + 🔨 gate not met;
non-core rows are listed, head unverified + 🔨 gate not met.
Head = verified `main` commit observed 2026-12-31T16:53+07:00
([BASELINE.json](BASELINE.json)) for core rows, `null` otherwise. Private CI = the
2026-12-31 private run recorded in
[docs/CI-EVIDENCE.md](docs/CI-EVIDENCE.md); it is not public CI
evidence and satisfies no gate item by itself.

| Package | Label | Version | Head | Private CI | Pending tag |
|---|---|---|---|---|---|
| `blood-security` | 🔨 In progress | 0.3.0 | `178b3c1` | not in run | `v0.3.0` |
| `bloodstack-ai` | 🔨 In progress | 0.1.0 | `null` (unverified) | PASS | `v0.1.0` |
| `bloodstack-auth` | 🔨 In progress | 0.3.0 | `5581e27` | PASS | `v0.3.0` |
| `bloodstack-authz` | 🔨 In progress | 0.1.0 | `null` (unverified) | PASS | `v0.1.0` |
| `bloodstack-crdt` | 🔨 In progress | 0.1.0 | `null` (unverified) | PASS | `v0.1.0` |
| `bloodstack-dbtools` | 🔨 In progress | 0.1.0 | `null` (unverified) | FAIL | `v0.1.0` |
| `bloodstack-deploy` | 🔨 In progress | 0.1.0 | `null` (unverified) | PASS | `v0.1.0` |
| `bloodstack-edge` | 🔨 In progress | 0.1.0 | `null` (unverified) | PASS | `v0.1.0` |
| `bloodstack-genui` | 🔨 In progress | 0.1.0 | `null` (unverified) | PASS | `v0.1.0` |
| `bloodstack-graphql` | 🔨 In progress | 0.1.0 | `null` (unverified) | FAIL | `v0.1.0` |
| `bloodstack-grpc` | 🔨 In progress | 0.1.0 | `null` (unverified) | PASS | `v0.1.0` |
| `bloodstack-i18n` | 🔨 In progress | 0.2.0 | `e9334b6` | PASS | `v0.2.0` |
| `bloodstack-image` | 🔨 In progress | 0.1.0 | `null` (unverified) | PASS | `v0.1.0` |
| `bloodstack-lint` | 🔨 In progress | 0.1.0 | `null` (unverified) | FAIL | `v0.1.0` |
| `bloodstack-mail` | 🔨 In progress | 0.2.0 | `167c4d3` | FAIL | `v0.2.0` |
| `bloodstack-orm` | 🔨 In progress | 0.2.0 | `7409f5d` | FAIL (test) | `v0.2.0` |
| `bloodstack-otel` | 🔨 In progress | 0.1.0 | `null` (unverified) | PASS | `v0.1.0` |
| `bloodstack-payments` | 🔨 In progress | 0.1.0 | `null` (unverified) | PASS | `v0.1.0` |
| `bloodstack-pdf` | 🔨 In progress | 0.1.0 | `null` (unverified) | PASS | `v0.1.0` |
| `bloodstack-queue` | 🔨 In progress | 0.3.0 | `b0fc7e7` | PASS | `v0.3.0` |
| `bloodstack-realtime` | 🔨 In progress | 0.1.0 | `null` (unverified) | PASS | `v0.1.0` |
| `bloodstack-release` | 🔨 In progress | 0.1.0 | `null` (unverified) | PASS | `v0.1.0` |
| `bloodstack-rpc` | 🔨 In progress | 0.1.0 | `null` (unverified) | FAIL | `v0.1.0` |
| `bloodstack-search` | 🔨 In progress | 0.1.0 | `null` (unverified) | FAIL | `v0.1.0` |
| `bloodstack-ssh` | 🔨 In progress | 0.1.0 | `null` (unverified) | FAIL | `v0.1.0` |
| `bloodstack-sso` | 🔨 In progress | 0.1.0 | `null` (unverified) | PASS | `v0.1.0` |
| `bloodstack-storage` | 🔨 In progress | 0.1.0 | `null` (unverified) | PASS | `v0.1.0` |
| `bloodstack-sync` | 🔨 In progress | 0.1.0 | `null` (unverified) | PASS | `v0.1.0` |
| `bloodstack-template` | 🔨 In progress | 0.3.0 | `8708a1e` | PASS | `v0.3.0` |
| `bloodstack-test` | 🔨 In progress | 0.1.0 | `null` (unverified) | PASS | `v0.1.0` |
| `bloodstack-wasm` | 🔨 In progress | 0.1.0 | `null` (unverified) | PASS | `v0.1.0` |
| `bloodstack-workflow` | 🔨 In progress | 0.1.0 | `null` (unverified) | PASS | `v0.1.0` |
| `create-bloodstack` | 🔨 In progress | 0.1.0 | `null` (unverified) | not in run | `v0.1.0` |

## Reference app — 🔨 In progress

Counted separately; public pre-release repo (audit 2026-12-31), gate not met, version unrecorded (no invented 0.1.0), public CI red at install step in the 21:05 WIB audit.

| Package | Label | Private CI |
|---|---|---|
| `bloodstack-reference-app` | 📦 Published (pre-release) + 🔨 In progress | not in run |

Internal support directories, not packages: `bloodstack-ci`
(private CI runner), `bloodstack-tuning` (benchmark loop state),
`bloodstack-submissions` (registry submission preparation,
awaiting explicit go-ahead) — all 🔨 In progress.

## Codec vs client (do not conflate)

Codec = bytes encode/decode only. Client = transport + session.
Codecs/cores with caller-owned or no transport: `bloodstack-grpc`
(framing), `bloodstack-ssh` (wire/KEX, no sockets),
`bloodstack-realtime` (core + frame codec), `bloodstack-storage`
(signed request builders), `bloodstack-otel` (export payloads),
`bloodstack-ai` (client core, caller transport),
`bloodstack-graphql` (no network I/O), `bloodstack-payments`
(no-network core, no real charges). Network clients:
`bloodstack-mail` (SMTP/IMAP, public) and `bloodstack-queue`
blocking AMQP/Kafka TCP clients in local 0.4.0 only — public
0.3.0 carries the codecs. Local versions ahead of the public
heads above (local manifests checked 2026-12-31):
auth/security/queue/template 0.4.0 vs 0.3.0 public, and
authz/rpc 0.2.0 vs 0.1.0 public. No tag exists for either
version of any package yet, so pinned install commands naming
`@vX.Y.Z` do not resolve today; vendoring / a path dependency is
the current route.

Benchmark claim state: the template ~6× claim is retired
(provisional tuning round, carried-over comparator). Template
0.3.0's canonical cached render was a 4.54× loss (deep-clone
regression); template 0.4.0 fixes it and the dedicated-machine
rerun figures are preliminary (single machine, local 0.4.0 without
a public SHA) and live only in BENCHMARKS.md — no headline claim. SHA-256 loses 4.08× at 64 KiB and
wins 0.84× at 64 B, preliminary — not a general hashing win.
Canonical table: [BENCHMARKS.md](BENCHMARKS.md).

## Planned — 🗓️

No package yet: media codecs beyond image (MP3/Opus/AAC, MIDI,
MP4/WebM), camera/microphone capture, speech recognition,
text-to-speech, inference engine, MySQL/MongoDB/Elasticsearch
clients, office documents, browser automation, debugger, editor
support, game engine, registry publishing flow (the
signed-release tool exists in-tree IN_QC, `tools/release-signing/`;
key publication and the first signed release are still planned),
package discovery portal, prebuilt multi-platform
binaries, ORM backends beyond SQLite. Phases and exit criteria:
[ROADMAP.md](ROADMAP.md).

## Trust-first pass — 2026-12-31 (core seven)

- **Argon2id status, one statement everywhere:** implemented in
  `blood-security` (`argon2.blood`), verified against the RFC 9106
  section 5 vectors, and the default password hash
  (`m=19456 KiB, t=2, p=1`, PHC format). scrypt/PBKDF2 still verify
  and are flagged for rehash. The umbrella security guide previously
  described the password-hash default incorrectly; corrected in
  this pass. Argon2id is implemented (OWASP floor m=19456 KiB,
  t=2, p=1; not an RFC 9106 profile claim).
- **Test counts are not pinned in this file.** Suites grow
  between snapshots, so a count copied here goes stale silently
  (the counts recorded earlier on 2026-12-31 were already
  superseded the same day). Run `blood test --list` in a package
  for its current suite; the Private CI column above is
  pass/fail in the dated 2026-12-31 run only, whose recorded
  counts live in [docs/CI-EVIDENCE.md](docs/CI-EVIDENCE.md) and
  describe that run, not current suite sizes. No ecosystem test
  total is claimed anywhere.
- **Benchmarks have one canonical figure per metric:** the
  dedicated-machine canonical rerun table at the top of
  [BENCHMARKS.md](BENCHMARKS.md) (template 0.3.0 cached render
  was a 4.54× loss there; template 0.4.0's fix rerun is
  preliminary, single-machine, and labeled as such). First-run, second-machine, tuning-round, and
  own-workload sections are labeled historical/provisional in
  their headings.
- **Fuzz harnesses:** deterministic seed-corpus mutation
  (`fuzz_tests.blood`, fixed-seed LCG, bounded iterations, crashes
  fail) for the template, SMTP/IMAP, CBOR/WebAuthn, PO/MO/plural,
  AMQP/Kafka, JWT/XML, encoded-hash, and ORM identifier parsers.
  The template harness found and fixed a parser trap on an
  unclosed `extends` tag.
- **Negative tests:** WebAuthn tampered assertion / wrong origin /
  wrong RP hash / expired ceremony / replay counter, OIDC bad
  issuer / audience / expiry / nonce, and SAML unsigned / wrong
  audience / expired all fail closed in `bloodstack-auth`.
- **Resource budgets enforced and tested:** KDF verification caps
  (`MAX_ARGON2_*`, `MAX_SCRYPT_*`, `MAX_PBKDF2_ITERATIONS` in
  `blood-security`; direct primitives take caller parameters),
  AMQP/Kafka declared-length caps and queue kind/payload caps,
  SMTP reply / IMAP response / message caps, template
  source/output caps, i18n catalog/expression caps, ORM
  limit/offset/identifier caps. WebSocket frame caps live in the
  realtime package, outside this pass's seven.


**Vendor KDF reverse-drift (open, other repos):** hardening caps for
direct KDF primitives were found in the reference-app vendor copy
before the public `blood-security` upstream; the upstream fix is in
the blood-security hardening lane (**IN_QC**, not pushed, not public
evidence). Until it lands and runs green publicly, callers must cap
`dklen`/Argon2 memory themselves and must not treat vendored code as
proof the public package is capped. Vendor lag/lockfile for the
reference app is likewise IN_QC in that repo, not closed here.

## Blockers

1. **Tags/releases are owner actions; CI fixes are IN_QC/BLOCKED.** Upstream workflows exist on 35/35 repos but 20 download a 404 Blood asset and all float `actions/checkout@v4` (21:05 WIB audit). Local hardening fixes are IN_QC (pdf/wasm BLOCKED), not pushed; until they land, run green, and tags/releases/`SHA256SUMS` exist, nothing is ✅ Shipped.
2. **Red private-CI results** on public packages
   (`bloodstack-dbtools`, `bloodstack-graphql`,
   `bloodstack-lint`, `bloodstack-mail`, `bloodstack-orm`,
   `bloodstack-rpc`, `bloodstack-search`, `bloodstack-ssh`)
   stay 🔨 In progress until green on Blood 0.0.28.
3. **Blood is pre-alpha (0.0.28).** Every release will state its
   tested toolchain (no release exists yet); cryptography and
   TLS are unaudited, and package READMEs that use them must
   say so — that wording is a gate item, not yet verified for
   every package.
4. **Registry submission** waits on explicit owner go-ahead and
   on tags, which registry indexing uses. Nothing has been
   submitted to awesome-blood/HOL, bloodbank, or blood.supply.
   The old program-not-library blocker is resolved locally for
   the thirty-two library packages (root manifest with no
   `entry`, example in its own workspace member, checked
   2026-12-31); `create-bloodstack` is a CLI program by design,
   so library registries do not apply to it. Remaining registry
   blockers are the missing tags, the freeze-version decision
   for packages whose local version is ahead, and per-package
   preflight files (`SECURITY.md`, `package.lock`,
   `blood-resource.json`) that several packages still lack
   locally. Detail: [docs/REGISTRY.md](docs/REGISTRY.md).

## How to update this file

On every gate landing: flip the package row to ✅ Shipped with
tag, release, and CI links in the same commit as the README row.
If a claim here cannot be re-verified, downgrade it — honest
status is the standard.

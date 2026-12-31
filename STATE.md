# Bloodstack — State

Consolidated tracking file for every package and blocker.
[ROADMAP.md](ROADMAP.md) is the plan; this file is the snapshot of
where things actually stand. Labels follow evidence:
**✅ Shipped** only when the full gate in
[docs/RELEASE-GATE.md](docs/RELEASE-GATE.md) holds (tag matching the
manifest version, green public CI on the tagged commit,
`SHA256SUMS` checksums manifest, honest README, changelog and
release in agreement); **🔨 In progress** for public pre-releases
and local work with a red result to chase; **⚠️ Experimental** for
local 0.1.0 packages whose API may change without notice;
**🗓️ Planned** for roadmap items with no package yet.

- **Snapshot:** 2026-12-31, Blood toolchain 0.0.28 (pre-alpha, no
  compatibility guarantee; upstream cryptography and TLS unaudited).
- **Shipped:** none yet. Thirty-three packages are public
  pre-releases (🔨 In progress, wave 3's eighteen landed
  2026-12-31); the reference app remains local 🔨 In progress. Prepared `ci.yml` workflows (first fifteen) and the exact
  pending tag list are recorded in
  [docs/RELEASE-GATE.md](docs/RELEASE-GATE.md); landing workflow
  files and creating tags are owner actions (connector identity
  refused with 403 on workflow files, verified 2026-12-31).

## Public packages — 🔨 In progress (pre-release)

Head = verified `main` commit on 2026-12-31. Private CI = the
2026-12-31 private run recorded in
[docs/CI-EVIDENCE.md](docs/CI-EVIDENCE.md); it is not public CI
evidence and satisfies no gate item by itself.

| Package | Label | Version | Head | Private CI | Pending tag |
|---|---|---|---|---|---|
| `blood-security` | 🔨 In progress | 0.3.0 | `774e05d` | not in run | `v0.3.0` |
| `bloodstack-ai` | 🔨 In progress | 0.1.0 | `f35ef6e` | PASS, 27 | `v0.1.0` |
| `bloodstack-auth` | 🔨 In progress | 0.3.0 | `1b768ed` | PASS, 40 | `v0.3.0` |
| `bloodstack-authz` | 🔨 In progress | 0.1.0 | `c894743` | PASS, 21 | `v0.1.0` |
| `bloodstack-crdt` | 🔨 In progress | 0.1.0 | `71e02e3` | PASS, 27 | `v0.1.0` |
| `bloodstack-dbtools` | 🔨 In progress | 0.1.0 | `d1ae202` | FAIL | `v0.1.0` |
| `bloodstack-deploy` | 🔨 In progress | 0.1.0 | `0e18975` | PASS, 35 | `v0.1.0` |
| `bloodstack-edge` | 🔨 In progress | 0.1.0 | `be1ba65` | PASS, 11 | `v0.1.0` |
| `bloodstack-genui` | 🔨 In progress | 0.1.0 | `dd78a14` | PASS, 24 | `v0.1.0` |
| `bloodstack-graphql` | 🔨 In progress | 0.1.0 | `ae16272` | FAIL | `v0.1.0` |
| `bloodstack-grpc` | 🔨 In progress | 0.1.0 | `9641628` | PASS, 39 | `v0.1.0` |
| `bloodstack-i18n` | 🔨 In progress | 0.2.0 | `f9129f5` | PASS, 33 | `v0.2.0` |
| `bloodstack-image` | 🔨 In progress | 0.1.0 | `5172c3d` | PASS, 24 | `v0.1.0` |
| `bloodstack-lint` | 🔨 In progress | 0.1.0 | `77fe344` | FAIL | `v0.1.0` |
| `bloodstack-mail` | 🔨 In progress | 0.2.0 | `cc62a7f` | FAIL | `v0.2.0` |
| `bloodstack-orm` | 🔨 In progress | 0.2.0 | `68b55f7` | FAIL (test) | `v0.2.0` |
| `bloodstack-otel` | 🔨 In progress | 0.1.0 | `c0f3f5c` | PASS, 24 | `v0.1.0` |
| `bloodstack-payments` | 🔨 In progress | 0.1.0 | `0695fc1` | PASS, 24 | `v0.1.0` |
| `bloodstack-pdf` | 🔨 In progress | 0.1.0 | `a91c4d6` | PASS, 18 | `v0.1.0` |
| `bloodstack-queue` | 🔨 In progress | 0.3.0 | `ac8ad66` | PASS, 30 | `v0.3.0` |
| `bloodstack-realtime` | 🔨 In progress | 0.1.0 | `a2b18a2` | PASS, 36 | `v0.1.0` |
| `bloodstack-release` | 🔨 In progress | 0.1.0 | `4eeec86` | PASS, 24 | `v0.1.0` |
| `bloodstack-rpc` | 🔨 In progress | 0.1.0 | `8248221` | FAIL | `v0.1.0` |
| `bloodstack-search` | 🔨 In progress | 0.1.0 | `af0cdfc` | FAIL | `v0.1.0` |
| `bloodstack-ssh` | 🔨 In progress | 0.1.0 | `61fa350` | FAIL | `v0.1.0` |
| `bloodstack-sso` | 🔨 In progress | 0.1.0 | `48cfd7e` | PASS, 21 | `v0.1.0` |
| `bloodstack-storage` | 🔨 In progress | 0.1.0 | `7b6a725` | PASS, 19 | `v0.1.0` |
| `bloodstack-sync` | 🔨 In progress | 0.1.0 | `3d9cfb3` | PASS, 25 | `v0.1.0` |
| `bloodstack-template` | 🔨 In progress | 0.3.0 | `cdf8682` | PASS, 46 | `v0.3.0` |
| `bloodstack-test` | 🔨 In progress | 0.1.0 | `b87208b` | PASS, 33 | `v0.1.0` |
| `bloodstack-wasm` | 🔨 In progress | 0.1.0 | `ed1c78f` | PASS, 20 | `v0.1.0` |
| `bloodstack-workflow` | 🔨 In progress | 0.1.0 | `2447883` | PASS, 22 | `v0.1.0` |
| `create-bloodstack` | 🔨 In progress | 0.1.0 | `c2299b9` | not in run | `v0.1.0` |

## Local packages — 🔨 In progress

Local only, version 0.1.0.

| Package | Label | Private CI |
|---|---|---|
| `bloodstack-reference-app` | 🔨 In progress | not in run |

Internal support directories, not packages: `bloodstack-ci`
(private CI runner), `bloodstack-tuning` (benchmark loop state),
`bloodstack-submissions` (registry submission preparation,
awaiting explicit go-ahead) — all 🔨 In progress.

## Planned — 🗓️

No package yet: media codecs beyond image (MP3/Opus/AAC, MIDI,
MP4/WebM), camera/microphone capture, speech recognition,
text-to-speech, inference engine, MySQL/MongoDB/Elasticsearch
clients, office documents, browser automation, debugger, editor
support, game engine, registry publishing flow with signed
releases, package discovery portal, prebuilt multi-platform
binaries, ORM backends beyond SQLite. Phases and exit criteria:
[ROADMAP.md](ROADMAP.md).

## Trust-first pass — 2026-12-31 (core seven)

- **Argon2id status, one statement everywhere:** implemented in
  `blood-security` (`argon2.blood`), verified against the RFC 9106
  section 5 vectors, and the default password hash
  (`m=19456 KiB, t=2, p=1`, PHC format). scrypt/PBKDF2 still verify
  and are flagged for rehash. The umbrella security guide previously
  described scrypt as the default and Argon2id as unimplemented;
  corrected in this pass. No document may describe Argon2id as
  planned or unimplemented.
- **Test counts are subset-labeled.** Counted 2026-12-31 by
  `blood test --list` per package, cross-checked with
  `grep -c '^test '` over each package's `.blood` files (agreement
  on every row): auth 73, security 34, template 71, queue 61,
  mail 60, orm 60, i18n 64 — subset subtotal 423 for these seven
  only, not an ecosystem total. The Private CI column above keeps
  the dated 2026-12-31 run's counts and is labeled as that run.
- **Benchmarks have one canonical figure per metric:** the
  dedicated-machine canonical rerun table at the top of
  [BENCHMARKS.md](BENCHMARKS.md) (template cached render is a
  4.54× loss there; the earlier cached win is withdrawn for the
  current package). First-run, second-machine, tuning-round, and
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

## Blockers

1. **Workflow landing + tags are owner actions.** Prepared
   `ci.yml` files for the first fifteen public packages and this
   umbrella were refused through the connector (403, workflow
   permission). Until they land and run green, and until tags,
   releases, and `SHA256SUMS` exist, nothing is ✅ Shipped.
2. **Red private-CI results** on public packages
   (`bloodstack-dbtools`, `bloodstack-graphql`,
   `bloodstack-lint`, `bloodstack-mail`, `bloodstack-orm`,
   `bloodstack-rpc`, `bloodstack-search`, `bloodstack-ssh`)
   stay 🔨 In progress until green on Blood 0.0.28.
3. **Blood is pre-alpha (0.0.28).** Every release states its
   tested toolchain; cryptography and TLS are unaudited and
   every README says so.
4. **Registry submission** waits on explicit owner go-ahead and
   on tags, which registry indexing uses.

## How to update this file

On every gate landing: flip the package row to ✅ Shipped with
tag, release, and CI links in the same commit as the README row.
If a claim here cannot be re-verified, downgrade it — honest
status is the standard.

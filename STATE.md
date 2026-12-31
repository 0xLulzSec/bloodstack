# Bloodstack — State

Consolidated tracking file for every package and blocker.
[ROADMAP.md](ROADMAP.md) is the plan; this file is the snapshot of
where things actually stand. Labels follow evidence:
**✅ Shipped** only when the full gate in
[docs/RELEASE-GATE.md](docs/RELEASE-GATE.md) holds (tag matching the
manifest version, green public CI on the tagged commit,
`SHA256SUMS` checksums manifest, honest README, changelog and
release in agreement); **📦 Published (pre-release)** for a public
repository whose gate is not yet fully met; 🔨 **In progress** is
gate state;
**⚠️ Experimental** qualifies an API/feature whose behavior may
change without notice (it is not a package label);
**🗓️ Planned** for roadmap items with no package yet.

- **Snapshot:** 2027-01-01, Blood toolchain 0.0.28 (pre-alpha, no
  compatibility guarantee; upstream cryptography and TLS unaudited).
- **Shipped gate: 31 of 33 listed packages ✅ Shipped** — public
  repository, green public CI on the tagged commit, git tag,
  published release, and `SHA256SUMS`, verified 2027-01-01
  (release links in the README ecosystem map).
- **Pending (2):** `bloodstack-queue` (0.4.0) and
  `bloodstack-mail` (0.2.0) are 📦 Published (pre-release) /
  🔨 In progress — tag, release, and final gate verification
  still to close; neither is labeled Shipped yet.
- Public CI (`.github/workflows/ci.yml`, Blood 0.0.28,
  `blood check` + `blood test`) is landed across the public
  repositories, including the reference app and this umbrella
  (docs check).

## Listed packages — 31 ✅ Shipped, 2 gate pending

Tag links point at the published release; each repository's Actions tab carries the green public CI run on the tagged commit. Pending rows close when their tag, release, and final gate verification land.

| Package | Label | Version | Tag |
|---|---|---|---|
| `blood-security` | ✅ Shipped | 0.4.0 | [`v0.4.0`](https://github.com/0xLulzSec/blood-security/releases/tag/v0.4.0) |
| `bloodstack-ai` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-ai/releases/tag/v0.1.0) |
| `bloodstack-auth` | ✅ Shipped | 0.5.0 | [`v0.5.0`](https://github.com/0xLulzSec/bloodstack-auth/releases/tag/v0.5.0) |
| `bloodstack-authz` | ✅ Shipped | 0.2.0 | [`v0.2.0`](https://github.com/0xLulzSec/bloodstack-authz/releases/tag/v0.2.0) |
| `bloodstack-crdt` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-crdt/releases/tag/v0.1.0) |
| `bloodstack-dbtools` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-dbtools/releases/tag/v0.1.0) |
| `bloodstack-deploy` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-deploy/releases/tag/v0.1.0) |
| `bloodstack-edge` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-edge/releases/tag/v0.1.0) |
| `bloodstack-genui` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-genui/releases/tag/v0.1.0) |
| `bloodstack-graphql` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-graphql/releases/tag/v0.1.0) |
| `bloodstack-grpc` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-grpc/releases/tag/v0.1.0) |
| `bloodstack-i18n` | ✅ Shipped | 0.3.0 | [`v0.3.0`](https://github.com/0xLulzSec/bloodstack-i18n/releases/tag/v0.3.0) |
| `bloodstack-image` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-image/releases/tag/v0.1.0) |
| `bloodstack-lint` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-lint/releases/tag/v0.1.0) |
| `bloodstack-mail` | 📦 Published (pre-release) · 🔨 gate pending | 0.2.0 | pending |
| `bloodstack-orm` | ✅ Shipped | 0.3.0 | [`v0.3.0`](https://github.com/0xLulzSec/bloodstack-orm/releases/tag/v0.3.0) |
| `bloodstack-otel` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-otel/releases/tag/v0.1.0) |
| `bloodstack-payments` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-payments/releases/tag/v0.1.0) |
| `bloodstack-pdf` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-pdf/releases/tag/v0.1.0) |
| `bloodstack-queue` | 📦 Published (pre-release) · 🔨 gate pending | 0.4.0 | pending |
| `bloodstack-realtime` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-realtime/releases/tag/v0.1.0) |
| `bloodstack-release` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-release/releases/tag/v0.1.0) |
| `bloodstack-rpc` | ✅ Shipped | 0.2.0 | [`v0.2.0`](https://github.com/0xLulzSec/bloodstack-rpc/releases/tag/v0.2.0) |
| `bloodstack-search` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-search/releases/tag/v0.1.0) |
| `bloodstack-ssh` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-ssh/releases/tag/v0.1.0) |
| `bloodstack-sso` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-sso/releases/tag/v0.1.0) |
| `bloodstack-storage` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-storage/releases/tag/v0.1.0) |
| `bloodstack-sync` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-sync/releases/tag/v0.1.0) |
| `bloodstack-template` | ✅ Shipped | 0.4.0 | [`v0.4.0`](https://github.com/0xLulzSec/bloodstack-template/releases/tag/v0.4.0) |
| `bloodstack-test` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-test/releases/tag/v0.1.0) |
| `bloodstack-wasm` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-wasm/releases/tag/v0.1.0) |
| `bloodstack-workflow` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/bloodstack-workflow/releases/tag/v0.1.0) |
| `create-bloodstack` | ✅ Shipped | 0.1.0 | [`v0.1.0`](https://github.com/0xLulzSec/create-bloodstack/releases/tag/v0.1.0) |

## Reference app — 🔨 In progress

Counted separately from the 33 packages; public with CI landed, 🔨 shipped gate not claimed for it.

| Package | Label | Version | Tag |
|---|---|---|---|---|
| `bloodstack-reference-app` | 🔨 In progress | 0.1.0 | pending |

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
`bloodstack-mail` (SMTP/IMAP) and `bloodstack-queue` 0.4.0
(blocking AMQP/Kafka TCP clients) — both gate pending, so
neither carries a release tag yet; vendor those or use a path
dependency. The 31 shipped packages install from their
published tags (README ecosystem map).

Benchmark claim state: the template ~6× claim is retired
(provisional tuning round, carried-over comparator). Template
0.3.0's canonical cached render was a 4.54× loss (deep-clone
regression); template 0.4.0 (released as v0.4.0) fixes it and the dedicated-machine
rerun figures are preliminary (single machine); canonical table in BENCHMARKS.md (mirrored,
preliminary, in the benchmark guide and site) — no headline claim. SHA-256 loses 4.08× at 64 KiB and
wins 0.84× at 64 B, preliminary — not a general hashing win.
Canonical table: [BENCHMARKS.md](BENCHMARKS.md).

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
  described the password-hash default incorrectly; corrected in
  this pass. Argon2id is implemented (OWASP floor m=19456 KiB,
  t=2, p=1; not an RFC 9106 profile claim).
- **Test counts are not pinned in this file.** Suites grow
  between snapshots, so a count copied here goes stale silently
  (counts go stale as suites grow). Run `blood test --list` in a
  package for its current suite; dated run counts live in
  [docs/CI-EVIDENCE.md](docs/CI-EVIDENCE.md) and describe that
  run, not current suite sizes. No ecosystem test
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

## Blockers

1. **Queue + mail gate closure.** `bloodstack-queue` (0.4.0)
   and `bloodstack-mail` (0.2.0) still need their tag, release,
   and final gate verification (green public CI on the tagged
   commit + `SHA256SUMS`) before either is labeled ✅ Shipped.
2. **Blood is pre-alpha (0.0.28).** Every shipped release states
   its tested toolchain; cryptography and TLS are unaudited
   upstream, and package READMEs that use them say so.
3. **Registry submission** waits on explicit owner go-ahead.
   Release tags now exist for the 31 shipped packages, which
   registry indexing uses. Nothing has been submitted to
   awesome-blood/HOL, bloodbank, or blood.supply yet. Detail:
   [docs/REGISTRY.md](docs/REGISTRY.md).

## How to update this file

On every gate landing: flip the package row to ✅ Shipped with
tag, release, and CI links in the same commit as the README row.
If a claim here cannot be re-verified, downgrade it — honest
status is the standard.

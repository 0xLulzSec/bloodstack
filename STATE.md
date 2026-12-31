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
- **Shipped:** none yet. Fifteen packages are public pre-releases
  (🔨 In progress); the rest are local ⚠️ Experimental or
  🔨 In progress. Prepared `ci.yml` workflows and the exact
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
| `bloodstack-dbtools` | 🔨 In progress | 0.1.0 | `d1ae202` | FAIL | `v0.1.0` |
| `bloodstack-deploy` | 🔨 In progress | 0.1.0 | `0e18975` | PASS, 35 | `v0.1.0` |
| `bloodstack-i18n` | 🔨 In progress | 0.2.0 | `f9129f5` | PASS, 33 | `v0.2.0` |
| `bloodstack-mail` | 🔨 In progress | 0.2.0 | `cc62a7f` | FAIL | `v0.2.0` |
| `bloodstack-orm` | 🔨 In progress | 0.2.0 | `68b55f7` | FAIL (test) | `v0.2.0` |
| `bloodstack-otel` | 🔨 In progress | 0.1.0 | `c0f3f5c` | PASS, 24 | `v0.1.0` |
| `bloodstack-queue` | 🔨 In progress | 0.3.0 | `ac8ad66` | PASS, 30 | `v0.3.0` |
| `bloodstack-realtime` | 🔨 In progress | 0.1.0 | `a2b18a2` | PASS, 36 | `v0.1.0` |
| `bloodstack-release` | 🔨 In progress | 0.1.0 | `4eeec86` | PASS, 24 | `v0.1.0` |
| `bloodstack-rpc` | 🔨 In progress | 0.1.0 | `8248221` | FAIL | `v0.1.0` |
| `bloodstack-template` | 🔨 In progress | 0.3.0 | `cdf8682` | PASS, 46 | `v0.3.0` |
| `bloodstack-workflow` | 🔨 In progress | 0.1.0 | `2447883` | PASS, 22 | `v0.1.0` |

## Local packages — ⚠️ Experimental / 🔨 In progress

Local only, version 0.1.0 each. ⚠️ Experimental where the private
run passed; 🔨 In progress where it failed or has not run yet.

| Package | Label | Private CI |
|---|---|---|
| `bloodstack-authz` | ⚠️ Experimental | PASS, 21 |
| `bloodstack-crdt` | ⚠️ Experimental | PASS, 27 |
| `bloodstack-edge` | ⚠️ Experimental | PASS, 11 |
| `bloodstack-genui` | ⚠️ Experimental | PASS, 24 |
| `bloodstack-graphql` | 🔨 In progress | FAIL |
| `bloodstack-grpc` | ⚠️ Experimental | PASS, 39 |
| `bloodstack-image` | ⚠️ Experimental | PASS, 24 |
| `bloodstack-lint` | 🔨 In progress | FAIL |
| `bloodstack-payments` | ⚠️ Experimental | PASS, 24 |
| `bloodstack-pdf` | ⚠️ Experimental | PASS, 18 |
| `bloodstack-reference-app` | 🔨 In progress | not in run |
| `bloodstack-search` | 🔨 In progress | FAIL |
| `bloodstack-ssh` | 🔨 In progress | FAIL |
| `bloodstack-sso` | ⚠️ Experimental | PASS, 21 |
| `bloodstack-storage` | ⚠️ Experimental | PASS, 19 |
| `bloodstack-sync` | ⚠️ Experimental | PASS, 25 |
| `bloodstack-test` | ⚠️ Experimental | PASS, 33 |
| `bloodstack-wasm` | ⚠️ Experimental | PASS, 20 |
| `create-bloodstack` | 🔨 In progress | not in run |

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

## Blockers

1. **Workflow landing + tags are owner actions.** Prepared
   `ci.yml` files for the fifteen public packages and this
   umbrella were refused through the connector (403, workflow
   permission). Until they land and run green, and until tags,
   releases, and `SHA256SUMS` exist, nothing is ✅ Shipped.
2. **Red private-CI results** on public packages
   (`bloodstack-dbtools`, `bloodstack-mail`, `bloodstack-orm`,
   `bloodstack-rpc`) and local packages (`bloodstack-graphql`,
   `bloodstack-lint`, `bloodstack-search`, `bloodstack-ssh`)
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

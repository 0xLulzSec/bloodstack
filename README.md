<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo-light.svg" alt="Bloodstack" width="560">
  </picture>
</p>

<p align="center">
  <strong>The application layer for Blood Lang.</strong><br>
  Packages, tools, and standards for building real applications in Blood.<br>
  One language. One binary. Every layer.
</p>

<p align="center">
  <a href="https://github.com/anomalyco/blood"><img src="https://img.shields.io/badge/Blood-pre--alpha%200.0.x-crimson?style=flat-square&labelColor=0d1117" alt="Blood pre-alpha"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-7ee787?style=flat-square&labelColor=0d1117" alt="MIT license"></a>
  <a href="ROADMAP.md"><img src="https://img.shields.io/badge/roadmap-public-79c0ff?style=flat-square&labelColor=0d1117" alt="Public roadmap"></a>
</p>

---

## What Bloodstack is

[Blood](https://github.com/anomalyco/blood) is Anomaly's systems language: native code and WebAssembly from one codebase, with a remarkably complete first-party foundation — HTTP, SQL, native UI, image and audio basics, PDF, gRPC, and more across 95 first-party packages (count as scoped in December 2026; upstream moves fast).

Bloodstack builds the layer above that foundation: the frameworks, integrations, media and AI tooling, and developer tools that real products need — written in pure Blood wherever possible, developed as focused, independently versioned packages, and held to one public standard of quality and honesty.

This repository is the umbrella: vision, mission, roadmap, standards, and contribution guide for the whole ecosystem.

## Vision

**Anyone who chooses Blood can build, ship, and run a real product in it.**

A web application, a media pipeline, an AI feature, a business integration, a developer tool — without leaving the language, without stitching together foreign runtimes, and without waiting for the foundation to grow every layer itself. The application layer should be as complete, as native, and as honest about its status as the foundation beneath it.

## Mission

1. **Build the application layer in pure Blood.** Frameworks, templates, sessions and auth, media codecs, speech and inference, email, queues, payments, i18n, office documents, browser automation, debugging, and registry publishing — each a focused package with its own release cadence. FFI only as a pinned, documented, replaceable bridge where no pure implementation exists yet.
2. **Ship production-shaped software, not demos.** Deployable as a single native binary or WASM, documented, tested, and honest about what is proven versus experimental — including the metrics we lose.
3. **Set a predictable standard.** MIT license, semantic versioning, changelogs that state the tested Blood toolchain version, reproducible benchmarks, and a public listing for every package — so quality is predictable before you read a line of code.
4. **Grow the people who maintain it.** Open contributors, open sponsors, public roadmap, coordinated releases. An ecosystem layer is only as durable as the community keeping it current while Blood itself moves fast.

The phased plan lives in [ROADMAP.md](ROADMAP.md), with exit criteria for every phase.

## Built to lead

Bloodstack's target is unambiguous: **the strongest application stack
available** — fastest under real workloads, safest by default, smallest
to ship, and the best to build with. One language, one binary, every
layer, with nothing left to stitch together. That sentence is the
target, not a measured result, and no stack-wide "fastest" claim is
made. Current measured evidence is narrower, and mixed. The template
~6× claim is retired: it came from a provisional tuning round
whose comparator median was carried over, not rerun. Template
0.3.0 then regressed to a 4.54× cached-render loss on the stated
workload (466-byte base+page source, 50-user context, 2,922-byte
output) by deep-cloning the context and loop items every render;
template 0.4.0 (local, no public SHA yet) addresses that; the
preliminary rerun figures live only in the preliminary table in
[BENCHMARKS.md](BENCHMARKS.md) and are not a headline claim until
rerun on a tagged commit.
Do not quote ~6×, 1.9× cached, or 14× fresh. SHA-256 loses
4.08× at 64 KiB and wins 0.84× at 64 B, preliminary — that
small-input figure is not a general hashing win, and large-input
SHA-256/PBKDF2 still lose to OpenSSL's SHA-NI path. Detail and
limits: [BENCHMARKS.md](BENCHMARKS.md).

That target is pursued in the open, under rules that keep it honest:

- **Performance** — throughput, tail latency, template rendering, build
  time, and cold start, measured against comparable stacks running the
  same workload on the same machine.
- **Security** — safe defaults, declared capabilities, a minimal and
  pinned dependency surface, and audit status stated plainly wherever
  cryptography or TLS is involved.
- **Developer experience** — time to first page, build and rebuild
  time, error quality, and the real cost of upgrading as Blood moves.
- **Footprint** — binary size, idle and loaded memory, and what must
  exist on the target machine besides the binary itself.

Every claim follows evidence: reproducible harnesses, published
methodology and hardware, raw output committed to the repository, and
**losses published alongside wins**. A metric is claimed only after it
clears the exit criteria in [BENCHMARKS.md](BENCHMARKS.md); until then
it is labeled a target, never presented as a result.

## Status, honestly

Blood is early pre-alpha: it changes a lot and offers no backward compatibility before 1.0. Bloodstack inherits that reality, and labels everything accordingly. The label **Shipped** is gated, not aspirational — see [docs/RELEASE-GATE.md](docs/RELEASE-GATE.md) for the full gate and [docs/CI-EVIDENCE.md](docs/CI-EVIDENCE.md) and the evidence checked on 2026-12-31.

| Label | Meaning |
|---|---|
| ✅ **Shipped** | Public repo **and** green public CI on the tagged commit **and** git tag **and** published release **and** `SHA256SUMS` checksums manifest — all publicly checkable |
| 📦 **Published (pre-release)** | Public repository exists; the shipped gate is not yet fully met |
| 🔨 **In progress** | Shipped gate not yet met, whatever the publication state (including a red result to chase); a verified public package is also 📦 Published, an unverified listing is labeled listed/head-unverified |
| 🗓️ **Planned** | On the roadmap with a phase and exit criteria; not started |
| ⚠️ **Experimental** | Works, but API or behavior may change without notice |

Published describes publication state and In progress describes gate state; a public package with a red result or unfinished gate work is both. **As of 2026-12-31, no package meets the full shipped gate, so none is labeled Shipped.** Seven core packages were verified Published (pre-release) in the dated [BASELINE.json](BASELINE.json) snapshot (2026-12-31 17:32 WIB; heads there are historical and stale — do not quote them as current heads); the other 26 listed packages are **listed, head unverified** (see [docs/FREEZE.md](docs/FREEZE.md)) — the former "33 Published" claim is relabeled, and none is Shipped. No package carries a tag or release yet. Public CI update (audit 2026-12-31 ~21:05 WIB, superseding the 18:49 WIB snapshot): all 35 public repos (umbrella + 33 listed packages + reference app) carry `.github/workflows/ci.yml`; 15 pass (`blood check` + `blood test` only) and 20 fail at the *Install Blood* step because their workflow downloads a non-existent `0xLulzSec/Blood` release asset (HTTP 404), so check/test were skipped there — a red install step is not a test result. Upstream workflows still float `actions/checkout@v4` (not SHA-pinned). No package has a tag, release, or green CI on a tagged commit, so none is Shipped. Local `hardening/qc-pass` fixes for other repos are **IN_QC** (not pushed/merged, not public CI evidence); `bloodstack-pdf` and `bloodstack-wasm` are **BLOCKED** on code tickets. Do not quote IN_QC/BLOCKED work as QC_PASSED, published, or shipped. A private CI run on 2026-12-31 (Blood 0.0.28, `blood check` + `blood test`, 32 local packages: 23 pass, 8 fail, 1 skipped) is recorded in docs/CI-EVIDENCE.md — engineering evidence, not public CI evidence, and satisfies no gate item by itself.

**QC update (2027-01-01, Luna QC cycle 2): 0 shipped, 0 QC_PASSED** until Luna QC returns PASS and the full shipped gate in [docs/RELEASE-GATE.md](docs/RELEASE-GATE.md) is publicly checkable per package. Umbrella `main` commit `1c719ba` claims 31-of-33 packages through the shipped gate; that claim is **not adopted here** — it was not re-verified in this umbrella lane (other repositories were not touched) and it contradicts the Luna QC cycle-2 verdict, so no package is labeled Shipped or QC_PASSED in this tree. The 15-pass/20-fail public-CI counts are the dated 2026-12-31 ~21:05 WIB snapshot, not a current recount: Luna QC cycle 2 reported the public-CI count as 27/13 against that snapshot, and that recount was not independently re-verified in this lane, so neither count is quoted as current. See [DECISIONS.md](DECISIONS.md).

No label, no claim. If a package says it is fast, the benchmark and its methodology are in the repository. If it depends on FFI or an external service, that is stated up front with the pinned version.

## Ecosystem map

Listed packages (core head = historical `main` commit observed 2026-12-31T16:53+07:00 in [BASELINE.json](BASELINE.json), stale since (upstream moved the same day); version column is that snapshot's version, unverified as current; non-core head = `null`, unverified; CI column = pass/fail in the dated private 2026-12-31 run above, not a current suite size — suite sizes change as packages grow, so this table deliberately pins no test counts; run `blood test --list` in a package for its current suite, and see [docs/CI-EVIDENCE.md](docs/CI-EVIDENCE.md) for that dated run's recorded counts):

| Package | Status | Version | Head | Private CI | What it covers |
|---|---|---|---|---|---|
| [`blood-security`](https://github.com/0xLulzSec/blood-security) | 📦 Published (pre-release) | 0.3.0 | `178b3c1` | not in run | **Argon2id password hashing by default** (OWASP minimum parameters; RFC 9106 vectors, not an RFC 9106 profile claim; scrypt/PBKDF2 legacy verify), SHA-256/HMAC, CSRF, signed sessions, rate limiting, security headers, validation/encoding, KDF verification budgets |
| [`bloodstack-ai`](https://github.com/0xLulzSec/bloodstack-ai) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | PASS | Tool-protocol client core, schema validation and pinning, approval gate for tool calls, provider-agnostic chat types, eval harness |
| [`bloodstack-auth`](https://github.com/0xLulzSec/bloodstack-auth) | 📦 Published (pre-release) | 0.3.0 | `5581e27` | PASS | Signed session cookies, CSRF, Origin/Fetch-Metadata checks, OAuth2 + PKCE, OIDC, ID-token verification, passkeys, SAML messages (public 0.3.0 cannot accept SAML responses) |
| [`bloodstack-authz`](https://github.com/0xLulzSec/bloodstack-authz) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | PASS | Authorization policy engine: RBAC + ABAC, deny-overrides, obligations, explain traces |
| [`bloodstack-crdt`](https://github.com/0xLulzSec/bloodstack-crdt) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | PASS | Conflict-free replicated data types: counters, LWW register, OR-set, RGA text |
| [`bloodstack-dbtools`](https://github.com/0xLulzSec/bloodstack-dbtools) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | **FAIL** | Database snapshot, branch, and backup tooling: manifests, checksum-verified backup/restore, migration ledger, schema-dump diff |
| [`bloodstack-deploy`](https://github.com/0xLulzSec/bloodstack-deploy) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | PASS | Preview deploy tooling: preview environment naming, container image-config generation, healthchecks, rollback plans, manifest validation |
| [`bloodstack-edge`](https://github.com/0xLulzSec/bloodstack-edge) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | PASS | Edge isolates: per-request contexts, capability grants, resource budgets |
| [`bloodstack-genui`](https://github.com/0xLulzSec/bloodstack-genui) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | PASS | Declarative generative-UI spec, allowlist validation, safe HTML rendering |
| [`bloodstack-graphql`](https://github.com/0xLulzSec/bloodstack-graphql) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | **FAIL** | GraphQL parser, SDL schema, validation, execution, introspection, depth/complexity limits |
| [`bloodstack-grpc`](https://github.com/0xLulzSec/bloodstack-grpc) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | PASS | Protocol Buffers wire format, `.proto` parsing, gRPC framing/status/metadata |
| [`bloodstack-i18n`](https://github.com/0xLulzSec/bloodstack-i18n) | 📦 Published (pre-release) | 0.2.0 | `e9334b6` | PASS | JSON + gettext catalogs, fallback chain, plural rules, interpolation, number/date/time/currency formatting |
| [`bloodstack-image`](https://github.com/0xLulzSec/bloodstack-image) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | PASS | Image processing on one RGBA core: PNG/BMP/PPM, resize, blur, grayscale |
| [`bloodstack-lint`](https://github.com/0xLulzSec/bloodstack-lint) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | **FAIL** | Linter and formatter for Blood source |
| [`bloodstack-mail`](https://github.com/0xLulzSec/bloodstack-mail) | 📦 Published (pre-release) | 0.2.0 | `167c4d3` | **FAIL** | SMTP send + IMAP read, MIME attachments, STARTTLS / implicit TLS, AUTH PLAIN/LOGIN |
| [`bloodstack-orm`](https://github.com/0xLulzSec/bloodstack-orm) | 📦 Published (pre-release) | 0.2.0 | `7409f5d` | **FAIL** (test) | SQLite query builder + model layer, schema builder, migrations, relations, transactions; bound parameters only |
| [`bloodstack-otel`](https://github.com/0xLulzSec/bloodstack-otel) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | PASS | Traces/spans, metrics, structured logs, export payload builders, context propagation |
| [`bloodstack-payments`](https://github.com/0xLulzSec/bloodstack-payments) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | PASS | Provider-agnostic payment core: money, checkout lifecycle, webhook verification, idempotency, refund ledger |
| [`bloodstack-pdf`](https://github.com/0xLulzSec/bloodstack-pdf) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | PASS | PDF writer and basic parser, core fonts, JPEG embed |
| [`bloodstack-queue`](https://github.com/0xLulzSec/bloodstack-queue) | 📦 Published (pre-release) | 0.3.0 | `b0fc7e7` | PASS | Persistent WAL job queue: lease/ack, backoff retry, dead-lettering, delayed jobs, worker loop, Kafka/AMQP wire codecs (public 0.3.0; blocking TCP clients are local 0.4.0, not yet public) |
| [`bloodstack-realtime`](https://github.com/0xLulzSec/bloodstack-realtime) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | PASS | Rooms, presence, pub/sub core, heartbeat, bounded outboxes, backpressure, frame codec; transport-agnostic |
| [`bloodstack-release`](https://github.com/0xLulzSec/bloodstack-release) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | PASS | Checksum manifests, software bills of materials, provenance attestations, semver/changelog tooling |
| [`bloodstack-rpc`](https://github.com/0xLulzSec/bloodstack-rpc) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | **FAIL** | Typed server functions: procedure registry, input/output schemas, runtime validation, auth requirements, generated client stubs |
| [`bloodstack-search`](https://github.com/0xLulzSec/bloodstack-search) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | **FAIL** | Full-text search: inverted index, BM25 ranking, prefix/fuzzy, facets |
| [`bloodstack-ssh`](https://github.com/0xLulzSec/bloodstack-ssh) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | **FAIL** | SSH protocol building blocks: wire codecs, KEX negotiation, known_hosts verdicts, fingerprints |
| [`bloodstack-sso`](https://github.com/0xLulzSec/bloodstack-sso) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | PASS | SCIM 2.0 provisioning + SAML 2.0 Web Browser SSO messages, fail-closed response checks (verification always errors; responses cannot be accepted) |
| [`bloodstack-storage`](https://github.com/0xLulzSec/bloodstack-storage) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | PASS | Object storage: SigV4 signing, presigned URLs, traversal-safe local driver |
| [`bloodstack-sync`](https://github.com/0xLulzSec/bloodstack-sync) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | PASS | Local-first sync engine: op-log, vector/Lamport clocks, LWW + tombstones, offline outbox |
| [`bloodstack-template`](https://github.com/0xLulzSec/bloodstack-template) | 📦 Published (pre-release) | 0.3.0 | `8708a1e` | PASS | Templates with autoescape, filters, loops, inheritance, includes |
| [`bloodstack-test`](https://github.com/0xLulzSec/bloodstack-test) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | PASS | Testing framework: assertions, mocks/spies, snapshots, property tests with shrinking |
| [`bloodstack-wasm`](https://github.com/0xLulzSec/bloodstack-wasm) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | PASS | Capability-based sandbox policy for WebAssembly guests, deny-wins, audit |
| [`bloodstack-workflow`](https://github.com/0xLulzSec/bloodstack-workflow) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | PASS | Durable workflow engine: ordered steps, append-only event log with replay, backoff retries, saga compensation, timers, signals |
| [`create-bloodstack`](https://github.com/0xLulzSec/create-bloodstack) | listed, head unverified · 🔨 gate not met | 0.1.0 | `null` (unverified) | not in run | Project scaffolding CLI: minimal/api/full templates, traversal guard, dry-run |

**Codec ≠ client.** A wire codec only encodes/decodes bytes; a
client also opens transport and runs the session. By that test:
`bloodstack-grpc` is protobuf/gRPC framing codecs, not a network
client/server; `bloodstack-ssh` is wire/KEX codecs and opens no
sockets; `bloodstack-realtime` is a transport-agnostic core plus
WebSocket frame codec (caller owns sockets); `bloodstack-storage`
builds signed requests (caller owns HTTP transport/retries);
`bloodstack-otel` builds export payloads (no network client);
`bloodstack-ai` is a tool-protocol client core with caller-supplied
transport; `bloodstack-graphql` parses/validates/executes with no
network I/O; `bloodstack-payments` is a no-network core (no real
charges). Real network clients today: `bloodstack-mail`
(SMTP/IMAP) and, locally ahead of the public 0.3.0,
`bloodstack-queue` 0.4.0 (blocking AMQP/Kafka TCP clients on its
codecs). Local versions ahead of public heads (auth/security/queue/template
0.4.0 local vs 0.3.0 public; authz/rpc 0.2.0 local vs 0.1.0
public, checked against the local manifests on 2026-12-31) are
labeled local wherever cited, and no tag exists for either the
public or the local version yet.

Generic layers (5 generic, not counted in the 33 listed above; repository
identity and gate evidence for these layers are not recorded in
this table, so this table claims neither Published nor Shipped
for them — see the inventory in
local shipped-gate prep notes (not yet landed; no public link)):

| Layer | Status | What it covers |
|---|---|---|
| Full-stack framework | 🔨 In progress (identity/gate evidence not recorded here) | File routing + codegen, SSR/SSG, typed API routes with OpenAPI, SQLite/Postgres, auth + CSRF + rate limiting, persistent queues, channels/LiveView/cluster, HTTP/2 with in-binary TLS 1.3, JS/TS client |
| Static site generation | 🔨 In progress (identity/gate evidence not recorded here) | Content-focused SSG with components and islands |
| Audio | 🔨 In progress (identity/gate evidence not recorded here) | Music composition and orchestration on Blood's synth/DSP basics |
| Crypto tooling | 🔨 In progress (identity/gate evidence not recorded here) | Applied crypto utilities; see Security below for audit status |
| API tooling | 🔨 In progress (identity/gate evidence not recorded here) | Live REST API pattern: Swagger docs, OpenAPI 3.1, Docker/PaaS deploy |

Reference app (counted separately, public pre-release repo `0xLulzSec/bloodstack-reference-app` observed in the 2026-12-31 audit; 🔨 gate not met; public CI red at install step in the 21:05 WIB audit (see status above)):

| Package | Version | Private CI | Scope |
|---|---|---|---|
| `bloodstack-reference-app` | unrecorded | not in run | Reference end-to-end application composed from the packages above |

Internal support directories, not packages and not counted above:
`bloodstack-ci` (private CI runner), `bloodstack-submissions`
(registry submission preparation, not submitted), and
`bloodstack-tuning` (benchmark loop state).

Still planned: media codecs beyond image (MP3/Opus/AAC, MIDI, MP4/WebM), speech recognition, text-to-speech, inference engine, office documents, browser automation, debugger, registry publishing. Detail, ordering, and exit criteria: [ROADMAP.md](ROADMAP.md).

### Test suites (no pinned counts here)

Every package carries its own `blood test` suite in its repository.
This umbrella deliberately does **not** pin per-package or total
test counts: suites grow between snapshots, and a pinned count goes
stale silently. For a current count, run `blood test --list` in the
package itself; for a dated result, see the private 2026-12-31 run
recorded in [docs/CI-EVIDENCE.md](docs/CI-EVIDENCE.md), whose counts
describe that run only and must not be quoted as current suite
sizes. The core packages' suites include deterministic parser fuzz
harnesses (`fuzz_tests.blood`: fixed seed corpus, fixed-seed LCG,
bounded iterations, crashes fail), resource-budget tests (KDF
parameter caps in `blood-security`, frame/message caps in
`bloodstack-queue` and `bloodstack-mail`, source/output caps in
`bloodstack-template`, catalog/expression caps in
`bloodstack-i18n`, limit/offset/identifier caps in
`bloodstack-orm`), and, in `bloodstack-auth`, fail-closed negative
tests for WebAuthn (tampered assertion, wrong origin/RP hash,
expired ceremony, replay counter), OIDC (bad
issuer/audience/expiry/nonce), and SAML (unsigned, wrong audience,
expired).

## Why trust Bloodstack

- **Tests are required, not aspirational.** Every package carries a `blood test` suite in-repo, and the shipped gate requires green public CI on the tagged commit — a private run, however green, does not count. Current results, failures included: [docs/CI-EVIDENCE.md](docs/CI-EVIDENCE.md).
- **Versions mean something.** Semantic versioning, a changelog per release, and the exact Blood toolchain version each release was built and tested against — critical while Blood is pre-alpha.
- **Benchmarks are reproducible.** Performance claims publish methodology, hardware, and the metrics we lose, not only the wins.
- **Listings are not claimed before they exist.** No Bloodstack package or this umbrella has been submitted to [awesome-blood](https://github.com/hashgraph-online/awesome-blood) / the HOL Blood Registry, bloodbank, or blood.supply yet, and none is listed or scanned there on our behalf. Submission drafts and the registry rules are prepared in [docs/REGISTRY.md](docs/REGISTRY.md); submission waits on release tags and an explicit maintainer go-ahead, in that order.
- **No silent substitution.** Pure Blood first. Every FFI bridge or external service is named, pinned to an exact version, and designed to be replaceable.

## Security

Safety is a design constraint, not a footnote:

- **Capability grants.** Packages declare the capabilities they need (network, filesystem, FFI) through Blood's package capability system; nothing reaches for more than it declares.
- **No silent FFI.** Native bridges are documented, version-pinned, and isolated behind a Blood API, so a bridge can be audited or swapped without rewriting callers.
- **Audit honesty.** Blood's own cryptography and TLS are **unaudited upstream**, and Bloodstack says so wherever they are used. Standard algorithms only; no home-grown cryptography presented as safe.
- **Release integrity.** The shipped gate uses two checksum files, never one name for both ([RELEASE-GATE](docs/RELEASE-GATE.md) item 3): `SHA256SUMS` in the repository root is the per-file repo manifest — one `<sha256>  <path>` line for every tracked file in the tagged tree except itself, committed before the tag and included in the source archive so an extracted tree verifies with `sha256sum -c SHA256SUMS`, never listing itself or any release artifact — while `<package>-vX.Y.Z.sha256` is the release-asset checksum file (one line per published artifact: the deterministic source archive and the SBOM), generated only after those artifacts exist, attached to the release, and never committed. No package meets this yet, which is one reason none is labeled Shipped. A checksum proves a download matches what was published, not who published it, and no release claims signing until a release is actually signed. The signing/verify tool now exists in-tree ([tools/release-signing](tools/release-signing/README.md), format in [docs/SIGNED-RELEASES.md](docs/SIGNED-RELEASES.md), IN_QC on `hardening/qc-pass`, adversarial tests run by `ci-smoke.sh`), but no release key is published and no release has been signed with it yet, so the claim boundary is unchanged.
- **Responsible disclosure.** Found a vulnerability? Do not open a public issue. Report it privately under the [security policy](SECURITY.md), which states supported versions, the disclosure window, and the security standard every package is held to (gate-verified per package before any ✅ Shipped label). Reporters are credited, and fixes are intended to publish with advisories and changelogs once releases exist.
- **Safe defaults.** Autoescaping in templates, CSRF protection and rate limiting in the framework layer, secrets kept out of repositories and logs.

## Quickstart

Install Blood:

```bash
asset=blood-0.0.28-linux-x86_64.tar.gz
curl -fsSL -o "$asset" "https://github.com/anomalyco/blood/releases/download/v0.0.28/$asset"
echo "6722f48ec0407017595c0539682077132385607710f1657e3766884a6483365b  $asset" | sha256sum --check --strict -
mkdir -p "$HOME/.local/opt/blood-0.0.28"
tar -xzf "$asset" -C "$HOME/.local/opt/blood-0.0.28" --strip-components=1
export PATH="$HOME/.local/opt/blood-0.0.28:$PATH"  # adjust if the tarball nests bin/
blood --version  # must print 0.0.28; stop if it does not
blood new hello && cd hello
blood test
blood run
```

Then pick a layer from the ecosystem map and follow its package documentation. No Bloodstack package has a release tag yet, so there is no pinned `blood pkg add github:…@vX.Y.Z` install to copy today — any such command in a package README names a tag that does not exist yet and will only work once that tag is created at the shipped gate. Until then, vendor the package or use it as a path dependency, as the [getting-started guide](docs/getting-started.md) shows. Pin your Blood toolchain version — pre-alpha means the ground moves, and every Bloodstack release will state exactly which version it stands on.

> **Pre-alpha warning:** Blood will change a lot before 1.0, with no backward-compatibility guarantee, and its cryptography and TLS are unaudited. Bloodstack inherits those caveats. Evaluate accordingly, pin versions, and read each package's stated limitations.

## Contributing and governance

Code, documentation, benchmarks, and new packages from the roadmap are all welcome. One public standard governs the ecosystem:

- [CONTRIBUTING.md](CONTRIBUTING.md) — workflow from proposal to merged pull request
- [docs/standards/](docs/standards/README.md) — package, documentation, and release standards
- [SECURITY.md](SECURITY.md) — responsible disclosure, supported versions, security requirements
- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) — conduct in every project space
- [BENCHMARKS.md](BENCHMARKS.md) — what is measured and the bar for claiming a metric

Issue and pull request templates in `.github/` ask for the evidence review needs: exact versions, a minimal reproduction or proposal, and the standards checklist.

## Sponsors

Bloodstack is independently maintained and open to sponsors. Sponsorship funds toolchain tracking (Blood moves fast), benchmark infrastructure, and documentation. Sponsor links will be listed here and in each package repository.

## License

MIT. See [LICENSE](LICENSE).

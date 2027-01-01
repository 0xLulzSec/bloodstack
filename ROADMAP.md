# Bloodstack Roadmap

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo-light.svg" alt="Bloodstack" width="420">
  </picture>
</p>

## Vision

**Anyone who chooses Blood can build, ship, and run a real product in it** — a web application, a media pipeline, an AI feature, a business integration, a developer tool — without leaving the language, without stitching together foreign runtimes, and without waiting for the foundation to grow every layer itself.

## Mission

1. **Build the application layer in pure Blood** — frameworks, media, AI, integrations, tools, registry — as focused, independently released packages; FFI only as a pinned, documented, replaceable bridge.
2. **Ship production-shaped software, not demos** — single-binary deploy, documentation, required tests, reproducible benchmarks, honest status including losses.
3. **Set a predictable standard** — MIT, semantic versioning, changelogs stating the tested Blood toolchain version, public listings for every package.
4. **Grow the people who maintain it** — open contributors, open sponsors, public roadmap, coordinated releases.

## How to read this roadmap

Every item carries an honest status. Nothing is claimed before it is proven.

| Label | Meaning |
|---|---|
| ✅ Shipped | Public repo + green public CI on the tagged commit + git tag + published release + `SHA256SUMS` manifest, all publicly checkable ([gate](docs/CI-EVIDENCE.md)) |
| 📦 Published (pre-release) | Public repository exists; the shipped gate is not yet fully met |
| 🔨 In progress | Local only, or public with a red CI result to chase; usable parts marked experimental |
| 🗓️ Planned | Scoped, phased, not started |
| ⚠️ Experimental | Works, but may change without notice |

**As of 2026-12-31, no package meets the full shipped gate, so none is labeled Shipped** — 7 core packages are verified Published (pre-release), 26 are listed/head-unverified, all 🔨 gate not met. Public CI update (audit 2026-12-31 ~21:05 WIB, superseding the 18:49 WIB snapshot): all 35 public repos (umbrella + 33 listed packages + reference app) carry `.github/workflows/ci.yml`; 15 pass (`blood check` + `blood test` only) and 20 fail at the *Install Blood* step because their workflow downloads a non-existent `0xLulzSec/Blood` release asset (HTTP 404), so check/test were skipped there — a red install step is not a test result. Upstream workflows still float `actions/checkout@v4` (not SHA-pinned). No package has a tag, release, or green CI on a tagged commit, so none is Shipped. Local `hardening/qc-pass` fixes for other repos are **IN_QC** (not pushed/merged, not public CI evidence); `bloodstack-pdf` and `bloodstack-wasm` are **BLOCKED** on code tickets. Do not quote IN_QC/BLOCKED work as QC_PASSED, published, or shipped. Evidence and the owner checklist: [docs/CI-EVIDENCE.md](docs/CI-EVIDENCE.md).

**QC update (2027-01-01, Luna QC cycle 2): 0 shipped, 0 QC_PASSED** until Luna QC returns PASS and the full shipped gate in [docs/RELEASE-GATE.md](docs/RELEASE-GATE.md) is publicly checkable per package. Umbrella `main` commit `1c719ba` claims 31-of-33 packages through the shipped gate; that claim is **not adopted here** — it was not re-verified in this umbrella lane (other repositories were not touched) and it contradicts the Luna QC cycle-2 verdict, so no package is labeled Shipped or QC_PASSED in this tree. The 15-pass/20-fail public-CI counts are the dated 2026-12-31 ~21:05 WIB snapshot, not a current recount: Luna QC cycle 2 reported the public-CI count as 27/13 against that snapshot, and that recount was not independently re-verified in this lane, so neither count is quoted as current. See [DECISIONS.md](DECISIONS.md).

Each phase ends with **exit criteria**: the verifiable conditions that must hold before the phase is called done. Phases are order, not walls — a contribution that ships a later-phase package early is welcome.

Planned packages were scoped against the official `anomalyco/blood` repository tree in December 2026.

---

## Phase 0 — Umbrella foundation 🔨

Establish Bloodstack as the named, trusted home of the application layer.

- [x] Umbrella repository: vision, mission, ecosystem map, standards, contribution guide
- [x] Logo and visual identity
- [x] Package inventory scoped against the official Blood repository tree
- [ ] Submit Bloodstack to awesome-blood / HOL Blood Registry
- [ ] Sponsor links live in umbrella and package repositories

**Exit criteria:** a newcomer can land on this repository and answer, in one page: what Bloodstack is, what is published versus planned, what standard every package meets, and how to contribute or sponsor.

## Phase 1 — Core packages 🔨

The web-application core every product needs, in production shape.

- [ ] 🔨 Full-stack framework layer (In progress; not counted in the 33, no Published/Shipped claim here) — file routing, SSR/SSG, typed API + OpenAPI, SQLite/Postgres, auth/CSRF/rate-limit, persistent queues, channels/LiveView, HTTP/2 + in-binary TLS 1.3
- [ ] 🔨 Static site generation layer (In progress; not counted, no Published/Shipped claim here)
- [ ] 🔨 Crypto tooling layer (In progress; not counted, no Published/Shipped claim here) (audit status stated honestly; see Security in README)
- [x] 📦 Template engine (Published, pre-release; `bloodstack-template` 0.2.0, head `4459ad4`, private CI PASS 46) — autoescape, filters, loops, inheritance, includes; test suite in-repo
- [x] 📦 CSRF + session auth as a standalone package (Published, pre-release) — [`bloodstack-auth`](https://github.com/0xLulzSec/bloodstack-auth): signed session cookies, synchronizer + double-submit CSRF, Origin / Fetch Metadata checks
- [x] 📦 OAuth2 / OIDC (Published, pre-release; `bloodstack-auth` 0.3.0, head `1b768ed`, private CI PASS 40) — [`bloodstack-auth`](https://github.com/0xLulzSec/bloodstack-auth): authorization code + PKCE (S256), OIDC discovery, ID-token verification (HS256 / EdDSA documented for the public pre-release; RS256/ES256 not claimed — see docs/security.md)
- [ ] 🔨 SAML — messages implemented in `bloodstack-auth` (public) and `bloodstack-sso` (public, private CI PASS 21); gate not met
- [ ] 🔨 GraphQL server + client — [`bloodstack-graphql`](https://github.com/0xLulzSec/bloodstack-graphql) 0.1.0 public (pre-release), private CI **FAIL** to chase
- [x] 📦 ORM (Published, pre-release; private CI **FAIL** on test to chase) — [`bloodstack-orm`](https://github.com/0xLulzSec/bloodstack-orm): SQLite query builder + model layer, schema builder, migrations, relations, transactions; values always bound parameters, never interpolated
- [ ] 🗓️ ORM backends beyond SQLite (`pg` / Postgres)
- [x] 📦 Security layer (Published, pre-release; `blood-security` 0.3.0) — [`blood-security`](https://github.com/0xLulzSec/blood-security): Argon2id default (OWASP minimum) with scrypt/PBKDF2 legacy verify (scrypt legacy params below OWASP minimum, flagged for rehash), SHA-256 / HMAC, CSRF, signed sessions, rate limiting, security headers, input validation + output encoding
- [ ] 🗓️ Coordinated releases: semver + changelog + tested-toolchain note + public CI + tag + release + `SHA256SUMS` for every package — the shipped gate; owner checklist in [docs/CI-EVIDENCE.md](docs/CI-EVIDENCE.md)

**Exit criteria:** every Phase 1 package installs from a documented source, passes its `blood test` suite on the stated toolchain, ships a changelog, and is publicly listed. A new web product can be built end-to-end in Blood without leaving the ecosystem.

## Phase 2 — Media + AI 🗓️

The modern media stack and the AI runtime, native to Blood.

- [ ] 🔨 Audio layer (In progress; not counted, no Published/Shipped claim here) — music composition on Blood's synth/DSP basics
- [ ] 🔨 API tooling layer (In progress; not counted, no Published/Shipped claim here) — REST API pattern (Swagger/OpenAPI, Docker/PaaS)
- [ ] 🗓️ AVIF / HEIC decode + encode
- [ ] 🗓️ MP3 / Opus / Vorbis / AAC / OGG codecs
- [ ] 🗓️ MIDI read/write + playback
- [ ] 🗓️ MP4 / H.264 / WebM / MKV mux-demux
- [ ] 🗓️ Camera / microphone capture
- [ ] 🗓️ Speech recognition (Whisper-class)
- [ ] 🗓️ Text-to-speech
- [ ] 🗓️ ONNX runtime bindings
- [ ] 🗓️ Inference engine (upstream `gguf` is header parsing today)
- [ ] 🗓️ Training utilities

**Exit criteria:** a media pipeline (ingest → transcode → serve) and an AI feature (speech in, speech out) each run from a single Blood binary, with reproducible benchmarks against the incumbent tools — wins and losses published.

## Phase 3 — Business integrations 🔨

The integrations real products bill, notify, and localize with.

- [x] 📦 Email: SMTP send (Published, pre-release) — [`bloodstack-mail`](https://github.com/0xLulzSec/bloodstack-mail): text + HTML mail, MIME attachments, STARTTLS / implicit TLS, AUTH PLAIN / LOGIN
- [ ] 🔨 Email: IMAP read — implemented in `bloodstack-mail` 0.2.0 (public); private CI **FAIL** to chase
- [x] 📦 Queues: persistent job queue (Published, pre-release; 0.3.0, head `38a154f`, private CI PASS 30) — [`bloodstack-queue`](https://github.com/0xLulzSec/bloodstack-queue): WAL persistence, lease / ack, exponential-backoff retry, dead-lettering, delayed jobs, worker loop
- [ ] 🔨 Queues: Kafka / AMQP wire codecs in `bloodstack-queue` (public); live-broker clients still planned
- [ ] 🗓️ MySQL / MongoDB / Elasticsearch clients
- [ ] 🔨 Payments — [`bloodstack-payments`](https://github.com/0xLulzSec/bloodstack-payments) 0.1.0 public (pre-release), private CI PASS 24; hosted checkout/subscriptions/webhooks still to build
- [x] 📦 i18n / locale (Published, pre-release; 0.2.0, head `11bce5f`, private CI PASS 33) — [`bloodstack-i18n`](https://github.com/0xLulzSec/bloodstack-i18n): JSON catalogs, fallback chain, plural rules, interpolation, number / date / time / currency formatting (`id-ID`, `en-US`, generic rules for other locales)
- [x] 📦 gettext catalogs — in `bloodstack-i18n` (public)
- [ ] 🔨 SSH — [`bloodstack-ssh`](https://github.com/0xLulzSec/bloodstack-ssh) 0.1.0 public (pre-release), private CI **FAIL** to chase; FTP / LDAP / WebRTC still planned
- [ ] 🗓️ Bluetooth / USB / serial
- [ ] 🗓️ DOCX / XLSX / PPTX read + write
- [ ] 🔨 PDF — [`bloodstack-pdf`](https://github.com/0xLulzSec/bloodstack-pdf) 0.1.0 public (pre-release; writer + basic parser, private CI PASS 18); full rendering still planned

**Exit criteria:** a typical SaaS checklist — send email, take payment, queue jobs, localize UI, export documents — is covered by Bloodstack packages with integration tests against real services, and credentials handled only through declared capabilities.

## Phase 4 — Developer tools + registry 🗓️

Make Blood pleasant to develop in, and Bloodstack packages trivial to publish, verify, and discover.

- [ ] 🗓️ Browser automation (CDP-class protocol client)
- [ ] 🗓️ Debugger (DAP; LSP exists upstream)
- [ ] 🗓️ VS Code extension
- [ ] 🗓️ Disassembler / decompiler frontend on upstream `binfmt`
- [ ] 🗓️ Game engine / ECS / physics
- [ ] 🗓️ Registry publishing flow for community packages, with signed releases and checksums (signing/verify tool in-tree IN_QC, `tools/release-signing/`; registry flow, key publication, and first signed release still open)
- [ ] 🗓️ Package discovery portal
- [ ] 🗓️ Prebuilt multi-platform binaries for Bloodstack packages

**Exit criteria:** a contributor can publish a package, a user can verify its signature and checksum, install it with declared capabilities, and debug it in their editor — without leaving Blood tooling.

---

## Wave 2 — published packages 📦

Eight further packages published as public repositories (pre-release; shipped gate not yet met), each in pure Blood with its own tests and documentation. Private-CI results from 2026-12-31 are noted; public CI, tags, releases, and checksums are still to come for every one:

- [x] 📦 [`bloodstack-rpc`](https://github.com/0xLulzSec/bloodstack-rpc) ([`8248221`](https://github.com/0xLulzSec/bloodstack-rpc/commit/8248221)) — typed server functions: procedure registry with input/output schemas, runtime validation, auth requirements, and generated typed client stubs from the same registry — private CI **FAIL** to chase
- [x] 📦 [`bloodstack-otel`](https://github.com/0xLulzSec/bloodstack-otel) ([`c0f3f5c`](https://github.com/0xLulzSec/bloodstack-otel/commit/c0f3f5c)) — observability: traces/spans, metrics, and structured logs with export payload builders and context propagation; deterministic, caller-supplied time and transport — private CI PASS 24
- [x] 📦 [`bloodstack-realtime`](https://github.com/0xLulzSec/bloodstack-realtime) ([`a2b18a2`](https://github.com/0xLulzSec/bloodstack-realtime/commit/a2b18a2)) — realtime rooms, presence, and pub/sub core with heartbeat, bounded per-connection outboxes, backpressure policies, and a frame codec; transport-agnostic — private CI PASS 36
- [x] 📦 [`bloodstack-ai`](https://github.com/0xLulzSec/bloodstack-ai) ([`f35ef6e`](https://github.com/0xLulzSec/bloodstack-ai/commit/f35ef6e)) — AI layer: tool-protocol client core, schema validation and pinning, approval gate for tool calls, provider-agnostic chat types, and an eval harness — private CI PASS 27
- [x] 📦 [`bloodstack-workflow`](https://github.com/0xLulzSec/bloodstack-workflow) ([`2447883`](https://github.com/0xLulzSec/bloodstack-workflow/commit/2447883)) — durable workflow engine: ordered steps, append-only event log with replay, exponential-backoff retries, saga compensation, timers, and signals — private CI PASS 22
- [x] 📦 [`bloodstack-dbtools`](https://github.com/0xLulzSec/bloodstack-dbtools) ([`d1ae202`](https://github.com/0xLulzSec/bloodstack-dbtools/commit/d1ae202)) — database snapshot, branch, and backup tooling: file-copy branching with manifests, checksum-verified backup/restore, migration ledger with drift detection, schema-dump diff — private CI **FAIL** to chase
- [x] 📦 [`bloodstack-deploy`](https://github.com/0xLulzSec/bloodstack-deploy) ([`0e18975`](https://github.com/0xLulzSec/bloodstack-deploy/commit/0e18975)) — preview deploy tooling: preview environment naming, container image-config generation, healthchecks, rollback plans, and deploy manifest validation — private CI PASS 35
- [x] 📦 [`bloodstack-release`](https://github.com/0xLulzSec/bloodstack-release) ([`4eeec86`](https://github.com/0xLulzSec/bloodstack-release/commit/4eeec86)) — release and supply-chain tooling: checksum manifests, software bills of materials, provenance attestations, and semantic-version / changelog tooling — private CI PASS 24

---

## Wave 3 — published packages 📦

Eighteen further packages published as public repositories on 2026-12-31 (pre-release; shipped gate not yet met), each in pure Blood with its own tests and documentation. Private-CI results from 2026-12-31 are noted; public CI, tags, releases, and checksums are still to come for every one:

- [x] 📦 [`bloodstack-authz`](https://github.com/0xLulzSec/bloodstack-authz) ([`c894743`](https://github.com/0xLulzSec/bloodstack-authz/commit/c894743)) — authorization policy engine: RBAC + ABAC, deny-overrides, obligations, explain traces — private CI PASS 21
- [x] 📦 [`bloodstack-crdt`](https://github.com/0xLulzSec/bloodstack-crdt) ([`71e02e3`](https://github.com/0xLulzSec/bloodstack-crdt/commit/71e02e3)) — conflict-free replicated data types: counters, LWW register, OR-set, RGA text — private CI PASS 27
- [x] 📦 [`bloodstack-edge`](https://github.com/0xLulzSec/bloodstack-edge) ([`be1ba65`](https://github.com/0xLulzSec/bloodstack-edge/commit/be1ba65)) — edge isolates: per-request contexts, capability grants, resource budgets — private CI PASS 11
- [x] 📦 [`bloodstack-genui`](https://github.com/0xLulzSec/bloodstack-genui) ([`dd78a14`](https://github.com/0xLulzSec/bloodstack-genui/commit/dd78a14)) — declarative generative-UI spec, allowlist validation, safe HTML rendering — private CI PASS 24
- [x] 📦 [`bloodstack-graphql`](https://github.com/0xLulzSec/bloodstack-graphql) ([`ae16272`](https://github.com/0xLulzSec/bloodstack-graphql/commit/ae16272)) — GraphQL parser, SDL schema, validation, execution, introspection, depth/complexity limits — private CI **FAIL** to chase
- [x] 📦 [`bloodstack-grpc`](https://github.com/0xLulzSec/bloodstack-grpc) ([`9641628`](https://github.com/0xLulzSec/bloodstack-grpc/commit/9641628)) — Protocol Buffers wire format, `.proto` parsing, gRPC framing/status/metadata — private CI PASS 39
- [x] 📦 [`bloodstack-image`](https://github.com/0xLulzSec/bloodstack-image) ([`5172c3d`](https://github.com/0xLulzSec/bloodstack-image/commit/5172c3d)) — image processing on one RGBA core: PNG/BMP/PPM, resize, blur, grayscale — private CI PASS 24
- [x] 📦 [`bloodstack-lint`](https://github.com/0xLulzSec/bloodstack-lint) ([`77fe344`](https://github.com/0xLulzSec/bloodstack-lint/commit/77fe344)) — linter and formatter for Blood source — private CI **FAIL** to chase
- [x] 📦 [`bloodstack-payments`](https://github.com/0xLulzSec/bloodstack-payments) ([`0695fc1`](https://github.com/0xLulzSec/bloodstack-payments/commit/0695fc1)) — provider-agnostic payment core: money, checkout lifecycle, webhook verification, idempotency, refund ledger — private CI PASS 24
- [x] 📦 [`bloodstack-pdf`](https://github.com/0xLulzSec/bloodstack-pdf) ([`a91c4d6`](https://github.com/0xLulzSec/bloodstack-pdf/commit/a91c4d6)) — PDF writer and basic parser, core fonts, JPEG embed — private CI PASS 18
- [x] 📦 [`bloodstack-search`](https://github.com/0xLulzSec/bloodstack-search) ([`af0cdfc`](https://github.com/0xLulzSec/bloodstack-search/commit/af0cdfc)) — full-text search: inverted index, BM25 ranking, prefix/fuzzy, facets — private CI **FAIL** to chase
- [x] 📦 [`bloodstack-ssh`](https://github.com/0xLulzSec/bloodstack-ssh) ([`61fa350`](https://github.com/0xLulzSec/bloodstack-ssh/commit/61fa350)) — SSH protocol building blocks: wire codecs, KEX negotiation, known_hosts verdicts, fingerprints — private CI **FAIL** to chase
- [x] 📦 [`bloodstack-sso`](https://github.com/0xLulzSec/bloodstack-sso) ([`48cfd7e`](https://github.com/0xLulzSec/bloodstack-sso/commit/48cfd7e)) — SCIM 2.0 provisioning + SAML 2.0 Web Browser SSO messages, fail-closed verification — private CI PASS 21
- [x] 📦 [`bloodstack-storage`](https://github.com/0xLulzSec/bloodstack-storage) ([`7b6a725`](https://github.com/0xLulzSec/bloodstack-storage/commit/7b6a725)) — object storage: SigV4 signing, presigned URLs, traversal-safe local driver — private CI PASS 19
- [x] 📦 [`bloodstack-sync`](https://github.com/0xLulzSec/bloodstack-sync) ([`3d9cfb3`](https://github.com/0xLulzSec/bloodstack-sync/commit/3d9cfb3)) — local-first sync engine: op-log, vector/Lamport clocks, LWW + tombstones, offline outbox — private CI PASS 25
- [x] 📦 [`bloodstack-test`](https://github.com/0xLulzSec/bloodstack-test) ([`b87208b`](https://github.com/0xLulzSec/bloodstack-test/commit/b87208b)) — testing framework: assertions, mocks/spies, snapshots, property tests with shrinking — private CI PASS 33
- [x] 📦 [`bloodstack-wasm`](https://github.com/0xLulzSec/bloodstack-wasm) ([`ed1c78f`](https://github.com/0xLulzSec/bloodstack-wasm/commit/ed1c78f)) — capability-based sandbox policy for WebAssembly guests, deny-wins, audit — private CI PASS 20
- [x] 📦 [`create-bloodstack`](https://github.com/0xLulzSec/create-bloodstack) ([`c2299b9`](https://github.com/0xLulzSec/create-bloodstack/commit/c2299b9)) — project scaffolding CLI: minimal/api/full templates, traversal guard, dry-run — not in the private run

---

## Most-advanced target — feature matrix

Scoped from a December 2026 survey of modern stack categories (full-stack
frameworks, edge/serverless, databases, auth, durable workflows, realtime,
AI integration, observability, registries, local-first sync, deployment).
The frontier is a composition, not a single product. Bloodstack's target is
to cover every row below in pure Blood, in one binary, with honest status.

| Capability | Table stakes | Most-advanced differentiator | Bloodstack status |
|---|---|---|---|
| Rendering | SSR + SSG + CSR per route, streaming | Islands / partial hydration, resumability, HTML-over-wire mode, compiler auto-memoization | 🔨 SSR/SSG + islands published (pre-release); per-route modes, streaming, resumability planned |
| API / types | Typed RPC / server functions + runtime validation, OpenAPI export | End-to-end types database → UI, generated clients, contract tests | 📦 Typed API + OpenAPI published; typed server functions with generated client stubs published, private CI **FAIL** to chase |
| Data | Relational database, migrations, pooling, backups / PITR | Branching / preview databases, row-level tenant isolation, logical-replication sync, vector search | 🔨 SQLite ORM + migrations and database snapshot/branch/backup tooling published, both private CI **FAIL** to chase; Postgres backend, sync planned |
| Auth | OAuth / OIDC, magic link, MFA, sessions | Passkey-first, organizations / RBAC / ABAC, SAML / SCIM, audit logs, ASVS L2 | 🔨 OAuth2 + PKCE, OIDC, sessions, CSRF, passkeys, SAML messages published; SCIM public (pre-release, private CI PASS); SAML/SCIM gate not met |
| Async | Queue, cron, retries, dead-letter | Durable execution, sagas, human-in-the-loop waits, workflow versioning / replay UI | 📦 Persistent queue and durable workflow engine (event log, replay, saga compensation, timers, signals) published (pre-release) |
| Realtime | WebSockets / SSE, presence | Rooms / CRDT collaboration, local-first offline writes, stateful edge objects | 🔨 Channels / LiveView and realtime rooms/presence/pub-sub published; CRDT + local-first sync public (pre-release, private CI PASS) |
| AI | Streaming chat, tool calling, structured output | Tool-protocol client + server, agent loop with approval, evals, model gateway, generative UI | 🔨 Tool-protocol client core, schema pinning, tool-call approval gate, chat types, and eval harness published; generative UI public (pre-release, private CI PASS); streaming, gateway planned |
| Edge / deploy | Preview deploys, CDN, TLS, rollback | Isolate + container hybrid, multi-region, self-host parity, GitOps | 🔨 Single-binary + container deploy and preview deploy tooling (naming, image config, healthchecks, rollback plans) published; edge isolates public (pre-release, private CI PASS) |
| Observability | Traces / logs / metrics, error tracking | SLOs, real-user monitoring, LLM evals / cost, audit trail | 🔨 Traces/spans, metrics, and structured logs with export payloads published; error tracking, SLOs planned |
| Security / supply chain | Strong password hashing, CSP, rate limits, dependency audit | Provenance / trusted publishing, SBOM, sandboxing, ASVS attestation | 🔨 Security layer and release provenance / checksum / SBOM tooling published; Argon2id in the security layer, gate not met |
| Developer experience | Hot reload, lint / format, test runner, docs | One-command dev (database + queue + mail seeded), agent-friendly docs, codemods, latency simulator | 🔨 Test framework + lint/formatter + scaffolding CLI public (pre-release; lint private CI **FAIL** to chase) + docs standards published; one-command dev planned |

### Priority order

**P0 — core.** Runtime + router + rendering modes, typed server functions,
relational data + ORM + migrations, auth (passkey + OAuth + magic link,
organizations), deploy previews + container self-host, traces / logs /
metrics + error tracking, ASVS L1 controls, Argon2id password hashing.

**P1 — product depth.** Durable workflows + transactional outbox, realtime
rooms / presence, file storage / CDN, admin / CRUD generation, AI layer
(streaming, tools, tool protocol, human approval), database branching,
rate limiting / billing hooks.

**P2 — frontier.** Local-first sync, edge isolates + stateful edge objects,
SAML / SCIM / audit logs, evals + model gateway, WASM plugin sandbox,
multi-region read replicas.

**P3 — research edge.** CRDT collaboration, generative UI, component-model
plugins, formal verification of authorization, own realistic-workload
benchmark suite with p99 reporting (see BENCHMARKS.md).

Priority order refines the phases above; it does not replace them. An item
moves to ✅ Shipped only through the full gate in [docs/CI-EVIDENCE.md](docs/CI-EVIDENCE.md):
public CI green on the tagged commit, tag, release, and `SHA256SUMS`,
with tests, documentation, and a stated toolchain version.

---

## Principles

1. **Pure Blood first.** FFI bridges are pinned, documented, isolated, and replaceable — never silent.
2. **Honest status.** Shipped (gated), published (pre-release), in progress, planned, experimental — labeled, with the tested toolchain version on every release.
3. **Tests required.** No passing `blood test` suite, no release.
4. **Reproducible benchmarks.** Methodology, hardware, wins and losses.
5. **Safe by default.** Capability grants, safe defaults, audit honesty, responsible disclosure.
6. **One standard.** MIT, semantic versioning, changelogs, public listings — no exceptions.

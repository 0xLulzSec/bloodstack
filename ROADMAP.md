# Bloodstack Roadmap

Shipped-gate status verified 2027-01-01: **31 of 33 listed packages ✅ Shipped** (tag + release + green public CI on the tagged commit + `SHA256SUMS`); `bloodstack-queue` and `bloodstack-mail` pending. Gate definition: [docs/RELEASE-GATE.md](docs/RELEASE-GATE.md).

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
| ✅ Shipped | Public repo + green public CI on the tagged commit + git tag + published release + `SHA256SUMS` manifest, all publicly checkable ([canonical gate](docs/RELEASE-GATE.md); [evidence](docs/CI-EVIDENCE.md)) |
| 📦 Published (pre-release) | Public repository whose shipped gate is not yet fully met (currently `bloodstack-queue`, `bloodstack-mail`) |
| 🔨 In progress | Shipped gate not yet met, whatever the publication state |
| 🗓️ Planned | Scoped, phased, not started |
| ⚠️ Experimental | Works, but may change without notice |

A checked box below means the item exists as listed. **As of 2027-01-01, 31 of the 33 listed packages meet the full shipped gate** (public repo, green public CI on the tagged commit, git tag, published release, `SHA256SUMS` — release links in the [README ecosystem map](README.md#ecosystem-map)); `bloodstack-queue` and `bloodstack-mail` remain 📦 Published (pre-release) / 🔨 In progress with tag, release, and final gate verification pending. The reference app is counted separately and carries no Shipped claim. Public CI is landed across the public repositories. Canonical gate: [docs/RELEASE-GATE.md](docs/RELEASE-GATE.md); dated evidence: [docs/CI-EVIDENCE.md](docs/CI-EVIDENCE.md). Nothing has been submitted to any registry yet; submission waits on an explicit maintainer go-ahead.

Each phase ends with **exit criteria**: the verifiable conditions that must hold before the phase is called done. Phases are order, not walls — a contribution that ships a later-phase package early is welcome.

Planned packages were scoped against the official `anomalyco/blood` repository tree in December 2026.

---

## Phase 0 — Umbrella foundation 🔨

Establish Bloodstack as the named, trusted home of the application layer.

- [x] Umbrella repository: vision, mission, ecosystem map, standards, contribution guide
- [x] Logo and visual identity
- [x] Package inventory scoped against the official Blood repository tree
- [ ] Submit Bloodstack to awesome-blood / HOL Blood Registry (submission drafts prepared locally in `bloodstack-submissions`; not submitted, awaiting owner go-ahead)
- [ ] Sponsor links live in umbrella and package repositories

**Exit criteria:** a newcomer can land on this repository and answer, in one page: what Bloodstack is, what is ✅ Shipped versus gate-pending versus planned, what standard every package is held to, and how to contribute or sponsor.

## Phase 1 — Core packages 🔨

The web-application core every product needs, in production shape.

- [x] 🔨 Full-stack framework layer (generic layer; identity/gate evidence not recorded in this roadmap, so no Published/Shipped claim is made here — see docs/FREEZE.md) — file routing, SSR/SSG, typed API + OpenAPI, SQLite/Postgres, auth/CSRF/rate-limit, persistent queues, channels/LiveView, HTTP/2 + in-binary TLS 1.3
- [x] 🔨 Static site generation layer (generic layer; identity/gate evidence not recorded here, no Published/Shipped claim)
- [x] 🔨 Crypto tooling layer (generic layer; identity/gate evidence not recorded here, no Published/Shipped claim) (audit status stated honestly; see Security in README)
- [x] ✅ Template engine (Shipped, `bloodstack-template` v0.4.0) — autoescape, filters, loops, inheritance, includes; test suite in-repo
- [x] ✅ CSRF + session auth as a standalone package (Shipped) — [`bloodstack-auth`](https://github.com/0xLulzSec/bloodstack-auth): signed session cookies, synchronizer + double-submit CSRF, Origin / Fetch Metadata checks
- [x] ✅ OAuth2 / OIDC (Shipped, `bloodstack-auth` v0.5.0) — [`bloodstack-auth`](https://github.com/0xLulzSec/bloodstack-auth): authorization code + PKCE (S256), OIDC discovery, ID-token verification (HS256 only with a privately held secret — never an `oct` key from a public/fetched JWKS, which anyone could forge HS256 tokens with; EdDSA for JWKS-sourced keys)
- [ ] 🔨 SAML — messages implemented in `bloodstack-auth` (public) and `bloodstack-sso` (✅ Shipped), `bloodstack-auth` verifies SAML responses (XML signature) within its supported profile; `bloodstack-sso` response checks remain fail-closed
- [x] ✅ GraphQL parser/validation/execution (no network server/client transport) — [`bloodstack-graphql`](https://github.com/0xLulzSec/bloodstack-graphql) Shipped at v0.1.0, maintainer local run failure to chase (recorded in docs/CI-EVIDENCE.md, not public CI evidence)
- [x] ✅ ORM (Shipped, `bloodstack-orm` v0.3.0) — [`bloodstack-orm`](https://github.com/0xLulzSec/bloodstack-orm): SQLite query builder + model layer, schema builder, migrations, relations, transactions; values always bound parameters, never interpolated
- [ ] 🗓️ ORM backends beyond SQLite (`pg` / Postgres)
- [x] ✅ Security layer (Shipped, `blood-security` v0.4.0) — [`blood-security`](https://github.com/0xLulzSec/blood-security): Argon2id password hashing by default at OWASP minimum parameters (RFC 9106 vectors, not an RFC 9106 profile claim; scrypt/PBKDF2 legacy verify), SHA-256 / HMAC, CSRF, signed sessions, rate limiting, security headers, input validation + output encoding
- [ ] 🔨 Coordinated releases: 31 of 33 packages shipped through the gate (semver + changelog + tested-toolchain note + public CI + tag + release + `SHA256SUMS`); `bloodstack-queue` and `bloodstack-mail` remain to close

**Exit criteria (31/33 met ecosystem-wide; Phase 1 packages shipped):** every Phase 1 package installs from its documented, tagged source, passes its `blood test` suite on the stated toolchain in public CI, and ships a changelog and `SHA256SUMS`. Public listing/registry submission remains, awaiting maintainer go-ahead. A new web product can be built end-to-end in Blood without leaving the ecosystem.

## Phase 2 — Media + AI 🔨

The modern media stack and the AI runtime, native to Blood.

- [x] 🔨 Audio layer (generic layer; identity/gate evidence not recorded here, no Published/Shipped claim) — music composition on Blood's synth/DSP basics
- [x] 🔨 API tooling layer (generic layer; identity/gate evidence not recorded here, no Published/Shipped claim) — REST API pattern (Swagger/OpenAPI, Docker/PaaS)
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

- [x] 🔨 Email: SMTP send (Published pre-release, gate pending) — [`bloodstack-mail`](https://github.com/0xLulzSec/bloodstack-mail): text + HTML mail, MIME attachments, STARTTLS / implicit TLS, AUTH PLAIN / LOGIN
- [ ] 🔨 Email: IMAP read — implemented in `bloodstack-mail` 0.2.0 — a real SMTP/IMAP network client, not only codecs; tag/release/gate verification pending
- [x] 🔨 Queues: persistent job queue (Published pre-release, 0.4.0; gate pending) — [`bloodstack-queue`](https://github.com/0xLulzSec/bloodstack-queue): WAL persistence, lease / ack, exponential-backoff retry, dead-lettering, delayed jobs, worker loop
- [ ] 🔨 Queues: Kafka / AMQP wire codecs plus blocking AMQP/Kafka TCP clients in `bloodstack-queue` 0.4.0 — codec and client are separate claims; gate pending
- [ ] 🗓️ MySQL / MongoDB / Elasticsearch clients
- [x] ✅ Payments — [`bloodstack-payments`](https://github.com/0xLulzSec/bloodstack-payments) ✅ Shipped at v0.1.0; provider-agnostic no-network core only — hosted checkout/subscriptions/real charges still to build
- [x] ✅ i18n / locale (Shipped, `bloodstack-i18n` v0.3.0) — [`bloodstack-i18n`](https://github.com/0xLulzSec/bloodstack-i18n): JSON catalogs, fallback chain, plural rules, interpolation, number / date / time / currency formatting (`id-ID`, `en-US`, generic rules for other locales)
- [x] ✅ gettext catalogs — in `bloodstack-i18n` (Shipped)
- [x] ✅ SSH codecs — [`bloodstack-ssh`](https://github.com/0xLulzSec/bloodstack-ssh) ✅ Shipped at v0.1.0, maintainer local run failure to chase (recorded in docs/CI-EVIDENCE.md, not public CI evidence); wire/KEX codecs only, opens no sockets — an SSH client/session layer, FTP / LDAP / WebRTC still planned
- [ ] 🗓️ Bluetooth / USB / serial
- [ ] 🗓️ DOCX / XLSX / PPTX read + write
- [x] ✅ PDF — [`bloodstack-pdf`](https://github.com/0xLulzSec/bloodstack-pdf) ✅ Shipped at v0.1.0 (writer + basic parser); full rendering still planned

**Exit criteria:** a typical SaaS checklist — send email, take payment, queue jobs, localize UI, export documents — is covered by Bloodstack packages with integration tests against real services, and credentials handled only through declared capabilities.

## Phase 4 — Developer tools + registry 🔨

Make Blood pleasant to develop in, and Bloodstack packages trivial to publish, verify, and discover.

- [ ] 🗓️ Browser automation (CDP-class protocol client)
- [ ] 🗓️ Debugger (DAP; LSP exists upstream)
- [ ] 🗓️ VS Code extension
- [ ] 🗓️ Disassembler / decompiler frontend on upstream `binfmt`
- [ ] 🗓️ Game engine / ECS / physics
- [x] 🔨 Developer-tool packages ✅ Shipped: `bloodstack-lint`, `bloodstack-test`, `bloodstack-release`, `create-bloodstack` (wave 3 below; lint maintainer local run failure to chase (recorded in docs/CI-EVIDENCE.md, not public CI evidence), shipped )
- [ ] 🔨 Registry readiness: rules, metadata standard, and submission drafts prepared ([docs/REGISTRY.md](docs/REGISTRY.md)); release tags now exist for the 31 shipped packages, so submission waits only on explicit maintainer go-ahead. The thirty-two library packages are library-shaped; `create-bloodstack` is a CLI program, not a library-registry entry
- [ ] 🗓️ Registry publishing flow for community packages, with signed releases and checksums
- [ ] 🗓️ Package discovery portal
- [ ] 🗓️ Prebuilt multi-platform binaries for Bloodstack packages

**Exit criteria:** a contributor can publish a package, a user can verify its signature and checksum, install it with declared capabilities, and debug it in their editor — without leaving Blood tooling.

---

## Wave 2 — shipped packages ✅

Eight further packages, each ✅ Shipped through the full gate on 2027-01-01 (tag, release, green public CI on the tagged commit, `SHA256SUMS`; release links in the README ecosystem map):

- [x] ✅ [`bloodstack-rpc`](https://github.com/0xLulzSec/bloodstack-rpc) — typed server functions: procedure registry with input/output schemas, runtime validation, auth requirements, and generated typed client stubs from the same registry
- [x] ✅ [`bloodstack-otel`](https://github.com/0xLulzSec/bloodstack-otel) — observability: traces/spans, metrics, and structured logs with export payload builders and context propagation; deterministic, caller-supplied time and transport
- [x] ✅ [`bloodstack-realtime`](https://github.com/0xLulzSec/bloodstack-realtime) — realtime rooms, presence, and pub/sub core with heartbeat, bounded per-connection outboxes, backpressure policies, and a frame codec; transport-agnostic
- [x] ✅ [`bloodstack-ai`](https://github.com/0xLulzSec/bloodstack-ai) — AI layer: tool-protocol client core, schema validation and pinning, approval gate for tool calls, provider-agnostic chat types, and an eval harness
- [x] ✅ [`bloodstack-workflow`](https://github.com/0xLulzSec/bloodstack-workflow) — durable workflow engine: ordered steps, append-only event log with replay, exponential-backoff retries, saga compensation, timers, and signals
- [x] ✅ [`bloodstack-dbtools`](https://github.com/0xLulzSec/bloodstack-dbtools) — database snapshot, branch, and backup tooling: file-copy branching with manifests, checksum-verified backup/restore, migration ledger with drift detection, schema-dump diff
- [x] ✅ [`bloodstack-deploy`](https://github.com/0xLulzSec/bloodstack-deploy) — preview deploy tooling: preview environment naming, container image-config generation, healthchecks, rollback plans, and deploy manifest validation
- [x] ✅ [`bloodstack-release`](https://github.com/0xLulzSec/bloodstack-release) — release and supply-chain tooling: checksum manifests, software bills of materials, provenance attestations, and semantic-version / changelog tooling

---

## Wave 3 — shipped packages ✅

Eighteen further packages, each ✅ Shipped through the full gate on 2027-01-01 (tag, release, green public CI on the tagged commit, `SHA256SUMS`; release links in the README ecosystem map):

- [x] ✅ [`bloodstack-authz`](https://github.com/0xLulzSec/bloodstack-authz) — authorization policy engine: RBAC + ABAC, deny-overrides, obligations, explain traces
- [x] ✅ [`bloodstack-crdt`](https://github.com/0xLulzSec/bloodstack-crdt) — conflict-free replicated data types: counters, LWW register, OR-set, RGA text
- [x] ✅ [`bloodstack-edge`](https://github.com/0xLulzSec/bloodstack-edge) — edge isolates: per-request contexts, capability grants, resource budgets
- [x] ✅ [`bloodstack-genui`](https://github.com/0xLulzSec/bloodstack-genui) — declarative generative-UI spec, allowlist validation, safe HTML rendering
- [x] ✅ [`bloodstack-graphql`](https://github.com/0xLulzSec/bloodstack-graphql) — GraphQL parser, SDL schema, validation, execution, introspection, depth/complexity limits
- [x] ✅ [`bloodstack-grpc`](https://github.com/0xLulzSec/bloodstack-grpc) — Protocol Buffers wire format, `.proto` parsing, gRPC framing/status/metadata codecs, not a network client/server
- [x] ✅ [`bloodstack-image`](https://github.com/0xLulzSec/bloodstack-image) — image processing on one RGBA core: PNG/BMP/PPM, resize, blur, grayscale
- [x] ✅ [`bloodstack-lint`](https://github.com/0xLulzSec/bloodstack-lint) — linter and formatter for Blood source
- [x] ✅ [`bloodstack-payments`](https://github.com/0xLulzSec/bloodstack-payments) — provider-agnostic payment core: money, checkout lifecycle, webhook verification, idempotency, refund ledger
- [x] ✅ [`bloodstack-pdf`](https://github.com/0xLulzSec/bloodstack-pdf) — PDF writer and basic parser, core fonts, JPEG embed
- [x] ✅ [`bloodstack-search`](https://github.com/0xLulzSec/bloodstack-search) — full-text search: inverted index, BM25 ranking, prefix/fuzzy, facets
- [x] ✅ [`bloodstack-ssh`](https://github.com/0xLulzSec/bloodstack-ssh) — SSH protocol building blocks: wire codecs, KEX negotiation, known_hosts verdicts, fingerprints
- [x] ✅ [`bloodstack-sso`](https://github.com/0xLulzSec/bloodstack-sso) — SCIM 2.0 provisioning + SAML 2.0 Web Browser SSO messages, fail-closed response checks (verification always errors; responses cannot be accepted)
- [x] ✅ [`bloodstack-storage`](https://github.com/0xLulzSec/bloodstack-storage) — object storage: SigV4 signing, presigned URLs, signed request builders, traversal-safe local driver; caller owns HTTP transport
- [x] ✅ [`bloodstack-sync`](https://github.com/0xLulzSec/bloodstack-sync) — local-first sync engine: op-log, vector/Lamport clocks, LWW + tombstones, offline outbox
- [x] ✅ [`bloodstack-test`](https://github.com/0xLulzSec/bloodstack-test) — testing framework: assertions, mocks/spies, snapshots, property tests with shrinking
- [x] ✅ [`bloodstack-wasm`](https://github.com/0xLulzSec/bloodstack-wasm) — capability-based sandbox policy for WebAssembly guests, deny-wins, audit
- [x] ✅ [`create-bloodstack`](https://github.com/0xLulzSec/create-bloodstack) — project scaffolding CLI: minimal/api/full templates, traversal guard, dry-run — not in the private run

---

## Most-advanced target — feature matrix

Scoped from a December 2026 survey of modern stack categories (full-stack
frameworks, edge/serverless, databases, auth, durable workflows, realtime,
AI integration, observability, registries, local-first sync, deployment).
The frontier is a composition, not a single product. Bloodstack's target is
to cover every row below in pure Blood, in one binary, with honest status.

| Capability | Table stakes | Most-advanced differentiator | Bloodstack status |
|---|---|---|---|
| Rendering | SSR + SSG + CSR per route, streaming | Islands / partial hydration, resumability, HTML-over-wire mode, compiler auto-memoization | ✅ Generic full-stack/SSG layers carry SSR/SSG + islands (identity/gate evidence not recorded here, so no Published/Shipped claim for those layers); `bloodstack-template` is ✅ Shipped; `bloodstack-genui` is ✅ Shipped; per-route modes, streaming, resumability planned |
| API / types | Typed RPC / server functions + runtime validation, OpenAPI export | End-to-end types database → UI, generated clients, contract tests | 🔨 Generic framework layer carries typed API + OpenAPI (identity/gate evidence not recorded here, no Published/Shipped claim); `bloodstack-rpc` (typed server functions, generated client stubs) and `bloodstack-graphql` are ✅ Shipped, both maintainer local run failure to chase (recorded in docs/CI-EVIDENCE.md, not public CI evidence) |
| Data | Relational database, migrations, pooling, backups / PITR | Branching / preview databases, row-level tenant isolation, logical-replication sync, vector search | ✅ `bloodstack-orm` (SQLite + migrations) is ✅ Shipped; `bloodstack-dbtools` (snapshot/branch/backup) is ✅ Shipped, both maintainer local run failure to chase (recorded in docs/CI-EVIDENCE.md, not public CI evidence); Postgres backend planned; `bloodstack-sync` (local-first sync) is ✅ Shipped |
| Auth | OAuth / OIDC, magic link, MFA, sessions | Passkey-first, organizations / RBAC / ABAC, SAML / SCIM, audit logs, ASVS L2 | ✅ `bloodstack-auth` (OAuth2 + PKCE, OIDC, sessions, CSRF, passkeys, SAML messages — public responses not accepted) is ✅ Shipped; `bloodstack-authz` (RBAC/ABAC) and `bloodstack-sso` (SCIM/SAML messages — public responses not accepted) are ✅ Shipped; magic link, organizations, audit logs planned;  |
| Async | Queue, cron, retries, dead-letter | Durable execution, sagas, human-in-the-loop waits, workflow versioning / replay UI | 🔨 `bloodstack-queue` (persistent queue; 0.3.0 public, blocking AMQP/Kafka clients local 0.4.0 only) is ✅ Shipped; `bloodstack-workflow` (durable workflow engine: event log, replay, saga compensation, timers, signals) is ✅ Shipped |
| Realtime | WebSockets / SSE, presence | Rooms / CRDT collaboration, local-first offline writes, stateful edge objects | 🔨 Generic framework layer carries channels/LiveView (identity/gate evidence not recorded here, no Published/Shipped claim); `bloodstack-realtime` (rooms/presence/pub-sub core), `bloodstack-crdt` and `bloodstack-sync` are ✅ Shipped |
| AI | Streaming chat, tool calling, structured output | Tool-protocol client + server, agent loop with approval, evals, model gateway, generative UI | ✅ `bloodstack-ai` (tool-protocol client core, schema pinning, tool-call approval gate, chat types, eval harness) and `bloodstack-genui` are ✅ Shipped; streaming, gateway planned |
| Edge / deploy | Preview deploys, CDN, TLS, rollback | Isolate + container hybrid, multi-region, self-host parity, GitOps | 🔨 Generic framework layer carries single-binary + container deploy (identity/gate evidence not recorded here, no Published/Shipped claim); `bloodstack-deploy` (preview deploy tooling: naming, image config, healthchecks, rollback plans) and `bloodstack-edge` (edge isolates) are ✅ Shipped |
| Observability | Traces / logs / metrics, error tracking | SLOs, real-user monitoring, LLM evals / cost, audit trail | ✅ `bloodstack-otel` (traces/spans, metrics, structured logs, export payload builders) is ✅ Shipped; error tracking, SLOs planned |
| Security / supply chain | Strong password hashing, CSP, rate limits, dependency audit | Provenance / trusted publishing, SBOM, sandboxing, ASVS attestation | 🔨 `blood-security` (Argon2id by default, v0.4.0) is ✅ Shipped; `bloodstack-release` (provenance/checksum/SBOM tooling) is ✅ Shipped; generic crypto-tooling layer carries no Published/Shipped claim here |
| Developer experience | Hot reload, lint / format, test runner, docs | One-command dev (database + queue + mail seeded), agent-friendly docs, codemods, latency simulator | ✅ `bloodstack-test`, `bloodstack-lint` and `create-bloodstack` are ✅ Shipped (lint maintainer local run failure to chase (recorded in docs/CI-EVIDENCE.md, not public CI evidence)); documentation standards live in this umbrella repository; one-command dev planned |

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
moves to ✅ Shipped only through the full gate in [docs/RELEASE-GATE.md](docs/RELEASE-GATE.md) (evidence in [docs/CI-EVIDENCE.md](docs/CI-EVIDENCE.md)):
public CI green on the tagged commit, tag, release, and `SHA256SUMS`,
with tests, documentation, and a stated toolchain version.

---

## Principles

1. **Pure Blood first.** FFI bridges are pinned, documented, isolated, and replaceable — never silent.
2. **Honest status.** Shipped (gated), Published (pre-release, gate pending), in progress, planned, experimental — labeled, with the tested toolchain version on every release.
3. **Tests required.** No passing `blood test` suite, no release.
4. **Reproducible benchmarks.** Methodology, hardware, wins and losses.
5. **Safe by default.** Capability grants, safe defaults, audit honesty, responsible disclosure.
6. **One standard.** MIT, semantic versioning, changelogs, public listings — no exceptions.

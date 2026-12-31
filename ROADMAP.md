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
| ✅ Shipped | Released, tested against a stated Blood version, documented |
| 🔨 In progress | Being built now; usable parts marked experimental |
| 🗓️ Planned | Scoped, phased, not started |
| ⚠️ Experimental | Works, but may change without notice |

Each phase ends with **exit criteria**: the verifiable conditions that must hold before the phase is called done. Phases are order, not walls — a contribution that ships a later-phase package early is welcome.

Planned packages were scoped against the official `anomalyco/blood` repository tree in December 2026.

---

## Phase 0 — Umbrella foundation ✅

Establish Bloodstack as the named, trusted home of the application layer.

- [x] Umbrella repository: vision, mission, ecosystem map, standards, contribution guide
- [x] Logo and visual identity
- [x] Package inventory scoped against the official Blood repository tree
- [ ] Submit Bloodstack to awesome-blood / HOL Blood Registry
- [ ] Sponsor links live in umbrella and package repositories

**Exit criteria:** a newcomer can land on this repository and answer, in one page: what Bloodstack is, what is shipped versus planned, what standard every package meets, and how to contribute or sponsor.

## Phase 1 — Core packages 🔨

The web-application core every product needs, in production shape.

- [x] ✅ Full-stack framework layer — file routing, SSR/SSG, typed API + OpenAPI, SQLite/Postgres, auth/CSRF/rate-limit, persistent queues, channels/LiveView, HTTP/2 + in-binary TLS 1.3
- [x] ✅ Static site generation layer
- [x] ✅ Crypto tooling layer (audit status stated honestly; see Security in README)
- [x] ✅ Template engine — autoescape, filters, loops, inheritance, includes; test suite in-repo
- [x] ✅ CSRF + session auth as a standalone package — [`bloodstack-auth`](https://github.com/0xLulzSec/bloodstack-auth): signed session cookies, synchronizer + double-submit CSRF, Origin / Fetch Metadata checks
- [x] ✅ OAuth2 / OIDC — [`bloodstack-auth`](https://github.com/0xLulzSec/bloodstack-auth): authorization code + PKCE (S256), OIDC discovery, ID-token verification (HS256 / EdDSA)
- [ ] 🗓️ SAML
- [ ] 🗓️ GraphQL server + client
- [x] ✅ ORM — [`bloodstack-orm`](https://github.com/0xLulzSec/bloodstack-orm): SQLite query builder + model layer, schema builder, migrations, relations, transactions; values always bound parameters, never interpolated
- [ ] 🗓️ ORM backends beyond SQLite (`pg` / Postgres)
- [x] ✅ Security layer — [`blood-security`](https://github.com/0xLulzSec/blood-security): scrypt / PBKDF2 password hashing, SHA-256 / HMAC, CSRF, signed sessions, rate limiting, security headers, input validation + output encoding
- [ ] 🗓️ Coordinated releases: semver + changelog + tested-toolchain note + checksums for every package

**Exit criteria:** every Phase 1 package installs from a documented source, passes its `blood test` suite on the stated toolchain, ships a changelog, and is publicly listed. A new web product can be built end-to-end in Blood without leaving the ecosystem.

## Phase 2 — Media + AI 🗓️

The modern media stack and the AI runtime, native to Blood.

- [x] ✅ Audio layer — music composition on Blood's synth/DSP basics
- [x] ✅ API tooling layer — REST API pattern (Swagger/OpenAPI, Docker/PaaS)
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

- [x] ✅ Email: SMTP send — [`bloodstack-mail`](https://github.com/0xLulzSec/bloodstack-mail): text + HTML mail, MIME attachments, STARTTLS / implicit TLS, AUTH PLAIN / LOGIN
- [ ] 🗓️ Email: IMAP read
- [x] ✅ Queues: persistent job queue — [`bloodstack-queue`](https://github.com/0xLulzSec/bloodstack-queue): WAL persistence, lease / ack, exponential-backoff retry, dead-lettering, delayed jobs, worker loop
- [ ] 🗓️ Queues: Kafka / AMQP clients
- [ ] 🗓️ MySQL / MongoDB / Elasticsearch clients
- [ ] 🗓️ Payments (Stripe-class)
- [x] ✅ i18n / locale — [`bloodstack-i18n`](https://github.com/0xLulzSec/bloodstack-i18n): JSON catalogs, fallback chain, plural rules, interpolation, number / date / time / currency formatting (`id-ID`, `en-US`, generic rules for other locales)
- [ ] 🗓️ gettext catalogs
- [ ] 🗓️ SSH / FTP / LDAP / WebRTC
- [ ] 🗓️ Bluetooth / USB / serial
- [ ] 🗓️ DOCX / XLSX / PPTX read + write
- [ ] 🗓️ Full PDF rendering

**Exit criteria:** a typical SaaS checklist — send email, take payment, queue jobs, localize UI, export documents — is covered by Bloodstack packages with integration tests against real services, and credentials handled only through declared capabilities.

## Phase 4 — Developer tools + registry 🗓️

Make Blood pleasant to develop in, and Bloodstack packages trivial to publish, verify, and discover.

- [ ] 🗓️ Browser automation (CDP / Playwright-class)
- [ ] 🗓️ Debugger (DAP; LSP exists upstream)
- [ ] 🗓️ VS Code extension
- [ ] 🗓️ Disassembler / decompiler frontend on upstream `binfmt`
- [ ] 🗓️ Game engine / ECS / physics
- [ ] 🗓️ Registry publishing flow for community packages, with signed releases and checksums
- [ ] 🗓️ Package discovery portal
- [ ] 🗓️ Prebuilt multi-platform binaries for Bloodstack packages

**Exit criteria:** a contributor can publish a package, a user can verify its signature and checksum, install it with declared capabilities, and debug it in their editor — without leaving Blood tooling.

---

## Principles

1. **Pure Blood first.** FFI bridges are pinned, documented, isolated, and replaceable — never silent.
2. **Honest status.** Shipped, in progress, planned, experimental — labeled, with the tested toolchain version on every release.
3. **Tests required.** No passing `blood test` suite, no release.
4. **Reproducible benchmarks.** Methodology, hardware, wins and losses.
5. **Safe by default.** Capability grants, safe defaults, audit honesty, responsible disclosure.
6. **One standard.** MIT, semantic versioning, changelogs, public listings — no exceptions.

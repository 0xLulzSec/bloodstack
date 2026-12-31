# Bloodstack Roadmap

## Vision

**A complete application layer for Blood Lang** — so that anyone who chooses Blood can build, ship, and run a real product with it: a web application, a media pipeline, an AI feature, a business integration, a developer tool — without leaving the language, without stitching together foreign runtimes, and without waiting for upstream to grow every layer itself.

## Mission

1. **Build the missing application layer in pure Blood** — frameworks, media, AI, integrations, tools, registry — as focused, independently released packages; FFI only as a pinned, documented, replaceable bridge.
2. **Ship production-shaped software, not demos** — single-binary deploy, documentation, tests, benchmarks with methodology, honest status including losses.
3. **Set the standard for the Blood ecosystem** — MIT, semver, changelogs stating the tested Blood toolchain version, awesome-blood listing for every project.
4. **Grow the community that maintains it** — open contributors, open sponsors, public roadmap, coordinated releases.

The gaps below were verified against the official `anomalyco/blood` repository tree in December 2026 (zero hits for each item). The roadmap is phased: each phase builds on the previous one, and items move from **Planned** to **In progress** to **Shipped** as projects land.

---

## Phase 0 — Umbrella foundation ✅

Establish Bloodstack as the named home of the application layer.

- [x] Umbrella repository: ecosystem map, vision & mission, standards, contribution guide
- [x] Ecosystem projects identified and mapped: Vena, astro-blood, Blood Symphony, vena-crypto, hentadidb-api, nartodrama-api
- [x] Verified gap inventory against the official Blood repository tree
- [ ] Logo and visual identity
- [ ] Submit Bloodstack and each project to awesome-blood / HOL Blood Registry
- [ ] Sponsor links live in umbrella and project repositories

## Phase 1 — Core packages

Extract and harden the web-application core that every product needs, starting from what Vena already proves in production shape.

- [x] **Full-stack web framework** — Vena: file routing, SSR/SSG, typed API + OpenAPI, SQLite/Postgres, auth/CSRF/rate-limit, persistent queues, channels/LiveView, HTTP/2 + in-binary TLS 1.3
- [x] **Static site generation** — astro-blood
- [x] **Applied crypto tooling** — vena-crypto
- [ ] Template engine (Jinja/Mustache-class), standalone
- [ ] CSRF + session auth as a standalone package (extracted from Vena)
- [ ] OAuth2 / OIDC / SAML
- [ ] GraphQL server + client
- [ ] ORM on top of `sql` / `pg` / `bsqlite`
- [ ] Coordinated releases: semver + changelog + tested-toolchain note for every project

## Phase 2 — Media + AI

The modern media stack and the AI runtime Blood does not ship yet.

- [x] **Music composition** — Blood Symphony on top of `pkg/audio`
- [x] **Scraper REST APIs** — hentadidb-api, nartodrama-api (httpcloak FFI, Swagger/OpenAPI, Docker/PaaS)
- [ ] AVIF / HEIC decode + encode
- [ ] MP3 / Opus / Vorbis / AAC / OGG codecs
- [ ] MIDI read/write + playback
- [ ] MP4 / H.264 / WebM / MKV mux-demux
- [ ] Camera / microphone capture
- [ ] ASR (Whisper-class speech recognition)
- [ ] TTS (text-to-speech)
- [ ] ONNX runtime bindings
- [ ] Inference engine (upstream `gguf` is header parsing only)
- [ ] Training utilities

## Phase 3 — Business integrations

The integrations real products bill, notify, and localize with.

- [ ] Email: SMTP send + IMAP read
- [ ] Queues: Kafka / AMQP clients
- [ ] MySQL / MongoDB / Elasticsearch clients
- [ ] Payments (Stripe-class)
- [ ] i18n / locale / gettext
- [ ] SSH / FTP / LDAP / WebRTC
- [ ] Bluetooth / USB / serial
- [ ] DOCX / XLSX / PPTX read + write
- [ ] Full PDF rendering

## Phase 4 — Developer tools + registry

Make Blood pleasant to develop in, and Bloodstack packages trivial to publish and discover.

- [ ] Browser automation (CDP / Playwright-class) — reverse-engineering and scraping toolkit
- [ ] Debugger (DAP) — LSP exists upstream, DAP does not
- [ ] VS Code extension
- [ ] Disassembler / decompiler frontend (Capstone FFI) on top of upstream `binfmt`
- [ ] Game engine / ECS / physics
- [ ] Registry publishing flow for community packages (today: thorn-packages, bloodbank, blood.supply)
- [ ] Package marketplace / discovery portal
- [ ] Prebuilt multi-platform binaries for Bloodstack projects

---

## Principles

1. Pure Blood first; FFI bridges are pinned, documented, and replaceable.
2. Every release states the tested Blood toolchain version.
3. Benchmarks publish methodology and losses, not only wins.
4. MIT, semver, docs, tests, awesome-blood listing — no exceptions.
5. Phases are order, not walls: a contribution that fills a later-phase gap early is welcome.

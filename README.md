# Bloodstack

> **The application layer for Blood Lang.**

Bloodstack is an open-source ecosystem of production-shaped libraries, frameworks, and tools built on top of [Blood](https://github.com/anomalyco/blood) — Anomaly's pre-alpha systems language that compiles to native code and WebAssembly.

Blood ships a remarkably complete foundation: 95 first-party packages covering HTTP, SQL, native UI, image and audio basics, PDF, gRPC, and more. What it does not ship yet is the **application layer** — the frameworks, integrations, and media/AI tooling you need to build and run real products. That is the layer Bloodstack builds, in pure Blood wherever possible, with FFI only where no pure implementation exists yet.

<!-- Logo: a stacked droplet / layered stack mark in deep red on dark. Final artwork TBD; contributions welcome. -->

## Vision

**A complete application layer for Blood Lang** — so that anyone who chooses Blood can build, ship, and run a real product with it: a web application, a media pipeline, an AI feature, a business integration, a developer tool — without leaving the language, without stitching together foreign runtimes, and without waiting for upstream to grow every layer itself.

Blood's foundation is already remarkably complete for a pre-alpha language. Our vision is that the layer above it — frameworks, media, AI, integrations, tools, and registry — becomes just as complete, just as native, and just as honest about its status. One language, one binary, every layer.

## Mission

1. **Build the missing application layer in pure Blood.** Frameworks, template/session/auth, media codecs, ASR/TTS and inference, email/queues/payments/i18n, office documents, browser automation, debugger, and registry publishing — each as a focused, independently released package. FFI only as a pinned, documented, replaceable bridge where no pure implementation exists yet.
2. **Ship production-shaped software, not demos.** Every project is deployable as a single native binary (or WASM), documented, tested, benchmarked with methodology, and honest about what is proven versus experimental — including the metrics we lose.
3. **Set the standard for the Blood ecosystem.** MIT license, semantic versioning, changelogs that state the tested Blood toolchain version, and an awesome-blood listing for every project — so Bloodstack quality is predictable before you read a line of code.
4. **Grow the community that maintains it.** Open contributors, open sponsors, public roadmap, and coordinated releases — because an ecosystem layer is only as durable as the people who keep it current while Blood itself moves fast.

The phased plan for getting there lives in [ROADMAP.md](ROADMAP.md).

## Why Bloodstack

- **Pure Blood first.** Every project starts as native Blood code. FFI is a bridge, not a crutch — and each bridge is documented, pinned, and replaceable.
- **One binary, everywhere.** Bloodstack projects compile to a single native binary (or WASM) with no runtime to install. Deploy to a VPS, a container, or a PaaS with one file.
- **Honest status.** Blood is pre-alpha and breaks compatibility freely before 1.0. Every Bloodstack release states the exact Blood version it was built and tested against, and what is proven versus experimental.
- **Standards over sprawl.** MIT license, semantic versioning, documentation, tests, and an [awesome-blood](https://github.com/hashgraph-online/awesome-blood) listing for every project.

## Ecosystem map

| Project | What it is | Fills which gap |
|---|---|---|
| **Vena** | Full-stack web framework in pure Blood, in the spirit of Next.js: file routing + codegen, SSR/SSG, typed API routes with OpenAPI, SQLite/Postgres, auth + CSRF + rate limiting, persistent queues, channels/LiveView/cluster, HTTP/2 with in-binary TLS 1.3, JS/TS client and framework adapters | Full-stack framework, template/session/CSRF layer |
| **astro-blood** | Astro rewritten in pure Blood: content-focused static site generation with components and islands | Static site generation |
| **Blood Symphony** | Music composition and orchestration on top of Blood's `pkg/audio` synth/DSP basics: scores, instruments, rendering | DAW/sequencer/composition layer |
| **vena-crypto** | Practical crypto tooling for the Vena ecosystem (standard AES-256-GCM plus a Blood-only format), served by the Vena binary itself | Applied crypto tooling |
| **hentadidb-api** | Live scraper REST API in Blood with httpcloak FFI, Swagger docs, OpenAPI 3.1, Docker/PaaS deploy | Anti-bot HTTP client, scraper API pattern |
| **nartodrama-api** | Live scraper REST API in Blood for a drama streaming catalog: listing, search, genres, detail/watch, upstream-block detection with partial fallback | Scraper API pattern, resilient upstream handling |

Each project lives in its own repository and releases independently. This repository is the umbrella: ecosystem map, roadmap, standards, and contribution guide.

## Roadmap: the verified gaps

The following gaps were verified against the official `anomalyco/blood` repository tree (December 2026) — zero hits for each. Bloodstack's roadmap targets them in application-layer order. See [ROADMAP.md](ROADMAP.md) for detail and status.

- **Media** — AVIF/HEIC, MP3/Opus/Vorbis/AAC/OGG, MIDI, MP4/H.264/WebM/MKV, camera/microphone capture
- **AI/ML** — ASR (Whisper-class), TTS, ONNX runtime bindings, a real inference engine (upstream `gguf` is a header parser only), training utilities
- **Web application** — template engine, CSRF, session auth, OAuth2/OIDC/SAML, GraphQL, ORM
- **Integrations** — email (SMTP/IMAP), queues (Kafka/AMQP), MySQL/MongoDB/Elasticsearch clients, payments, i18n/locale, SSH/FTP/LDAP/WebRTC, Bluetooth/USB/serial
- **Documents** — DOCX/XLSX/PPTX read/write, full PDF rendering
- **Developer tools** — browser automation (CDP/Playwright-class), debugger (DAP), VS Code extension, disassembler/decompiler frontend, game engine/ECS/physics
- **Ecosystem** — public registry publishing (`blood pkg` currently covers first-party + git/path sources; community registries such as thorn-packages, bloodbank, and blood.supply fill this today), marketplace

## Standards

Every Bloodstack project commits to:

1. **MIT license**, open contributors, open sponsors.
2. **Semantic versioning** with a changelog per release; the tested Blood toolchain version is stated in every release note.
3. **Documentation** — README with install, quickstart, and honest limitations; API docs generated where the project exposes an API (OpenAPI for HTTP services).
4. **Tests** — `blood test` suite in-repo; benchmarks published with methodology when performance is claimed, including the metrics we lose.
5. **awesome-blood listing** — each project is submitted to the curated list and scanned by the HOL Blood Registry.
6. **No silent substitution** — if a project uses FFI or an external service, it says so up front, with the pinned version.

## Getting started

Install Blood first:

```bash
curl -fsSL https://blood-lang.org/install.sh | sh
blood new hello && cd hello
blood test
blood run
```

Then pick a Bloodstack project from the ecosystem map above and follow its README. Vena is the recommended entry point for web applications.

> **Pre-alpha warning:** Blood itself is early pre-alpha, will change a lot, and offers no backward compatibility before 1.0. Its cryptography and TLS are unaudited upstream. Bloodstack inherits those caveats — evaluate accordingly, pin your toolchain, and read each project's stated limitations.

## Contributing

Contributions are welcome across all Bloodstack projects — code, documentation, benchmarks, and new packages that fill a roadmap gap. See [CONTRIBUTING.md](CONTRIBUTING.md) for the workflow and standards.

## Sponsors

Bloodstack is independently maintained and open to sponsors. Sponsorship funds toolchain tracking (Blood moves fast), benchmark infrastructure, and documentation. Sponsor links will be listed here and in each project repository.

## License

MIT. See [LICENSE](LICENSE).

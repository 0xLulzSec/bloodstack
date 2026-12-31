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

[Blood](https://github.com/anomalyco/blood) is Anomaly's systems language: native code and WebAssembly from one codebase, with a remarkably complete first-party foundation — HTTP, SQL, native UI, image and audio basics, PDF, gRPC, and more across 95 first-party packages.

Bloodstack builds the layer above that foundation: the frameworks, integrations, media and AI tooling, and developer tools that real products need — written in pure Blood wherever possible, shipped as focused, independently released packages, and held to one public standard of quality and honesty.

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
layer, with nothing left to stitch together.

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

Blood is early pre-alpha: it changes a lot and offers no backward compatibility before 1.0. Bloodstack inherits that reality, and labels everything accordingly:

| Label | Meaning |
|---|---|
| ✅ **Shipped** | Released, tested against a stated Blood version, documented |
| 🔨 **In progress** | Being built now; usable parts are marked experimental |
| 🗓️ **Planned** | On the roadmap with a phase and exit criteria; not started |
| ⚠️ **Experimental** | Works, but API or behavior may change without notice |

No label, no claim. If a package says it is fast, the benchmark and its methodology are in the repository. If it depends on FFI or an external service, that is stated up front with the pinned version.

## Ecosystem map

| Layer | Status | What it covers |
|---|---|---|
| Full-stack framework | ✅ Shipped | File routing + codegen, SSR/SSG, typed API routes with OpenAPI, SQLite/Postgres, auth + CSRF + rate limiting, persistent queues, channels/LiveView/cluster, HTTP/2 with in-binary TLS 1.3, JS/TS client |
| Static site generation | ✅ Shipped | Content-focused SSG with components and islands |
| Template engine | ✅ Shipped | Templates with autoescape, filters, loops, inheritance, includes |
| Audio | ✅ Shipped | Music composition and orchestration on Blood's synth/DSP basics |
| Crypto tooling | ✅ Shipped | Applied crypto utilities; see Security below for audit status |
| API tooling | ✅ Shipped | Live REST API pattern: Swagger docs, OpenAPI 3.1, Docker/PaaS deploy |
| [`bloodstack-rpc`](https://github.com/0xLulzSec/bloodstack-rpc) | ✅ Shipped ([`8248221`](https://github.com/0xLulzSec/bloodstack-rpc/commit/8248221)) | Typed server functions: procedure registry with input/output schemas, runtime validation, auth requirements, and generated typed client stubs from the same registry |
| [`bloodstack-otel`](https://github.com/0xLulzSec/bloodstack-otel) | ✅ Shipped ([`c0f3f5c`](https://github.com/0xLulzSec/bloodstack-otel/commit/c0f3f5c)) | Observability: traces/spans, metrics, and structured logs with export payload builders and context propagation; deterministic, caller-supplied time and transport |
| [`bloodstack-realtime`](https://github.com/0xLulzSec/bloodstack-realtime) | ✅ Shipped ([`a2b18a2`](https://github.com/0xLulzSec/bloodstack-realtime/commit/a2b18a2)) | Realtime rooms, presence, and pub/sub core with heartbeat, bounded per-connection outboxes, backpressure policies, and a frame codec; transport-agnostic |
| [`bloodstack-ai`](https://github.com/0xLulzSec/bloodstack-ai) | ✅ Shipped ([`f35ef6e`](https://github.com/0xLulzSec/bloodstack-ai/commit/f35ef6e)) | AI layer: tool-protocol client core, schema validation and pinning, approval gate for tool calls, provider-agnostic chat types, and an eval harness |
| [`bloodstack-workflow`](https://github.com/0xLulzSec/bloodstack-workflow) | ✅ Shipped ([`2447883`](https://github.com/0xLulzSec/bloodstack-workflow/commit/2447883)) | Durable workflow engine: ordered steps, append-only event log with replay, exponential-backoff retries, saga compensation, timers, and signals |
| [`bloodstack-dbtools`](https://github.com/0xLulzSec/bloodstack-dbtools) | ✅ Shipped ([`d1ae202`](https://github.com/0xLulzSec/bloodstack-dbtools/commit/d1ae202)) | Database snapshot, branch, and backup tooling: file-copy branching with manifests, checksum-verified backup/restore, migration ledger with drift detection, schema-dump diff |
| [`bloodstack-deploy`](https://github.com/0xLulzSec/bloodstack-deploy) | ✅ Shipped ([`0e18975`](https://github.com/0xLulzSec/bloodstack-deploy/commit/0e18975)) | Preview deploy tooling: preview environment naming, container image-config generation, healthchecks, rollback plans, and deploy manifest validation |
| [`bloodstack-release`](https://github.com/0xLulzSec/bloodstack-release) | ✅ Shipped ([`4eeec86`](https://github.com/0xLulzSec/bloodstack-release/commit/4eeec86)) | Release and supply-chain tooling: checksum manifests, software bills of materials, provenance attestations, and semantic-version / changelog tooling |
| Media codecs | 🗓️ Planned | AVIF/HEIC, MP3/Opus/AAC, MIDI, MP4/WebM |
| AI runtime | 🗓️ Planned | Speech recognition, text-to-speech, inference engine |
| Business integrations | 🗓️ Planned | Email, queues, payments, i18n, office documents |
| Developer tools | 🗓️ Planned | Browser automation, debugger, editor support |
| Registry publishing | 🗓️ Planned | Public publish flow for community packages |

Detail, ordering, and exit criteria: [ROADMAP.md](ROADMAP.md).

## Why trust Bloodstack

- **Tests are required, not aspirational.** Every package ships a `blood test` suite in-repo; a release without passing tests does not happen.
- **Versions mean something.** Semantic versioning, a changelog per release, and the exact Blood toolchain version each release was built and tested against — critical while Blood is pre-alpha.
- **Benchmarks are reproducible.** Performance claims publish methodology, hardware, and the metrics we lose, not only the wins.
- **Listings are public.** Packages are submitted to [awesome-blood](https://github.com/hashgraph-online/awesome-blood) and scanned by the HOL Blood Registry, so status is visible outside our own repositories.
- **No silent substitution.** Pure Blood first. Every FFI bridge or external service is named, pinned to an exact version, and designed to be replaceable.

## Security

Safety is a design constraint, not a footnote:

- **Capability grants.** Packages declare the capabilities they need (network, filesystem, FFI) through Blood's package capability system; nothing reaches for more than it declares.
- **No silent FFI.** Native bridges are documented, version-pinned, and isolated behind a Blood API, so a bridge can be audited or swapped without rewriting callers.
- **Audit honesty.** Blood's own cryptography and TLS are **unaudited upstream**, and Bloodstack says so wherever they are used. Standard algorithms only; no home-grown cryptography presented as safe.
- **Release integrity.** Releases publish checksums; signed releases are on the roadmap as the registry phase lands.
- **Responsible disclosure.** Found a vulnerability? Do not open a public issue. Report it privately under the [security policy](SECURITY.md), which states supported versions, the disclosure window, and the security standard every package meets. Reporters are credited and fixes publish with advisories and changelogs.
- **Safe defaults.** Autoescaping in templates, CSRF protection and rate limiting in the framework layer, secrets kept out of repositories and logs.

## Quickstart

Install Blood:

```bash
curl -fsSL https://blood-lang.org/install.sh | sh
blood new hello && cd hello
blood test
blood run
```

Then pick a layer from the ecosystem map and follow its package documentation. Pin your Blood toolchain version — pre-alpha means the ground moves, and every Bloodstack release tells you exactly which version it stands on.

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

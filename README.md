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
layer, with nothing left to stitch together. That sentence is the
target, not a measured result, and no stack-wide "fastest" claim is
made. Current measured evidence is narrower, and mixed: on one
stated template workload (466-byte base+page source, 50-user
context, 2,922-byte output; compile-once cached render; median of
seven interleaved rounds; Blood 0.0.28 vs Jinja2 3.1.6 on Python
3.13.5, second machine) the earlier template package measured about
1.9× faster cached and about 14× faster fresh — but a canonical
rerun against template 0.3.0 found cached rendering regressed to a
4.54× loss on that workload, so the cached win claim is withdrawn
for the current package (fresh parse+render still wins, about
1.7×). Pure-Blood SHA-256/PBKDF2 still loses to OpenSSL's SHA-NI
path at the measured large-input sizes, gap narrowed but
published. Detail and limits: [BENCHMARKS.md](BENCHMARKS.md).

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
| 🔨 **In progress** | Local only, or public with a red CI result to chase |
| 🗓️ **Planned** | On the roadmap with a phase and exit criteria; not started |
| ⚠️ **Experimental** | Works, but API or behavior may change without notice |

**As of 2026-12-31, no package meets the full shipped gate, so none is labeled Shipped.** Fifteen packages are Published (pre-release) and the rest are In progress. Three further repositories (`bloodstack-edge`, `bloodstack-sso`, `bloodstack-sync`) were created on 2026-12-31 but were still empty when checked, so they stay In progress until content lands. No package repository carries a public CI workflow, tag, release, or checksums manifest yet. A pinned-toolchain `ci.yml` (`blood check` + `blood test`, tag-only release-gate job) is prepared for each of the fifteen; landing workflow files through the automation connector was refused with 403 on 2026-12-31, so workflow landing, tag creation, and release publishing are owner actions with the exact pending tag list in [docs/RELEASE-GATE.md](docs/RELEASE-GATE.md), the canonical gate definition. A private CI run on 2026-12-31 (Blood 0.0.28, `blood check` + `blood test`, 32 local packages: 23 pass, 8 fail, 1 skipped) is recorded there in full, failures included — it is engineering evidence, not public CI evidence, and satisfies no gate item by itself.

No label, no claim. If a package says it is fast, the benchmark and its methodology are in the repository. If it depends on FFI or an external service, that is stated up front with the pinned version.

## Ecosystem map

Public packages (head = verified `main` commit on 2026-12-31; CI column = the private 2026-12-31 run above):

| Package | Status | Version | Head | Private CI | What it covers |
|---|---|---|---|---|---|
| [`blood-security`](https://github.com/0xLulzSec/blood-security) | 📦 Published (pre-release) | 0.3.0 | `774e05d` | not in run | scrypt/PBKDF2 hashing, SHA-256/HMAC, CSRF, signed sessions, rate limiting, security headers, validation/encoding |
| [`bloodstack-ai`](https://github.com/0xLulzSec/bloodstack-ai) | 📦 Published (pre-release) | 0.1.0 | `f35ef6e` | PASS, 27 | Tool-protocol client core, schema validation and pinning, approval gate for tool calls, provider-agnostic chat types, eval harness |
| [`bloodstack-auth`](https://github.com/0xLulzSec/bloodstack-auth) | 📦 Published (pre-release) | 0.3.0 | `1b768ed` | PASS, 40 | Signed session cookies, CSRF, Origin/Fetch-Metadata checks, OAuth2 + PKCE, OIDC, ID-token verification, passkeys, SAML messages |
| [`bloodstack-dbtools`](https://github.com/0xLulzSec/bloodstack-dbtools) | 📦 Published (pre-release) | 0.1.0 | `d1ae202` | **FAIL** | Database snapshot, branch, and backup tooling: manifests, checksum-verified backup/restore, migration ledger, schema-dump diff |
| [`bloodstack-deploy`](https://github.com/0xLulzSec/bloodstack-deploy) | 📦 Published (pre-release) | 0.1.0 | `0e18975` | PASS, 35 | Preview deploy tooling: preview environment naming, container image-config generation, healthchecks, rollback plans, manifest validation |
| [`bloodstack-i18n`](https://github.com/0xLulzSec/bloodstack-i18n) | 📦 Published (pre-release) | 0.2.0 | `f9129f5` | PASS, 33 | JSON + gettext catalogs, fallback chain, plural rules, interpolation, number/date/time/currency formatting |
| [`bloodstack-mail`](https://github.com/0xLulzSec/bloodstack-mail) | 📦 Published (pre-release) | 0.2.0 | `cc62a7f` | **FAIL** | SMTP send + IMAP read, MIME attachments, STARTTLS / implicit TLS, AUTH PLAIN/LOGIN |
| [`bloodstack-orm`](https://github.com/0xLulzSec/bloodstack-orm) | 📦 Published (pre-release) | 0.2.0 | `68b55f7` | **FAIL** (test) | SQLite query builder + model layer, schema builder, migrations, relations, transactions; bound parameters only |
| [`bloodstack-otel`](https://github.com/0xLulzSec/bloodstack-otel) | 📦 Published (pre-release) | 0.1.0 | `c0f3f5c` | PASS, 24 | Traces/spans, metrics, structured logs, export payload builders, context propagation |
| [`bloodstack-queue`](https://github.com/0xLulzSec/bloodstack-queue) | 📦 Published (pre-release) | 0.3.0 | `ac8ad66` | PASS, 30 | Persistent WAL job queue: lease/ack, backoff retry, dead-lettering, delayed jobs, worker loop, Kafka/AMQP wire codecs |
| [`bloodstack-realtime`](https://github.com/0xLulzSec/bloodstack-realtime) | 📦 Published (pre-release) | 0.1.0 | `a2b18a2` | PASS, 36 | Rooms, presence, pub/sub core, heartbeat, bounded outboxes, backpressure, frame codec; transport-agnostic |
| [`bloodstack-release`](https://github.com/0xLulzSec/bloodstack-release) | 📦 Published (pre-release) | 0.1.0 | `4eeec86` | PASS, 24 | Checksum manifests, software bills of materials, provenance attestations, semver/changelog tooling |
| [`bloodstack-rpc`](https://github.com/0xLulzSec/bloodstack-rpc) | 📦 Published (pre-release) | 0.1.0 | `8248221` | **FAIL** | Typed server functions: procedure registry, input/output schemas, runtime validation, auth requirements, generated client stubs |
| [`bloodstack-template`](https://github.com/0xLulzSec/bloodstack-template) | 📦 Published (pre-release) | 0.3.0 | `cdf8682` | PASS, 46 | Templates with autoescape, filters, loops, inheritance, includes |
| [`bloodstack-workflow`](https://github.com/0xLulzSec/bloodstack-workflow) | 📦 Published (pre-release) | 0.1.0 | `2447883` | PASS, 22 | Durable workflow engine: ordered steps, append-only event log with replay, backoff retries, saga compensation, timers, signals |

Generic layers (gate evidence not recorded in this table, so no Shipped label):

| Layer | Status | What it covers |
|---|---|---|
| Full-stack framework | 📦 Published (pre-release) | File routing + codegen, SSR/SSG, typed API routes with OpenAPI, SQLite/Postgres, auth + CSRF + rate limiting, persistent queues, channels/LiveView/cluster, HTTP/2 with in-binary TLS 1.3, JS/TS client |
| Static site generation | 📦 Published (pre-release) | Content-focused SSG with components and islands |
| Audio | 📦 Published (pre-release) | Music composition and orchestration on Blood's synth/DSP basics |
| Crypto tooling | 📦 Published (pre-release) | Applied crypto utilities; see Security below for audit status |
| API tooling | 📦 Published (pre-release) | Live REST API pattern: Swagger docs, OpenAPI 3.1, Docker/PaaS deploy |

Local only, not yet public — ⚠️ Experimental where the private run passed, 🔨 In progress where it failed or has not run (see [STATE.md](STATE.md) for the per-package label table):

| Package | Version | Private CI | Scope |
|---|---|---|---|
| `bloodstack-authz` | 0.1.0 | PASS, 21 | Authorization policy engine (RBAC/ABAC-class) |
| `bloodstack-crdt` | 0.1.0 | PASS, 27 | Conflict-free replicated data types |
| `bloodstack-edge` | 0.1.0 | PASS, 11 | Edge isolates: per-request contexts, capability grants, resource budgets |
| `bloodstack-genui` | 0.1.0 | PASS, 24 | Declarative generative-UI spec, allowlist validation, safe HTML rendering |
| `bloodstack-graphql` | 0.1.0 | **FAIL** | GraphQL query parser, schema definition, execution |
| `bloodstack-grpc` | 0.1.0 | PASS, 39 | Protocol Buffers wire format, `.proto` parsing, gRPC messages |
| `bloodstack-image` | 0.1.0 | PASS, 24 | Image processing on one RGBA core |
| `bloodstack-lint` | 0.1.0 | **FAIL** | Linter and formatter for Blood source |
| `bloodstack-payments` | 0.1.0 | PASS, 24 | Provider-agnostic payment core |
| `bloodstack-pdf` | 0.1.0 | PASS, 18 | PDF writer and basic parser |
| `bloodstack-reference-app` | 0.1.0 | not in run | Reference end-to-end application composed from the packages above |
| `bloodstack-search` | 0.1.0 | **FAIL** | Full-text search: inverted index, BM25 ranking |
| `bloodstack-ssh` | 0.1.0 | **FAIL** | SSH protocol building blocks |
| `bloodstack-sso` | 0.1.0 | PASS, 21 | SCIM 2.0 provisioning + SAML 2.0 Web Browser SSO messages |
| `bloodstack-storage` | 0.1.0 | PASS, 19 | Object storage |
| `bloodstack-sync` | 0.1.0 | PASS, 25 | Local-first sync engine |
| `bloodstack-test` | 0.1.0 | PASS, 33 | Testing framework |
| `bloodstack-wasm` | 0.1.0 | PASS, 20 | Capability-based sandbox policy for WebAssembly guests |
| `create-bloodstack` | 0.1.0 | not in run | Project scaffolding CLI |

Still planned: media codecs beyond image (MP3/Opus/AAC, MIDI, MP4/WebM), speech recognition, text-to-speech, inference engine, office documents, browser automation, debugger, registry publishing. Detail, ordering, and exit criteria: [ROADMAP.md](ROADMAP.md).

## Why trust Bloodstack

- **Tests are required, not aspirational.** Every package carries a `blood test` suite in-repo, and the shipped gate requires green public CI on the tagged commit — a private run, however green, does not count. Current results, failures included: [docs/CI-EVIDENCE.md](docs/CI-EVIDENCE.md).
- **Versions mean something.** Semantic versioning, a changelog per release, and the exact Blood toolchain version each release was built and tested against — critical while Blood is pre-alpha.
- **Benchmarks are reproducible.** Performance claims publish methodology, hardware, and the metrics we lose, not only the wins.
- **Listings are public.** Packages are submitted to [awesome-blood](https://github.com/hashgraph-online/awesome-blood) and scanned by the HOL Blood Registry, so status is visible outside our own repositories.
- **No silent substitution.** Pure Blood first. Every FFI bridge or external service is named, pinned to an exact version, and designed to be replaceable.

## Security

Safety is a design constraint, not a footnote:

- **Capability grants.** Packages declare the capabilities they need (network, filesystem, FFI) through Blood's package capability system; nothing reaches for more than it declares.
- **No silent FFI.** Native bridges are documented, version-pinned, and isolated behind a Blood API, so a bridge can be audited or swapped without rewriting callers.
- **Audit honesty.** Blood's own cryptography and TLS are **unaudited upstream**, and Bloodstack says so wherever they are used. Standard algorithms only; no home-grown cryptography presented as safe.
- **Release integrity.** The shipped gate requires a `SHA256SUMS` checksums manifest attached to the release and committed in the repository; no package has one yet, which is one reason none is labeled Shipped. Signed releases are on the roadmap as the registry phase lands.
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

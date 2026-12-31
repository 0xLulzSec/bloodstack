# Bloodstack Documentation

Bloodstack is the application layer for Blood Lang: focused packages,
tools, and standards for building real applications in Blood. One
language. One binary. Every layer.

This documentation covers Bloodstack itself — how to start, how each
Bloodstack package is used, how security is handled across the stack,
and how performance claims are measured and proven.

> **Pre-alpha warning:** Blood is early pre-alpha. It changes a lot
> before 1.0, offers no backward-compatibility guarantee, and its own
> cryptography and TLS are unaudited upstream. Bloodstack inherits
> those caveats. Pin exact versions, and read each package's stated
> limitations before relying on it.

## Start here

- [Getting started](getting-started.md) — install Blood, add a
  Bloodstack package, grant capabilities, run the tests, and render
  your first page.
- [Security guide](security.md) — safe defaults, capability grants,
  audit status stated plainly, and how to report a vulnerability.
- [Benchmark guide](benchmarks.md) — what Bloodstack measures, how a
  result earns the right to be claimed, and the current wins and
  losses with their evidence.

## Package guides

Each guide covers one package end to end: install, quick start, the
core API, worked examples, and honest limits.

| Package | Guide | Status | What it does |
|---|---|---|---|
| [`bloodstack-template`](https://github.com/0xLulzSec/bloodstack-template) | [Template guide](guides/template.md) | 📦 Published (pre-release) 0.3.0 public (0.4.0 local) | Jinja-class templates: autoescape, filters, loops, inheritance, includes |
| [`bloodstack-mail`](https://github.com/0xLulzSec/bloodstack-mail) | [Mail guide](guides/mail.md) | 📦 Published (pre-release) 0.2.0 | SMTP/IMAP client, MIME, attachments, STARTTLS / implicit TLS |
| [`bloodstack-orm`](https://github.com/0xLulzSec/bloodstack-orm) | [ORM guide](guides/orm.md) | 📦 Published (pre-release) 0.2.0 | SQLite query builder, models, relations, schema, migrations |
| [`bloodstack-auth`](https://github.com/0xLulzSec/bloodstack-auth) | [Auth guide](guides/auth.md) | 📦 Published (pre-release) 0.3.0 public (0.4.0 local) | OAuth2 + PKCE, OIDC, signed session cookies, CSRF defense |
| [`bloodstack-queue`](https://github.com/0xLulzSec/bloodstack-queue) | [Queue guide](guides/queue.md) | 📦 Published (pre-release) 0.3.0 public (0.4.0 local) | Persistent job queue: WAL, lease/ack, retry, dead-lettering; AMQP/Kafka codecs public, blocking clients local |
| [`bloodstack-i18n`](https://github.com/0xLulzSec/bloodstack-i18n) | [i18n guide](guides/i18n.md) | 📦 Published (pre-release) 0.2.0 | JSON + gettext catalogs, fallback chain, plurals, number/date/currency formatting |
| [`blood-security`](https://github.com/0xLulzSec/blood-security) | [Security package guide](guides/security.md) | 📦 Published (pre-release) 0.3.0 public (0.4.0 local) | Argon2id by default, signed sessions, CSRF, rate limiting, security headers |

## How status labels work

Bloodstack labels everything by the same public standard. No label,
no claim.

| Label | Meaning |
|---|---|
| ✅ **Shipped** | Public repo + green public CI on the tagged commit + git tag + published release + `SHA256SUMS` manifest — none yet ([gate](RELEASE-GATE.md)) |
| 📦 **Published (pre-release)** | Verified public repository exists; gate not yet met (7 core verified; 26 listed/head-unverified — [FREEZE.md](FREEZE.md)) |
| 🔨 **In progress** | Shipped gate not yet met, whatever the publication state (including a red result to chase); a verified public package is also 📦 Published, an unverified listing is labeled listed/head-unverified |
| 🗓️ **Planned** | On the roadmap with a phase and exit criteria; not started |
| ⚠️ **Experimental** | Works, but API or behavior may change without notice |

Every guide states its package version, the Blood toolchain version
it was tested against, and its limits; guides pin no test count
(suites grow — run `blood test --list` in the package). If a guide
says a package is fast, the benchmark and its methodology are linked.
If a package depends on FFI or an external service, that is stated up
front with the pinned surface.

## Standards and registry

- [Package standard](standards/package-standard.md) — what every
  Bloodstack package must meet before it ships.
- [Documentation standard](standards/documentation-standard.md) — how
  these pages are written and kept true.
- [Release standard](standards/release-standard.md) — semantic
  versioning, changelogs, checksums, tested-toolchain notes.
- [Registry](REGISTRY.md) — registry rules, readiness, and
  submission drafts; nothing is submitted or listed yet.
- [Registry design](REGISTRY-DESIGN.md) — root-blocker exit design:
  library format, per-package tag steps, bloodbank/blood.supply
  sequencing, checksum/signature, pin migration, Shipped criteria,
  and the single final-approval list (nothing executed yet).

## Project documents

- [README](../README.md) — vision, mission, ecosystem map
- [ROADMAP](../ROADMAP.md) — phases, ordering, exit criteria
- [BENCHMARKS](../BENCHMARKS.md) — measured results, wins and losses
- Shipped-gate prep (local notes, not yet landed; no public link) — local preparation
  checklist: findings mapped to hunks and named negative tests,
  generic-layer inventory, and the single final-approval list for
  public CI, tags, and `SHA256SUMS` (nothing executed yet)
- [SECURITY](../SECURITY.md) — disclosure policy and security standard
- [CONTRIBUTING](../CONTRIBUTING.md) — from proposal to merged pull request

## License

MIT. See [LICENSE](../LICENSE).

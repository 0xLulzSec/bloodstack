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
| `bloodstack-template` | [Template guide](guides/template.md) | ✅ Shipped 0.1.0 | Jinja-class templates: autoescape, filters, loops, inheritance, includes |
| `bloodstack-mail` | [Mail guide](guides/mail.md) | ✅ Shipped 0.1.0 | SMTP send with MIME, attachments, STARTTLS / implicit TLS |
| `bloodstack-orm` | [ORM guide](guides/orm.md) | ✅ Shipped 0.1.0 | SQLite query builder, models, relations, schema, migrations |
| `bloodstack-auth` | [Auth guide](guides/auth.md) | ✅ Shipped 0.1.0 | OAuth2 + PKCE, OIDC, signed session cookies, CSRF defense |
| `bloodstack-queue` | [Queue guide](guides/queue.md) | ✅ Shipped 0.1.0 | Persistent job queue: WAL, lease/ack, retry, dead-lettering |
| `bloodstack-i18n` | [i18n guide](guides/i18n.md) | ✅ Shipped 0.1.0 | Locale catalogs, fallback chain, plurals, number/date/currency formatting |
| `blood-security` | [Security package guide](guides/security.md) | ✅ Shipped 0.1.0 | Password hashing, signed sessions, CSRF, rate limiting, security headers |

## How status labels work

Bloodstack labels everything by the same public standard. No label,
no claim.

| Label | Meaning |
|---|---|
| ✅ **Shipped** | Released, tested against a stated Blood version, documented |
| 🔨 **In progress** | Being built now; usable parts are marked experimental |
| 🗓️ **Planned** | On the roadmap with a phase and exit criteria; not started |
| ⚠️ **Experimental** | Works, but API or behavior may change without notice |

Every guide states its package version, the Blood toolchain version
it was tested against, its test count, and its limits. If a guide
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
- [Registry](REGISTRY.md) — the public listing of Bloodstack packages.

## Project documents

- [README](../README.md) — vision, mission, ecosystem map
- [ROADMAP](../ROADMAP.md) — phases, ordering, exit criteria
- [BENCHMARKS](../BENCHMARKS.md) — measured results, wins and losses
- [SECURITY](../SECURITY.md) — disclosure policy and security standard
- [CONTRIBUTING](../CONTRIBUTING.md) — from proposal to merged pull request

## License

MIT. See [LICENSE](../LICENSE).

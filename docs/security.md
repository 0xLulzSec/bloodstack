# Security Guide

| | |
|---|---|
| Status | 📦 Safe defaults in the documented pre-release packages; none meets the shipped gate yet ([gate](RELEASE-GATE.md)) |
| Audit status | ⚠️ Unaudited — Blood's cryptography and TLS upstream, and Bloodstack packages, have had no independent security audit |
| Policy | [SECURITY.md](../SECURITY.md) — disclosure route, supported versions, package standard |

Safety is a design constraint in Bloodstack, not a footnote. This
guide explains the security model every package is held to, what is
proven by tests today, what is honestly not proven, and what your
deployment still owns.

## The model in one page

1. **Safe defaults.** Autoescaping in templates, CSRF protection and
   rate limiting in web layers, strict security headers where HTTP
   is served. Turning a protection off is an explicit, documented
   choice by the application author, never the default.
2. **Declared capabilities.** A package declares the capabilities it
   needs (network, filesystem, FFI, randomness) through Blood's
   package capability system and reaches for nothing beyond its
   declaration. Grant exactly what a package guide declares.
3. **No silent FFI or external services.** Native bridges and
   external services are named up front, pinned, isolated behind a
   Blood API, and designed to be replaceable. A vendored binary
   without its source and license is not accepted.
4. **Minimal, pinned dependencies.** Fewer dependencies win. Every
   dependency is pinned, and adding one is justified in the pull
   request that introduces it.
5. **Secrets stay out.** Secrets never enter repositories, logs,
   error messages, or test fixtures. Credentials are read through
   declared capabilities from the deployment environment.
6. **Input is untrusted.** Parsers, decoders, and protocol handlers
   validate lengths and ranges, fail closed on malformed input, and
   ship tests with malformed and boundary inputs.
7. **Security properties are tested.** Each claimed property —
   escaping, CSRF, rate limiting, capability limits, secret handling
   — has an automated test in the package suite, named in the
   release notes.
8. **Release integrity.** Semantic versioning, a changelog, the
   tested Blood toolchain version, and checksums for published
   artifacts. The signed-release tool exists in-tree
   (`tools/release-signing/`, format in
   [SIGNED-RELEASES.md](SIGNED-RELEASES.md), IN_QC), but no release
   key is published and no release has been signed yet, so signed
   releases are not a current claim until a release is actually
   signed and its key pinned through a trusted channel.
9. **Fixes ship with disclosure.** A security fix is released
   together with its advisory and changelog entry, crediting the
   reporter unless they asked not to be named.

## What is proven today, package by package

| Package | Proven properties (automated tests in-repo) |
|---|---|
| [bloodstack-template](guides/template.md) | HTML autoescaping by default; unescaped output only via explicit `\| raw`; render errors are values, never panics |
| [bloodstack-mail](guides/mail.md) | STARTTLS upgrade required when configured; certificate verification with no off switch; header/newline injection rejected; Bcc never in headers |
| [bloodstack-orm](guides/orm.md) | Values always bound parameters, never interpolated; identifiers validated and quoted; operators allow-listed; update/delete refuse to build without `WHERE` |
| [bloodstack-auth](guides/auth.md) | PKCE S256 only; HTTPS endpoints; JWT alg allowlist with fail-closed unsupported-alg errors; constant-time secret comparison; strict JSON and canonical base64url |
| [bloodstack-queue](guides/queue.md) | WAL record checksums; torn-tail crash recovery to the last complete record; job ids never reused |
| [bloodstack-i18n](guides/i18n.md) | Malformed catalogs return positioned errors, never panics; untranslated keys stay visible instead of rendering blank |
| [blood-security](guides/security.md) | Argon2id/scrypt/PBKDF2/SHA-256/HMAC against published vectors; constant-time compare; fail-closed OS randomness; strict headers; hostile-hash DoS guard |

Each guide pins no test count and its capability list is unverified
against the current manifest (suites and manifests move; run
`blood test --list` and read `package.blood` in the package clone).
A property without a named test is a target, not a claim.

## Audit status, honestly

- Blood's own cryptography and TLS are **unaudited upstream**, and
  Bloodstack says so wherever they are used. No Bloodstack package
  may present unaudited cryptography as audited or certified.
- Bloodstack packages are likewise **unaudited**. Test vectors prove
  implementations match their specifications; they do not prove the
  absence of side channels, misuse resistance in every deployment,
  or fitness for a specific regulated use.
- Standard algorithms only. Home-grown cryptography is never
  presented as safe, and new cryptographic constructions need review
  before release, with the review status stated in the release
  notes.
- If a package ever completes an independent audit, the auditor,
  date, scope, and report location are published with the claim.
  Until then, the honest label is "unaudited".

Evaluate accordingly: pin exact versions, review the code you rely
on, and test against your own providers and deployment before
handling real users' data.

## Known limits you must design around

- **ID-token verification covers HS256 and EdDSA only.** RS256 and
  ES256 tokens are refused with an explicit error, because the Blood
  standard library provides no RSA or ECDSA verification. Never work
  around a refusal by trusting an unverified token. ⚠️ **HS256 is
  only safe with a privately held secret symmetric key:** an `oct`
  key taken from a public JWKS is public, so anyone can forge HS256
  tokens with it — never accept `oct` keys from a fetched/public
  JWKS for ID-token verification, and prefer asymmetric EdDSA for
  OIDC. This is a known open finding in the pre-release auth
  package, not yet closed. Detail: [auth guide](guides/auth.md).
- **Argon2id is the default password hash** in blood-security
  (`m=19456 KiB, t=2, p=1`, OWASP parameters), with scrypt (legacy `n=32768`, below the OWASP minimum `n=131072` — quarter strength, verify-and-rehash only) and PBKDF2-HMAC-SHA256 still verifying and flagged for rehash. Detail:
  [security package guide](guides/security.md). A per-package ASVS
  L1/L2 checklist mapping is in [ASVS-AUDIT.md](ASVS-AUDIT.md); it is a
  self-audit, not an independent audit or a certification.
- **Constant-time is algorithmic.** Compare loops never exit early,
  but cycle-exact timing on every CPU is not promised.
- **Pure-Blood hashing has no hardware acceleration.** Work factors
  are set so the cost stays meaningful; measured gaps are published
  in the [benchmark guide](benchmarks.md).
- **Session payloads are signed, not encrypted.** Clients can read
  them. Keep secrets server-side.

## What your deployment still owns

- TLS termination and certificate management, where your application
  serves HTTP directly.
- Secret storage (environment, KMS, vault) and secret rotation
  scheduling.
- Database access control and authorization logic — who may do what.
  Authentication packages verify identity; permission decisions are
  yours.
- Rate-limit placement (per account, per IP), audit-log retention,
  and alerting on dead-lettered jobs and failed sign-ins.
- Dependency hygiene: pinned versions, deliberate upgrades, tests
  before rollout.

## Reporting a vulnerability

**Do not open a public issue for a security vulnerability.**

1. Open a private security advisory on the affected repository (the
   **Security** tab, then **Report a vulnerability**). For the
   umbrella repository:
   <https://github.com/0xLulzSec/bloodstack/security/advisories/new>
2. If the affected package has no advisory form, contact its
   maintainers through the private contact route stated in that
   package's README or security policy.

Include the package name and exact version, the Blood toolchain
version (`blood --version`), the affected component and property, a
minimal reproduction, the observed impact, and any suggested fix.
Do not include real credentials, tokens, or third-party private
data; redact secrets and use synthetic values.

The default coordinated-disclosure window is **90 days** from the
private report, or until a fix is released, whichever comes first.
There is currently no paid bug-bounty program; reporters acting in
good faith are credited in the advisory and changelog unless they
ask not to be named. Full policy, supported versions, and response
targets: [SECURITY.md](../SECURITY.md).

## Supported versions

Blood and Bloodstack are pre-1.0, and support is deliberately
narrow. No Bloodstack package has a tagged release yet (see the
[shipped gate](RELEASE-GATE.md)), so there is no released version
to support today; once releases exist, support covers the latest
released version of each package, built and tested against the
Blood toolchain version stated in its release notes, and older
releases are not supported.

## License

MIT. Back to the [documentation index](README.md) or
[getting started](getting-started.md).

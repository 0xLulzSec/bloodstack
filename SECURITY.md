# Security Policy

Bloodstack is the application layer for Blood Lang. This policy covers
this umbrella repository and sets the security standard every Bloodstack
package is expected to meet. A package repository may add stricter
rules; it may not weaken the rules here without stating the exception
and the reason in its own security policy.

Blood is early pre-alpha, and Bloodstack inherits that reality. Read
the supported-versions and audit-status sections before relying on any
package in production.

## Reporting a vulnerability

> Private security contact: anonymous@rebirth666.com

**Do not open a public issue for a security vulnerability.**

Report it privately, in this order of preference:

1. Open a private security advisory on the affected repository
   (the **Security** tab, then **Report a vulnerability**). For this
   umbrella repository:
   <https://github.com/0xLulzSec/bloodstack/security/advisories/new>
2. If the affected package has no advisory form, contact its
   maintainers through the private contact route stated in that
   package's README or security policy.

A useful report includes:

- the package name and exact version, and the Blood toolchain version
  (`blood --version`);
- the affected component and the security property that fails;
- a minimal reproduction: code, configuration, and steps;
- the impact you observed, and the conditions needed to trigger it;
- any suggested fix, if you have one.

Please do not include real credentials, tokens, or private data from
third parties in a report. Redact secrets and use synthetic values.

## Responsible disclosure

- Give maintainers a reasonable chance to fix the issue before public
  disclosure. The default coordinated-disclosure window is **90 days**
  from the private report, or until a fix is released, whichever comes
  first. If a fix needs longer, maintainers will say so in the private
  thread and agree a new date with the reporter.
- Do not access, modify, or exfiltrate data that is not yours while
  testing. Test against your own installation and your own data.
- Do not run denial-of-service tests against infrastructure you do not
  own.
- Reporters acting in good faith under this policy will be credited in
  the advisory and changelog, unless they ask not to be named.
- There is currently **no paid bug-bounty program**. Reports are
  welcomed and credited; payment is not promised.

## What to expect from maintainers

These are targets for an independently maintained project, not a
contractual service-level agreement:

| Step | Target |
|---|---|
| Acknowledge a private report | within 7 days |
| Confirm or dispute the issue, with reasoning | within 14 days |
| Fix released, or a dated plan shared with the reporter | within 90 days |
| Public advisory with the fix | together with the fixed release |

If a target will slip, the reporter is told in the private thread
rather than left waiting in silence.

## Supported versions

Blood and Bloodstack are pre-1.0. Compatibility breaks between
releases are expected, and support is deliberately narrow:

| Scope | Supported |
|---|---|
| This umbrella repository | The `main` branch. It carries documentation and standards, not a versioned runtime. |
| A Bloodstack package | The **latest released version** of that package, built and tested against the Blood toolchain version stated in its release notes. |
| Older package releases | **Not supported.** Security fixes land in a new release; backports to older releases are not promised. Upgrade to the latest release. |
| Unreleased branches and forks | Not supported, unless a package states otherwise in writing. |
| Blood itself | Upstream. Report Blood toolchain vulnerabilities to the Blood project through its own channels; Bloodstack cannot fix the toolchain. |

When a security fix ships, the advisory states the affected versions,
the fixed version, and the tested Blood toolchain version, so users can
tell exactly what to upgrade to.

## Audit status, honestly

- Blood's own cryptography and TLS are **unaudited upstream**, and
  Bloodstack says so wherever they are used. No Bloodstack package may
  present unaudited cryptography as audited or certified.
- Standard algorithms only. Home-grown cryptography must never be
  presented as safe, and new cryptographic constructions need review
  before release, with the review status stated in the release notes.
- If a package ever completes an independent audit, the auditor, date,
  scope, and report location are published with the claim. Until then,
  the honest label is "unaudited".

## Security standards for packages

Every Bloodstack package is held to these standards; reviewers check
them in pull requests (see [CONTRIBUTING.md](CONTRIBUTING.md)):

1. **Safe defaults.** Autoescaping in templates, CSRF protection and
   rate limiting in web layers, strict security headers where HTTP is
   served. Turning a protection off is an explicit, documented choice
   by the application author, never the default.
2. **Declared capabilities.** A package declares the capabilities it
   needs (network, filesystem, FFI) through Blood's package capability
   system and reaches for nothing beyond its declaration.
3. **No silent FFI or external services.** Native bridges and external
   services are named up front, pinned to an exact version, isolated
   behind a Blood API, and designed to be replaceable. A vendored
   binary without its source and license is not accepted.
4. **Minimal, pinned dependencies.** Fewer dependencies win. Every
   dependency is pinned, and adding one is justified in the pull
   request that introduces it.
5. **Secrets stay out.** Secrets never enter repositories, logs, error
   messages, or test fixtures. Credentials are read through declared
   capabilities from the deployment environment.
6. **Input is untrusted.** Parsers, decoders, and protocol handlers
   validate lengths and ranges, fail closed on malformed input, and
   ship tests with malformed and boundary inputs.
7. **Security properties are tested.** Each claimed property (escaping,
   CSRF, rate limiting, capability limits, secret handling) has an
   automated test in the package suite, named in the release notes.
8. **Release integrity.** Releases follow the
   [release standard](docs/standards/release-standard.md): semantic
   versioning, a changelog, the tested Blood toolchain version, and
   checksums for published artifacts. Signed releases are a roadmap
   artifacts. The signed-release tool exists in-tree
   (`tools/release-signing/`, format in
   [SIGNED-RELEASES.md](docs/SIGNED-RELEASES.md), IN_QC), but no release
   key is published and no release has been signed yet, so signed
   releases are not a current claim until a release is actually
   signed and its key pinned through a trusted channel.
9. **Fixes ship with disclosure.** A security fix is released together
   with its advisory and changelog entry, crediting the reporter
   unless they asked not to be named.

## Scope

In scope: Bloodstack package code, this umbrella repository, and the
release artifacts Bloodstack publishes.

Out of scope: the Blood toolchain itself (report upstream), third-party
services a package merely connects to, and vulnerabilities that require
an attacker to already control the machine, the deployment environment,
or the application's own secrets. When in doubt, report privately and
let maintainers triage; a good-faith report is never penalized.

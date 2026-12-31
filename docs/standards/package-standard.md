# Package Standard

What a package must contain and prove before it is presented as part
of Bloodstack. "Shipped" is a claim with evidence behind it, not a
label a repository gives itself.

## Identity

- One focused purpose, stated in one sentence in the README. A package
  that grows a second purpose splits, or explains in its README why
  the purposes belong together.
- MIT license, with the license file in the repository root.
- A status label — shipped, in progress, planned, experimental — that
  matches the evidence in the repository. The label changes in the
  same pull request as the evidence that justifies it.

## Repository contents

A shipped package repository contains, at minimum:

| Item | Requirement |
|---|---|
| `README.md` | Per the [documentation standard](documentation-standard.md): install, quickstart, status, limitations |
| `LICENSE` | MIT, unmodified |
| `CHANGELOG.md` | One entry per release, per the [release standard](release-standard.md) |
| `SECURITY.md` | The umbrella [security policy](../../SECURITY.md), or a stricter local policy that links to it |
| `CODE_OF_CONDUCT.md` | The umbrella [code of conduct](../../CODE_OF_CONDUCT.md), or a link to it |
| `CONTRIBUTING.md` | The umbrella [contributing guide](../../CONTRIBUTING.md), plus package-specific setup |
| Source | Pure Blood wherever possible; see "FFI and external services" |
| Tests | A `blood test` suite in-repo; see "Tests" |
| Issue and pull request templates | The umbrella templates, adapted only where the package genuinely differs |

## Pure Blood first

- The default implementation language is Blood. Foreign code enters
  only as a bridge, under the rules below.
- **FFI bridges** are named in the README, pinned to an exact version,
  isolated behind a Blood API, and designed to be replaceable without
  rewriting callers. The bridge's license and source location are
  stated. A vendored binary without its source and license is not
  accepted.
- **External services** are named up front, with what data leaves the
  machine, what credentials are needed, and what happens when the
  service is unreachable. Credentials are read through declared
  capabilities from the deployment environment, never committed.
- **Dependencies** are minimal and pinned. Adding one is justified in
  the pull request that introduces it: what it does, why it is needed,
  and what it costs in size and capability surface.

## Capabilities and safety

- The package declares the capabilities it needs (network, filesystem,
  FFI) through Blood's package capability system and reaches for
  nothing beyond its declaration. Reviewers treat an undeclared
  capability as a defect.
- Safe defaults per the [security policy](../../SECURITY.md):
  autoescaping, CSRF protection and rate limiting in web layers,
  strict headers where HTTP is served. Disabling a protection is an
  explicit, documented choice by the application author.
- Parsers, decoders, and protocol handlers treat input as untrusted:
  lengths and ranges validated, malformed input fails closed, and
  boundary cases are covered by tests.
- Cryptography uses standard algorithms only. Audit status is stated
  wherever cryptography or TLS is used; unaudited is labeled unaudited.

## Tests

- A `blood test` suite lives in the repository and passes on the Blood
  toolchain version stated in the release notes.
- New behavior arrives with a test. A bug fix arrives with a regression
  test that fails without the fix.
- Each claimed security property has an automated test, named in the
  release notes.
- Tests do not depend on real credentials, paid services, or private
  data. Where an integration test needs a live service, it is marked
  as such and the default suite still passes without it.

## Performance claims

- No performance claim without a reproducible benchmark: harness,
  hardware, versions, methodology, raw output, and the metrics the
  package loses, per [BENCHMARKS.md](../../BENCHMARKS.md).
- Until a metric clears its exit criteria there, it is labeled a
  target, never presented as a result.

## Public listing

- A shipped package is submitted for public listing and scanning where
  a curated registry for Blood packages accepts submissions, so its
  status is visible outside its own repository. Until a listing is
  accepted, the README says "listing submitted" or "not yet listed",
  whichever is true — never "listed" before it is.

## Exceptions

A package that cannot meet part of this standard states the exception
and the reason in its README, with the condition that would close it.
An honest exception keeps trust; a silent gap spends it.

# Contributing to Bloodstack

Bloodstack is the application layer for Blood Lang: frameworks,
integrations, media and AI tooling, and developer tools, in pure Blood
wherever possible. Contributions of code, documentation, benchmarks,
and new packages are welcome — and held to one public standard, so
quality is predictable before anyone reads a line of code.

By participating you agree to the [code of conduct](CODE_OF_CONDUCT.md).
Security vulnerabilities are never reported in public; see
[SECURITY.md](SECURITY.md) for private reporting.

## Before you start

- Install Blood and note your toolchain version (`blood --version`).
  Blood is pre-alpha and breaks compatibility freely; every Bloodstack
  package states the version it was tested against, and so must every
  contribution.
- Check the [roadmap](ROADMAP.md): the most valuable contributions
  ship a planned package, harden a shipped one, or add the evidence
  (tests, benchmarks, documentation) a claim is waiting on.
- Search existing issues before opening a new one. Bug reports and
  feature proposals use the issue templates; they ask for exactly the
  information review needs.
- For a new package, open a feature proposal first: the problem, the
  package surface, the pure-Blood versus FFI split, and how success is
  proven. This avoids duplicate work across the ecosystem and settles
  scope before code exists. A proposal is not a commitment; status
  stays "planned" until the package ships.

## The standards

Every Bloodstack package, including new contributions, commits to:

| Standard | Rule in one line |
|---|---|
| [Package standard](docs/standards/package-standard.md) | Focused purpose, required repository contents, declared capabilities, tests in-repo |
| [Documentation standard](docs/standards/documentation-standard.md) | Install, runnable quickstart, honest limitations, evidence behind every claim |
| [Release standard](docs/standards/release-standard.md) | Semantic versioning, changelog per release, tested toolchain version, checksums |
| [Security policy](SECURITY.md) | Safe defaults, no silent FFI, audit honesty, responsible disclosure |
| [Benchmarks](BENCHMARKS.md) | Reproducible harness, published methodology, losses alongside wins |

The short version, which reviewers enforce:

1. **MIT license.** By contributing you agree your work is licensed
   under MIT. Third-party material keeps its license and attribution,
   stated in the pull request that introduces it.
2. **Pure Blood first.** FFI bridges and external services are named
   up front, pinned to an exact version, isolated behind a Blood API,
   and replaceable. Never vendor a binary without its source and
   license. No silent substitution, ever.
3. **Declared capabilities.** A package declares what it needs
   (network, filesystem, FFI) and reaches for nothing beyond its
   declaration.
4. **Safe defaults.** Autoescaping, CSRF protection, rate limiting,
   strict headers where they apply. Turning a protection off is an
   explicit, documented choice. Secrets never enter repositories,
   logs, tests, or pull request descriptions.
5. **Tests required.** A `blood test` suite in-repo. New behavior
   arrives with a test; a bug fix arrives with a regression test that
   fails without the fix. Each claimed security property has a named
   automated test.
6. **Documentation in the same pull request.** README, changelog, and
   any affected standard or roadmap entry change together with the
   behavior they describe. HTTP services ship OpenAPI documentation
   checked against the implementation.
7. **Honest status and claims.** Shipped, in progress, planned,
   experimental — labeled with evidence. Performance is claimed only
   with a reproducible benchmark that includes the metrics lost.
   Unaudited cryptography and TLS are labeled unaudited wherever they
   are used; standard algorithms only.
8. **Public listing.** A shipped package is submitted for public
   listing and scanning where a curated registry for Blood packages
   accepts submissions, and its README states the listing status
   truthfully until it is accepted.

A contribution that cannot meet part of a standard says so in the pull
request, with the reason and the condition that would close the gap.
An honest exception can be reviewed; a silent gap cannot.

## Workflow

1. Fork the package repository and create a focused branch.
2. Make the change. Keep it scoped to one purpose; match the existing
   code style; prefer the smallest change that fully solves the
   problem.
3. Run the test suite on a stated Blood toolchain version. Where a
   benchmark exists and your change could move it, run it and report
   the result either way.
4. Update documentation and the changelog in the same pull request.
5. Open the pull request using the template: what changed, why, status
   honesty, evidence (toolchain version, tests, benchmarks), and the
   standards checklist.
6. Respond to review on the merits. Reviewers may ask for tests,
   evidence, a narrower scope, or a standard exception stated in
   writing. "No, with reasons" from a maintainer is a complete answer;
   an appeal with new evidence is always welcome.

## Review

Review checks, in order: correctness and tests; security properties
and capability surface; documentation and status honesty; then style.
A change that is correct but over-claims — a label, a benchmark, an
audit status — is sent back for the claim, not merged with it. That is
the standard working as intended, not a judgment on the contributor.

## Security contributions

- Report vulnerabilities privately per [SECURITY.md](SECURITY.md),
  including vulnerabilities you find while contributing.
- A security fix is coordinated privately and released together with
  its advisory and changelog entry. Do not disclose a fix's details in
  a public pull request before the fixed release exists.
- Contributions touching cryptography or TLS state their audit status
  plainly in the pull request and the release notes.

## Benchmark contributions

A benchmark contribution commits the harness, the hardware and version
record, the raw output, and the summary — wins and losses. A corrected
benchmark that moves a number against Bloodstack is a contribution
credited by name, per [BENCHMARKS.md](BENCHMARKS.md).

## Sponsors

Bloodstack accepts sponsors at the ecosystem and per-package level.
Sponsorship funds maintenance, toolchain tracking, benchmark
infrastructure, and documentation. It does not buy roadmap control,
review outcomes, or status labels.

# Contributing to Bloodstack

Bloodstack is the application layer for Blood Lang: frameworks, integrations, media/AI tooling, and developer tools, in pure Blood wherever possible. Contributions of code, documentation, benchmarks, and new packages are welcome.

## Before you start

- Install Blood and note your toolchain version (`blood --version`). Blood is pre-alpha and breaks compatibility freely; every Bloodstack project states the version it was tested against.
- Check the [ROADMAP](ROADMAP.md): the most valuable contributions ship a planned package or harden a shipped project.
- For a new package, open an issue first describing the package it adds, the pure-Blood vs FFI split, and the API surface. This avoids duplicate work across the ecosystem.

## Standards

Every Bloodstack project, including new contributions, commits to:

1. **MIT license.** By contributing you agree your work is licensed under MIT.
2. **Semantic versioning** with a changelog entry per release and the tested Blood version in the release notes.
3. **Documentation.** README with install, quickstart, and honest limitations. HTTP services ship OpenAPI docs.
4. **Tests.** A `blood test` suite in-repo. New behavior needs a test; bug fixes need a regression test.
5. **Benchmarks with methodology.** If you claim performance, publish how it was measured and include the metrics you lose.
6. **No silent substitution.** FFI dependencies and external services are declared up front, with pinned versions. Never vendor a binary without its source and license.
7. **awesome-blood listing.** Shipped projects are submitted to the curated list for HOL registry scanning.

## Workflow

1. Fork the project repository and create a branch.
2. Make the change; keep it focused. Match the existing code style.
3. Run the test suite and, where applicable, the benchmark suite.
4. Update documentation and the changelog in the same pull request.
5. Open the pull request with: what changed, why, the Blood version tested, and test/benchmark evidence.

## Security

Do not open public issues for security vulnerabilities. Report them privately to the maintainers. Note that upstream Blood cryptography and TLS are unaudited; contributions touching crypto must state their audit status plainly.

## Sponsors

Bloodstack accepts sponsors at the ecosystem and per-project level. Sponsorship does not buy roadmap control; it funds maintenance, toolchain tracking, and infrastructure.

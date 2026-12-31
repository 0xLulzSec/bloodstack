# Bloodstack Standards

One standard, applied to every package, is what makes quality
predictable before you read a line of code. These documents are that
standard. They are requirements for anything presented as part of
Bloodstack, and review checklists for contributors.

| Standard | Covers |
|---|---|
| [Package standard](package-standard.md) | What a Bloodstack package must contain and prove before it is called shipped |
| [Documentation standard](documentation-standard.md) | READMEs, guides, API reference, and honest status labels |
| [Release standard](release-standard.md) | Versioning, changelogs, artifacts, checksums, and security-fix releases |
| [Security policy](../../SECURITY.md) | Responsible disclosure, supported versions, and security requirements |
| [Code of conduct](../../CODE_OF_CONDUCT.md) | Conduct in every project space and how it is enforced |
| [Contributing](../../CONTRIBUTING.md) | Workflow from proposal to merged pull request |
| [Benchmarks](../../BENCHMARKS.md) | What is measured, methodology, and the bar for claiming a metric |

## Principles behind every standard

1. **Honest status.** Shipped, in progress, planned, experimental —
   labeled, with evidence. A target is never presented as a result,
   and a loss is published alongside a win.
2. **Pure Blood first.** FFI bridges and external services are pinned,
   documented, isolated, and replaceable — never silent.
3. **Tests required.** No passing test suite, no release.
4. **Safe by default.** Declared capabilities, safe defaults, audit
   honesty, responsible disclosure.
5. **Predictable releases.** Semantic versioning, a changelog per
   release, and the exact Blood toolchain version each release was
   built and tested against.

## Changing a standard

Standards change in the open, like code: open an issue using the
feature-request template (kind: standard or governance change), state
the problem and the proposed rule, and land the change in a pull
request that updates every document the rule touches. A package that
cannot meet a standard states the exception and the reason in its own
README until it can; silent non-compliance is the one option that is
never available.

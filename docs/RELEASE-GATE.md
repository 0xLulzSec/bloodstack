# Release Gate — CI, Tags, and Checksums

This file is the canonical shipped gate for every Bloodstack package.
[CI-EVIDENCE.md](CI-EVIDENCE.md) records the evidence checked against
it; [standards/release-standard.md](standards/release-standard.md)
covers versioning and changelog shape. A package earns the
**✅ Shipped** label only when every gate item below holds for the
same version and each item is publicly checkable. Until then the
honest labels are **🔨 In progress** (public pre-release, or local
work with a red result to chase), **⚠️ Experimental** (local 0.1.0,
API may change without notice), and **🗓️ Planned** (roadmap only).

## The gate

1. **Tag matches manifest version.** The git tag is exactly
   `vX.Y.Z`, where `X.Y.Z` equals the `version` field in
   `package.blood` at the tagged commit. No tag is created for a
   version the manifest does not declare, and a released version
   number is never reused or moved.
2. **Tests green in public CI.** `.github/workflows/ci.yml` in the
   package repository installs the pinned Blood toolchain
   (0.0.28 at this writing, `--version` pinned, version verified in
   the run), then runs `blood check` and `blood test`. The run on
   the exact tagged commit is green and linked from the package
   README. A private or local run is engineering evidence only.
   The workflow also carries a tag-only `release-gate` job that
   fails the run when the tag and manifest disagree, when the
   changelog lacks the version or the tested toolchain, or when
   `SHA256SUMS` is absent or does not verify.
3. **Checksums manifest.** `SHA256SUMS` (SHA-256, algorithm named
   in the release notes) covers every published artifact, is
   committed in the repository at the tagged commit, and is
   attached to the published release. For a source-only release
   the artifact is a source archive of the tagged tree named
   `<package>-vX.Y.Z.tar.gz`. A checksum proves a download matches
   what was published; it does not prove who published it, and no
   release claims signing until signing actually ships.
4. **README honest.** The README states what the package does,
   its limits, its label (shipped / in-progress / planned /
   experimental), the tested Blood toolchain version, and audit
   status wherever cryptography or TLS is used. No feature is
   described as shipped before the release that ships it, and
   performance claims link to a reproducible benchmark with
   losses published alongside wins.
5. **Changelog and release agree.** `CHANGELOG.md` carries the
   `X.Y.Z` entry with date, tested toolchain, changes, breaking
   changes, and known limitations; the published release for the
   tag repeats that entry and attaches `SHA256SUMS`.
6. **Fail-closed posture.** Safe defaults on, declared
   capabilities only, no secrets in repository or artifacts.

Order of operations per package: freeze the tree, update README
and changelog, generate `SHA256SUMS`, land the workflow file,
confirm green public CI on `main`, create the tag on that exact
commit, confirm green public CI on the tagged commit, publish
the release with `SHA256SUMS` attached, then flip the umbrella
README and STATE rows to ✅ Shipped with tag, release, and CI
links. Any red step stops the release; the label stays
in-progress.

## Current state (2026-12-31)

Fifteen packages are public pre-releases and therefore
🔨 In progress, not shipped: no package yet has a public CI run,
a tag, a published release, or a `SHA256SUMS` manifest.

A `ci.yml` workflow (pinned Blood 0.0.28, `blood check` +
`blood test`, tag-only release-gate job) is prepared for each of
the fifteen package repositories plus this umbrella. Landing
those files through the automation connector was attempted on
2026-12-31 and refused by the hosting platform with
`403 Resource not accessible by integration` on tree creation:
the connector identity does not hold workflow-file permission.
The files therefore wait on an owner action in the hosting UI
(or a connector identity granted workflow permission), and no
public CI claim is made until a run is actually green. Tag
creation is likewise an owner action; the exact tag list below
is prepared, not created, and nothing here fakes a tag.

## Pending tags (exact names, owner action)

Create each tag only on the final gate commit for that package
(workflow landed, `SHA256SUMS` committed, CI green) — the head
column is the verified `main` head on 2026-12-31 for reference,
not the tag target.

| Repository | Manifest version | Tag to create | Head at 2026-12-31 |
|---|---|---|---|
| `0xLulzSec/blood-security` | 0.3.0 | `v0.3.0` | `774e05d` |
| `0xLulzSec/bloodstack-ai` | 0.1.0 | `v0.1.0` | `f35ef6e` |
| `0xLulzSec/bloodstack-auth` | 0.3.0 | `v0.3.0` | `1b768ed` |
| `0xLulzSec/bloodstack-dbtools` | 0.1.0 | `v0.1.0` | `d1ae202` |
| `0xLulzSec/bloodstack-deploy` | 0.1.0 | `v0.1.0` | `0e18975` |
| `0xLulzSec/bloodstack-i18n` | 0.2.0 | `v0.2.0` | `f9129f5` |
| `0xLulzSec/bloodstack-mail` | 0.2.0 | `v0.2.0` | `cc62a7f` |
| `0xLulzSec/bloodstack-orm` | 0.2.0 | `v0.2.0` | `68b55f7` |
| `0xLulzSec/bloodstack-otel` | 0.1.0 | `v0.1.0` | `c0f3f5c` |
| `0xLulzSec/bloodstack-queue` | 0.3.0 | `v0.3.0` | `ac8ad66` |
| `0xLulzSec/bloodstack-realtime` | 0.1.0 | `v0.1.0` | `a2b18a2` |
| `0xLulzSec/bloodstack-release` | 0.1.0 | `v0.1.0` | `4eeec86` |
| `0xLulzSec/bloodstack-rpc` | 0.1.0 | `v0.1.0` | `8248221` |
| `0xLulzSec/bloodstack-template` | 0.3.0 | `v0.3.0` | `cdf8682` |
| `0xLulzSec/bloodstack-workflow` | 0.1.0 | `v0.1.0` | `2447883` |

If a manifest version changes before its gate commit lands, the
tag name changes with it — item 1 above decides, not this table.

# Release Standard

A release is a promise a user can check: this version, built and
tested against this Blood toolchain, with these changes and these
known limitations. This standard defines how that promise is made and
kept.

## Versioning

- Semantic versioning: `MAJOR.MINOR.PATCH`.
- While a package is pre-1.0, minor releases may break compatibility,
  and the changelog says so explicitly when they do. Blood itself is
  pre-alpha and breaks compatibility freely; pinning versions is the
  user's protection and stating versions is ours.
- A version number, once released, is never reused or moved. A bad
  release is superseded by a new version, with the problem stated in
  the new changelog entry.

## Before a release

All of the following hold, or the release does not happen:

1. The `blood test` suite passes on the exact Blood toolchain version
   named in the release notes.
2. The README quickstart runs as written on that toolchain.
3. The changelog entry is complete (see below).
4. Status labels in the README and roadmap match the evidence in this
   release. A feature is "shipped" only when this release ships it.
5. Every FFI bridge and external service is pinned to an exact
   version, and the pins in code and documentation agree.
6. No secrets in the repository, the artifacts, or the release notes.
7. Performance claims in the release notes link to a benchmark run
   that meets [BENCHMARKS.md](../../BENCHMARKS.md); otherwise the
   claim is removed or labeled a target.

## Changelog and release notes

`CHANGELOG.md` carries one entry per release, newest first. Each entry
states:

- version and release date;
- the Blood toolchain version built and tested against;
- added, changed, deprecated, removed, and fixed items, in plain
  language a user can act on;
- breaking changes called out at the top of the entry, with the
  migration step for each;
- security fixes with a link to the advisory (see below);
- known limitations that remain true in this release.

Release notes on the hosting platform repeat the changelog entry
rather than replacing it, so the record survives in the repository
itself.

## Artifacts and integrity

- Where a release publishes artifacts (binaries, archives, packages),
  it publishes a checksum for each artifact alongside it, with the
  algorithm named.
- Artifacts are built from the tagged source of that release, and the
  tag points at the exact commit the changelog describes.
- The signed-release tool exists in the umbrella repository
  (`tools/release-signing/`, IN_QC); until a release is actually
  signed and its key pinned through a trusted channel, no release
  claims to be signed; checksums are the integrity mechanism, and
  their limits are stated plainly: a checksum proves the download
  matches what was published, not who published it.
- Prebuilt artifacts state their target platform and what must exist
  on the target machine besides the artifact itself.

## Supported versions and security fixes

- Only the latest released version of a package is supported, per the
  [security policy](../../SECURITY.md). Security fixes land in a new
  release; backports to older releases are not promised.
- A security fix is released together with its public advisory and
  changelog entry. The advisory states affected versions, the fixed
  version, the tested toolchain version, and credits the reporter
  unless they asked not to be named.
- A fix is never shipped silently inside an unrelated release. If
  users need to upgrade for safety, the release says so at the top.

## Coordinated releases

- When a Blood toolchain change breaks several packages, fixes are
  released package by package as each one passes its suite on the new
  toolchain, and the umbrella roadmap records which packages are
  current and which are still catching up. A package is never marked
  current on a toolchain it has not been tested against.
- Ecosystem-wide announcements list each package's version and tested
  toolchain separately. One banner version for the whole ecosystem is
  claimed only when every named package actually stands on it.

## Yanking a release

If a release is dangerous or fundamentally broken, it is withdrawn
from distribution where the platform allows, the changelog records
the withdrawal and the reason, and a fixed version supersedes it.
History is corrected in the open, never rewritten in silence.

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
   package repository installs the pinned Blood toolchain (0.0.28:
   `anomalyco/blood` asset `blood-0.0.28-linux-x86_64.tar.gz`,
   SHA256 `6722f48ec0407017595c0539682077132385607710f1657e3766884a6483365b`
   verified before extraction; checkout pinned to a 40-char SHA;
   runner `ubuntu-24.04`), then runs `blood check .` and
   `blood test .` inside the package clone, plus `ci-smoke.sh` /
   `sha256sum -c SHA256SUMS` where those files exist. The run on the
   exact tagged commit is green and linked from the package README.
   A private or local run is engineering evidence only. A tag-only
   release-gate job (where present) fails when tag and manifest
   disagree, the changelog lacks the version/toolchain, or
   `SHA256SUMS` is absent or does not verify; absence of that job
   means the gate item is unproven, not waived.
3. **Checksums — two files, never one name for both.**
   `SHA256SUMS` in the repository root is the per-file repo
   manifest: one `<sha256>  <path>` line for every tracked file in
   the tagged tree except itself, committed before the tag and
   included in the source archive so an extracted tree verifies
   with `sha256sum -c SHA256SUMS`; it never lists itself or any
   release artifact. `<package>-vX.Y.Z.sha256` is the release-asset
   checksum file: one line per published artifact (deterministic
   source archive, SBOM), generated only after those artifacts
   exist, attached to the release, never committed. A checksum
   proves a download matches what was published, not who published
   it, and no release claims signing until a release is actually signed (the tool exists in-tree, `tools/release-signing/`, IN_QC; no key published, nothing signed yet — see [SIGNED-RELEASES.md](SIGNED-RELEASES.md)).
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
   tag repeats that entry and attaches `<package>-vX.Y.Z.sha256`
   (not the repo `SHA256SUMS`, which is already in the tree).
6. **Fail-closed posture.** Safe defaults on, declared
   capabilities only, no secrets in repository or artifacts.

Order of operations per package: freeze the tree, update README
and changelog, generate `SHA256SUMS`, land the workflow file,
confirm green public CI on `main`, create the tag on that exact
commit, confirm green public CI on the tagged commit, publish
the release with `<package>-vX.Y.Z.sha256` attached, then flip the umbrella
README and STATE rows to ✅ Shipped with tag, release, and CI
links. Any red step stops the release; the label stays
in-progress.

## Current state (2026-12-31 ~21:05 WIB audit)

Public CI update (audit 2026-12-31 ~21:05 WIB, superseding the 18:49 WIB snapshot): all 35 public repos (umbrella + 33 listed packages + reference app) carry `.github/workflows/ci.yml`; 15 pass (`blood check` + `blood test` only) and 20 fail at the *Install Blood* step because their workflow downloads a non-existent `0xLulzSec/Blood` release asset (HTTP 404), so check/test were skipped there — a red install step is not a test result. Upstream workflows still float `actions/checkout@v4` (not SHA-pinned). No package has a tag, release, or green CI on a tagged commit, so none is Shipped. Local `hardening/qc-pass` fixes for other repos are **IN_QC** (not pushed/merged, not public CI evidence); `bloodstack-pdf` and `bloodstack-wasm` are **BLOCKED** on code tickets. Do not quote IN_QC/BLOCKED work as QC_PASSED, published, or shipped.

## Pending tags (exact names, owner action)

Create each tag only on the final gate commit for that package
(workflow landed, `SHA256SUMS` committed, CI green) — the head
column is a historical 2026-12-31 snapshot head (stale, unverified
as current), for reference only, not the tag target; re-observe the
head and manifest version at gate time.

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

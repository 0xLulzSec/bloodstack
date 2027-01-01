# CI Evidence and the Shipped Gate

Status labels in this repository follow evidence, not intention.
The canonical gate definition is [RELEASE-GATE.md](RELEASE-GATE.md);
this file records the evidence checked against it on 2026-12-31
and gives the owner checklist. Counts in the dated private-run
snapshot below describe that run only: suites have grown since,
so do not quote those counts as current suite sizes (run
`blood test --list` in a package for its current suite).

Heads in the run tables below are historical run heads from the dated private run, not current verified heads (current core heads: ../BASELINE.json; non-core: null/unverified).

## The shipped gate

A package is labeled **✅ Shipped** only when **every** item below
holds for the same version, and each item is publicly checkable:

1. **Public repository** — source, README with honest limits,
   CHANGELOG, MIT license, and a `blood test` suite, all public.
2. **Public CI evidence** — a green continuous-integration run on
   the exact tagged commit, reachable from the repository (workflow
   file in `.github/workflows/` plus a linked run record or badge
   that resolves to that run). A private or local test run is
   useful engineering evidence; it does not satisfy this item.
3. **Git tag** — an annotated or lightweight tag `vX.Y.Z` pointing
   at the exact commit the changelog describes.
4. **Release** — a published release for that tag whose notes repeat
   the changelog entry and state the tested Blood toolchain version.
5. **Checksums (two files, never one name for both)** —
   `SHA256SUMS` in the repo root is the per-file repo manifest
   (every tracked file in the tagged tree except itself, committed
   before the tag, never listing itself or any release artifact);
   `<package>-vX.Y.Z.sha256` is the release-asset checksum file
   (one line per published artifact), generated after the artifacts
   exist, attached to the release, never committed. Canonical
   definition: [RELEASE-GATE.md](RELEASE-GATE.md) item 3. A checksum proves a download matches
   what was published; it does not prove who published it, and no
   release claims signing until signing actually ships.
6. **Fail-closed security posture** — safe defaults on, declared
   capabilities only, no secrets in repository or artifacts, and
   audit status stated plainly wherever cryptography or TLS is used.

Until all six hold, the honest labels are:

| Label | Meaning |
|---|---|
| 📦 **Published (pre-release)** | Public repository exists; the shipped gate is not yet fully met |
| 🔨 **In progress** | Shipped gate not yet met, whatever the publication state (including a red result to chase); a verified public package is also 📦 Published, an unverified listing is labeled listed/head-unverified |
| 🗓️ **Planned** | On the roadmap with a phase and exit criteria; not started |
| ⚠️ **Experimental** | Works, but API or behavior may change without notice |
| ✅ **Shipped** | Every gate item above holds and is publicly checkable |

**As of 2026-12-31, no Bloodstack package meets the full gate, so
none is labeled Shipped.** Seven core packages are verified Published (pre-release); 26 listed packages are head-unverified (docs/FREEZE.md); none is Shipped.
Public-CI update (audit 2026-12-31 ~21:05 WIB): Public CI update (audit 2026-12-31 ~21:05 WIB, superseding the 18:49 WIB snapshot): all 35 public repos (umbrella + 33 listed packages + reference app) carry `.github/workflows/ci.yml`; 15 pass (`blood check` + `blood test` only) and 20 fail at the *Install Blood* step because their workflow downloads a non-existent `0xLulzSec/Blood` release asset (HTTP 404), so check/test were skipped there — a red install step is not a test result. Upstream workflows still float `actions/checkout@v4` (not SHA-pinned). No package has a tag, release, or green CI on a tagged commit, so none is Shipped. Local `hardening/qc-pass` fixes for other repos are **IN_QC** (not pushed/merged, not public CI evidence); `bloodstack-pdf` and `bloodstack-wasm` are **BLOCKED** on code tickets. Do not quote IN_QC/BLOCKED work as QC_PASSED, published, or shipped. Item 2 (green CI on the exact tagged commit) stays open because no tags exist.

## Update 2027-01-01 — signing tool in ci-smoke; Actions still unproven here

- `ci-smoke.sh` on `hardening/qc-pass` now also runs
  `blood check .` + `blood test .` in `tools/release-signing`
  (the one Blood package in the umbrella tree), fail-closed, on
  the pinned Blood 0.0.28. Local evidence on the instabox
  `bloodstack` machine, 2027-01-01: check ok, 17/17 adversarial
  tests pass, CLI sign/verify roundtrip ok, tamper/wrong-key/
  overwrite refusals exit nonzero, and one produced signature
  verified independently with OpenSSL. That is local engineering
  evidence only: this branch has not run in GitHub Actions, so
  no public-CI claim is made for it, and it satisfies no gate
  item by itself. 0 shipped, 0 QC_PASSED until Luna QC PASS.
- Umbrella `main` `e922fc2` updates its installer to Blood
  0.0.29; that asset/hash was not verified or adopted in this
  lane, which stays on the verified 0.0.28 pin. The installer
  evidence gap above (template CI not landed, public runs not
  recounted) is unchanged.

## Evidence checked on 2026-12-31

- Public repositories under `0xLulzSec` were enumerated and each
  `main` head verified against the local sync record. Heads match.
- Historical (superseded by the audit update above): at the time
  of this evidence check no package repository carried a
  `.github/workflows/` CI workflow. Item 2 is still open for
  every package.
- No tag, release, or `SHA256SUMS` manifest was found in the
  package trees or sync records inspected. Items 3–5 are open for
  every package and are owner actions (see checklist below); this
  document records the gate, it does not create tags or releases.
- A private CI run on a dedicated machine (Blood 0.0.28,
  2026-12-31T06:16:12Z, `blood check` + `blood test` per package)
  covered 32 local packages: **23 pass, 8 fail, 1 skipped** (no
  package manifest). It is engineering evidence only — not public,
  and not run against tagged commits — so it satisfies no gate
  item by itself. Its results, including every failure, are in the
  status table below. Losses are published alongside wins.
- The umbrella workflow (`.github/workflows/ci.yml`, added upstream
  2026-12-31 in `5daedc1`) was red: it downloaded the 404
  `0xLulzSec/Blood` asset and ran `blood check .`/`blood test .` on a
  repository with no `package.blood`. The hardening branch replaces
  it with pinned checkout/Blood asset plus `ci-smoke.sh`
  (docs/link/median/bench-schema checks that actually run here);
  it proves documentation consistency only, not any package, and is
  IN_QC until pushed and green in Actions.

### Private CI snapshot, 2026-12-31T06:16:12Z (Blood 0.0.28)

`blood-security` and `create-bloodstack` were outside that run's
package glob and have no result in it; their rows say so rather
than borrowing a number.

Head sync, 2026-12-31: the Public head column below is synced to
[STATE.md](../STATE.md) / [README.md](../README.md) /
[ROADMAP.md](../ROADMAP.md) / [RELEASE-GATE.md](RELEASE-GATE.md),
which agreed with each other; this file was the one lagging for
five packages. The private-CI results themselves were recorded
against the older snapshot heads — `blood-security` `efedede`,
`bloodstack-i18n` `11bce5f`, `bloodstack-mail` `0a47522`,
`bloodstack-queue` `38a154f`, `bloodstack-template` `4459ad4`
(template 0.2.0 then; 0.3.0 at the synced head) — and are **not**
claimed for the synced heads. Each of the five needs a green rerun
on its freeze head before any push, like every other package.

| Package | Public head | Version (manifest) | Private CI |
|---|---|---|---|
| `blood-security` | `774e05d` | 0.3.0 | not in run |
| `bloodstack-ai` | `f35ef6e` | 0.1.0 | PASS, 27 passed |
| `bloodstack-auth` | `1b768ed` | 0.3.0 | PASS, 40 passed |
| `bloodstack-dbtools` | `d1ae202` | 0.1.0 | **FAIL** (check + test), 3 passed before failure |
| `bloodstack-deploy` | `0e18975` | 0.1.0 | PASS, 35 passed |
| `bloodstack-i18n` | `f9129f5` | 0.2.0 | PASS, 33 passed |
| `bloodstack-mail` | `cc62a7f` | 0.2.0 | **FAIL** (check + test), 0 passed |
| `bloodstack-orm` | `68b55f7` | 0.2.0 | **FAIL** (test), 30 passed before failure |
| `bloodstack-otel` | `c0f3f5c` | 0.1.0 | PASS, 24 passed |
| `bloodstack-queue` | `ac8ad66` | 0.3.0 | PASS, 30 passed |
| `bloodstack-realtime` | `a2b18a2` | 0.1.0 | PASS, 36 passed |
| `bloodstack-release` | `4eeec86` | 0.1.0 | PASS, 24 passed |
| `bloodstack-rpc` | `8248221` | 0.1.0 | **FAIL** (check + test), 38 passed before failure |
| `bloodstack-template` | `cdf8682` | 0.3.0 | PASS, 46 passed |
| `bloodstack-workflow` | `2447883` | 0.1.0 | PASS, 22 passed |

Also in the same run (local-only then; published as public
pre-releases later on 2026-12-31, so this list is the run's
snapshot, not a current local-only list): PASS — `bloodstack-authz`
(21), `bloodstack-crdt` (27), `bloodstack-edge` (11),
`bloodstack-genui` (24), `bloodstack-grpc` (39),
`bloodstack-image` (24), `bloodstack-payments` (24),
`bloodstack-pdf` (18), `bloodstack-sso` (21),
`bloodstack-storage` (19), `bloodstack-sync` (25),
`bloodstack-test` (33), `bloodstack-wasm` (20).
**FAIL** — `bloodstack-graphql`, `bloodstack-lint`,
`bloodstack-search`, `bloodstack-ssh`. Skipped (no package
manifest yet): `bloodstack-submissions`. Created after the run,
no result yet: `bloodstack-reference-app`, `create-bloodstack`.

Known documentation lag found while checking the public heads:
the changelogs of `bloodstack-mail` and `bloodstack-queue`
topped out at 0.1.0 while their public manifests said
0.2.0 / 0.3.0, and `bloodstack-otel` had no CHANGELOG. Locally,
all three now carry a `CHANGELOG.md` with an Unreleased section
(checked 2026-12-31); that closes nothing by itself — the
freeze-version entry with date and tested toolchain still has to
land and agree with the release, per the checklist below.

## Public CI workflow template for packages

Per the 21:05 WIB audit, upstream package workflows are one of two
variants: 15 green (anomalyco Blood asset, `blood check`+`blood test`
only) and 20 red at install (404 `0xLulzSec/Blood` asset, check/test
skipped); all float `actions/checkout@v4`. The pinned template every
repo should carry: `actions/checkout@11d5960a326750d5838078e36cf38b85af677262`
`# v4.4.0`, `persist-credentials: false`, `permissions: contents: read`,
runner `ubuntu-24.04`, timeout set, Blood 0.0.28 from
`anomalyco/blood` asset `blood-0.0.28-linux-x86_64.tar.gz` verified
against SHA256 `6722f48ec0407017595c0539682077132385607710f1657e3766884a6483365b`
before extraction, then `blood check .` + `blood test .` inside the
package clone, plus `ci-smoke.sh`/`release-gate.sh`/`sha256sum -c
SHA256SUMS` where those files exist in that repo. Local hardening
branches implementing this are IN_QC (pdf/wasm BLOCKED), not public
evidence. Once a package's first green run exists on a tagged commit,
link that run from the package README and the umbrella status table;
a badge alone, without a reachable run record, is not evidence.

## Owner checklist: Published (pre-release) → Shipped

Per package, in order. Tag and release creation are owner actions
in the hosting UI or an authenticated local checkout; they are
deliberately not automated from the umbrella repository.

- [ ] Chase every red private-CI result to green on Blood 0.0.28
      (all eight are public pre-releases now: `bloodstack-dbtools`,
      `bloodstack-graphql`, `bloodstack-lint`, `bloodstack-mail`,
      `bloodstack-orm`, `bloodstack-rpc`, `bloodstack-search`,
      `bloodstack-ssh`), and get a first result for the two that
      were not in the run (`blood-security`, `create-bloodstack`).
      A dated private result, green or red, is not a current
      suite verdict; rerun on the freeze head.
- [ ] README with honest limits (including no pinned install
      command naming a tag that does not exist yet), CHANGELOG
      current with the freeze manifest version, tested toolchain
      stated.
- [ ] Land the pinned `.github/workflows/ci.yml` (IN_QC locally; pdf/wasm BLOCKED);
      confirm a green public run on `main`.
- [ ] Generate the repo-file `SHA256SUMS` (every tracked file
      except itself) and commit it before tagging; generate
      `<package>-vX.Y.Z.sha256` over the release artifacts only
      after the archive/SBOM exist, and attach it to the release
      without committing it (RELEASE-GATE item 3).
- [ ] Create tag `vX.Y.Z` on the exact commit the changelog
      describes.
- [ ] Publish the release for that tag: changelog entry repeated,
      toolchain version stated, `SHA256SUMS` attached.
- [ ] Confirm the public CI run for the tagged commit is green
      and link it from the package README.
- [ ] Flip the umbrella README / ROADMAP / STATE rows to
      ✅ Shipped with tag, release, and CI links — only then.

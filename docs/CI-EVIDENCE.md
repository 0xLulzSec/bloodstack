# CI Evidence and the Shipped Gate

Status labels in this repository follow evidence, not intention.
The canonical gate definition is [RELEASE-GATE.md](RELEASE-GATE.md);
this file records the current gate evidence (2027-01-01) and,
below it, the dated 2026-12-31 evidence snapshot and owner
checklist. Counts in the dated private-run
snapshot below describe that run only: suites have grown since,
so do not quote those counts as current suite sizes (run
`blood test --list` in a package for its current suite).

## Current evidence — 2027-01-01 (Blood 0.0.29)

All 33 listed packages and the separately counted reference app
meet the gate: public repository, tag at the released version,
published release, `SHA256SUMS` at the tag, and a successful
public CI run on `refs/tags/<tag>`. The per-package evidence
(tag commit, head, CI run URL, release and checksum URLs) is
recorded in [../gate-evidence.json](../gate-evidence.json),
collected from public sources by
`tools/collect_gate_evidence.py`, and folded into
[../packages.json](../packages.json) by
`tools/gen_packages_docs.py`; `tools/validate_packages.py
--mode gate` verifies every Shipped claim on the scanned
surfaces against that recorded evidence.

Heads in the run tables below are historical run heads from the dated private run, not current verified heads.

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
5. **Checksums manifest** — a `SHA256SUMS` file (algorithm named)
   covering every published artifact, attached to the release and
   committed in the repository. A checksum proves a download matches
   what was published; it does not prove who published it, and no
   release claims signing until signing actually ships.
6. **Fail-closed security posture** — safe defaults on, declared
   capabilities only, no secrets in repository or artifacts, and
   audit status stated plainly wherever cryptography or TLS is used.

Until all six hold, the honest labels are:

| Label | Meaning |
|---|---|
| 📦 **Published (pre-release)** | Verified public repository (7 core packages only, heads in BASELINE.json); the shipped gate is not yet fully met. Non-core and reference-app listings are listed, head unverified, not Published |
| 🔨 **In progress** | Shipped gate not yet met, whatever the publication state (including a red result to chase); a verified public package is also 📦 Published, an unverified listing is labeled listed/head-unverified |
| 🗓️ **Planned** | On the roadmap with a phase and exit criteria; not started |
| ⚠️ **Experimental** | Works, but API or behavior may change without notice |
| ✅ **Shipped** | Every gate item above holds and is publicly checkable |

**Historical snapshot, 2026-12-31: at that date no Bloodstack
package met the full gate, so none was labeled Shipped**
(superseded by the 2027-01-01 evidence above). Seven core packages are verified Published (pre-release); 26 listed packages are head-unverified (docs/FREEZE.md); none is Shipped.
(pre-release) — wave 3's eighteen landed 2026-12-31 — and the
reference app is listed, head unverified (🔨 gate not met, version/head unrecorded). Public-CI
update (audit 2026-12-31 18:49 WIB): 15 of 35 public repos carry
`.github/workflows/ci.yml` — 13 pass, 2 fail
(`bloodstack-deploy`, `bloodstack-release`) — and 20 have none.
That dated snapshot supersedes "no public CI workflow yet"
wording in the historical evidence below; item 2 (green CI on the
exact tagged commit) stays open because no tags exist.
and the tables in [README.md](../README.md), [STATE.md](../STATE.md),
and [ROADMAP.md](../ROADMAP.md) say so. Prepared `ci.yml` files
cover a fifteen-package CI-prep subset, and pinned wave-3 + umbrella prep files now
exist locally in local CI-prep files (not yet landed; no public link) (18 packages +
umbrella, installer checksum and action SHA pinned); none of them is
landed in a package repository yet, so item 2 stays open.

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
- A documentation-integrity workflow for the umbrella
  (`.github/workflows/ci.yml`: required files present, internal
  links resolve, gate text present) is prepared and its checks pass
  locally, but the GitHub integration used for snapshot pushes
  cannot write workflow files (403 on tree creation, 2026-12-31),
  so it is **not yet in the public repository**. Adding it is an
  owner action. It would prove documentation consistency only; it
  does not test any package.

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

The pinned template lives in local CI-prep files (not yet landed; no public link): one
generated `ci.yml` per wave-3 package (18) plus the umbrella,
regenerated from `ci-prep/generate.py` so the copies cannot drift
by hand. Each package repository should carry its file as
`.github/workflows/ci.yml`. Pins, all fail-closed:

- `actions/checkout@11d5960a326750d5838078e36cf38b85af677262`
  `# v4.4.0` (full SHA, never a movable tag),
  `persist-credentials: false`, `permissions: contents: read`,
  runner `ubuntu-24.04`.
- Blood `0.0.28` exactly: the installer is downloaded from a pinned
  `anomalyco/blood` commit, its SHA-256
  (`2e2c0e901fda87443130bc45e69678974c581a466e645b441b3dc0d0dfe44ab8`)
  is verified before it runs — no `curl … | sh` from a moving URL —
  then `--version 0.0.28` and a `blood --version` check that fails
  the run on any other version, before `blood check` / `blood test`.
- A tag-only `release-gate` job: tag = manifest version, changelog
  carries the version and the tested toolchain, the repo-file
  `SHA256SUMS` verifies every tracked file except itself, and a
  deterministic archive rebuilt from the tagged tree (`git archive`,
  `.git` excluded, `SHA256SUMS` included, `gzip -n`) matches the
  release-asset checksum file `<package>-vX.Y.Z.sha256` — see
  RELEASE-GATE item 3 for the single definition.

Honest caveats, stated up front (detail and provenance in
local CI-prep files (not yet landed; no public link)):

- The installer checksum and checkout SHA were quoted from public
  sources on 2026-12-31 and must be recomputed/re-resolved from
  upstream before landing; a wrong pin fails the run, it never
  passes silently.
- The Blood installer has **not yet been proven inside GitHub
  Actions** for these repositories; the first run in each
  repository is the proof, and a red install step is a real result
  to fix, not to bypass.
- Blood is pre-alpha (0.0.28 at this writing) with no compatibility
  guarantee. An unpinned "latest" run proves nothing repeatable.

Once a package's first green run exists on a tagged commit, link
that run from the package README and from the umbrella status
table; a badge alone, without a reachable run record, is not
evidence.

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
- [ ] Add `.github/workflows/ci.yml` from local CI-prep files (not yet landed; no public link);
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

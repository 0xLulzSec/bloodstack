# CI Evidence and the Shipped Gate

Status labels in this repository follow evidence, not intention.
This file defines the gate, records the evidence checked on
2026-12-31, and gives the checklist that moves a package through it.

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
| 📦 **Published (pre-release)** | Public repository exists; the shipped gate is not yet fully met |
| 🔨 **In progress** | Local only, or public with a red CI result to chase |
| 🗓️ **Planned** | On the roadmap with a phase and exit criteria; not started |
| ⚠️ **Experimental** | Works, but API or behavior may change without notice |
| ✅ **Shipped** | Every gate item above holds and is publicly checkable |

**As of 2026-12-31, no Bloodstack package meets the full gate, so
none is labeled Shipped.** Fifteen packages are Published
(pre-release); the rest are In progress. Three further repositories (`bloodstack-edge`, `bloodstack-sso`, `bloodstack-sync`) were created on 2026-12-31 but were still empty when checked, so they stay In progress until content lands. That is the accurate
state, and the tables in [README.md](../README.md) and
[ROADMAP.md](../ROADMAP.md) say so.

## Evidence checked on 2026-12-31

- Public repositories under `0xLulzSec` were enumerated and each
  `main` head verified against the local sync record. Heads match.
- No package repository carries a `.github/workflows/` CI workflow
  yet, so there is no public CI run to link. Item 2 is open for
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

| Package | Public head | Version (manifest) | Private CI |
|---|---|---|---|
| `blood-security` | `efedede` | 0.3.0 | not in run |
| `bloodstack-ai` | `f35ef6e` | 0.1.0 | PASS, 27 passed |
| `bloodstack-auth` | `1b768ed` | 0.3.0 | PASS, 40 passed |
| `bloodstack-dbtools` | `d1ae202` | 0.1.0 | **FAIL** (check + test), 3 passed before failure |
| `bloodstack-deploy` | `0e18975` | 0.1.0 | PASS, 35 passed |
| `bloodstack-i18n` | `11bce5f` | 0.2.0 | PASS, 33 passed |
| `bloodstack-mail` | `0a47522` | 0.2.0 | **FAIL** (check + test), 0 passed |
| `bloodstack-orm` | `68b55f7` | 0.2.0 | **FAIL** (test), 30 passed before failure |
| `bloodstack-otel` | `c0f3f5c` | 0.1.0 | PASS, 24 passed |
| `bloodstack-queue` | `38a154f` | 0.3.0 | PASS, 30 passed |
| `bloodstack-realtime` | `a2b18a2` | 0.1.0 | PASS, 36 passed |
| `bloodstack-release` | `4eeec86` | 0.1.0 | PASS, 24 passed |
| `bloodstack-rpc` | `8248221` | 0.1.0 | **FAIL** (check + test), 38 passed before failure |
| `bloodstack-template` | `4459ad4` | 0.2.0 | PASS, 46 passed |
| `bloodstack-workflow` | `2447883` | 0.1.0 | PASS, 22 passed |

Local-only packages in the same run: PASS — `bloodstack-authz`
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

Known documentation lag found while checking: the changelogs of
`bloodstack-mail` and `bloodstack-queue` still top out at 0.1.0
while their manifests say 0.2.0 / 0.3.0, and `bloodstack-otel`
has no CHANGELOG yet. Each is a gate item 1 / 4 fix, tracked in
the checklist below.

## Public CI workflow template for packages

Each package repository should carry this workflow (adapted only
in the package name). Honest caveats, stated up front:

- The Blood installer step uses the same install script as the
  README quickstart. It has **not yet been proven inside GitHub
  Actions**; the first run in each repository is the proof, and a
  red install step is a real result to fix, not to bypass.
- Blood is pre-alpha (0.0.28 at this writing) with no compatibility
  guarantee. Pin the toolchain version in the workflow and in the
  changelog; an unpinned "latest" run proves nothing repeatable.
- The workflow fails closed: install failure, `blood check`
  failure, or `blood test` failure each fail the run. No step is
  allowed to pass silently.

```yaml
name: CI
on:
  push:
    branches: [main]
    tags: ["v*"]
  pull_request:
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Install Blood (pinned)
        run: |
          curl -fsSL https://blood-lang.org/install.sh | sh
          blood --version
      - name: Check
        run: blood check
      - name: Test
        run: blood test
```

Once a package's first green run exists on a tagged commit, link
that run from the package README and from the umbrella status
table; a badge alone, without a reachable run record, is not
evidence.

## Owner checklist: Published (pre-release) → Shipped

Per package, in order. Tag and release creation are owner actions
in the hosting UI or an authenticated local checkout; they are
deliberately not automated from the umbrella repository.

- [ ] Chase every red private-CI result to green on Blood 0.0.28
      (`bloodstack-dbtools`, `bloodstack-mail`, `bloodstack-orm`,
      `bloodstack-rpc` first — they are public).
- [ ] README with honest limits, CHANGELOG current with the
      manifest version, tested toolchain stated
      (`bloodstack-mail`, `bloodstack-queue`, `bloodstack-otel`
      are the known fixes).
- [ ] Add `.github/workflows/ci.yml` from the template above;
      confirm a green public run on `main`.
- [ ] Generate `SHA256SUMS` over the release artifacts (or, for a
      source-only release, over a deterministic source archive)
      and commit it.
- [ ] Create tag `vX.Y.Z` on the exact commit the changelog
      describes.
- [ ] Publish the release for that tag: changelog entry repeated,
      toolchain version stated, `SHA256SUMS` attached.
- [ ] Confirm the public CI run for the tagged commit is green
      and link it from the package README.
- [ ] Flip the umbrella README / ROADMAP / STATE rows to
      ✅ Shipped with tag, release, and CI links — only then.

# Registry readiness

How Bloodstack packages get discovered, listed, and installed through
the public Blood ecosystem registries and directories — and the one
metadata standard every Bloodstack package meets before any submission.

Status: **preparation only.** No submission has been made from this
document. Every entry below is a draft for maintainer review and an
explicit go-ahead before anything is sent anywhere.

Verified against the sources at the end of this document on
2026-12-31. Registry rules move while Blood is pre-alpha, so re-check
each source on the day of an actual submission.

## The landscape, honestly

Blood itself has **no central registry**. The official package guide
says it plainly: run `blood new mylib --lib`, push to Git, tag a
release, and consumers add it with
`blood pkg add github:owner/mylib@v0.1.0` (`--path` selects a
subfolder). First-party packages resolve by short name at the
compiler's own release tag; everything else is a Git source pinned in
`package.lock`.

Discovery and trust therefore live in community layers around that
Git-based core. Four matter for Bloodstack, and they are not
interchangeable:

| Layer | What it is | How a package gets in | What it proves |
|---|---|---|---|
| [bloodbank](https://github.com/consolelabs/bloodbank) (Console Labs) | Auto-discovered directory; each library is installed into a fresh project and type-checked in a sandbox, daily | No submission: discovery finds public GitHub repositories, then listing rules filter them | The install command works and the package type-checks on a stated Blood version. Explicitly not a security review |
| [blood.supply registry](https://blood.supply/registry/) | Publish-and-index registry over public GitHub tags; search and install commands are public | Signed-in submission of repository + tag (+ optional subdirectory); the registry rechecks the commit before publication | A stable tagged release exists with a literal manifest and a license; install commands pin a full commit |
| [awesome-blood](https://github.com/hashgraph-online/awesome-blood) / HOL Blood Registry | Curated catalog; merged entries get a registry page and a nightly source scan with a score | One-line catalog entry by pull request, maintainer review; optional `blood-resource.json` manifest | A human reviewed the listing; the scan reports findings for one commit and never runs the code. A listing needs a complete scan, not a minimum score |
| [thorn-packages](https://github.com/anomalyco/thorn-packages) | Thorn's default registry: JavaScript recipes that build command-line tools from source | A recipe directory (`package.json` + `default.js` + `resolve.js`) contributed to that repository | A tool builds from upstream source for any requested version, on declared platforms |

The practical consequence: **a Bloodstack library needs no thorn
entry** — thorn installs tools, not Blood libraries — and **no
registry replaces the Git tag**. The tag, the manifest, and the
repository metadata are the submission; registries only index them.

## Requirements per registry

### bloodbank — be discoverable, be a library, type-check

Discovery is automatic and daily. Candidate repositories come from
code search for `package.blood`, repository search (`topic:blood-lang`,
the `blood-lang` name search, and READMEs showing `package.blood`,
`blood pkg add`, or `blood check`), and a community list. Forks,
archived, and private repositories are skipped, as are repositories
with more than 200 package manifests.

A discovered package is listed only when all of these hold:

- **It is a library.** The manifest has no `entry`, and the package
  name is lowercase words joined by `_` or `.`
  (`^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)*$`) — the shape Blood requires
  of fetched packages. A program in the same repository makes its
  sibling libraries listable only when each sibling manifest documents
  itself (a leading `///` description) and the sibling count stays
  small; the safe shape is one library per repository, examples in
  their own workspace member.
- **The manifest is literal.** Discovery parses `Package { ... }`
  text, not Blood code: `name`, `version`, `entry`, `caps`, `ffi`,
  `toolchain`, and `deps` are read as literals, and the description
  comes from leading `///` comment lines. A computed manifest is
  invisible.
- **The path is ordinary.** Manifests under `examples/`, `tests/`,
  `fixtures/`, `vendor/`, `bench/`, `demos/`, and similar folders are
  skipped, as are paths with unusual characters.
- **It installs and type-checks.** The checker runs the generated
  install command (`blood pkg add github:owner/repo@<tag>`, plus
  `--path` for a subfolder, `--name` when the repository name differs
  from the package name, and capability/FFI flags the type-checker
  asks for) in a sandbox, then type-checks. Results are published as
  works / fails check / won't install / not checked, per Blood
  version. The newest plain semantic-version tag (`v1.2.3` or
  `1.2.3`; prereleases do not count) is the checked ref, so **tag
  stable releases** and keep the default branch type-checking too.
- **Capabilities are grantable.** If the library needs host access,
  the checker derives the `--caps` / `--allow-ffi` /
  `--allow-callback` flags a consumer must pass and shows them.
  Declaring the smallest true `caps` set in the manifest keeps that
  ask honest and small.

There is nothing to submit and no account to create. Readiness is
entirely a property of the repository.

### blood.supply — tagged release, literal manifest, signed-in submit

Publishing a release takes three steps:

1. A literal `Package { ... }` in `package.blood` in a **public
   GitHub repository**, including a license and a short description
   in a leading `///` comment.
2. A **stable tag** such as `v0.1.0`. An explicit manifest `version`
   must match the tag without its optional `v`. New releases need
   new versions; a package keeps its repository and directory.
3. Sign in and submit repository, tag, and optional subdirectory,
   checking the commit and manifest in the preview before
   publishing. Any signed-in user can index an existing public tag;
   the listing identifies the upstream repository, and the registry
   rechecks the commit before publication.

Naming: short names belong to the Blood toolchain. A community ID
combines the GitHub owner and the Blood package name
(`owner/package_name`), and its install command pins a full Git
commit and selects the package directory. Capabilities and native
FFI shown on an entry come from the manifest, dependencies can add
permission requests, and no permission is granted automatically —
consumers are told to run their own dry run
(`blood pkg add ... --dry-run --json`) and review each request.

### awesome-blood / HOL — one factual line, review, nightly scan

The catalog README is the reviewed source; `blood.json` is generated
from it after merge and must not be edited by contributors. Rules
that shape a submission:

- **Scope:** only Anomaly's Blood. Link the canonical repository or
  project page over HTTPS — no shorteners, tracking parameters,
  credentials in URLs, mirrors, or redirects. Search first; no
  duplicate name or URL.
- **Entry format:** exactly one Markdown list line,
  `- [Name](REGISTRY.md) - Concise one-sentence description.` — factual,
  one sentence, no HTML, badges, or ranking claims, placed in the
  most specific existing section, alphabetically sorted
  case-insensitively. Sections are fixed: Official, Documentation,
  Compiler & Toolchain, Standard Library & Packages, Editor & IDE,
  Command-Line Tools, Examples & Demos, Benchmarks & Verification,
  Community, Articles & Media.
- **Quality bar:** a substantive resource with clear authorship.
  Placeholder repositories, copied upstream docs, unsourced
  performance claims, and promotional text that omits Blood's
  pre-alpha status are rejected. Nothing may describe Blood, its
  ownership checker, cryptography, or TLS as production-ready.
- **Pull request body:** the resource URL, the canonical
  `blood-resource.json` URL when one exists, the section, why the
  resource is useful, and how its relevance to Anomaly's Blood and
  public accessibility were verified. Upstream also requires the
  pull request author to star the catalog and scanner repositories
  before merge (an automated status checks this) — an owner action,
  never done silently on someone's behalf.
- **Scan:** every added or changed GitHub project is scanned; the
  status passes when each scan completes, and the score (0–100:
  security behaviour, package conformance, dependencies, powers and
  native code, maintenance, transparency) is advice for reviewers,
  not a gate. After merge, the project gets a HOL registry page
  within minutes, a nightly scan, and an optional owner claim and
  README badge. The scanner reads files only; it never builds or
  runs the project, and a clear result is not a security audit.

Scanner findings worth designing out in advance (the standard below
covers each): tests present, `toolchain` pinned in the root manifest
or workspace, `package.lock` committed, `.blood/` in `.gitignore`,
dependencies pinned by tag or revision rather than branch, GitHub
Actions pinned by full commit with least-privilege permissions, and
`README.md`, `LICENSE`, and `SECURITY.md` at the repository root.

The optional **`blood-resource.json`** manifest (spec 1.2.0) is
author-supplied metadata kept at the resource root. Required:
`specVersion`, `name` (2–100 chars), `kind`, `summary` (one factual
sentence, 20–280 chars, ending in a period), and canonical HTTPS
`url`. Recommended for packages: `version`, `repository`, `license`
(SPDX), `icon`, `blood.testedVersions` (exact versions, more honest
than a range while Blood is pre-alpha), `platforms`, `maturity`,
`topics` (≤12 lowercase slugs), `maintainers` (GitHub logins),
`usage`, `safety.notes`, and the 1.2.0 `packages` array (`path`,
`releaseTag` pattern such as `v{version}`, and `access` entries with
a reason per capability kind). Unknown properties are rejected;
validate offline before submitting. A manifest never bypasses
review, and its commands are display data that consumers must not
execute.

### thorn-packages — only for shipped command-line tools

Thorn installs tools from JavaScript recipes; a pure Blood library
has no thorn entry, and adding one would be a category error. When a
Bloodstack package ships a CLI binary worth installing through
thorn, its recipe directory must meet that registry's two defining
rules — **build from source** and **never hardcode versions** — plus:

- `package.json` with accurate `description`, HTTPS `homepage`,
  SPDX `license`, `build` (`source`; `binary`/`bootstrap` only for
  seed packages that break a build cycle), and optional `platforms`
  (`linux-amd64`, `linux-arm64`, `darwin-arm64`, `windows-amd64`,
  and the other names the registry validates; omit only when every
  platform works).
- `default.js` reads `thorn.version` and builds whatever version was
  requested from upstream source inside the sandbox; numbered recipe
  files (`MAJOR.js`, `MAJOR.MINOR.js`) only where build instructions
  genuinely change. No literal version, no per-release checksum
  table: prefer upstream's published checksum file
  (`source.checksums`), otherwise let the consumer's `thorn.lock`
  record the fetched digest. Never fall back silently from a failed
  source build to a prebuilt binary, and never depend on host
  userland libraries — every linked library is declared in
  `requires`.
- `resolve.js` discovers upstream releases for the index and returns
  `{ versions, aliases? }`; it runs for maintainers, never in the
  CLI. `.index/<name>.json` is generated (`./registry index`) and
  committed with the recipe, without `"fixed": true` on versioned
  packages.
- Verification before committing: a real build with `THORN_CACHE=0`
  and a fresh `THORN_HOME`, the installed program run, an explicit
  `name@x.y.z` request proven (not only latest), then
  `./registry check`, `./registry index --check`, and the resolver
  tests. A `delegate` rule in `package.json` can route versions to
  an upstream-maintained `thorn.js` instead, with ownership
  confirmed in review.

## The Bloodstack package metadata standard

One set of facts, declared once per surface, identical everywhere.
A package is registry-ready when every row below is true; the
checklist after it is how that gets proven.

| Fact | Canonical home | Rule |
|---|---|---|
| Package name | `package.blood` `name` | Lowercase fetched-package shape: `[a-z][a-z0-9_]*` segments joined by `_` or `.`, ≤128 chars. Repository name may differ (hyphens are fine there); install commands then carry `--name` |
| Description | Leading `///` comment in `package.blood` | One factual sentence. The same sentence, adapted only for length limits, is the GitHub description, the `blood-resource.json` `summary`, and the catalog entry description |
| Version | `package.blood` `version` + Git tag | Semantic versioning; tag is `v<version>` exactly, stable tags only for registry releases; a new release is a new version, never a moved tag |
| Toolchain | `package.blood` or `workspace.blood` `toolchain` | Exact tested Blood version, no `v` prefix. Release notes and `blood.testedVersions` state the same version |
| Capabilities | `package.blood` `caps` | Always explicit — `[]` for none — and the smallest true set. Fetched packages get nothing by default, so an omitted `caps` is an undeclared ask. FFI and callbacks are declared the same way, with the bridge named and pinned in the README |
| Dependencies | `package.blood` `deps` / `grants` + committed `package.lock` | Every dependency pinned by tag or full revision, never a branch; transitive access granted explicitly per `via` chain; lockfile committed so contents are reproducible |
| Library shape | Repository layout | A library package has **no `entry` and no `main`**. Examples and demos live in their own workspace member or folder with their own manifest, so the library stays listable and its capability ask stays minimal |
| License | `LICENSE` at root | MIT, unmodified, matching the SPDX expression declared in every registry surface |
| README | `README.md` at root | Install command with the pinned tag, quickstart, declared capabilities and dependencies, honest limitations including Blood's pre-alpha status and any unaudited-crypto boundary, security reporting route, license. The README shows `blood pkg add` (a discovery signal) and states listing status truthfully: not yet listed / submitted / listed, whichever is true |
| Trust files | Repository root | `SECURITY.md`, `CHANGELOG.md` (one entry per release, tested toolchain stated), `.gitignore` covering `.blood/`, tests in-repo passing with `blood test` on the pinned toolchain |
| GitHub metadata | Repository settings | Public, not a fork, not archived; `blood-lang` topic set; description is the canonical sentence; homepage is the canonical project page; Actions pinned by full commit SHA with least-privilege permissions |
| Resource manifest | `blood-resource.json` at root | Spec 1.2.0, validated offline, fields mirroring the rows above; no tokens, private URLs, or personal data; usage commands are display text with pinned versions |
| Thorn recipe | Only for CLI tools | Per the thorn section above; libraries skip this row and say so in their release notes rather than inventing an entry |

Canonical library manifest shape:

```blood
/// One factual sentence describing what the package does.
Package {
    name: "bloodstack_example"
    version: "0.1.0"
    toolchain: "0.0.28"
    caps: []
    deps: []
}
```

Install command consumers copy (tag pinned, name explicit when the
repository name differs):

```sh
blood pkg add github:0xLulzSec/bloodstack-example@v0.1.0 --name bloodstack_example
```

## Submission checklist

Nothing here runs itself. Each box is checked by a person, in order,
and the submission steps wait for an explicit maintainer go-ahead.

### Preflight (repository)

- [ ] Manifest matches the standard above: literal `Package`,
      `///` description, lowercase name, `version`, exact
      `toolchain`, explicit minimal `caps`, pinned `deps`.
- [ ] Library shape confirmed: no `entry`/`main` in the library
      package; examples in their own member.
- [ ] `blood check` and `blood test` pass on the pinned toolchain;
      the quickstart runs as written.
- [ ] Clean-room install proven: in a fresh Blood project,
      `blood pkg add github:0xLulzSec/<repo>@v<version> --name <name>`
      (plus only the capability flags the README declares), then
      `blood check` passes. This is the exact path bloodbank and
      blood.supply consumers take.
- [ ] `README.md`, `LICENSE`, `SECURITY.md`, `CHANGELOG.md`,
      `package.lock`, `.gitignore` with `.blood/` all at root and
      current; listing status in the README is truthful.
- [ ] `blood-resource.json` written from the same facts and
      validated offline against spec 1.2.0.
- [ ] GitHub settings: public, `blood-lang` topic, canonical
      description and homepage; Actions pinned, least-privilege.
- [ ] Duplicate check: the name and URL appear in no target
      registry yet (search each one; an auto-discovered bloodbank
      entry may already exist).

### Release

- [ ] Changelog entry finalized with the tested toolchain version.
- [ ] Stable tag `v<version>` pushed, matching the manifest
      `version` exactly. The tag is never moved afterward.

### Submit (only on explicit go-ahead, in this order)

- [ ] **bloodbank:** nothing to send. After the topic/README signals
      and tag are live, wait for the daily discovery run, then verify
      the entry shows the expected install command and a works
      result on the current Blood version. A fails-check or
      won't-install result is a release bug: fix, bump, re-tag.
- [ ] **blood.supply:** sign in, submit repository + tag (+
      subdirectory when applicable), and verify the preview's commit,
      manifest, description, license, and capability ask before
      publishing. Confirm the community ID and the pinned-commit
      install command on the published entry.
- [ ] **awesome-blood / HOL:** one-line entry in the correct
      section, alphabetically placed; pull request body carries the
      resource URL, manifest URL, section, usefulness, and
      verification notes. The author-star requirement and any owner
      claim or badge are owner actions, decided by the maintainer.
      After merge, verify the HOL page, the nightly scan result, and
      that findings match expectations.
- [ ] **thorn-packages:** only when the package ships a CLI tool.
      Recipe, `resolve.js`, generated index, and the registry's own
      checks (`./registry check`, `./registry index --check`, fresh
      explicit-version build) all pass before the contribution is
      proposed.

### After listing

- [ ] README listing status updated to the truth, with registry
      links; no badge or claim appears before the listing it
      describes.
- [ ] Each new release repeats preflight + release, then a new
      blood.supply submission for the new tag; bloodbank rechecks
      automatically on tag, commit, or Blood-version change; the
      catalog entry changes only when its one line stops being true.

## Draft entries — Bloodstack umbrella

The umbrella repository is documentation and standards, not an
installable package: it has no `package.blood`, so bloodbank and
blood.supply have nothing to index, and thorn does not apply. Its
one registry surface is the curated catalog.

**awesome-blood draft** (section: Standard Library & Packages;
maintainers may place an ecosystem umbrella under Community instead —
the line itself does not change):

```markdown
- [Bloodstack](https://github.com/0xLulzSec/bloodstack) - Application layer for Blood Lang: ecosystem map, package standards, roadmap, and registry readiness for frameworks, integrations, and tools in pure Blood.
```

**`blood-resource.json` draft** (for the umbrella repository root,
when the maintainer chooses to add it):

```json
{
  "$schema": "https://raw.githubusercontent.com/hashgraph-online/awesome-blood/main/schema/blood-resource-v1.2.0.schema.json",
  "specVersion": "1.2.0",
  "name": "Bloodstack",
  "kind": "other",
  "summary": "Application layer for Blood Lang: ecosystem map, package standards, roadmap, and registry readiness for frameworks, integrations, and tools in pure Blood.",
  "url": "https://github.com/0xLulzSec/bloodstack",
  "repository": {
    "type": "git",
    "url": "https://github.com/0xLulzSec/bloodstack"
  },
  "license": "MIT",
  "maturity": "experimental",
  "topics": ["ecosystem", "framework", "packages", "standards"],
  "maintainers": [{ "github": "0xLulzSec" }],
  "safety": {
    "notes": [
      "Blood is early pre-alpha with no backward-compatibility guarantee before 1.0, and its cryptography and TLS are unaudited."
    ]
  }
}
```

Readiness notes: `SECURITY.md` at the root and the truthful listing
status line are the preflight items to confirm before this draft is
used. The summary is deliberately a description of what exists
(standards and roadmap), not of planned packages.

## Draft entries — bloodstack-template

Current state, checked 2026-12-31: public repository, MIT license,
README with install and quickstart, test suite in-repo, manifest
`name: "bloodstack_template"`, `version: "0.1.0"`. Three changes
come before any submission, because today the package reads as a
program rather than a library:

1. **Library shape.** The manifest carries
   `entry: "bloodstack_template.main"` and `caps: [.Stdio]` for its
   example program. Move the example into its own workspace member,
   drop `entry` from the library manifest, and set `caps: []` — the
   template engine itself needs no host access. Until then,
   bloodbank's library rule excludes it.
2. **Manifest metadata.** Add the leading `///` description and the
   exact tested `toolchain` pin (the README states Blood 0.0.28+;
   the pin names the version actually tested).
3. **Release tag.** No `v0.1.0` tag exists yet. blood.supply needs
   the stable tag, and bloodbank checks the newest stable tag, so
   tagging is part of readiness, not an afterthought. Root
   `SECURITY.md`, `CHANGELOG.md`, `package.lock`, and the
   `blood-lang` topic complete the preflight.

**Target manifest:**

```blood
/// Jinja-style template engine in pure Blood: autoescaping, inheritance, includes, loops, conditionals, and filters.
Package {
    name: "bloodstack_template"
    version: "0.1.0"
    toolchain: "0.0.28"
    caps: []
}
```

**Expected bloodbank entry** (automatic once discoverable): install
command `blood pkg add github:0xLulzSec/bloodstack-template@v<version> --name bloodstack_template  # hypothetical shape only: no such tag exists yet`,
no capability or FFI flags, checked by install + type-check on the
current Blood version.

**blood.supply draft:** repository `0xLulzSec/bloodstack-template`,
tag `v0.1.0`, no subdirectory; expected community ID
`0xLulzSec/bloodstack_template` (confirm exact casing in the submit
preview), description and license read from the manifest and
repository, capability ask: none.

**awesome-blood draft** (section: Standard Library & Packages):

```markdown
- [bloodstack-template](https://github.com/0xLulzSec/bloodstack-template) - Jinja-style template engine in pure Blood with autoescaping, layout inheritance, includes, loops, conditionals, and filters.
```

**`blood-resource.json` draft** (for the package repository root):

```json
{
  "$schema": "https://raw.githubusercontent.com/hashgraph-online/awesome-blood/main/schema/blood-resource-v1.2.0.schema.json",
  "specVersion": "1.2.0",
  "name": "bloodstack-template",
  "version": "0.1.0",
  "kind": "package",
  "summary": "Jinja-style template engine in pure Blood with autoescaping, layout inheritance, includes, loops, conditionals, and filters.",
  "url": "https://github.com/0xLulzSec/bloodstack-template",
  "repository": {
    "type": "git",
    "url": "https://github.com/0xLulzSec/bloodstack-template"
  },
  "license": "MIT",
  "blood": {
    "testedVersions": ["0.0.28"],
    "notes": "Blood is pre-alpha; exact-version compatibility is not guaranteed before Blood 1.0."
  },
  "platforms": ["linux", "macos", "windows", "wasm"],
  "maturity": "experimental",
  "topics": ["templates", "html", "jinja", "ssr"],
  "maintainers": [{ "github": "0xLulzSec" }],
  "packages": [
    { "path": ".", "releaseTag": "v{version}", "access": [] }
  ],
  "usage": {
    "summary": "Add the package at its pinned release tag, then render templates through the documented engine API.",
    "commands": [
      {
        "label": "Add dependency",
        "command": "blood pkg add github:0xLulzSec/bloodstack-template@v<version> --name bloodstack_template  # hypothetical shape only: no such tag exists yet"
      }
    ]
  },
  "safety": {
    "notes": [
      "Output is HTML-escaped by default; the raw filter disables escaping for the value it is applied to.",
      "Blood is early pre-alpha and its cryptography and TLS are unaudited; this package uses neither."
    ]
  }
}
```

**thorn-packages:** not applicable — a library, not a command-line
tool. No recipe is drafted, on purpose.

Platforms in the draft (`linux`, `macos`, `windows`, `wasm`) follow
from pure Blood with no FFI and no capabilities; confirm each one
the release actually tests before submitting, and trim the list to
the tested set.

## Sources

Checked 2026-12-31; re-check before submitting.

- Blood package guide (`anomalyco/blood`, `docs/guide/packages.md`):
  manifest fields, capability grants, Git-based publishing, no
  central registry.
- [bloodbank](https://github.com/consolelabs/bloodbank) README and
  indexer (`discover.mjs`, `rules.mjs`, `manifest.mjs`) at commit
  `02bc9c3`: discovery signals, library rule, literal-manifest
  parsing, install/type-check results.
- [blood.supply documentation](https://blood.supply/docs/),
  package registry section: publish steps, community IDs,
  pinned-commit install commands, permission review.
- [awesome-blood](https://github.com/hashgraph-online/awesome-blood)
  `CONTRIBUTING.md`, `SCANNER_GUIDE.md`, and
  `docs/resource-manifest.md` (spec 1.2.0) at commit `a0a187d`:
  entry format, sections, quality bar, scan gates, manifest fields.
- [thorn-packages](https://github.com/anomalyco/thorn-packages)
  README and `AGENTS.md` at commit `0d818e3`: source-build and
  any-version rules, recipe files, platform names, verification
  commands.

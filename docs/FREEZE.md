# Scope Freeze — Bloodstack (U02)

Declared 2026-12-31 (WIB), local execution record pending the owner's
single final approval; this declaration is not a gate pass and not
public evidence until landed. Baseline: [../BASELINE.json](../BASELINE.json) (historical 2026-12-31 17:32 WIB snapshot; heads stale, superseded for CI state by the ~21:05 WIB audit).

## Measurable scope (frozen)

| Kind | Count | Meaning |
|---|---:|---|
| Listed packages | 33 | 7 verified core + 26 non-core listed, head unverified |
| Reference app | 1 | `bloodstack-reference-app`, counted separately |
| Generic layers | 5 generic | framework / SSG / audio / crypto-tooling / API-tooling layers |
| Internal | 3 internal | support directories, never counted as packages |

Arithmetic: 33 + 1 + 5 + 3 = 42 tracked entries; only the 33 are
listed packages, and only 7 of those have a verified head in
`BASELINE.json`.

## Written decision: the 26 non-core repositories

The former claim "33 Published" is **relabeled**. Until a non-core
repository's head, tags, releases, and public CI are observed and
recorded in `BASELINE.json` (today: `head_sha: null`,
`verification: "unrecorded"` for all 26), its honest label is
**listed, head unverified · 🔨 gate not met** — not verified
Published, and never Shipped. Tagging the 7 core packages must not
leave a "33 Published" claim standing. A non-core package joins the
verified set only by an observation entry, never by copying a stale
ecosystem-table short head.

`bloodstack-reference-app` is counted as the 1 reference app, not as
a package. Audit sync 2026-12-31: it is a public pre-release repo
(gate label 🔨 In progress; public CI red at install step in the 2026-12-31 ~21:05 WIB audit); its head and version are unrecorded in the baseline — no invented version.

The 5 generic layers (including the full-stack framework, the SSG
layer, and the audio layer) are **outside** the 33-package count and
outside the first tag train; they carry no Published/Shipped claim
here. The 3 internal directories are not packages.

## Freeze rules

Until the first experimental tag train completes or the owner ends
the freeze in writing: no new repository, package, feature, label,
or claim number. Labels and counts are derived, never hand-typed
into a new claim. Security fixes may break the freeze, recorded in
this file the same day. The freeze ends by written owner decision,
not by silent expiry. Owner approval is given once, at the end of
the mature series; it does not replace per-change technical gates,
and all tests must pass before any push.

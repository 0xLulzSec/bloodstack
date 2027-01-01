# Decisions

Decision log for the Bloodstack umbrella repository. Each entry states
what was decided, why, and what evidence would change it. Status labels
follow [docs/RELEASE-GATE.md](docs/RELEASE-GATE.md) and
[STATE.md](STATE.md); this file does not upgrade any label by itself.

## 2027-01-01 — Signed-release tool in-tree; still 0 shipped, 0 QC_PASSED

- `tools/release-signing/` (pure Blood, `std.crypto` Ed25519,
  unaudited) implements the canonical release-manifest + signature
  format v1 in `docs/SIGNED-RELEASES.md`: sign with a caller-managed
  seed file, verify fail-closed against an out-of-band pinned
  public key (the key inside the signature file is never trusted
  alone), adversarial tests run by `ci-smoke.sh`. IN_QC on
  `hardening/qc-pass`; no release key published, no release signed,
  registry publishing flow still planned. The count stays
  **0 shipped, 0 QC_PASSED** until Luna QC returns PASS.
- Umbrella `main` moved again (`e922fc2`, Blood 0.0.29 installer).
  Not adopted in this lane: the pinned toolchain here remains the
  verified Blood 0.0.28, and the `1c719ba` shipped claim remains
  not adopted (below).

## 2027-01-01 — 0 shipped, 0 QC_PASSED until Luna QC PASS

- **Decision:** No package is labeled Shipped or QC_PASSED in this
  tree. The count is **0 shipped, 0 QC_PASSED** until Luna QC returns
  PASS and, per package, the full shipped gate is publicly checkable
  (public repo, green public CI on the tagged commit, git tag,
  published release, `SHA256SUMS` manifest, honest README/changelog).
- **Why:** Umbrella `main` commit `1c719ba` claims 31-of-33 packages
  through the shipped gate with queue/mail pending. That claim was not
  re-verified in this umbrella lane (other repositories were not
  touched here) and it contradicts the Luna QC cycle-2 verdict, which
  gives zero shipped/QC credit. A commit message is not gate evidence.
- **What changes it:** A Luna QC PASS verdict plus per-package public
  gate evidence linked from [STATE.md](STATE.md) and
  [README.md](README.md). Until then, IN_QC/BLOCKED hardening work is
  not public evidence and must not be quoted as shipped.

## 2027-01-01 — Public-CI counts are a dated snapshot, not current

- **Decision:** The 15-pass/20-fail public-CI counts in README, STATE,
  ROADMAP, and [docs/CI-EVIDENCE.md](docs/CI-EVIDENCE.md) are the
  audit snapshot of 2026-12-31 ~21:05 WIB. They are not a current
  recount and must not be quoted as one.
- **Why:** Upstream CI commits landed after that snapshot. Luna QC
  cycle 2 reported the public-CI count as 27/13 against the dated
  snapshot; that recount was not independently re-verified in this
  umbrella lane, so neither count is presented as current here.
- **What changes it:** A dated recount against public Actions runs,
  recorded with its date and scope in docs/CI-EVIDENCE.md.

## 2027-01-01 — Fail-closed umbrella CI, executable scripts

- **Decision:** `ci-smoke.sh` and `release-gate.sh` are executable
  (git mode 100755) because the workflow invokes them as `./ci-smoke.sh`
  and `./release-gate.sh`. `ci-smoke.sh` is fail-closed: a missing
  `SHA256SUMS`, an incomplete checksum manifest, or a missing/wrong
  Blood toolchain (expected 0.0.28) fails the run instead of warning.
  The umbrella has no `package.blood`, so CI runs no fake
  `blood check`/`blood test`; it runs the docs/link/median/bench gate,
  checksum verification, and the pinned toolchain version check.
  Workflow actions are pinned to a 40-character commit SHA on
  `ubuntu-24.04`.
- **Why:** Luna QC cycle 2 found both scripts at mode 100644 while the
  workflow called them with `./`, and ci-smoke treated a missing
  `SHA256SUMS` and a missing Blood toolchain as skippable warnings.

## 2027-01-01 — SHA256SUMS is a completeness manifest

- **Decision:** Root `SHA256SUMS` lists every tracked file in this
  repository except itself — including `SECURITY.md` and this
  `DECISIONS.md` — one `<sha256>  <path>` line per file, regenerated
  as the last step after all other edits and verified with
  `sha256sum --check --strict SHA256SUMS`. `scripts/docs_check.py`
  additionally gates completeness (listed set equals the on-disk file
  set, no duplicates, well-formed lines), so a file cannot silently
  drop out of the manifest. The release-asset checksum file
  (`<package>-vX.Y.Z.sha256`) is a different artifact: generated after
  release artifacts exist, attached to a release, never committed.
  No release exists yet, so no such file is claimed.
- **Why:** A checksum manifest that omits files, or whose hashes are
  stale, proves nothing about the tree it ships with.

## 2027-01-01 — Docs gate must not be bypassable by rephrasing

- **Decision:** `scripts/docs_check.py` gates numeric shipped and
  QC_PASSED claims (not only one exact phrase), requires the explicit
  0-shipped/0-QC_PASSED statement in README, STATE, and this file,
  scans JSON/text/Python/YAML files as well as Markdown/HTML/shell
  (excluding only itself, which contains the banned patterns as data),
  treats `javascript:` links as broken, reads files as strict UTF-8,
  and checks script executable bits and workflow action pins.
- **Why:** Luna QC cycle 2 found the previous gate could be bypassed
  by rephrasing a shipped claim or moving it into an unscanned file
  type; the `main` 31-of-33 claim passed the old patterns.

## Earlier decisions (audit 2026-12-31, retained)

- Honest labels: Shipped is gated, Published (pre-release) is
  publication state, In progress is gate state; the former
  33-published claim was relabeled (7 core verified published
  pre-release, 26 listed/head-unverified, none shipped).
- Benchmarks: medians recomputed from raw logs and gated; losses
  published alongside wins; `benchmarks/compare.py` does not exist
  and its protocol is planned, not implemented; all figures are
  preliminary until rerun against a tagged commit.
- Security documentation: RS256/ES256 claims withdrawn pending
  verification; scrypt legacy parameters stated below the OWASP
  minimum; see [SECURITY.md](SECURITY.md) and
  [docs/security.md](docs/security.md). The security contact and
  supported-version statement live in SECURITY.md; no separate
  security file is claimed.
- Registry: nothing is submitted to any registry until tags exist
  and the owner gives the final go-ahead.
- Harness naming: the three standalone benchmark harness programs
  (`bench/harness/`, `benchmarks/hash/`, `benchmarks/template/`) are
  separate programs, each with its own entry point; their helper
  functions carry per-harness prefixes so a whole-tree duplicate-name
  scan only reports the separate entry points, which are not one
  package and not a duplicate definition.

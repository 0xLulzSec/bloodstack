# Changelog

All notable changes to the Bloodstack umbrella repository.
No package is Shipped yet (see docs/RELEASE-GATE.md); entries below
are not releases and carry no tag.

## Unreleased

- Signed-release tool (2027-01-01, IN_QC): `tools/release-signing/`
  pure-Blood canonical manifest + Ed25519 signature format v1
  (`docs/SIGNED-RELEASES.md`), fail-closed verify against an
  out-of-band pinned key, adversarial tests wired into
  `ci-smoke.sh`; docs synced so signing is stated as tool-exists /
  nothing-signed-yet everywhere it was labeled planned. No release
  key published, no release signed, **0 shipped, 0 QC_PASSED**
  until Luna QC returns PASS. No tag, no release.

- Tested toolchain: Blood 0.0.28.
- QC cycle-2 honesty pass (2027-01-01): **0 shipped, 0 QC_PASSED** until Luna QC returns PASS; the `main` `1c719ba` 31-of-33 claim is not adopted (not re-verified in this lane, contradicts Luna QC cycle 2); public-CI counts are a dated 2026-12-31 snapshot, not a current recount (Luna reported 27/13, not re-verified here). `ci-smoke.sh`/`release-gate.sh` are executable (mode 100755) and ci-smoke is fail-closed (missing `SHA256SUMS` or missing/wrong Blood toolchain fails); `scripts/docs_check.py` now gates shipped/QC_PASSED numeric claims, `DECISIONS.md`/`SECURITY.md` presence, `SHA256SUMS` completeness, and script executable bits. `SHA256SUMS` regenerated last. See [DECISIONS.md](DECISIONS.md). No tag, no release.
- Honest-status pass (audit 2026-12-31): public CI snapshot updated
  (35/35 repos carry ci.yml, 15 pass check+test only, 20 fail at
  install on a 404 Blood asset; local hardening IN_QC, pdf/wasm
  BLOCKED); site cards relabeled (7 core published, 26
  listed/head-unverified, reference-app version unrecorded);
  getting-started/guides no longer claim Shipped, short-name install,
  or `blood run` in library packages; guide test counts unpinned,
  capability lists marked unverified, local 0.4.0 marked IN_QC.
- Benchmark honesty: medians recomputed from raw logs and gated by
  `scripts/docs_check.py` (template fresh 39,277; PBKDF2 hashlib
  1,228,364; median per-round ratios labeled); `compare.py` claim
  withdrawn (file does not exist, protocol planned); bench collector
  exact per-sample checksum gate, subprocess timeout, full-precision
  raw samples, schema 2 provenance; committed results.json labeled
  historical schema-1; hash/template harnesses monotonic clock,
  hash harness namespace/Result-API fixed for security 0.4.0
  (compile unverified in umbrella lane).
- Security docs: RS256/ES256 claim withdrawn pending verification
  (HS256/EdDSA documented public surface); scrypt legacy parameters
  stated below OWASP minimum (quarter strength); Argon2id default
  at OWASP minimum; vendor KDF reverse-drift recorded IN_QC.
- Release gate: single SHA256SUMS definition (repo per-file manifest
  vs release-asset checksum file); umbrella CI pinned (checkout SHA,
  ubuntu-24.04, anomalyco Blood asset + SHA256) running ci-smoke
  instead of fake `blood check/test`; CHANGELOG and SHA256SUMS added.
- LIMITS registry semantics: 216 registered rows, 197 open, 58 rows
  outside Bloodstack scope.

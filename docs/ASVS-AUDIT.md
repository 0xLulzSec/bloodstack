# ASVS Security Checklist Audit — Bloodstack Packages

| | |
|---|---|
| Date | 2026-12-31 (historical snapshot; scope versions, test counts, and several findings below are stale/superseded — do not quote as current state; current status: [../STATE.md](../STATE.md)) |
| Standard | OWASP Application Security Verification Standard (ASVS) 4.0.3, Levels 1 and 2 |
| Scope | `bloodstack` (umbrella docs/policy), `bloodstack-auth` 0.2.0, `bloodstack-i18n` 0.2.0, `bloodstack-mail` 0.1.0, `bloodstack-orm` 0.2.0, `bloodstack-queue` 0.2.0, `bloodstack-template` 0.1.0, `blood-security` 0.2.0 (versions from each `package.blood`) |
| Method | Static review of source, READMEs, package manifests, and in-repo test suites. Test suites were not re-run in this audit environment (no Blood toolchain on PATH), so test counts below are the counts stated in each README. |
| Audit status | ⚠️ This is a self-audit checklist mapping, not an independent audit and not an ASVS certification. Every package remains unaudited, as each README and [SECURITY.md](../SECURITY.md) state. |

## How to read this document

ASVS verifies a deployed application. These are libraries, so each
control is judged at the boundary the package actually controls:

- **Pass** — the package implements the control, with code and test evidence.
- **Partial** — part of the control is implemented, or the package provides
  the mechanism and the caller/deployment must finish it, or coverage has a
  stated exception.
- **Fail** — the control applies to this package and is absent or contradicted.
- **N/A (caller)** — the control belongs to the application or deployment
  using the package; the package neither implements nor blocks it. Where the
  package documentation assigns it to the caller explicitly, that is noted
  as evidence.

A Fail here is a checklist result, not a vulnerability claim: several Fails
are deliberate fail-closed limits (a feature refuses rather than operating
unsafely), and each is labelled as such.

## Summary

| Package | L1 | L2 | Headline result |
|---|---|---|---|
| bloodstack (umbrella) | Partial | Partial | Strong policy/disclosure/safe-defaults standard; package guides were refreshed 2026-12-31 (finding 1 resolution below — the audit-time lag is retained as history, not current state); signed-release tool in-tree IN_QC, no release signed yet. |
| bloodstack-auth | Partial | Partial | PKCE S256, strict JWT/JWKS, WebAuthn EdDSA, CSRF and session controls pass; RS256/ES256, SAML response verification, and non-EdDSA WebAuthn fail closed; transport, storage, revocation are caller-owned. |
| bloodstack-i18n | Partial | Partial | Parsers fail closed with positioned errors; no size/depth caps on catalogs and no output-encoding duty (caller escapes interpolated values). |
| bloodstack-mail | Partial | Partial | STARTTLS/implicit TLS with certificate verification and no off switch, header-injection refusal, Bcc handling pass; explicit `plain` mode can still carry credentials, AUTH is PLAIN/LOGIN only, IMAP SEARCH criteria are caller-sanitized. |
| bloodstack-orm | Partial | Partial | Bound parameters, identifier/operator allow-lists, guarded mass assignment, one-statement prepare pass; vendored native code widens the trusted base, LIKE wildcards are not escaped, no encryption at rest or authorizer. |
| bloodstack-queue | Partial | Partial | WAL checksums, torn-tail recovery, fail-closed wire codecs with caller caps pass; checksum is non-cryptographic, payloads are plaintext at rest, no queue-level authorization or size caps. |
| bloodstack-template | Partial | Partial | HTML autoescaping by default with explicit `raw` opt-out and recursion cap pass; escaping is HTML-context only and there was no output-size cap at audit time (source/output byte budgets added 2026-12-31, `MAX_TEMPLATE_SOURCE_BYTES` / `MAX_TEMPLATE_OUTPUT_BYTES`). |
| blood-security | Partial | Partial | Argon2id at OWASP minimum parameters; scrypt legacy verify below OWASP minimum (n=32768 vs 131072), PBKDF2-HMAC-SHA256 600k, constant-time compare, strict headers/cookies, CSRF, rate limiting pass; session/CSRF secrets have no enforced minimum length, audit lines are not encoded, no revocation or idle timeout. |

No package is rated Pass overall at L1 or L2, because every package leaves
at least one applicable control to the caller or carries a stated limit.
That is expected for pre-1.0 libraries; the per-package tables below show
exactly which controls those are.

## Cross-cutting findings (fix first)

1. **Documentation drift (V1.14, V14.1 — Partial/Fail).** The umbrella
   guides describe an earlier state than the code: `guides/security.md`
   still presents scrypt as the default and Argon2id as unimplemented
   (the package defaults to Argon2id, `blood-security/README.md`);
   `guides/auth.md` lists SAML as planned and 26 tests (package: WebAuthn
   and SAML stage shipped, 40 tests); `guides/i18n.md` lists gettext as
   planned and 20 tests (package: PO/MO shipped, 33 tests);
   `guides/mail.md` lists IMAP as planned (package: `imap.blood` shipped);
   `guides/orm.md` states no FFI and no driver (package: vendored native
   code via `ffi` in `package.blood`, `vendor/README.md`);
   `guides/queue.md` lists broker codecs as planned and 15 tests
   (package: AMQP/Kafka codecs shipped, 30 tests). Guide version labels
   (0.1.0) also lag several manifests (0.2.0). Stale security-relevant
   claims are the highest-value fix in this audit. One trivial instance
   was corrected alongside this document (the Argon2id known-limit in
   [security.md](security.md)). **Resolution 2026-12-31:** the guides
   refresh pass landed — Argon2id is stated as implemented and the
   default everywhere, SAML/IMAP/gettext/broker-codec scope and
   version labels match the packages, and guide test counts match
   `blood test --list` at that date (auth 73, security 34, template
   71, queue 61, mail 60, orm 60, i18n 64; subset subtotal 423, not
   an ecosystem total). The drift description above is retained as
   the audit-time record.
2. **Per-package SECURITY.md (V1.14 — Partial).** Only `bloodstack` and
   `blood-security` carry one. The other packages rely on the umbrella
   policy, which [SECURITY.md](../SECURITY.md) permits, but their READMEs
   do not all link the private reporting route (auth and security state
   unaudited status in-README; template, orm, queue, i18n, mail do not
   state a reporting route).
3. **No signed release or SBOM evidence yet (V14.2 — Partial).**
   Update 2027-01-01: the signing/verify tool now exists in-repo
   (`tools/release-signing/`, canonical manifest + Ed25519 signature
   format in [SIGNED-RELEASES.md](SIGNED-RELEASES.md), fail-closed
   verify against an out-of-band pinned key, adversarial tests in
   `ci-smoke.sh`), IN_QC on `hardening/qc-pass`. That closes the
   tooling gap only: no release key is published, no release has
   been signed, and SBOM evidence is still absent, so the Partial
   verdict stands. At audit time [SECURITY.md](../SECURITY.md)
   labeled signing planned; manifests pin versions and the vendored
   native code is pinned with SHA-256 hashes
   (`bloodstack-orm/vendor/README.md`).
4. **Caller-owned controls are consistently documented** (transport,
   storage, authorization, secret storage, rate-limit placement). This is
   a genuine strength against V1/V4/V13: the boundary is stated rather
   than implied.

## bloodstack (umbrella: policy, standards, guides)

| ASVS | Control | Verdict | Evidence |
|---|---|---|---|
| V1.1/V1.14 | Documented security architecture, standards, disclosure | Partial | `SECURITY.md`: 90-day coordinated disclosure, response targets, supported versions, nine package standards. Guides lag code (finding 1). |
| V7.4 | Error handling / disclosure policy | Pass | Private advisory route, redaction guidance, no public issue for vulnerabilities. |
| V10.3 | Dependency / supply-chain policy | Partial | Minimal pinned dependencies, no silent FFI, vendored binary requires source+license; signing tool in-tree IN_QC, no signed release claimed. |
| V14.1 | Build/release configuration guidance | Partial | Release standard referenced; guide version labels stale. |
| V2–V6, V8, V9, V11–V13 | Runtime controls | N/A (caller) | Umbrella ships documentation, not runtime code; controls are audited per package below. |

## bloodstack-auth

| ASVS | Control | Verdict | Evidence |
|---|---|---|---|
| V2.1/V2.2 | Authentication strength, anti-automation | Partial | OAuth2 code flow + PKCE S256 only (`plain` refused), 256-bit `state`/`nonce`, pending-request expiry, constant-time state compare, duplicate-parameter refusal. Rate limiting / lockout is caller-owned. |
| V2.7/V2.8 | Out-of-band / one-time verifiers | Partial | WebAuthn EdDSA registration+authentication with challenge/origin/rpIdHash/flags and sign-counter clone detection pass; ES256-family and attestation formats beyond `none`/`packed` self-attestation fail closed. |
| V2.9/V2.10 | Federation / service authentication | Partial | OIDC discovery issuer pinning, HTTPS endpoints, ID-token checks (`iss`, `aud`, `azp`, `nonce`, `exp`/`iat`/`nbf`/`auth_time`, 24 h cap) for HS256/EdDSA with `alg` allow-list and `crit` refusal. RS256/ES256 fail closed (no RSA/ECDSA in the standard library). SAML AuthnRequest generation ships; response verification always refuses (fail-closed Fail for SAML sign-in). |
| V3.2/V3.3 | Session binding, timeout, termination | Partial | Signed session cookies: HMAC domain-separated and bound to cookie name, expiry + issue-time checks, up to 8-key rotation, `__Host-` rules, Secure/HttpOnly/SameSite=Lax default. Payload is readable (signed, not encrypted); idle timeout, revocation, and logout invalidation are caller-owned. |
| V4.1/V4.2 | Access control | N/A (caller) | Package verifies identity; authorization decisions and pending-request single-use storage are documented as caller duties. |
| V5.1/V5.5 | Input validation, deserialization | Pass | Strict JSON (duplicate keys, exact types, trailing content refused), canonical base64url, size caps on URLs/queries/tokens/cookies, strict CBOR, SAML XML with DOCTYPE/entity expansion refused. |
| V6.2/V6.3 | Algorithms, randomness | Partial | Standard algorithms only, keys/secrets ≥ 32 bytes enforced, OS randomness via declared `Random` capability; underlying crypto unaudited, stated in README. |
| V7.1/V7.4 | Logging, error handling | Partial | `Result<_, str>` errors, CSRF verify returns plain `bool` (no error oracle); no audit-log emission (caller logs auth events). |
| V8.3 | Sensitive data in transit/storage | Partial | HTTPS required (loopback HTTP only for development), client secret in Basic header never body/URL; token storage is caller-owned. |
| V9.1 | TLS | N/A (caller) | No transport of its own; README requires caller HTTPS with certificate verification, no redirect following on token requests. |
| V13.1/V13.2 | API / web-service security | Partial | Synchronizer CSRF tokens bound to session id with expiry, double-submit compare, exact Origin and Fetch Metadata checks. |
| V14.2 | Dependencies | Pass | No dependencies beyond the standard library; capabilities declared (`.Stdio`, `.Random`). |

## blood-security

| ASVS | Control | Verdict | Evidence |
|---|---|---|---|
| V2.1/V2.4 | Password policy and storage | Pass | Argon2id `m=19456 KiB, t=2, p=1` default (RFC 9106 vectors), scrypt/PBKDF2-HMAC-SHA256 600k still verify and are flagged by `password_needs_rehash`, 16-byte OS salt, hostile-parameter DoS caps before KDF work. `valid_password`: 12–256 chars, no composition rules. Breached-password screening is caller-owned. |
| V2.2 | Anti-automation | Partial | Token-bucket rate limiter with injectable clock; placement (per account/IP) and persistence are caller-owned. |
| V3.2/V3.3 | Session management | Partial | HMAC-signed tokens with mandatory expiry and previous-secret rotation grace window; cookie builder emits HttpOnly/Secure/SameSite=Lax. No idle timeout, revocation, or session-id regeneration helper; payload readable. |
| V4 | Access control | N/A (caller) | Stated in `SECURITY.md`: authenticates tokens, does not decide permissions. |
| V5.1/V5.3 | Validation and output encoding | Partial | Fail-closed email/URL/username/password validators with length caps; HTML escape for `& < > " '`. `valid_url` accepts `http://`; `session_cookie` and `Csp.set` do not validate name/value/directive, so a caller passing CR/LF could inject a header — inputs there are normally developer-controlled. |
| V6.2/V6.3/V6.4 | Crypto, randomness, secrets | Partial | SHA-256/HMAC/BLAKE2b from spec against published vectors, constant-time compare with length folded in, fail-closed OS randomness, no PRNG fallback. Session/CSRF secrets have no enforced minimum length (contrast bloodstack-auth's 32-byte floor); no memory-wiping guarantee, stated in README. |
| V7.1/V7.3 | Logging | Partial | Structured audit hook whose API takes no secret material; `AuditLog.record` formats kind/subject/detail without CR/LF encoding, so untrusted detail could forge log lines. Retention/alerting caller-owned. |
| V8.3 | Sensitive data | Partial | Secrets-out-of-logs by design; secret storage/rotation scheduling caller-owned. |
| V13.2 | CSRF | Pass | Double-submit token HMAC-bound to session id, constant-time verify of both values; forged/wrong-session/wrong-secret rejected in tests. Token is deterministic per session (no per-request rotation or expiry). |
| V14.4 | Security headers | Pass | One-call strict set: CSP `default-src 'none'`, HSTS preload, nosniff, frame deny, no-referrer, Permissions-Policy, COOP/COEP/CORP, no-store. |
| V14.2 | Dependencies | Pass | Pure Blood, no FFI, no dependencies; capabilities `.Stdio`, `.Random`. |

## bloodstack-template

| ASVS | Control | Verdict | Evidence |
|---|---|---|---|
| V5.3 | Output encoding / XSS | Partial | HTML autoescaping by default; unescaped output only via explicit `raw`/`safe` filter. Escaping is HTML-context only — no URL, JavaScript, or CSS context encoding, so placing a value inside a `javascript:` URL in an `href` attribute, a script block, or a style block is not made safe by autoescaping. README does not state this boundary. |
| V5.1/V5.5 | Input handling, template injection | Partial | Templates are developer-supplied and compiled from a name registry (includes/extends resolve to registered names, not filesystem paths); render errors are values, never panics; recursion capped at depth 32 (`template.blood` render paths). No output-size, loop-iteration, or template-size cap, so untrusted templates or huge collections can exhaust memory/CPU. |
| V1/V4/V8 | Architecture, access, data | N/A (caller) | No I/O beyond `.Stdio`, no dependencies, no FFI; what data enters the context is the caller's decision. |
| V7.4 | Error handling | Pass | Unknown tag, unclosed tag, absent include/parent, and excessive recursion return errors with messages. |
| V14.2 | Dependencies | Pass | No dependencies; capability `.Stdio` only. |

## bloodstack-orm

| ASVS | Control | Verdict | Evidence |
|---|---|---|---|
| V5.3 | Injection (SQL) | Partial | Values always bound parameters (`sqlite3_bind_*` to `?`), identifiers validated against `[A-Za-z_][A-Za-z0-9_]*` and quoted, operators/directions/join kinds/DDL keywords allow-listed, no raw-fragment API, one statement per prepare with trailing SQL refused, update/delete refuse to build without `WHERE` unless `allow_all_rows()`. `where_like` binds the pattern but does not escape `%`/`_` wildcards, so a user-supplied pattern can widen matches. |
| V4.1/V4.2 | Access control / mass assignment | Partial | Model fillable allow-list; primary key never fillable; `fill` ignores non-fillable keys. Row-level authorization is caller-owned; no database authorizer hook is set. |
| V8.2/V8.3 | Data protection at rest | Partial | Foreign keys enforced, WAL journal, 5 s busy timeout on open. No encryption at rest, no secure-deletion pragma; database file permissions are deployment-owned. |
| V10.3/V14.2 | Native code / dependencies | Partial | Vendored amalgamation pinned at 3.50.4 with SHA-256 hashes and public-domain notice (`vendor/README.md`); FFI surface declared in `package.blood` with `SQLITE_OMIT_LOAD_EXTENSION`. Native code still widens the trusted base beyond pure Blood, and the umbrella guide still claims no FFI (finding 1). |
| V7.4 | Error handling | Partial | Errors are values; open errors include the database path, which can leak filesystem layout into logs if callers forward them verbatim. |
| V11 | Business logic | Partial | Transactions with savepoints, migration-per-transaction with rollback on failure, duplicate migration versions rejected. |
| V12 | File handling | N/A (caller) | Database path is caller-supplied; no upload surface. |

## bloodstack-mail

| ASVS | Control | Verdict | Evidence |
|---|---|---|---|
| V9.1 | TLS / communications | Partial | STARTTLS required when configured (refuses when not offered), implicit TLS mode, certificate verification via system roots or `tls_root_pem` with no off switch, capabilities re-read after upgrade, extra pre-upgrade data refused on IMAP. Explicit `tls: "plain"` still sends AUTH PLAIN/LOGIN credentials and message content in cleartext; SMTP plain mode has no loopback restriction in code (documented as local-relays-only). |
| V2.10 | Service authentication | Partial | AUTH PLAIN/LOGIN only; no OAuth2/XOAUTH2 or CRAM-MD5 (stated limit). Credentials refused when a connection meant to be encrypted is not. IMAP LOGIN refused under `LOGINDISABLED` on an unencrypted connection. |
| V5.1/V5.3 | Header/command injection | Partial | Address/subject/header newline injection refused, never silently sanitized; Bcc via envelope only, never in headers; IMAP mailbox/reference/pattern/username CR/LF refused and quoted strings escaped. IMAP SEARCH criteria are passed through as written after a CR/LF check (`imap_valid_criteria`), so untrusted criteria text is caller-sanitized. |
| V5.5 | Parser robustness | Partial | IMAP response capped at 64 MiB; address validation with length caps. No stated cap on SMTP reply size or attachment/message size. |
| V7.1/V7.4 | Logging / errors | Partial | IMAP errors avoid echoing the LOGIN command so the password cannot leak into an error message; SMTP errors include server reply text (server-controlled). |
| V8.3 | Sensitive data | Partial | No DKIM signing or S/MIME (stated limit); message confidentiality rests on TLS mode chosen by the caller. |
| V14.2 | Dependencies / FFI | Partial | Depends on Blood TLS packages; `allow_ffi: true` required on the TLS backend edge and stated in README. Capabilities declared (`.Clock`, `.Fs`, `.Net`, `.Random`, `.Stdio`). |

## bloodstack-queue

| ASVS | Control | Verdict | Evidence |
|---|---|---|---|
| V8.2 | Data integrity at rest | Partial | Append-only WAL, per-record checksum, replay stops at first unverifiable record, torn tail truncated, job ids never reused across restarts/compaction. The checksum is a non-cryptographic hash (`queue.blood` `checksum`), so it detects torn/corrupt writes, not tampering by someone who can write the file. |
| V8.3 | Confidentiality at rest | Fail | Job kind/payload/last_error are stored as plaintext in the WAL; no encryption option and no file-permission control. Acceptable only if payloads are non-sensitive or the deployment protects the file — README does not state this boundary. |
| V4 | Access control | N/A (caller) | No per-job authorization; whoever can open the WAL or call the API controls the queue. One instance per WAL file; concurrent writers not coordinated (stated). |
| V5.1/V5.5 | Parser / wire robustness | Pass | AMQP and Kafka codecs fail closed: truncated input, declared length above caller cap, unknown types, invalid UTF-8, reserved bits, trailing bytes all error; encoders validate ranges before writing. Caps are caller-supplied, so a caller passing an unbounded cap reopens the DoS surface. |
| V9.1/V2.10 | Broker transport/auth | N/A (caller) | Codecs open no socket and negotiate no session; transport, TLS, and broker authentication stay with the caller (stated). The PLAIN response helper builds credentials for the caller to send. |
| V11 | Business logic | Partial | At-least-once delivery stated up front, lease/ack/fail with exponential backoff and cap, dead-lettering and requeue. No payload-size, queue-depth, or enqueue-rate cap. |
| V7.4 | Error handling | Partial | `last_error` is persisted in the WAL (plaintext, see V8.3); handler error strings should not carry secrets. |
| V14.2 | Dependencies | Pass | No FFI, no dependencies; capabilities `.Fs`, `.Stdio`. |

## bloodstack-i18n

| ASVS | Control | Verdict | Evidence |
|---|---|---|---|
| V5.1/V5.5 | Parser robustness | Partial | JSON, PO, and MO parsers return positioned errors, never panics; MO magic/revision/string tables/NUL terminators validated; non-UTF-8 charset header refused; fuzzy/obsolete/untranslated entries never serve a lookup. No catalog size, entry-count, or nesting-depth cap is stated, so a hostile catalog is bounded only by caller memory. |
| V5.3 | Output encoding | N/A (caller) | Interpolation inserts parameter values as written; escaping for HTML or other contexts is the caller's/template layer's duty. README does not state this boundary. |
| V5.2 | Sanitization of expressions | Partial | Plural-Forms header expression is evaluated as written within a restricted C subset (`n`, literals, arithmetic, comparisons, ternary); division by zero yields 0 and the result is clamped. No eval of arbitrary code, but expression length/complexity is uncapped. |
| V8/V4 | Data / access | N/A (caller) | Catalogs are caller-supplied data; an absent key renders as the key/msgid itself (visible, not blank), which can leak internal key names if keys are sensitive. |
| V7.4 | Error handling | Pass | Malformed catalogs return `Result.Err` with position/line; negotiation honors `q=0` refusal. |
| V14.2 | Dependencies | Pass | No FFI, no dependencies; capability `.Stdio` (`.Fs` for tests only). |

## Recommended order of work

1. Refresh the umbrella guides to shipped state (finding 1) — documentation
   integrity, no code risk.
2. State the unstated boundaries in READMEs: template HTML-context-only
   escaping, queue plaintext payloads, i18n caller-side escaping, mail
   plain-mode credential exposure.
3. Enforce a minimum secret length in blood-security session/CSRF APIs,
   matching bloodstack-auth's 32-byte floor; encode CR/LF in audit lines;
   validate cookie name/value and CSP directive inputs.
4. Add size/depth caps where parsers accept external data (i18n catalogs,
   template output/iterations, queue payload/depth, mail message size),
   with defaults rather than caller-only caps.
5. Escape LIKE wildcards in bloodstack-orm (or document pattern semantics
   as caller-owned), and restrict mail `plain` mode to loopback hosts in
   code, matching bloodstack-auth's loopback rule.
6. Longer term, already on the stated roadmap: RS256/ES256 verification,
   SAML signature verification, a published release key + first signed release, independent audit.

## License

MIT. Back to the [documentation index](README.md) or the
[security guide](security.md).

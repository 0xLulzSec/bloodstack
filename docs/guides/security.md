# Security Package Guide — blood-security

| | |
|---|---|
| Status | 📦 Published (pre-release) 0.3.0 public (0.4.0 local, IN_QC, not public) |
| Blood toolchain | 0.0.28 |
| Tests | Not pinned here (suites grow; counts copied into guides went stale the same day) — run `blood test --list` in the package clone for its current suite |
| Capabilities | `.Stdio`, `.Random` — as documented here, unverified against the current manifest; check `package.blood` at the head you vendor and grant only what it declares |
| Dependencies | None. Pure Blood, no FFI |
| Audit status | ⚠️ Unaudited. No independent security audit has been performed |
| Repository | <https://github.com/0xLulzSec/blood-security> |

The security layer for Blood applications. Pure Blood, no FFI.
Every cryptographic primitive is implemented from its public
specification and verified against published test vectors.

Vision: the most secure application stack we can prove — every claim
in this guide is backed by a test in the package repository. Where a
stronger option exists that has not been proven yet, this guide says
so plainly (see [Honest limits](#honest-limits)).

## What's inside

| Area | What you get | Standard |
|---|---|---|
| Password hashing (default) | **Argon2id** `m=19456 KiB, t=2, p=1`, 16-byte OS salt, 32-byte tag, PHC encoded format with parameter upgrade detection | RFC 9106, OWASP parameters |
| Password hashing (legacy verify) | scrypt `n=32768, r=8, p=1` legacy verify only, flagged for rehash | RFC 7914 vector; **below** the OWASP minimum (`n=131072, r=8, p=1`) — one quarter of the OWASP work factor, not OWASP parameters |
| Password hashing (alt) | PBKDF2-HMAC-SHA256, 600,000 iterations | RFC 8018, OWASP parameters |
| Hashing / MAC | SHA-256, HMAC-SHA256 | FIPS 180-4, RFC 2104 |
| Constant-time compare | All token/signature/password comparisons | No early exit, length folded in |
| Secure random | OS randomness via the Blood `Random` service, fail-closed | No weak fallback, ever |
| CSRF | Double-submit token bound to session id via HMAC | Constant-time verify |
| Sessions | HMAC-signed tokens, expiry, secret rotation with grace window | Tamper + expiry tested |
| Rate limiting | Token bucket with injectable clock | Burst + refill tested |
| Input validation | Strict email / URL / username / password policy | Fail-closed, length caps |
| Output encoding | HTML escape | `& < > " '` |
| Security headers | CSP strict (`default-src 'none'`), HSTS preload, nosniff, frame deny, no-referrer, Permissions-Policy, COOP/COEP/CORP, no-store | One call |
| Cookies | `HttpOnly; Secure; SameSite=Lax` session cookie builder | — |
| Audit | Structured audit event log with caller-forwarded sink line | Secrets never logged by design |

## Install

Vendor the package and add it as a path dependency in
`package.blood`, granting the `.Stdio` and `.Random` capabilities it
declares.

## Quick start

Load secrets from your deployment environment through a declared
capability; never write a real secret into source code.

```blood
namespace my_app

pub fn main() needs { std.sys.Stdio, std.sys.Random } fails { std.sys.IoError, std.os.Errno } {
    // Hash a password (Argon2id, OWASP parameters, PHC format)
    let encoded = blood_security.hash_password("correct horse battery staple")?
    let ok = blood_security.verify_password("correct horse battery staple", encoded)

    // Signed session token with expiry
    let secret = blood_security.bytes_of(session_secret_from_environment)
    let token = blood_security.session_issue(secret, "user:42", 1735689600, 3600)

    // Strict security headers for every response
    let headers = blood_security.security_headers()

    std.sys.Stdio.write_out("ok=${ok}\n")?
}
```

## Passwords

- Default: **Argon2id** with OWASP parameters
  (`m=19456 KiB, t=2, p=1`), implemented in this package and
  verified against the RFC 9106 section 5 test vectors, a fresh
  16-byte OS salt per password, and a PHC encoded format that
  carries its parameters so `password_needs_rehash` can flag hashes
  for upgrade at next successful sign-in.
- Legacy verify: scrypt (`n=32768, r=8, p=1` — below the OWASP
  minimum `n=131072`, i.e. quarter strength; verify-and-rehash only) and
  PBKDF2-HMAC-SHA256 at 600,000 iterations still verify and are
  flagged for rehash to Argon2id.
- Encoded hashes with absurd parameters are rejected before any KDF
  work — a stored value cannot turn verification into a denial of
  service.
- Tune parameters to your hardware; the defaults follow OWASP
  guidance. Verification budgets (`MAX_ARGON2_*`, `MAX_SCRYPT_*`,
  `MAX_PBKDF2_ITERATIONS`) reject hostile encoded parameters
  before any KDF work.

## Sessions, CSRF, and rate limiting

- Session tokens are HMAC-SHA256 signed with mandatory expiry;
  tampering, a wrong key, or expiry is rejected. Secret rotation
  keeps a previous-secret grace window so rotation does not sign
  everyone out at once.
- CSRF uses a double-submit token bound to the session id via HMAC,
  verified in constant time on both the cookie and the submitted
  value. A forged value, a wrong session, and a wrong secret are all
  rejected in tests.
- The token-bucket rate limiter takes an injectable clock, so burst
  and refill behavior is deterministic under test. Deploy it per
  account and per IP; the package provides the mechanism, placement
  is yours.

## Headers, cookies, validation, audit

- `security_headers()` returns the strict set in one call: CSP
  `default-src 'none'`, HSTS with preload, nosniff, frame deny,
  no-referrer, Permissions-Policy, COOP/COEP/CORP, and no-store.
  Relaxing a header for a page that needs scripts or framing is an
  explicit override, reviewed like code.
- The session cookie builder emits `HttpOnly; Secure;
  SameSite=Lax`.
- Validation helpers for email, URL, username, and password policy
  are fail-closed with length caps; script injection,
  credential-in-URL, and scheme tricks are rejected in tests.
- Audit events are structured lines forwarded to a sink you supply;
  the API takes no secret material as event detail, so secrets stay
  out of logs by design.

## Proven by tests

`blood test` — **34 tests** (`blood test --list` count, 2026-12-31; Blood 0.0.28):

- SHA-256 against FIPS 180-4 vectors (empty, `abc`, multi-block)
- HMAC-SHA256 against RFC 4231 test case 1
- PBKDF2-HMAC-SHA256 against published vectors (1 and 4096 iterations)
- scrypt against the RFC 7914 test vector
- Argon2d, Argon2i, and Argon2id against all three RFC 9106
  section 5 test vectors; Argon2id is the default password hash
- Password hash → verify → wrong-password rejection,
  parameter-upgrade detection, hostile parameter rejection (DoS
  guard on encoded hashes)
- Session token tamper, wrong-key, and expiry rejection; rotation
  from a previous secret
- CSRF double-submit: forged value, wrong session, and wrong secret
  all rejected
- Rate limiter burst, exhaustion, and refill
- Validation: script injection, credential-in-URL, and scheme tricks
  rejected
- Header set completeness, CSP builder override, cookie attributes,
  audit hook

Passing test vectors proves the math matches the spec. It does not
prove the absence of side channels or fitness for a specific
regulated use.

## Feature coverage, stated carefully

This is a feature checklist against what general-purpose stacks
typically ship in their standard security layer — not a security
ranking. No stack can honestly claim a ranking without independent
audit, and this package has not had one.

| Capability | blood-security | Typical framework default |
|---|---|---|
| Memory-hard password hashing by default | ✅ Argon2id OWASP params | ⚠️ often bcrypt/PBKDF2, sometimes fast hash |
| Constant-time token compare everywhere | ✅ | ⚠️ varies by helper |
| CSRF double-submit bound to session | ✅ | ✅ usually |
| Session expiry + secret rotation built in | ✅ | ⚠️ rotation often manual |
| COOP + COEP + CORP headers by default | ✅ | ❌ rarely all three |
| CSP `default-src 'none'` strict default | ✅ | ⚠️ usually permissive starter |
| Rate limiter in the same package | ✅ | ❌ separate package |
| Audit log hook in the same package | ✅ | ❌ separate package |
| Fail-closed OS randomness | ✅ | ✅ usually |
| Independent security audit | ❌ not yet | ✅ major frameworks |

## Honest limits

- **Not audited.** This code has not had an independent security
  audit. It is not a substitute for one.
- **Argon2id is implemented and is the default** password hash
  (OWASP first choice), verified against the RFC 9106 vectors.
  Lanes with `p > 1` run sequentially on one thread; the default
  `p=1` is unaffected. Verification caps reject encoded hashes
  above the stated memory/time/lane budgets before any KDF work,
  so stronger hashes produced elsewhere above those caps will not
  verify here.
- **Pure Blood means no hardware acceleration.** SHA-256 here does
  not use SHA-NI. That is a performance limit, not a correctness
  one — parameters are set so the work factor stays meaningful.
  Measured losses against hardware-accelerated hashing are published
  in the [benchmark guide](../benchmarks.md).
- **Constant-time is algorithmic.** The compare loops never exit
  early, but no pure-language implementation can promise cycle-exact
  timing on every CPU. Treat it as the standard defense, not a
  physical guarantee.
- **Blood itself is pre-alpha** and its own cryptography/TLS are
  unaudited upstream. This package does not depend on upstream
  crypto; it implements its primitives from spec.
- **You still own the deployment:** secret storage, TLS termination,
  database access control, and dependency hygiene are outside this
  package.

## Reporting a vulnerability

Do not open a public issue. Follow the private reporting route in
the [security guide](../security.md).

## License

MIT. Back to the [documentation index](../README.md) or
[getting started](../getting-started.md).

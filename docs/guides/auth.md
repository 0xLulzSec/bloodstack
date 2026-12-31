# Auth Guide — bloodstack-auth

| | |
|---|---|
| Status | 📦 Published (pre-release) 0.3.0 public (0.4.0 local, IN_QC, not public) |
| Blood toolchain | 0.0.28 |
| Tests | Not pinned here (suites grow; counts copied into guides went stale the same day) — run `blood test --list` in the package clone for its current suite |
| Capabilities | `.Stdio`, `.Random` — as documented here, unverified against the current manifest; check `package.blood` at the head you vendor and grant only what it declares |
| Dependencies | None beyond the Blood standard library. Pure Blood, no network I/O of its own |
| Repository | <https://github.com/0xLulzSec/bloodstack-auth> |

OAuth 2.0 authorization-code flow with PKCE, OpenID Connect
discovery parsing and ID-token verification, signed session
cookies, and CSRF tokens for Blood applications. The package builds
and validates every message; the caller moves bytes over HTTPS.
That split keeps the whole flow deterministic under test.

## What it covers

- **Authorization code + PKCE (S256 only).** 256-bit `state` and
  `nonce`, a 43-character code verifier, an expiry on the pending
  request, constant-time state comparison on the callback, duplicate
  parameter refusal, and provider error handling.
- **Token endpoint requests.** Code exchange, refresh, and
  revocation request bodies, HTTP Basic client authentication for
  confidential clients (the secret never enters the body or a URL),
  and strict token-response parsing with expiry arithmetic.
- **OIDC discovery.** Issuer pinning against the expected issuer,
  HTTPS endpoint validation, and a hard requirement that the
  provider advertise S256 PKCE and the `code` response type.
- **ID-token verification.** HS256 and EdDSA, including JWKS key
  selection by `kid` for `oct` and OKP Ed25519 keys. Issuer,
  audience, `azp`, nonce, `exp`, `iat`, `nbf`, `auth_time`, and a
  24-hour lifetime cap are all checked, and signatures are verified
  before any claim is trusted.
- **Signed session cookies.** Versioned `v1.` values carrying an
  HMAC-SHA256 over a domain label, the cookie name, and the payload;
  expiry and issue-time checks; key rotation across up to eight
  keys; `__Host-` prefix rules; Secure, HttpOnly, SameSite=Lax by
  default.
- **CSRF defense.** Synchronizer tokens bound to the session id with
  their own expiry, a double-submit comparison, exact Origin
  checking, and Fetch Metadata (`Sec-Fetch-Site`) checking.

## Install

Add the package as a path dependency and grant it the Random
capability, which it uses for state, nonce, verifier, session, and
CSRF entropy:

```blood
Package {
    name: "my_app"
    version: "0.1.0"
    caps: [.Stdio, .Random, .Net, .Clock]
    deps: [
        Dep { name: "bloodstack_auth", source: .Path { path: "../bloodstack-auth" }, caps: [.Random] }
    ]
}
```

## Quick start: sign-in flow

Begin a sign-in, store the pending request server-side bound to the
browser session, and redirect to `pending.url`:

```blood
// Each call returns Result<_, str>; match on it and fail the
// sign-in on Err. The ? below is shorthand for that handling.
let discovery = bloodstack_auth.parse_discovery(discovery_json, issuer)?
let client = bloodstack_auth.client_from_discovery(
    discovery, client_id, redirect_uri, client_secret, ["openid", "profile"])
let pending = bloodstack_auth.begin_auth_random(client, now, 600)?

// On the callback, exactly once, then discard the pending request:
let callback = bloodstack_auth.parse_callback(query, pending, now)?
let exchange = bloodstack_auth.token_request(client, callback.code, pending.code_verifier)?
// Send exchange.method/url/body over HTTPS, without following
// redirects, then parse the response body:
let tokens = bloodstack_auth.parse_token_response(response_body, now)?
let claims = bloodstack_auth.verify_id_token_hs256(
    tokens.id_token, secret, issuer, client_id, pending.nonce, now, 60)?
```

`now` is Unix seconds from the caller's clock. Functions that draw
randomness declare `needs { std.sys.Random }` and can fail with
`std.os.Errno`; everything else returns `Result<_, str>` and
performs no I/O. A complete runnable walkthrough lives in the
package's example workspace member, if present (library root is not runnable).

## Security properties

- PKCE `plain` is refused; only S256 challenges are produced or
  accepted, and discovery documents that fail to advertise S256 are
  rejected.
- Endpoints, redirect URIs, and issuers must be HTTPS. Plain HTTP is
  accepted only on loopback hosts (`localhost`, `127.0.0.1`, `[::1]`)
  for local development. Fragments, userinfo, spaces, and control
  characters in URLs are refused, as are header-injection attempts
  in tokens.
- JWT `alg` is an allowlist, never a hint taken from the token:
  HS256 verifiers reject every other alg, including `none` and RS256
  tokens carrying a valid HMAC, and the JWKS verifier additionally
  requires the key type to match the alg and the key `use` to be
  signing. A `crit` header is refused.
- JSON is parsed strictly: duplicate keys, wrong field types, and
  trailing content are errors, for discovery documents, token
  responses, JWKS, JWT headers and payloads, and session payloads.
- Base64url decoding is canonical: padding, foreign characters, and
  non-zero trailing bits are rejected, so encodings cannot be
  smuggled past signature checks in a second form.
- Every secret comparison (state, nonce, MACs, signatures, CSRF
  tokens, origins) goes through the constant-time comparison in
  `std.crypto`. CSRF verification returns a plain `bool` so callers
  cannot build an error oracle.
- Keys and shared secrets must be at least 32 bytes. Session and
  CSRF MACs are domain-separated and bound to the cookie name and
  session id respectively, so values cannot be replayed across
  purposes, and rotating the session id at sign-in invalidates
  earlier CSRF tokens.
- Size caps apply to URLs, queries, JSON documents, tokens, cookies,
  and claim values throughout.

## Your side of the contract

- **Transport is yours.** Fetch the discovery document and JWKS,
  post to the token endpoint, and call userinfo over HTTPS with
  certificate verification, short timeouts, and no redirect
  following on token requests. Cache discovery and JWKS per issuer;
  refetch when a token names an unknown `kid`.
- **Storage is yours.** Pending state, nonce, and verifier, refresh
  tokens, and session revocation lists live in your store. Pending
  requests must be single-use and bound to the browser session that
  started them; refresh tokens should be rotated and reuse treated
  as compromise.
- **Session payloads are signed, not encrypted.** The client can read
  the subject, session id, and `data`. Keep secrets server-side.

## Verify it yourself

```bash
blood test .  # suite size not pinned here; blood test --list
              # session, CSRF, parser fuzz, fail-closed negatives
blood check .
blood check . && blood test .  # library package: no runnable root; do not `blood run` here
```

## Honest limits

- **ID-token algorithms:** HS256 and EdDSA are the documented public pre-release surface. RS256/ES256 are **not claimed** here: an earlier line in this guide claimed they verify, contradicting docs/security.md and the ASVS audit; that claim is withdrawn pending verification in the auth lane (IN_QC). Treat RS256/ES256 tokens as refused until a green public CI run on a tagged commit proves otherwise. HS256 is only safe with a privately held secret; never accept `oct` keys from a public JWKS.

- **Unaudited.** This package and the standard library crypto it
  builds on have not had an independent security audit. Review the
  code, pin exact versions, and test against your provider before
  relying on it for production sign-in.
- SAML 2.0 Web Browser SSO messages ship with XML Signature
  verification against a pinned IdP key; unsigned, wrong-audience,
  and expired responses fail closed (negative tests in
  `fuzz_tests.blood`). WebAuthn attestation beyond `none` and
  `packed` self-attestation fails closed.
- ⚠️ Blood is pre-alpha; this package's API may change with the
  language. Pin the package and toolchain versions together.

## License

MIT. Back to the [documentation index](../README.md) or
[getting started](../getting-started.md).

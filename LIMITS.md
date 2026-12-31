# Bloodstack — Master Limits Registry

Collected 2026-12-31 (UTC) from README.md / ROADMAP.md across `~/workspace/bloodstack*`, `blood-security`, `blood-framework` (Vena), `astro-blood`, `blood-symphony`, and `vena-crypto`. Docs-only registry: no Vena/astro-blood code was edited, and no claim below was re-tested for this file — the Proof column is the source statement that proves the limit (or, for `fixed`, the later statement that proves it closed). Where a README contradicts itself, both sides are cited and the stale side is marked `fixed`.

**Registered rows: 216** — chasing 113 · fixed 19 · structural 84. Semantics, honestly: `fixed` rows are closed/stale-claim rows, not current limits, so **open limits are 197** (113 chasing + 84 structural), not 216. Scope is also wider than Bloodstack: 58 rows belong to Vena (28), astro-blood (21), Blood Symphony (4), and vena-crypto (5), leaving 158 Bloodstack/umbrella/internal rows (139 open). Coverage gaps below are uncounted, several rows duplicate a limit stated in two packages, and no row was re-tested for this registry — quote a row with its status and scope, never the bare total. (An earlier 213 figure, wherever quoted, does not match the 216 rows actually registered here.)

## How to read

- **chasing** — fixable/planned; work intended or needed.
- **fixed** — stated as a limit in one place, proven done in a later section or another package's README; the remaining work is deleting the stale claim.
- **structural** — by design, upstream, or physics; not a bug, but a caller must design around it.
- Duplicate upstream limits (Blood pre-alpha, unaudited crypto/TLS) are counted once under Umbrella and cross-referenced, not re-counted per package.


## Umbrella (47: chasing 35, fixed 10, structural 2)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | Blood is pre-alpha, no backward compatibility before 1.0; pin toolchain | structural | bloodstack/README Status, honestly; ROADMAP Principles |
| 2 | Blood upstream crypto/TLS unaudited; inherited by every package using them | structural | bloodstack/README Security + Pre-alpha warning |
| 3 | Signed releases not yet; checksums only, signing tied to registry phase | chasing | bloodstack/README Security: Release integrity |
| 4 | Umbrella not yet submitted to awesome-blood / HOL Blood Registry | chasing | bloodstack/ROADMAP Phase 0 unchecked |
| 5 | Sponsor links not live in umbrella/package repos | chasing | bloodstack/ROADMAP Phase 0 unchecked; README Sponsors 'will be listed' |
| 6 | Ecosystem map still labels media/AI/business/dev-tools/registry 'Planned' while packages now exist (mail, queue, i18n, ai, otel, workflow, sync, pdf...) — map is stale | fixed | bloodstack/README Ecosystem map vs bloodstack-*/README.md present 2026-12-31 |
| 7 | Coordinated releases (semver+changelog+tested-toolchain+checksums for every package) not done | chasing | bloodstack/ROADMAP Phase 1 unchecked |
| 8 | SAML listed planned in roadmap | chasing | ROADMAP Phase 1; partly fixed: bloodstack-auth/README SAML stage exists but cannot accept responses (see Auth) |
| 9 | GraphQL server+client planned, not shipped | chasing | bloodstack/ROADMAP Phase 1 unchecked; bloodstack-graphql has no README |
| 10 | ORM backends beyond SQLite (Postgres) planned | chasing | bloodstack/ROADMAP Phase 1; bloodstack-orm/README Limits: SQLite only |
| 11 | AVIF/HEIC decode+encode planned | chasing | bloodstack/ROADMAP Phase 2 unchecked |
| 12 | MP3/Opus/Vorbis/AAC/OGG codecs planned | chasing | bloodstack/ROADMAP Phase 2 unchecked |
| 13 | MIDI read/write+playback listed planned | fixed | ROADMAP Phase 2 unchecked, but blood-symphony/README: SMF 0/1 export, 0/1/2 import in pure Blood |
| 14 | MP4/H.264/WebM/MKV mux-demux planned | chasing | bloodstack/ROADMAP Phase 2 unchecked |
| 15 | Camera/microphone capture planned | chasing | bloodstack/ROADMAP Phase 2 unchecked |
| 16 | Speech recognition (Whisper-class) listed planned | fixed | ROADMAP Phase 2; blood-symphony/README: TinyASR CPU port transcribes 16kHz WAV (not Whisper-class — see Symphony) |
| 17 | Text-to-speech planned | chasing | bloodstack/ROADMAP Phase 2 unchecked |
| 18 | ONNX runtime bindings planned | chasing | bloodstack/ROADMAP Phase 2 unchecked |
| 19 | Inference engine planned; upstream gguf is header parsing today | chasing | bloodstack/ROADMAP Phase 2 unchecked |
| 20 | Training utilities planned | chasing | bloodstack/ROADMAP Phase 2 unchecked |
| 21 | Email IMAP read listed planned | fixed | ROADMAP Phase 3 unchecked, but bloodstack-mail/README: IMAP LOGIN/LIST/SELECT/SEARCH/FETCH shipped |
| 22 | Kafka/AMQP clients planned (codecs only today) | chasing | ROADMAP Phase 3; bloodstack-queue/README Wire codecs: no socket/session |
| 23 | MySQL/MongoDB/Elasticsearch clients planned | chasing | bloodstack/ROADMAP Phase 3 unchecked |
| 24 | Payments (hosted checkout, subscriptions, webhooks) listed planned | fixed | ROADMAP Phase 3; bloodstack-payments/README models exist — but no network/real charges (see Payments) |
| 25 | gettext catalogs listed planned | fixed | ROADMAP Phase 3 unchecked, but bloodstack-i18n/README: PO+MO catalogs shipped |
| 26 | SSH/FTP/LDAP/WebRTC planned | chasing | bloodstack/ROADMAP Phase 3 unchecked; bloodstack-ssh has no README |
| 27 | Bluetooth/USB/serial planned | chasing | bloodstack/ROADMAP Phase 3 unchecked |
| 28 | DOCX/XLSX/PPTX read+write planned | chasing | bloodstack/ROADMAP Phase 3 unchecked |
| 29 | Full PDF rendering planned (writer+basic parser only today) | chasing | ROADMAP Phase 3; bloodstack-pdf/README parser limits |
| 30 | Browser automation (CDP client) planned | chasing | bloodstack/ROADMAP Phase 4 unchecked |
| 31 | Debugger (DAP) planned; LSP exists upstream | chasing | bloodstack/ROADMAP Phase 4 unchecked |
| 32 | VS Code extension planned | chasing | bloodstack/ROADMAP Phase 4 unchecked |
| 33 | Disassembler/decompiler frontend on upstream binfmt planned | chasing | bloodstack/ROADMAP Phase 4 unchecked |
| 34 | Game engine/ECS/physics planned | chasing | bloodstack/ROADMAP Phase 4 unchecked |
| 35 | Registry publishing flow with signed releases+checksums planned | chasing | bloodstack/ROADMAP Phase 4 unchecked |
| 36 | Package discovery portal planned | chasing | bloodstack/ROADMAP Phase 4 unchecked |
| 37 | Prebuilt multi-platform binaries for packages planned | chasing | bloodstack/ROADMAP Phase 4 unchecked |
| 38 | Feature-matrix gaps: per-route rendering modes, streaming, resumability planned | chasing | bloodstack/ROADMAP feature matrix: Rendering |
| 39 | Feature-matrix gaps: DB branching/preview DBs, PITR/backups, tenant isolation, vector search planned | chasing | bloodstack/ROADMAP feature matrix: Data |
| 40 | Feature-matrix gaps: magic link, organizations/RBAC/ABAC, audit logs, ASVS L2 planned | chasing | bloodstack/ROADMAP feature matrix: Auth (authz engine exists, see Authz) |
| 41 | Feature-matrix gaps: durable workflows listed planned | fixed | ROADMAP matrix Async; bloodstack-workflow/README: event-log engine, sagas, timers, signals shipped |
| 42 | Feature-matrix gaps: CRDT + local-first listed planned | fixed | ROADMAP matrix Realtime; bloodstack-sync/README shipped — whole-value LWW only (see Sync) |
| 43 | Feature-matrix gaps: preview deploys, edge, multi-region planned | chasing | ROADMAP matrix Edge/deploy; bloodstack-edge/deploy are model/generator only |
| 44 | Feature-matrix gaps: observability listed planned | fixed | ROADMAP matrix; bloodstack-otel/README shipped — payload layer only (see Otel) |
| 45 | Feature-matrix gaps: Argon2id, provenance, SBOM listed planned | fixed | ROADMAP matrix Security; blood-security/README Argon2id default, bloodstack-release/README SBOM+provenance |
| 46 | Feature-matrix gaps: one-command dev, codemods, latency simulator planned | chasing | bloodstack/ROADMAP feature matrix: Developer experience |
| 47 | P2/P3 frontier: WASM plugin sandbox, stateful edge objects, multi-region read replicas, formal verification of authorization, own p99 benchmark suite | chasing | bloodstack/ROADMAP Priority order P2/P3 |

## Vena (blood-framework) (28: chasing 8, fixed 8, structural 12)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | Active development, working name may change before first release; Blood 0.0.28 pre-alpha, expect API movement | structural | blood-framework/README Status block + Quick start prerequisites |
| 2 | Stored handlers cannot capture closures or carry ambient services; dependencies travel as Context data | structural | blood-framework/README Architecture rule 1 (proven with spike vs checker) |
| 3 | Stored functions not Portable: App cannot cross threads; each worker builds its own App via AppFactory | structural | blood-framework/README Architecture rule 2 |
| 4 | Linear values must be consumed exactly once (app.close() etc.) | structural | blood-framework/README Architecture rule 3 |
| 5 | No globals/reflection/runtime route discovery: unregistered route does not exist | structural | blood-framework/README Architecture: Explicit everything |
| 6 | Validator rules today only required/min_len/max_len/email/integer; URL/range/DB-uniqueness/nested are roadmap | chasing | blood-framework/README Validation |
| 7 | OpenAPI carries paths/methods/summaries only; request/response schemas from handler types are roadmap | chasing | blood-framework/README OpenAPI and API docs |
| 8 | In-memory DB driver data does not survive restarts | structural | blood-framework/README In-memory driver |
| 9 | Password storage experimental: Blood crypto pre-alpha/unaudited; argon2id salt-in/hex-out API shape only is stable | structural | blood-framework/README Auth and sessions caveat |
| 10 | Auth flows (remember-me, OAuth, registration) roadmap on primitives; session expiry/rotation listed roadmap in Auth+Security sections | fixed | blood-framework/README Security/templates/admin/islands: sessions expire+rotate, CSRF, rate limiting shipped — older sections stale |
| 11 | Queue bounded 10,000 jobs default; pushes past capacity rejected | structural | blood-framework/README Queues and jobs |
| 12 | SSE batch-formatted; long-lived push called roadmap in same section | fixed | blood-framework/README SSE: long-lived push wired in vena-http + HTTP/2 streaming — sentence after contradicts it, docs stale |
| 13 | Channels/LiveView called 'next realtime step' in WebSockets section | fixed | blood-framework/README Channels/LiveView/Postgres/HTTPS + HTTP/2 sections: shipped, verified live two raw-socket clients |
| 14 | Image optimization called roadmap in Static assets | fixed | blood-framework/README HTTP/2, pools, cluster, images: vena-image resize/convert/srcset shipped |
| 15 | vena dev killing does not kill child app process | fixed | blood-framework/README CLI known limit vs Known limits Done: 'vena dev kills its child' (codegen v2) — docs stale |
| 16 | Workers never retire once spawned; adaptive pool only grows | structural | blood-framework/README Server configuration |
| 17 | Request caps: 1 MiB body/head, bounded connection queue, 100 requests per keep-alive connection | structural | blood-framework/README Security notes: Request caps |
| 18 | vena-tls TLS 1.3 in-process but Blood TLS pre-alpha/unaudited; reverse proxy is conservative production shape; lone self-signed cert rejected | structural | blood-framework/README Deployment + HTTPS (real leaf+chain required) |
| 19 | Known-limits list stale: says no reader pool, Postgres IPv4/no TLS, no cluster fan-out, whole-mount LiveView click-only, no image opt, admin one-table/no auth/pagination/search | fixed | blood-framework/README Known limits vs Done in v0.3.0 list directly below it (pools, DNS+sslmode TLS, cluster, vena-image, multi-model admin, per-node diffs) |
| 20 | WebSocket-over-TLS not wired yet (plain HTTP WS is) | chasing | blood-framework/README Known limits |
| 21 | Template components are Blood functions, not a {{ }} template language | structural | blood-framework/README Known limits |
| 22 | Islands hydrate JS/TS today; placeholder/loader API only WASM-ready | chasing | blood-framework/README Known limits |
| 23 | Roadmap left: long-lived SSE push + streaming HTTP/2 responses (partly contradicted above), cluster heartbeat/TTL presence, queue compaction automation | chasing | blood-framework/README Known limits roadmap 1-2 |
| 24 | Roadmap left: WebP/AVIF encode, EXIF orientation, disk variant cache | chasing | blood-framework/README Known limits roadmap 3 |
| 25 | Roadmap left: pool health-check/reconnect, IPv6 Postgres | chasing | blood-framework/README Known limits roadmap 4 |
| 26 | Test count inconsistent: 105/105 in status block vs 103 in Testing section | chasing | blood-framework/README Status vs Testing — docs drift, not re-run here |
| 27 | Benchmark losses notes-list/RSS vs Axum | fixed | blood-framework/README Benchmark: list 77.7k vs Axum 42.3k, RSS 7.5 vs 10.5 MiB, cold start level 2.43 vs 2.42 ms (paired runs, 4-vCPU instabox) |
| 28 | Per-method codegen exports planned for codegen v2 | fixed | blood-framework/README File-based routing vs Done: codegen v2 per-method exports, typed params [id:int] |

## astro-blood (21: chasing 14, fixed 0, structural 7)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | Not .astro syntax compatible; pages/components are Blood functions | structural | astro-blood/README Honest limits vs real Astro |
| 2 | No React/Vue/Svelte/Solid, JSX, framework renderer, npm ecosystem, or Tailwind; islands are vanilla-JS factories | structural | astro-blood/README Honest limits |
| 3 | Codegen manual step outside dev; namespace convention required | chasing | astro-blood/README Honest limits |
| 4 | Markdown GFM-flavoured not full CommonMark: no raw HTML blocks, highlighting is small tokenizer not grammar; MDX no imports/expressions | chasing | astro-blood/README Honest limits + Roadmap MDX |
| 5 | Remote content flat JSON objects only, fetched at startup/build not per request, whole-collection cache TTL | chasing | astro-blood/README Honest limits |
| 6 | Remote https on pre-alpha/unaudited TLS (tls.awslc): IPv4 only after DNS, no client certs, no redirects; root must provide tls layers + direct dep | structural | astro-blood/README Honest limits |
| 7 | DB SQLite only (no remote/libSQL), one file opened per request, not a pool; SSG renders without DB rows; sqlite3.c 8.9MB fetched not committed | chasing | astro-blood/README Honest limits + Roadmap pooled DB |
| 8 | Env fail-fast refuses to serve but process exits 0 (no exit-code API yet); check stderr | chasing | astro-blood/README Honest limits + Roadmap exit codes |
| 9 | Image service PNG/JPEG/BMP only: no WebP/AVIF (stb has no WebP codec), no EXIF; without astro-image /_image is 501 | chasing | astro-blood/README Honest limits + Roadmap WebP |
| 10 | Server single-process worker pool HTTP/1.1 keep-alive 100 req/conn: no HTTP/2, no TLS termination (nginx/Caddy in front) | chasing | astro-blood/README Honest limits + Roadmap HTTP/2+TLS |
| 11 | Adapters static + plain VPS only; no Cloudflare Workers/Vercel/Netlify SSR adapter | chasing | astro-blood/README Honest limits |
| 12 | Sessions/actions in-memory single process, reset on restart, absent in SSG; guarded pages need server adapter; Blood crypto unaudited | structural | astro-blood/README Honest limits |
| 13 | Dynamic config mode declarative subset: no custom handlers/middleware/DB/i18n/MDX/image; serving throughput unbenchmarked; Blood-app cold build unchanged ~3.8s primed cross-machine | chasing | astro-blood/README Honest limits |
| 14 | i18n routing+dictionaries only: no locale collections, pluralization, Accept-Language negotiation | chasing | astro-blood/README Honest limits + Roadmap |
| 15 | Middleware before-only: cannot rewrite response body after route | chasing | astro-blood/README Honest limits |
| 16 | API routes return ApiResult not bare Response; JSON body flat string/number/bool fields only | structural | astro-blood/README Honest limits |
| 17 | Server islands need server adapter; static prerenders fallback only; prefetch is link rel=prefetch, no Speculation Rules | chasing | astro-blood/README Honest limits |
| 18 | Standalone scaffold fetches core astro only from v1.1.0 tag; DB/image/remote opt-in | structural | astro-blood/README Honest limits (verified local git tag without sqlite3.c) |
| 19 | Benchmark loss: GET /about Hugo 71,054 rps beats astro-blood 61,900; serving at noise-level distance | chasing | astro-blood/README Benchmark table (4vCPU/8GiB, 32 keep-alive, median 3) |
| 20 | Benchmark caveats: warm build 0.003s is CLI compile cache; forced recompile 0.034s, first-ever Blood-app build 9.6s; dist 382B with adapter files off (+582B on) | structural | astro-blood/README Benchmark prose |
| 21 | Roadmap: public demo deploy + awesome-blood submission not done | chasing | astro-blood/README Roadmap |

## blood-security (8: chasing 3, fixed 0, structural 5)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | Not independently audited; not a substitute for audit | chasing | blood-security/README Honest limits + comparison table |
| 2 | Argon2id lanes p>1 run sequentially on one thread; no parallel-lane wall-clock benefit (default p=1 unaffected) | chasing | blood-security/README Honest limits |
| 3 | No memory-wiping/zeroization guarantee for password/key material | chasing | blood-security/README Honest limits |
| 4 | Verification caps reject Argon2id m>262144KiB/t>10/p>16/m*t>1048576; stronger hashes made elsewhere will not verify | structural | blood-security/README Honest limits (DoS guard) |
| 5 | Argon2d/Argon2i exposed for completeness/RFC vectors; only Argon2id for passwords | structural | blood-security/README Honest limits |
| 6 | Pure Blood = no hardware acceleration (no SHA-NI); performance limit | structural | blood-security/README Honest limits; Argon2id hash+verify ~0.5s measured |
| 7 | Constant-time is algorithmic, not cycle-exact timing guarantee on every CPU | structural | blood-security/README Honest limits |
| 8 | Deployment owned by user: secret storage, TLS termination, DB access control, dependency hygiene outside package | structural | blood-security/README Honest limits |

## bloodstack-auth (12: chasing 7, fixed 0, structural 5)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | RS256/ES256 ID tokens cannot be verified (stdlib has SHA-256/HMAC/Ed25519, no RSA/ECDSA); HS256+EdDSA only, fails closed — many hosted providers default RS256 | structural | bloodstack-auth/README Limits, stated plainly |
| 2 | No transport: discovery/JWKS fetch, token POST, userinfo are caller's HTTPS job | structural | bloodstack-auth/README Limits |
| 3 | No storage: pending state/nonce/verifier, refresh tokens, revocation in caller's store; single-use + rotation required | structural | bloodstack-auth/README Limits |
| 4 | Session payloads signed not encrypted; client can read subject/session id/data | structural | bloodstack-auth/README Limits |
| 5 | WebAuthn EdDSA only (alg -8); ES256/384/512 + RS256 COSE refused — some authenticators unsupported | structural | bloodstack-auth/README Limits (same stdlib reason) |
| 6 | WebAuthn attestation beyond none + packed self-attestation fails closed; no cert-chain/metadata validation | chasing | bloodstack-auth/README Limits |
| 7 | WebAuthn extension output parsed not processed; no public-suffix list, caller must pick registrable rpId | chasing | bloodstack-auth/README Limits |
| 8 | WebAuthn not tested against real browser/hardware authenticator; generated fixture vectors only | chasing | bloodstack-auth/README Limits |
| 9 | SAML responses cannot be accepted: XML Signature canonicalization/verification not implemented, verify always errors, unverified parser is inspection-only | chasing | bloodstack-auth/README Limits |
| 10 | SAML namespace prefixes matched by local name not URI; must tighten with signature verification | chasing | bloodstack-auth/README Limits |
| 11 | SAML HTTP-Redirect binding (raw DEFLATE) not generated; POST only; IdP-initiated refused by design | chasing | bloodstack-auth/README Limits |
| 12 | Unaudited package + stdlib crypto; test against provider before production sign-in | chasing | bloodstack-auth/README Limits |

## bloodstack-authz (2: chasing 0, fixed 0, structural 2)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | Engine decides, caller gathers: authentication, attributes, policy storage/distribution, obligation discharge are app's job | structural | bloodstack-authz/README Scope |
| 2 | Ordered comparisons integer-only; missing attribute is false for every operator incl. ne; type mismatch false | structural | bloodstack-authz/README conditions |

## bloodstack-mail (7: chasing 5, fixed 0, structural 2)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | One message per SMTP connection; no pooling/pipelining; IMAP ops one at a time | chasing | bloodstack-mail/README Limits |
| 2 | SMTP AUTH PLAIN/LOGIN + IMAP LOGIN only; no OAuth2/XOAUTH2/CRAM-MD5 | chasing | bloodstack-mail/README Limits |
| 3 | IMAP subset: no IDLE/APPEND/STORE/COPY/MOVE/EXPUNGE, no BODYSTRUCTURE/ENVELOPE parsing, RFC2047 encoded-words undecoded | chasing | bloodstack-mail/README Limits |
| 4 | Mailbox names quoted UTF-8 not modified UTF-7; strict servers reject non-ASCII names | chasing | bloodstack-mail/README Limits |
| 5 | UTF-8 text only; one IMAP response capped 64MiB; binary/very large FETCH out of scope | structural | bloodstack-mail/README Limits |
| 6 | No DKIM signing, S/MIME, or inline images (Content-ID) yet | chasing | bloodstack-mail/README Limits |
| 7 | TLS verification cannot be skipped (system roots or tls_root_pem); FFI native crypto via tls.awslc, allow_ffi required | structural | bloodstack-mail/README Limits + Install |

## bloodstack-orm (6: chasing 3, fixed 0, structural 3)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | SQLite only, one connection per Connection, no pool; one per thread or guard shared | chasing | bloodstack-orm/README Limits |
| 2 | Vendored SQLite amalgamation ~9MB C compiled each fresh build; Linux/macOS declared, Windows untested | chasing | bloodstack-orm/README Limits (pin 3.50.4) |
| 3 | execute drains/discards returned rows incl. RETURNING; use query | structural | bloodstack-orm/README Limits |
| 4 | Booleans read back 0/1 (SQLite has no boolean); timestamps caller-supplied ISO text, package does not read clock | structural | bloodstack-orm/README Limits |
| 5 | History records every attempted statement incl. rejected ones | structural | bloodstack-orm/README Limits |
| 6 | Composite keys/check constraints/triggers/views need hand-written Query | chasing | bloodstack-orm/README Limits |

## bloodstack-queue (7: chasing 4, fixed 0, structural 3)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | At-least-once delivery: leased-unacked job re-runs after restart; handlers must tolerate duplicates | structural | bloodstack-queue/README intro |
| 2 | Each append persists whole WAL file; compact() manual on long-lived queues | chasing | bloodstack-queue/README How persistence works |
| 3 | One Queue instance per WAL file; concurrent writers not coordinated | structural | bloodstack-queue/README How persistence works |
| 4 | AMQP/Kafka codecs only: no socket, session negotiation, channel/correlation tracking, TLS, auth — caller owns transport | structural | bloodstack-queue/README Wire codecs |
| 5 | AMQP float/double table values rejected on decode | chasing | bloodstack-queue/README AMQP |
| 6 | AMQP exchange/queue declaration, transactions, publisher confirms not covered | chasing | bloodstack-queue/README AMQP |
| 7 | Kafka Metadata v9 only; produce/fetch/groups/record batches + other versions not covered; no ApiVersions negotiation | chasing | bloodstack-queue/README Kafka |

## bloodstack-i18n (5: chasing 2, fixed 0, structural 3)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | Full formatting id-ID/en-US; other locales generic rules, English month/weekday names, en-US separators fallback | chasing | bloodstack-i18n/README intro + formatting sections |
| 2 | JSON number/boolean/null leaves skipped; missing key returns key, missing placeholder stays as written | structural | bloodstack-i18n/README Catalogs/Lookup/Interpolation |
| 3 | Fuzzy/obsolete/untranslated PO entries never serve lookup; non-UTF-8 charset header rejected | structural | bloodstack-i18n/README Gettext |
| 4 | Plural-Forms is C subset only; div/mod by zero yields 0, result clamped | structural | bloodstack-i18n/README Plural-Forms expressions |
| 5 | Currency symbols built in for 12 codes; unknown code renders 'CODE amount' | chasing | bloodstack-i18n/README currency formatting |

## bloodstack-template (3: chasing 1, fixed 0, structural 2)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | No explicit Limits section in README (registry gap in source) | chasing | bloodstack-template/README headings: Syntax/Errors/Benchmark only |
| 2 | Missing context name renders empty text (silent) | structural | bloodstack-template/README Context values |
| 3 | Benchmark on shared heavily loaded VM (load ~18): absolute numbers noisy, paired ratio is signal | structural | bloodstack-template/README Benchmark (46 tests) |

## bloodstack-genui (3: chasing 0, fixed 0, structural 3)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | 20 allowlisted components only; no arbitrary HTML, inline style, script, class, or handler props by design | structural | bloodstack-genui/README Safety rules |
| 2 | Actions are data-action names only; client code decides behavior; layout/color/spacing entirely caller CSS | structural | bloodstack-genui/README Safety rules + Rendering |
| 3 | Default caps depth 32 / 1,000 nodes / 200 children / 10,000 bytes text (configurable) | structural | bloodstack-genui/README Limits |

## bloodstack-sync (5: chasing 2, fixed 0, structural 3)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | Whole-value LWW per key; no per-field/text merging, concurrent edit loses one value as conflict; richer CRDT future | chasing | bloodstack-sync/README Limits |
| 2 | Operation log grows without bound; caller needs snapshot/pruning; early tombstone drop can revive key | chasing | bloodstack-sync/README Limits |
| 3 | No transport/authentication/encryption; plain JSON batches, any peer delivering batch can write | structural | bloodstack-sync/README Limits |
| 4 | Node ids must stay unique/stable; shared id mints colliding op ids; single-owner Replica, multi-process state file uncoordinated | structural | bloodstack-sync/README Limits |
| 5 | Conflict history per merge direction; same divergence can appear on each replica | structural | bloodstack-sync/README Limits |

## bloodstack-deploy (4: chasing 0, fixed 0, structural 4)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | Generates plans/manifests only: no build stage (binary prebuilt), does not execute rollback | structural | bloodstack-deploy/README Dockerfile + Rollback plans |
| 2 | OCI diff_ids caller-supplied (package does not build layers); Healthcheck in config is Docker extension strict OCI ignores | structural | bloodstack-deploy/README OCI caveats |
| 3 | Docker/Compose HTTP probe requires your binary implement --healthcheck (minimal images have no curl/wget) | structural | bloodstack-deploy/README Healthchecks |
| 4 | Rollback commands assume kubectl + deployment/service named app, container app, blue-green <app>-green + version label; adapt before running | structural | bloodstack-deploy/README Rollback plans |

## bloodstack-edge (3: chasing 1, fixed 0, structural 2)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | fetch is fetch_stub; production host still owns real fetch/secrets/KV persistence (DESIGN.md) | chasing | bloodstack-edge/README Model + Wasm |
| 2 | Cooperative op budget + deadline, body/response ceilings; evict drops KV store, next dispatch cold | structural | bloodstack-edge/README Model |
| 3 | Wasm numbers measured one VM under Node only (~25KB module, compile ~0.84ms) | structural | bloodstack-edge/README Wasm |

## bloodstack-otel (3: chasing 2, fixed 0, structural 1)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | Signal model + payload layer, not SDK: no network client, batching timer, retry loop; caller owns transport/scheduling | structural | bloodstack-otel/README Scope and limits |
| 2 | Attribute values scalar only; array-valued attributes not supported yet | chasing | bloodstack-otel/README Scope and limits |
| 3 | Metrics cumulative only; no delta temporality or views | chasing | bloodstack-otel/README Scope and limits |

## bloodstack-release (3: chasing 1, fixed 0, structural 2)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | Does not sign/verify, fetch dependency metadata, or walk filesystem; key management + artifact collection caller's | structural | bloodstack-release/README Conventions and limits |
| 2 | Timestamps exact UTC YYYY-MM-DDTHH:MM:SSZ only; offsets/fractional refused | structural | bloodstack-release/README Conventions and limits |
| 3 | Unaudited; review before relying for release integrity | chasing | bloodstack-release/README Conventions and limits |

## bloodstack-workflow (3: chasing 1, fixed 0, structural 2)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | Each append persists whole log; log retained in full, no compaction | chasing | bloodstack-workflow/README How persistence works |
| 2 | One Engine per log file; concurrent writers uncoordinated; steps sequential, no parallel branches; handlers synchronous on caller thread | structural | bloodstack-workflow/README How persistence works |
| 3 | Crash mid-activity re-dispatches same attempt/idempotency_key; handler must be idempotent | structural | bloodstack-workflow/README Crash recovery |

## bloodstack-realtime (3: chasing 0, fixed 0, structural 3)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | Transport-agnostic core, no I/O: caller owns sockets, draining outboxes, closing slow consumers | structural | bloodstack-realtime/README intro + Putting it together |
| 2 | Backpressure loss possible by policy (drop/coalesce/disconnect); loss counted never silent, caller must close | structural | bloodstack-realtime/README outbox/backpressure |
| 3 | Default caps 10k connections/1k rooms/100 subs/64KiB payload/256 msgs+256KiB outbox | structural | bloodstack-realtime/README Configuration |

## bloodstack-ai (4: chasing 3, fixed 0, structural 1)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | No built-in transport/provider client/streaming; caller supplies send/receive + model calls; server requests/notifications handled in transport, exactly matching response expected | structural | bloodstack-ai/README Limits |
| 2 | MCP surface initialize/ping/tools/list/tools/call only; resources/prompts/sampling/elicitation not implemented | chasing | bloodstack-ai/README Limits |
| 3 | Schema validation documented subset, fails closed outside; resolve $refs before handing schemas in | chasing | bloodstack-ai/README Limits |
| 4 | Tool result text extraction text parts only; other parts verbatim JSON; chat JSON is neutral shape not provider wire format; tests all against MockServer | chasing | bloodstack-ai/README Limits + Chat + Tests (27 tests) |

## bloodstack-payments (3: chasing 0, fixed 0, structural 3)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | No network I/O, real charges, or card data; hosted fields/redirect + references only | structural | bloodstack-payments/README Scope and responsibilities |
| 2 | Stores in-memory reference semantics; caller must persist with uniqueness on idempotency keys/event ids | structural | bloodstack-payments/README Scope |
| 3 | Amounts bounded signed 64-bit minor units; past bound is error; unaudited | structural | bloodstack-payments/README Scope |

## bloodstack-pdf (3: chasing 2, fixed 0, structural 1)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | Writer PDF 1.4 classic xref, 14 core fonts only (no embedding); WinAnsi text, other code points render '?' | structural | bloodstack-pdf/README Text and fonts |
| 2 | text_width exact for Courier, per-character average estimate for proportional fonts | chasing | bloodstack-pdf/README Text and fonts |
| 3 | JPEG images only embedded; parser classic xref-table only, no object/xref streams, no page-text extraction | chasing | bloodstack-pdf/README Images + Parsing |

## bloodstack-image (4: chasing 3, fixed 0, structural 1)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | JPEG/GIF header metadata only; entropy-coded pixel data not implemented, decode() errors | chasing | bloodstack-image/README JPEG and GIF |
| 2 | PNG interlaced Adam7 returns error; compressed zTXt/iTXt listed not decoded; encode filter-None 8-bit only | chasing | bloodstack-image/README PNG + Metadata |
| 3 | BMP RLE/bitfield and 1/4/16bpp rejected; 8-bit RGBA model, 268,435,456-pixel cap, 16-bit samples scaled to 8-bit | structural | bloodstack-image/README image model + BMP/PNG |
| 4 | No WebP/AVIF/HEIC codec (see Umbrella media roadmap) | chasing | bloodstack-image/README codecs list: PPM/PGM/BMP/PNG + JPEG/GIF headers |

## bloodstack-sso (4: chasing 3, fixed 0, structural 1)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | SAML XML Signature verification not implemented; verify always Err, unverified parse never for sign-in — do not build login on this stage yet (duplicates bloodstack-auth SAML stage) | chasing | bloodstack-sso/README Limits, stated plainly |
| 2 | SAML HTTP-Redirect binding not generated (raw DEFLATE); encrypted assertions refused | chasing | bloodstack-sso/README Limits |
| 3 | SCIM core User/Group only; extension attrs carried untyped; caller owns transport/auth/uniqueness/storage/clock | structural | bloodstack-sso/README Limits + intro |
| 4 | Unaudited; review before use | chasing | bloodstack-sso/README Limits |

## bloodstack-storage (4: chasing 2, fixed 0, structural 2)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | Single-part uploads only; no multipart builder yet | chasing | bloodstack-storage/README Limits |
| 2 | Builders stop at request: no transport/retries/redirects; caller HTTP client | structural | bloodstack-storage/README Limits |
| 3 | Presigned URLs sign host only; extra signed headers not enforced | chasing | bloodstack-storage/README Limits |
| 4 | Local driver no metadata sidecar: content type guessed from key, etags SHA-256 not MD5; single-node/dev shape | structural | bloodstack-storage/README Limits + intro |

## bloodstack-test (4: chasing 2, fixed 0, structural 2)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | HTTP test client pure model, no sockets; route table one segment per :param, flat JSON field asserts | structural | bloodstack-test/README HTTP test client |
| 2 | Coverage is explicit recording model (declare/hit/branch fed by instrumentation), not automatic instrumentation | structural | bloodstack-test/README Coverage |
| 3 | Property shrink integer-only toward range floor; generators limited set (i64/u64/bool/f64/string/vec/shuffle) | chasing | bloodstack-test/README Property-based checks |
| 4 | No explicit Limits section in README (registry gap in source) | chasing | bloodstack-test/README headings |

## Blood Symphony (4: chasing 2, fixed 0, structural 2)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | Clone clones melody/structure, not singer voice or original timbre; dense mixes interleave chord tones | structural | blood-symphony/README Features: Clone |
| 2 | Clone accuracy measured: tempo 112.25 vs 112 true, melody precision 0.79 recall 0.86 on demo ground truth | chasing | blood-symphony/README Clone accuracy |
| 3 | Voice-to-music needs external TinyASR .tzf model pack; input 16kHz mono 16-bit WAV; CPU only, no Metal/GPU | structural | blood-symphony/README Voice to music |
| 4 | Output 16-bit stereo PCM WAV; one-pole filters, Schroeder reverb; roadmap FM/wavetable, biquad+resonance/flanger, live playback FFI, piano-roll studio | chasing | blood-symphony/README Features + Roadmap |

## vena-crypto (5: chasing 2, fixed 0, structural 3)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | Pre-alpha unaudited; do not protect production secrets yet; learning/interoperability | structural | vena-crypto/README Status block |
| 2 | PBKDF2 chosen over Argon2 for cross-language stdlib availability (600k iterations OWASP) | structural | vena-crypto/README Format |
| 3 | Only Python+Node snippets executed/cross-verified; other 9 language snippets not executed in this environment | chasing | vena-crypto/README Snippets verified-by-execution note |
| 4 | External web binary build blocked: pinned vena_http manifest lacks .Scheduler capability; library/tests build, live tools run inside docs site | chasing | vena-crypto/README Web app known packaging issue |
| 5 | Stored handlers cannot carry Random: startup 32-byte seed, per-request salt/nonce = BLAKE3(seed||request id||purpose); library API caller supplies salt/nonce | structural | vena-crypto/README Entropy note + Blood library |

## bloodstack-ci (2: chasing 0, fixed 0, structural 2)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | PASS-NO-TESTS when no *test*.blood, SKIP-NO-PACKAGE without package.blood — green can mask missing tests | structural | bloodstack-ci/README Pieces |
| 2 | Instabox machine auto-suspends 1800 idle s, free plan 120-min run cap; no on-box timer, Muse cron every 6h wakes it; 600s exec cap worked around with nohup+poll | structural | bloodstack-ci/README Schedule + Pieces |

## bloodstack-submissions (6: chasing 5, fixed 1, structural 0)

| # | Limit | Status | Proof / source |
|---|---|---|---|
| 1 | DO NOT SUBMIT YET: nothing submitted/pushed/PR'd, drafts await maintainer go-ahead | chasing | bloodstack-submissions/README title + intro |
| 2 | bloodbank blocker: all 7 packages carry entry+caps for example, bloodbank lists libraries only (manifest without entry) so will skip them | chasing | bloodstack-submissions/README one blocker |
| 3 | Advertised v<version> tags not verified to exist/match package.blood from workspace | chasing | bloodstack-submissions/README Pre-submit checklist |
| 4 | bloodstack-orm manifest missing description+toolchain; README install line needs pinned github form | chasing | bloodstack-submissions/README checklist |
| 5 | Missing SECURITY.md/package.lock/.gitignore where applicable; blood-resource.json not copied/validated; platforms [linux] is tested set to confirm; awesome-blood author-star is owner action | chasing | bloodstack-submissions/README checklist |
| 6 | Hold list stale: ai/deploy/genui/otel/realtime/release/workflow/dbtools called local-only no README, several now have READMEs | fixed | bloodstack-submissions/README Scope vs bloodstack-*/README.md present 2026-12-31 |

## Coverage gaps (not counted above)

These directories existed at collection time with **no README.md**, so any limits in their code/headers are *not* in this registry — each needs a README with an honest-limits section before it can be registered: `bloodstack-crdt`, `bloodstack-dbtools`, `bloodstack-graphql`, `bloodstack-grpc`, `bloodstack-lint`, `bloodstack-rpc`, `bloodstack-search`, `bloodstack-ssh`, `bloodstack-tuning`, `bloodstack-wasm`. (List shrank during collection as READMEs landed; re-check before citing.)

Also out of scope by instruction: BENCHMARKS.md / STATE.md / SECURITY.md / CHANGELOG.md / DESIGN.md and nested package READMEs (e.g. `vena-tls/README.md`, `symphony-asr/README.md`) — limits stated only there are not registered here.

## Maintenance

When a limit closes, flip its status to `fixed` and put the proof (test count, live check, benchmark run) in the Proof column; do not delete the row. When a package README gains a limits section, add its rows here in the same change.


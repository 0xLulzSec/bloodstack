# Bloodstack — State

Consolidated tracking file for every wave, package, and blocker.
[ROADMAP.md](ROADMAP.md) is the plan; this file is the snapshot of where
things actually stand. Nothing is claimed here before it is proven.

**Shipped gate (2026-12-31):** a package is **✅ Shipped** only with
public repository + green public CI on the tagged commit + git tag +
published release + `SHA256SUMS` checksums manifest, all publicly
checkable. Full definition, evidence, and owner checklist:
[docs/CI-EVIDENCE.md](docs/CI-EVIDENCE.md). **No package meets the
full gate yet, so none is labeled Shipped** — earlier "shipped"
wording in the wave notes below is superseded by this gate: read it
as Published (pre-release) for public packages and In progress for
local ones. No package repository carries a public CI workflow,
tag, release, or checksums manifest yet.

- **Snapshot:** 2026-12-31 ~13:40 WIB (06:40 UTC), taken mid-swarm —
  new package directories were still appearing while this was written,
  so in-flight rows may already be stale. Re-verify before acting.
- **Umbrella:** `0xLulzSec/bloodstack`, branch `main`, head before
  this sync `21cf3bd0d19c` (benchmark tuning round; the prior
  "Wave 2 shipped" label at `a0db76088680` is superseded by the
  gate above). This sync is the commit that follows it.
- **Public packages (15), heads verified 2026-12-31:**
  `blood-security` 0.3.0 `efedede`, `bloodstack-ai` 0.1.0 `f35ef6e`,
  `bloodstack-auth` 0.3.0 `1b768ed`, `bloodstack-dbtools` 0.1.0
  `d1ae202`, `bloodstack-deploy` 0.1.0 `0e18975`,
  `bloodstack-i18n` 0.2.0 `11bce5f`, `bloodstack-mail` 0.2.0
  `0a47522`, `bloodstack-orm` 0.2.0 `68b55f7`, `bloodstack-otel`
  0.1.0 `c0f3f5c`, `bloodstack-queue` 0.3.0 `38a154f`,
  `bloodstack-realtime` 0.1.0 `a2b18a2`, `bloodstack-release`
  0.1.0 `4eeec86`, `bloodstack-rpc` 0.1.0 `8248221`,
  `bloodstack-template` 0.2.0 `4459ad4`, `bloodstack-workflow`
  0.1.0 `2447883`. All 📦 Published (pre-release). Repositories for
  `bloodstack-edge`, `bloodstack-sso`, and `bloodstack-sync` were
  created 2026-12-31 but were empty when checked (409, no commits);
  they remain 🔨 In progress until content lands.
- **Private CI evidence:** run 2026-12-31T06:16:12Z on a dedicated
  machine, Blood 0.0.28, `blood check` + `blood test`, 32 local
  packages: 23 pass, 8 fail, 1 skipped. Public-package failures to
  chase first: `bloodstack-dbtools`, `bloodstack-mail`,
  `bloodstack-orm` (test), `bloodstack-rpc`. Local failures:
  `bloodstack-graphql`, `bloodstack-lint`, `bloodstack-search`,
  `bloodstack-ssh`. Private evidence satisfies no gate item; the
  umbrella documentation-integrity workflow
  (`.github/workflows/ci.yml`) is prepared locally but the snapshot
  integration cannot write workflow files (403, 2026-12-31), so it
  awaits an owner push; a package workflow template is
  in [docs/CI-EVIDENCE.md](docs/CI-EVIDENCE.md), unproven in public
  CI until its first green run.
- **Toolchain:** Blood 0.0.28 (pre-alpha, no compatibility guarantee;
  upstream cryptography and TLS unaudited — stated in every README).
- **Labels:** ✅ shipped (full gate) · 📦 published (pre-release,
  public, gate incomplete) · 🔨 in progress (local, or red CI) ·
  🗓️ planned (roadmap only) · ⚠️ blocker / caveat.

## Waves

### Wave 0 — Umbrella foundation ✅ (Phase 0, mostly)

Umbrella repo with vision/mission, ecosystem map, logo/identity,
standards (`docs/standards/`), contribution + security + conduct docs,
issue/PR templates, docs site content (`docs/`: getting started, one
guide per shipped package, security and benchmark guides), registry
readiness (`docs/REGISTRY.md`), ASVS self-audit (`docs/ASVS-AUDIT.md`),
and reproducible benchmarks (`BENCHMARKS.md`, `benchmarks/`, `bench/`).

Open from Phase 0: awesome-blood / HOL submission not yet made
(registry doc is preparation only, awaiting explicit go-ahead);
sponsor links not yet live.

### Wave 1 — Core packages ✅ (Phase 1 / Phase 3 core)

Seven packages public under `0xLulzSec`, each with README, CHANGELOG,
MIT license, and `blood test` suite, all on toolchain 0.0.28:

| Package | Version | Covers |
|---|---|---|
| `bloodstack-template` | 0.1.0 | Template engine: autoescape, filters, loops, inheritance, includes |
| `blood-security` | 0.2.0 | scrypt/PBKDF2 hashing, SHA-256/HMAC, CSRF, signed sessions, rate limiting, headers, validation/encoding |
| `bloodstack-auth` | 0.2.0 | Signed session cookies, synchronizer + double-submit CSRF, Origin/Fetch-Metadata, OAuth2 code + PKCE (S256), OIDC discovery, ID-token verification (HS256/EdDSA) |
| `bloodstack-orm` | 0.2.0 | SQLite query builder + model layer, schema builder, migrations, relations, transactions; bound parameters only |
| `bloodstack-mail` | 0.1.0 | SMTP send: text + HTML, MIME attachments, STARTTLS / implicit TLS, AUTH PLAIN/LOGIN |
| `bloodstack-queue` | 0.2.0 | Persistent WAL job queue: lease/ack, exponential-backoff retry, dead-lettering, delayed jobs, worker loop |
| `bloodstack-i18n` | 0.2.0 | JSON catalogs, fallback chain, plural rules, interpolation, number/date/time/currency formatting (`id-ID`, `en-US`) |

Pre-existing layers the roadmap counts as shipped: full-stack
framework (Vena: file routing/codegen, SSR/SSG, typed API + OpenAPI,
SQLite/Postgres, auth/CSRF/rate-limit, queues, channels/LiveView,
HTTP/2 + in-binary TLS 1.3), static site generation (astro-blood),
crypto tooling (vena-crypto; unaudited, standard AES-256-GCM plus a
Blood-only format), audio (blood-symphony), API tooling pattern.

### Wave 2 — Deepening the shipped seven 🔨

Local work expanding Wave 1 packages beyond their last public sync;
present on disk, **not yet verified public** at snapshot:

- `bloodstack-auth`: `webauthn.blood` (passkeys, EdDSA) and
  `saml.blood` (SAML AuthnRequest generation) added locally —
  roadmap still lists SAML as planned; passkeys were P0.
- `bloodstack-mail`: `imap.blood` (IMAP read) + mock IMAP fixture —
  roadmap still lists IMAP as planned.
- `bloodstack-queue`: `kafka.blood`, `amqp.blood`, `wire.blood` +
  wire tests — roadmap still lists Kafka/AMQP as planned.
- `bloodstack-i18n`: `gettext.blood` (PO/MO catalogs) + fixtures —
  roadmap still lists gettext as planned. (This one has a public
  sync record; verify head before marking shipped.)
- `blood-security`: `argon2.blood` added locally — Argon2id was the
  P0 password-hashing gap.
- `bloodstack-orm`: vendored SQLite (`vendor/sqlite3.c/.h`),
  `sqlite.blood` + tests; Postgres/`pg` backend still 🗓️ planned.

Until each is pushed, tested on the stated toolchain, and its
changelog/README updated, ROADMAP.md correctly keeps them planned.

### Wave 3 — Gap swarm: new packages 🔨 (local only at snapshot)

New 0.1.0 packages scaffolded in the 2026-12-31 swarm, each a local
directory with `package.blood` (toolchain 0.0.28) and core modules.
None had a public sync record at snapshot, and most still lack
README/CHANGELOG — by the standard above, none is shipped yet:

| Package | Scope (from manifest) | Tests file |
|---|---|---|
| `bloodstack-ai` | MCP JSON-RPC client core, schema pinning/validation, tool-call approval gate, provider-agnostic chat types, eval harness | yes |
| `bloodstack-authz` | Authorization (RBAC/ABAC-class) | — |
| `bloodstack-dbtools` | Database tooling (backup/PITR-class) | — |
| `bloodstack-deploy` | Preview deploy: Dockerfile/OCI generation, preview env naming, healthchecks, rollback plans, manifest validation | — |
| `bloodstack-edge` | Edge isolates: per-request contexts, capability grants, resource budgets, wasm32 mapping | yes |
| `bloodstack-genui` | Declarative generative-UI spec, allowlist validation, safe HTML rendering | — |
| `bloodstack-grpc` | gRPC layer | — |
| `bloodstack-image` | Image codecs (AVIF/HEIC-class gap) | — |
| `bloodstack-lint` | Lint / DX tooling | — |
| `bloodstack-otel` | Traces/spans, metrics, structured logs, OTLP JSON export, W3C propagation | yes |
| `bloodstack-payments` | Payments (hosted checkout/subscriptions/webhooks) — directory only at snapshot | — |
| `bloodstack-pdf` | PDF rendering | — |
| `bloodstack-realtime` | Rooms, presence, pub/sub, heartbeat, backpressure, RFC 6455 frame codec | — |
| `bloodstack-release` | Checksums manifests, CycloneDX/SPDX SBOM, SLSA-style provenance + DSSE, semver/changelog tooling | yes |
| `bloodstack-rpc` | Typed server functions: procedure registry, schema validation, JSON codec, error envelope, auth hook, generated Blood/JS client stubs | — |
| `bloodstack-search` | Search layer | — |
| `bloodstack-sso` | SCIM 2.0 provisioning + SAML 2.0 Web Browser SSO messages | — |
| `bloodstack-sync` | Local-first sync / CRDT-class | yes |
| `bloodstack-workflow` | Durable workflows: steps, event-log replay, retries, saga compensation, timers, signals | yes |

These map to the roadmap's most-advanced matrix (AI, observability,
edge/deploy, durable workflows, realtime, supply chain, DX) and its
P0–P2 priorities. Exit bar per package, unchanged: public repo,
README with honest limits, CHANGELOG stating toolchain, passing
`blood test`, then roadmap row flips to ✅.

### Continuous tuning 🔨

`bloodstack-tuning` tracks the benchmark loop (cron
`bloodstack-continuous-tuning`, baseline 2026-12-31, second machine:
AMD EPYC 4 vCPU, Blood 0.0.28). Baseline honestly recorded:
template render **wins** vs Jinja2 (cached 0.53×, fresh parse+render
0.07× per round); SHA-256 and PBKDF2 **lose** vs hashlib (64 KiB
6.03×, 64 B 1.55×, PBKDF2-10k 4.48× after pad-state tuning).
No tuning run recorded yet (`last_run: null`).

## Package inventory (snapshot)

Sync head = last confirmed public snapshot push for that directory;
`—` means no confirmed public push from this workspace.

| Directory | Version | Last public sync | README / CHANGELOG / test files |
|---|---|---|---|
| astro-blood | — | — | Y / Y / 0 at root |
| blood-framework (Vena) | — | `prisma-ui/vena@1e51140` ⚠️ see blockers | Y / Y / 0 at root |
| blood-security | 0.2.0 | `0xLulzSec/blood-security@acdfb49` | Y / Y / 1 |
| blood-symphony | — | — | Y / — / 0 at root |
| bloodstack (umbrella) | — | `0xLulzSec/bloodstack@ab182b5` + docs `1521e88` | Y / — / 0 |
| bloodstack-ai | 0.1.0 | — | — / — / 1 |
| bloodstack-auth | 0.2.0 | `0xLulzSec/bloodstack-auth@1077fe0` | Y / Y / 1 |
| bloodstack-authz | 0.1.0 | — | — / — / 0 |
| bloodstack-dbtools | 0.1.0 | — | — / — / 0 |
| bloodstack-deploy | 0.1.0 | — | — / — / 0 |
| bloodstack-edge | 0.1.0 | — | — / — / 1 |
| bloodstack-genui | 0.1.0 | — | — / — / 0 |
| bloodstack-grpc | 0.1.0 | — | — / — / 0 |
| bloodstack-i18n | 0.2.0 | `0xLulzSec/bloodstack-i18n@11bce5f` | Y / Y / 2 |
| bloodstack-image | 0.1.0 | — | — / — / 0 |
| bloodstack-lint | 0.1.0 | — | — / — / 0 |
| bloodstack-mail | 0.1.0 | `0xLulzSec/bloodstack-mail@1383650` | Y / Y / 1 |
| bloodstack-orm | 0.2.0 | `0xLulzSec/bloodstack-orm@3c4fcfd` | Y / Y / 2 |
| bloodstack-otel | 0.1.0 | — | — / — / 1 |
| bloodstack-payments | — | — | — / — / 0 |
| bloodstack-pdf | 0.1.0 | — | — / — / 0 |
| bloodstack-queue | 0.2.0 | `0xLulzSec/bloodstack-queue@38a154f` | Y / Y / 2 |
| bloodstack-realtime | 0.1.0 | — | — / — / 0 |
| bloodstack-release | 0.1.0 | — | — / — / 1 |
| bloodstack-rpc | 0.1.0 | — | — / — / 0 |
| bloodstack-search | 0.1.0 | — | — / — / 0 |
| bloodstack-sso | 0.1.0 | — | — / — / 0 |
| bloodstack-sync | 0.1.0 | — | — / — / 1 |
| bloodstack-template | 0.1.0 | `0xLulzSec/bloodstack-template@1c36829` | Y / Y / 1 |
| bloodstack-tuning | — | — | state file only |
| bloodstack-workflow | 0.1.0 | — | — / — / 1 |
| vena-crypto | 0.1.0 | — | Y / — / 1 |

## Blockers and open risks

1. **Blood is pre-alpha (0.0.28).** No backward-compatibility
   guarantee before 1.0; every release must state its tested
   toolchain. Upstream crypto/TLS is **unaudited**, and so is every
   Bloodstack package — `docs/ASVS-AUDIT.md` is a self-audit mapping,
   not a certification. Nothing may be described as production-ready
   on that axis.
2. **Wave 3 is not shipped.** 19 new packages exist locally; most
   lack README/CHANGELOG and several lack test files. Each needs
   repo creation, tests green on 0.0.28, docs, and a public push
   before any roadmap row moves. Concurrent swarm writes also mean
   this snapshot ages in minutes.
3. **Wave 2 divergence.** Auth/mail/queue/security/orm local trees
   are ahead of their public sync heads (WebAuthn, SAML, IMAP,
   Kafka/AMQP, Argon2, vendored SQLite). Umbrella docs guides lag
   shipped code in places (versions, test counts, planned-vs-shipped
   features — itemized in `docs/ASVS-AUDIT.md`).
4. **Coordinated releases not done.** Semver + changelog +
   tested-toolchain note + checksums + stable tags for every
   package (Phase 1 exit criterion) — tags are also what
   bloodbank/blood.supply index, so registry listing waits on them.
5. **Registry submission pending owner go-ahead.**
   `docs/REGISTRY.md` is preparation only: no awesome-blood/HOL PR,
   no blood.supply submission, no sponsor links live yet. The
   awesome-blood flow also needs the repo owner to star the catalog
   and scanner repos — an owner action, never done silently.
6. **Known performance losses.** SHA-256/PBKDF2 trail hashlib by
   1.55×–6.03× (see tuning baseline); template rendering leads.
   Losses stay published alongside wins per BENCHMARKS.md.
7. **Vena provenance caveat.** The local sync record for
   `blood-framework` points at `prisma-ui/vena@1e51140`; that
   account later returned 404 and work was re-pushed under
   `0xLulzSec`. Verify the canonical remote head before the next
   Vena push; do not trust the stale record.
8. **Roadmap remainders still planned** (no local package yet):
   media codecs beyond image (MP3/Opus/AAC, MIDI, MP4/WebM),
   camera/mic capture, speech recognition, TTS, ONNX/inference,
   MySQL/MongoDB/Elasticsearch clients, SSH/FTP/LDAP/WebRTC,
   Bluetooth/USB/serial, DOCX/XLSX/PPTX, browser automation (CDP),
   debugger (DAP), VS Code extension, game engine/ECS, registry
   publishing flow + discovery portal, prebuilt multi-platform
   binaries, ORM Postgres backend.

## How to update this file

On every wave landing: move the package row from 🔨 to ✅ with its
public head, flip the matching ROADMAP.md checkbox in the same
commit, and refresh the snapshot line. If a claim here cannot be
re-verified, downgrade it — honest status is the standard.

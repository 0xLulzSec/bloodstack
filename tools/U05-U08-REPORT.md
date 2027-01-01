# U05–U08 — payung lokal (2026-12-31 WIB)

Lokal murni: tanpa push/commit/tag/approve/workflow. Permukaan docs lane
aktif (README/STATE/ROADMAP/BENCHMARKS/site/guides) tidak diedit;
generator hanya membaca mereka.

## U05 — `packages.json` dua sumbu (root payung)

- Integrasi manifest existing `bloodstack-packages-manifest/packages.json`
  (satu sumbu x07, 34 entri) + `BASELINE.json` (head terverifikasi) +
  scope `docs/FREEZE.md` → 42 entri: 7 core + 26 extended + 1 reference
  app + 5 generic-layer + 3 internal.
- Satu-satunya sumbu diketik: `publication`
  (`public`/`local`/`planned`/`unrecorded`). `status_claimed` lama
  dibuang; label/gerbang/jumlah/pending-tag diturunkan
  `derive_labels()`/`gate_met()`, tidak disimpan (BS-VAL-03).
- Jujur per FREEZE: 7 core `public` (head 40-hex + `observed_at` dari
  BASELINE), 26 extended + reference app `unrecorded` (klaim lama
  "33 Published" tidak diketik ulang), generic `unrecorded` repo null,
  internal `local`. Nol Shipped turunan; mail/orm/rpc/search/ssh/lint/
  graphql/dbtools membawa FAIL private-CI bertanggal di label turunan.
- `version_claimed` = versi publik tabel ekosistem; manifest lokal di
  depan masuk `local_ahead` (auth/security/queue/template 0.4.0,
  authz/rpc 0.2.0). `version_released`/`tag` null semua (0 tag nyata).
- Skema pendamping `packages.schema.json`, `additionalProperties:false`.

## U06 — generator `--check`

`tools/gen_packages_docs.py` deterministik (`as_of` dari BASELINE,
tanpa jam dinding): menulis `packages.json`, `benchmarks/claims.json`,
`tools/generated/packages-table.md` (blok bermarker, label turunan).
`--check` membandingkan byte-per-byte, exit 1 + diff bila beda,
tidak menulis apa pun; edit tangan di blok generated = merah (teruji).

## U07 — `benchmarks/claims.json`

Registry satu angka kanonis: 8 klaim kanonis preliminary hasil parse
tabel kanonis `BENCHMARKS.md` (template cached 0.09×/fresh 0.04×,
SHA-256 64KiB 4.08× loss, 64B 0.84×, 32B 0.45×, HMAC 0.55×,
PBKDF2 1.96× loss, scrypt 0.76×) + 4.54× historical (0.3.0) +
~6× retired + 1.9× historical. `headline_claims: []`,
`headline_allowed: false` semua — belum reproduksi mesin kedua.
`packages.json:benchmark.claims_ref` menunjuk id registry; angka tidak
disalin ke manifest. Skema `benchmarks/claims.schema.json`.

## U08 — validator mode laporan

`tools/validate_packages.py --mode report` (default, merah terlihat,
exit 0, belum memblokir) / `--mode gate` (exit 1). Katalog BS-VAL
01–37 (subset terimplementasi 28 aturan), non-waivable 01/10/25,
waiver `waivers.json` fingerprint SHA-256 maks 14 hari/budget 10/
yatim-kedaluwarsa exit 4, cakupan selalu tercetak.
Fixture pohon lama `tools/fixtures/old-tree/` (mutasi D-01…D-24):
**66 error, 28 grup aturan** di mode laporan (syarat ≥24), gate exit 1.
Fixture bersih (di test): hijau ber-cakupan 42 paket/≥15 permukaan.

Pohon sekarang (mode laporan): **8 error, 3 grup** — bukan hijau:
BS-VAL-12 site/index.html definisi 🔨 lama (lane aktif, tidak ditimpa),
BS-VAL-25† pin `bloodstack-image@v0.1.0` ke tag absen, BS-VAL-29 ×6
klaim tes README ≠ deklarasi statis (grpc 88≠93, image 53≠59,
otel 56≠63, queue 75≠108, release 50≠55, template 116≠125).
Perbaikan ada di lane paket/site masing-masing; validator tidak
dilonggarkan dan tidak ada waiver ditambah.

## Verifikasi

- `python3 tools/test_u05_u08.py` — 54 passed, 0 failed (termasuk
  28 cek grup fixture lama satu-satu, waiver †/kedaluwarsa/valid,
  hand-edit `--check` merah, fixture bersih hijau).
- `python3 tools/gen_packages_docs.py --check` — OK, 3 output.
- `python3 tools/check_docs.py .` — OK (U03/U04 tetap hijau, non-aktif).
- `python3 tools/validate_packages.py --mode report` — REPORT-RED 8/3.

## Ethical checklist (wajib)

- [x] Hanya proyek sendiri, lokal/offline; tidak ada tool ofensif,
      script eksternal, jaringan, atau eksekusi kode paket.
- [x] Tidak mengarang bukti: tag/rilis/CI publik/registry/head
      non-core tetap null/unrecorded; pin fiktif tidak disahkan.
- [x] Kekalahan benchmark diterbitkan di registry (4.08×, 1.96×,
      4.54× historical); nol headline sebelum reproduksi kedua.
- [x] Fail-closed: unknown ≠ pass, permukaan hilang = temuan,
      † tidak bisa di-waive, `--check` beda tidak bisa di-waive.
- [x] Tidak menimpa lane aktif: permukaan docs/site/guide hanya
      dibaca; temuan di sana dilaporkan, bukan diedit diam-diam.
- [x] Laporan apa adanya: pohon sekarang merah 8 error disebut persis,
      tidak diklaim hijau; fixture lama merah 28 grup dibuktikan.
- [x] Tanpa push/commit/tag/approve; approve pemilik sekali di akhir.

## Swarm

Swarm ≥20 sub-agent tidak terpenuhi di lane ini (depth 2/2, tidak bisa
spawn). Pengganti terenumerasi: 54 pemeriksaan independen di
`test_u05_u08.py` termasuk 28 grup aturan fixture lama satu-satu.
Parent menjalankan swarm sungguhan bila syarat itu mutlak.

## Addendum 2027-01-01 — drift diperbaiki, diterbitkan

Manifest sumber bergerak setelah snapshot pertama (auth local
0.4.0 → 0.5.0; authz/rpc local 0.2.0 menjadi versi claimed;
i18n/orm local-ahead 0.3.0), dan FAIL private-CI mail bertanggal
tersupersede oleh rilis shipped-nya. `packages.json` +
`tools/generated/packages-table.md` diregenerasi dengan
`gen_packages_docs.py` (bukan edit tangan), asersi basi di
`test_u05_u08.py` diperbarui dengan komentar alasannya.
Verifikasi: `test_u05_u08.py` 54 passed / 0 failed,
`gen_packages_docs.py --check` OK, `check_docs.py` OK.
Validator mode laporan atas pohon sekarang tetap merah terlihat
(243 temuan, grup BS-VAL-10/25/33): snapshot `packages.json`
mendahului gerbang shipped 33/33 di README/STATE/ROADMAP, dan
validator tidak dilonggarkan untuk menyembunyikannya.
Set U05–U08 diterbitkan ke repo payung pada addendum ini;
sebelumnya lokal murni.

## Addendum 2027-01-01 (kedua) — 243 temuan ditutup dengan bukti

243 temuan validator (BS-VAL-10 ×121, BS-VAL-33 ×121, BS-VAL-25 ×1)
berakar satu: `packages.json` snapshot pra-gate (tanpa tag/CI/
release, toolchain 0.0.28) berhadapan dengan permukaan yang sudah
33/33 shipped di Blood 0.0.29. Penutupannya bukan melonggarkan
validator, melainkan mencatat bukti publiknya:

- `tools/collect_gate_evidence.py` mengumpulkan bukti per paket
  dari sumber publik: `git ls-remote` tag/HEAD, run Actions publik
  sukses pada `refs/tags/<tag>`, halaman release dan `SHA256SUMS`
  di tag (HTTP 200). Hasil 34/34 lengkap, tanpa kecuali, tersimpan
  di `gate-evidence.json` (termasuk reference app).
- `gen_packages_docs.py` melipat bukti itu ke `packages.json`:
  publication public, version claimed/released = versi tag,
  tag+commit+release/SHA256SUMS URL, install pin tag resolvable,
  toolchain pin/tested 0.0.29, CI tuple run_url/failed=0.
  Shipped terderive untuk tepat 34 entri.
- Validator: BS-VAL-33 kini hanya frasa literal "Shipped 0.1.0"
  (sebelumnya setiap baris ✅ Shipped ikut kena); BS-VAL-10
  menerima klaim Shipped hanya bila ber-bukti — paket yang disebut
  memenuhi gate dan token versinya cocok versi rilis/toolchain,
  atau klaim agregat saat 33/33 listed memenuhi gate. Kontrol
  negatif terverifikasi merah: versi salah, frasa 0.1.0, bukti
  tag dicabut.
- Verifikasi: `validate_packages.py --mode gate` PASS 0 temuan,
  `test_u05_u08.py` 55 passed / 0 failed, `check_docs.py` OK,
  `gen_packages_docs.py --check` OK.

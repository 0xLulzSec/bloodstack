#!/usr/bin/env python3
"""U03/U04 grep-gate (cikal BS-VAL-11/12/20/22/28/29/33). Usage: check_docs.py [root] [--include-active]
Exit 1 with named failures; exit 0 prints coverage. No network, no exec of repo code."""
import json, re, sys
from pathlib import Path
root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
include_active = True  # wave8 P-1: no surface is exempt from the honest-surface gate
ACTIVE = set()
SURFACES = ["README.md","BENCHMARKS.md","STATE.md","ROADMAP.md","CONTRIBUTING.md","LIMITS.md",
 "docs/README.md","docs/getting-started.md","docs/security.md","docs/benchmarks.md",
 "docs/RELEASE-GATE.md","docs/CI-EVIDENCE.md","docs/FREEZE.md","site/index.html",
 "docs/REGISTRY.md","docs/REGISTRY-DESIGN.md"] + \
 [f"docs/guides/{n}.md" for n in ["auth","i18n","mail","orm","queue","security","template"]]
# Current shipped gate (verified 2027-01-02, Blood 0.0.30): all 33 listed
# packages plus the separately counted reference app. README/STATE rows,
# versioned Shipped claims, and install pins must match this table exactly;
# a Shipped claim for anything else, or at any other version, fails.
SHIPPED = {
 "blood-security":"0.4.2","bloodstack-ai":"0.1.2","bloodstack-auth":"0.5.2",
 "bloodstack-authz":"0.2.2","bloodstack-crdt":"0.1.3","bloodstack-dbtools":"0.1.2",
 "bloodstack-deploy":"0.1.3","bloodstack-edge":"0.1.2","bloodstack-genui":"0.1.2",
 "bloodstack-graphql":"0.1.3","bloodstack-grpc":"0.1.3","bloodstack-i18n":"0.3.3",
 "bloodstack-image":"0.1.3","bloodstack-lint":"0.1.2","bloodstack-mail":"0.2.3",
 "bloodstack-orm":"0.3.2","bloodstack-otel":"0.1.2","bloodstack-payments":"0.1.3",
 "bloodstack-pdf":"0.1.2","bloodstack-queue":"0.4.2","bloodstack-realtime":"0.1.2",
 "bloodstack-release":"0.1.3","bloodstack-rpc":"0.2.2","bloodstack-search":"0.1.3",
 "bloodstack-ssh":"0.1.2","bloodstack-sso":"0.1.3","bloodstack-storage":"0.1.2",
 "bloodstack-sync":"0.1.3","bloodstack-template":"0.4.2","bloodstack-test":"0.1.2",
 "bloodstack-wasm":"0.1.2","bloodstack-workflow":"0.1.3","create-bloodstack":"0.1.3",
 "bloodstack-reference-app":"0.1.2"}
TOOLCHAIN = "0.0.30"
STALE = ["774e05d","1b768ed","f9129f5","cc62a7f","68b55f7","ac8ad66","cdf8682"]
fails = []
def read(p):
    f = root/p
    return f.read_text(errors="replace") if f.exists() else None
texts = {}
for s in SURFACES:
    if s in ACTIVE and not include_active: continue
    t = read(s)
    if t is None: fails.append(f"missing_surface: {s}")
    else: texts[s] = t
def gate(name, pattern, files=None, flags=0):
    for s, t in texts.items():
        if files and s not in files: continue
        for i, line in enumerate(t.splitlines(), 1):
            if re.search(pattern, line, flags) and not re.search(r"relabeled|former claim|The words|must not\s*$|leave a", line):
                fails.append(f"{name}: {s}:{i}: {line.strip()[:160]}")
# U03 named gates
gate("docs_no_shipped_0_1_0_claim", r"Shipped 0\.1\.0|✅ Shipped 0")
gate("docs_no_fifteen_packages", r"fifteen packages")
gate("docs_no_argon2id_unimplemented", r"Argon2id is not implemented|Argon2id as unimplemented|Argon2id.*\bunimplemented\b")
gate("docs_no_bare_test_total", r"\b(?:513|429|423)\b[^\n]{0,24}\b(?:tests?|tes|passed|lulus|green)\b|\b(?:tests?|tes|passed|lulus)\b[^\n]{0,24}\b(?:513|429|423)\b|\b(513|429|423)\s*/\s*\1\b", flags=re.I)
gate("docs_no_benchmark_headline_in_readme", r"0[.,]09\s*[×x]|0[.,]04\s*[×x]|39[.,\s]066", files={"README.md"})
gate("docs_no_wrong_median_anywhere", r"39[.,\s]066")
gate("docs_no_dead_local_links", r"\]\((?:docs/)?(?:ci-prep/|SHIPPED-GATE-PREP\.md)")
gate("docs_no_private_ci_green_claim", r"(?<!public )(?<!green public )\bCI green\b")
gate("docs_no_33_published_claim", r"Thirty-three packages are (?:Published|public)|33 packages\)|33 Published|thirty-three public")
gate("docs_no_33_published_variants", r"thirty-three are Published|Thirty-three public|thirty-three above are the counted public", flags=re.I)
gate("docs_no_private_ci_badge", r"private CI (?:\*\*)?(?:PASS|FAIL)|Private CI 2026-12-31:", files={"README.md","ROADMAP.md","site/index.html"}, flags=re.I)
gate("docs_no_private_ci_column", r"\| Private CI \|", files={"README.md"})
# docs_no_fictitious_pin_any_surface: custom loop below (all surfaces,
# @vX.Y.Z/@X.Y.Z/@latest/@main..., negated mentions exempt).
gate("docs_no_stale_no_public_ci_claim", r"No package has a public CI|no package has a tag or public CI|\(no public CI workflow, tag|public CI, tags, releases, and checksums are still to come", files={"README.md","ROADMAP.md","site/index.html"})
gate("docs_argon2id_attributed", r"Argon2id password hashing by default.*local 0\.4\.0", files={"README.md"})
gate("docs_no_reference_app_local_only", r"reference app remains local|bloodstack-reference-app.*local only|Local only.*reference|reference-app.*not yet public", flags=re.I)
gate("docs_no_stale_site_status", r"none meets the full shipped gate|gate not met|head unverified|published \(pre-release\) \d|Shipped \(gated, none yet\)|no release exists yet", files={"site/index.html"}, flags=re.I)
gate("docs_no_stale_pre_gate_claims", r"\b31 (?:of|/) ?33\b|31/33|bloodstack-(?:queue|mail)[^\n]{0,80}(?:gate pending|pre-release|remain to close)|awaits its `v0\.1\.2` tag|crdt[^\n]{0,40}links (?:the shipped )?`v0\.1\.1`", files={"README.md","STATE.md","ROADMAP.md"}, flags=re.I)
# U04 taxonomy / heads
gate("docs_single_taxonomy", r"local only, or public|Experimental\*\* \(local 0\.1\.0|Experimental.*for\s*$|⚠️ Experimental.*local 0\.1\.0")
gate("docs_no_stale_core_heads", "|".join(STALE), files={"README.md","STATE.md","ROADMAP.md","docs/RELEASE-GATE.md"})
# relative links exist (local tree)
for s, t in texts.items():
    if s.endswith(".html"): continue
    for m in re.finditer(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", t):
        link = m.group(1)
        if "://" in link or link.startswith("mailto:"): continue
        if not (root/s).parent.joinpath(link).exists():
            fails.append(f"docs_no_dead_relative_links: {s}: {link}")
# BASELINE.json
b = read("BASELINE.json")
if b is None:
    fails.append("baseline_heads_are_40hex_or_null: BASELINE.json missing")
    fails.append("baseline_as_of_has_time: BASELINE.json missing")
else:
    try: data = json.loads(b)
    except Exception as e: data = {}; fails.append(f"baseline_parse: {e}")
    if not re.search(r"T\d{2}:\d{2}", str(data.get("as_of",""))):
        fails.append("baseline_as_of_has_time: as_of lacks time")
    verified = [r for r in data.get("repos",[]) if r.get("head_sha")]
    if len(verified) != 8: fails.append(f"baseline_8_verified: got {len(verified)}")
    for r in data.get("repos",[]):
        h = r.get("head_sha")
        if h is not None and not re.fullmatch(r"[0-9a-f]{40}", h):
            fails.append(f"baseline_heads_are_40hex_or_null: {r.get('repo')} {h}")
        if h is None and r.get("verification") != "unrecorded":
            fails.append(f"baseline_null_is_unrecorded: {r.get('repo')}")
    noncore = [r for r in data.get("repos",[]) if r.get("kind")=="non-core"]
    if len(noncore) != 26 or any(r.get("head_sha") for r in noncore):
        fails.append(f"baseline_26_noncore_null: got {len(noncore)}")
# Non-core Published claim gate (every checked surface: README, site,
# ROADMAP/STATE, docs/*.md in SURFACES incl. guides, plus the final-
# approval addendum below): Published (pre-release) is reserved for the
# 7 verified core repos in BASELINE.json. A line naming a non-core/
# reference repo (kind != core/umbrella, head_sha null/unrecorded)
# together with a Published/📦 label fails, unless that label is
# directly negated in English or Indonesian ("not Published", "makes
# no Published/Shipped claim", "bukan Published", "tidak ada klaim
# \"33 Published\"", ...). The addendum joins only this gate, not the
# generic SURFACES gates (see its dedicated gate below); other prep
# docs outside SURFACES are not scanned.
_repos = data.get("repos", []) if "data" in globals() else []
_noncore_names = sorted({r.get("repo","").split("/")[-1] for r in _repos
                         if r.get("kind") in ("non-core", "reference-app")})
if "bloodstack-reference-app" not in _noncore_names or len(_noncore_names) < 27:
    fails.append(f"docs_no_noncore_published_claim: baseline non-core set incomplete: {_noncore_names}")
ADDENDUM = "docs/FINAL-APPROVAL-ADDENDUM-2026-12-31.md"
_published_texts = dict(texts)
_addendum_text = read(ADDENDUM)
if _addendum_text is not None:
    _published_texts[ADDENDUM] = _addendum_text
for _s, _text in _published_texts.items():
    for _i, _line in enumerate(_text.splitlines(), 1):
        # Clause segments: a long row may label a core package Published in
        # one clause and a non-core package listed in the next; only a
        # segment naming a non-core repo with the label is a claim on it.
        # Table pipes are NOT separators: name and label sit in different cells.
        _segs = re.split(r";|\.\s+(?=\**[A-Z`])", _line)
        for _si, _seg in enumerate(_segs):
            _named = [n for n in _noncore_names
                      if re.search(r"(?<![\w-])(?:"
                                   + re.escape(n) + r"|"
                                   + re.escape(n.replace("-", "_"))
                                   + r")(?![\w-])", _seg)]
            if not _named and re.search(r"reference[ -]app", _seg, re.I):
                _named = ["bloodstack-reference-app"]
            if not _named:
                # Label-only next segment still claims the non-core repo
                # named just before the separator ("bloodstack-search;
                # Published"). A following clause naming its own (core)
                # subject is not label-only and stays exempt.
                if _si and re.match(r"\s*(?:✅|📦|\**published\b|is\s+published\b|are\s+published\b)",
                                    _seg, re.I):
                    _prev = _segs[_si - 1]
                    _pnamed = [n for n in _noncore_names
                               if re.search(r"(?<![\w-])(?:"
                                            + re.escape(n) + r"|"
                                            + re.escape(n.replace("-", "_"))
                                            + r")(?![\w-])", _prev)]
                    if _pnamed:
                        fails.append(f"docs_no_noncore_published_claim: {_s}:{_i}: {_pnamed} {_line.strip()[:160]}")
                continue
            # Case-insensitive: site cards label core "📦 published (pre-release)".
            for _m in re.finditer(r"(?i)published|📦", _seg):
                _before = _seg[max(0, _m.start()-40):_m.start()]
                # Negation within 3 words before the label; quoted words
                # count ("tidak ada klaim \"33 Published\""), but a comma
                # breaks it ("bukan core, Published" stays a claim).
                # Contrast/certainty words between negator and label void
                # the negation ("not only Published", "bukan core tapi
                # Published", "no doubt it is Published" are claims).
                _neg = re.search(
                    r"\b(no|not|never|without|bukanlah|bukan|tidaklah|tidak|belum|tanpa)\s+"
                    r"((?:[\"'“”]?\w+[\"'“”]?\s+){0,3})$"
                    r"|n['’]t\s+((?:[\"'“”]?\w+[\"'“”]?\s+){0,3})$",
                    _before, re.I)
                if _neg:
                    _mid = (_neg.group(2) or _neg.group(3) or "").lower()
                    if not re.search(r"\b(only|just|merely|sekadar|hanya|saja|tapi|but|"
                                     r"melainkan|doubt|ragu|mind|question|no|not|never|"
                                     r"without|bukan|tidak|belum|tanpa)\b", _mid):
                        continue
                fails.append(f"docs_no_noncore_published_claim: {_s}:{_i}: {_named} {_seg.strip()[:160]}")
                break
# Affirmative-claim gates (texts only; the addendum keeps its dedicated
# gate above so its quoted negated/future claims do not false-positive).
# Current gate state: the 33 listed packages + reference app in SHIPPED
# are ✅ Shipped on Blood 0.0.30. A Shipped claim is honest only for a
# package in that table, at exactly its table version; generic layers
# and anything else must not carry the label.
_all_pkg_names = sorted(SHIPPED)
for _s, _text in texts.items():
    for _i, _line in enumerate(_text.splitlines(), 1):
        _named = [n for n in _all_pkg_names
                  if re.search(r"(?<![\w-])" + re.escape(n) + r"(?![\w-])", _line)]
        if re.search(r"\bshipped\b", _line, re.I) and not re.search(
                r"\b(none|nothing|not|never|no|belum|tidak|bukan|only when|only through|only then|moves to|flip)\b[^\n]{0,40}\bshipped\b"
                r"|\bshipped\b[^\n]{0,40}\bonly\b"
                r"|no (?:Published/)?Shipped claim|neither Published nor Shipped"
                r"|label \*\*Shipped\*\* is gated|Shipped \(gated\)"
                r"|✅ \*\*Shipped\*\* \||✅ Shipped \| Public|✅ Shipped \| Public repo"
                r"|what is ✅ Shipped|Shipped rows|shipped gate|Shipped-gate"
                r"|33 (?:listed )?packages|33 of 33|all 33|33 shipped"
                r"|shipped packages|each ✅ Shipped through|Reference app — ✅ Shipped"
                r"|rows to ✅ Shipped|gate ✅ Shipped|Kriteria ✅ Shipped|Label ✅ Shipped hanya"
                r"|before any ✅ Shipped label|33 ✅ Shipped|reference app is shipped|core ✅ Shipped|CLI ✅ Shipped"
                r"|\bstatus\b[^\n]{0,40}✅", _line, re.I):
            # Versioned claim: "(Shipped, `pkg` vX.Y.Z)" / "Shipped at vX.Y.Z"
            _vm = re.search(r"shipped[^\n]{0,30}?v(\d+\.\d+\.\d+)", _line, re.I)
            if _vm and _named and not any(SHIPPED[n] == _vm.group(1) for n in _named):
                fails.append(f"docs_shipped_version_matches_gate: {_s}:{_i}: {_named} != v{_vm.group(1)}: {_line.strip()[:160]}")
            elif not _named and re.search(r"✅|\b(?:is|are|now|already|sudah|telah)\s+(?:✅\s*)?\**shipped\b", _line, re.I):
                fails.append(f"docs_no_unlisted_shipped_claim: {_s}:{_i}: {_line.strip()[:160]}")
        # Benchmark headline: unscoped superlative/general-speed claims
        # on headline surfaces. Scoped preliminary ratios live in
        # BENCHMARKS.md/guides and are not matched here.
        if _s in ("README.md", "STATE.md", "site/index.html",
                  "docs/benchmarks.md", "docs/README.md") and re.search(
                r"\bheadline\s*[:—-]"
                r"|\b\d+(?:[.,]\d+)?\s*[×x]\s*(?:faster|lebih cepat)\b"
                r"|\bfastest\s+(?:stack|framework|library)\b"
                r"|\btercepat\b"
                r"|\b(?:beats|mengalahkan)\s+(?:every|all|semua)\b",
                _line, re.I):
            fails.append(f"docs_no_benchmark_headline_claim: {_s}:{_i}: {_line.strip()[:160]}")
        # Install pin: a concrete @vX.Y.Z pin is honest only when it is
        # the shipped tag of the package named on the line; @latest /
        # @main style pins are never honest. Negated mentions and the
        # @vX.Y.Z placeholder stay exempt.
        for _m in re.finditer(r"@(?:v?(\d+\.\d+\.\d+)|latest|main|master|HEAD)\b"
                              r"|\b(?:ref|tag)\s*=\s*[\"']v?(\d+\.\d+\.\d+)",
                              _line):
            _before = _line[max(0, _m.start()-40):_m.start()]
            if re.search(r"\b(no|not|never|without|bukan|tidak|belum|tanpa)\s+"
                         r"(?:[\"'`“”]?\w+[\"'`“”]?\s+){0,3}[\"'`“”\s]*$", _before, re.I):
                continue
            _ver = _m.group(1) or _m.group(2)
            if _ver and _named and any(SHIPPED[n] == _ver for n in _named):
                continue
            fails.append(f"docs_pin_matches_shipped_tag: {_s}:{_i}: {_line.strip()[:160]}")
            break
        # Aggregate test total on headline surfaces goes stale silently;
        # per-package dated counts (CI-EVIDENCE) and scoped suite ratios
        # (BENCHMARKS) are evidence, not headline totals.
        if _s in ("README.md", "STATE.md", "ROADMAP.md", "site/index.html",
                  "docs/getting-started.md") and re.search(
                r"\b\d{2,4}(?:[.,]\d{3})?\s*(?:tests?|tes)\s+"
                r"(?:passed|passing|lulus|green)\b"
                r"|\b(?:tests?|tes)\s*[:=]?\s*\d{3,4}\s*/\s*\d{3,4}\b",
                _line, re.I):
            fails.append(f"docs_no_aggregate_test_total_headline: {_s}:{_i}: {_line.strip()[:160]}")
# Ecosystem rows: README + STATE must list exactly the SHIPPED table
# (33 packages + reference app), each ✅ Shipped at its gate version with
# a release link to the matching tag; ROADMAP must state 33/33 on the
# current toolchain with queue/mail/crdt at their shipped versions.
for s in ["README.md","STATE.md"]:
    t_ = texts.get(s,"")
    for pkg, ver in SHIPPED.items():
        row = re.compile(r"(?<![\w-])" + re.escape(pkg) + r"(?![\w-])[^\n]*✅ Shipped \| "
                         + re.escape(ver) + r" \| \[`v" + re.escape(ver)
                         + r"`\]\(https://github\.com/0xLulzSec/" + re.escape(pkg)
                         + r"/releases/tag/v" + re.escape(ver) + r"\)")
        if not row.search(t_):
            fails.append(f"docs_ecosystem_rows_match_shipped_gate: {s} {pkg} != {ver}")
_rm = texts.get("ROADMAP.md","")
for _token in ["33 of 33", "Blood " + TOOLCHAIN, "`bloodstack-queue` v" + SHIPPED["bloodstack-queue"],
               "`bloodstack-mail` v" + SHIPPED["bloodstack-mail"]]:
    if _token not in _rm:
        fails.append(f"docs_roadmap_states_current_gate: missing {_token!r}")
for s in ["README.md","STATE.md"]:
    if ("Blood " + TOOLCHAIN) not in texts.get(s,""):
        fails.append(f"docs_states_current_toolchain: {s} lacks Blood {TOOLCHAIN}")
# FREEZE scope arithmetic stated
fz = texts.get("docs/FREEZE.md","")
for token in ["33", "26", "bloodstack-reference-app", "5 generic", "3 internal"]:
    if token not in fz: fails.append(f"freeze_scope_counts_add_up: missing {token!r}")
if "CI" not in texts.get("CONTRIBUTING.md","") or "private" not in texts.get("CONTRIBUTING.md","").lower():
    fails.append("contributing_ci_green_ban: prohibition missing")
# Final-approval addendum surface (dedicated gate, not generic SURFACES:
# the addendum legitimately quotes negated/future claims -- a stale
# `@v0.1.0` mention, a negated "33 Published"/Shipped, the future B14
# label flip -- that the generic gates would false-positive on).
# Invariants: the 47 A/B/C items (A1-A23, B1-B15, C1-C9) plus the 3
# U-1' decision boxes are all empty checkboxes, silence defaults to
# hold, and there is no affirmative Shipped claim or concrete install
# pin (@vX.Y.Z / @latest) presented as current fact.
_add = _addendum_text
_addendum_checked = 0
if _add is None:
    fails.append(f"final_approval_addendum_present: missing {ADDENDUM}")
else:
    _addendum_checked = 1
    _ids = re.findall(r"^- \[ \] \*\*([ABC]\d+)\.", _add, re.M)
    _expected = ([f"A{i}" for i in range(1, 24)] + [f"B{i}" for i in range(1, 16)]
                 + [f"C{i}" for i in range(1, 10)])
    if _ids != _expected:
        fails.append(f"final_approval_addendum_47_abc_checkboxes_empty: got {_ids}")
    _checked = re.findall(r"^- \[[xX]\].*$", _add, re.M)
    if _checked:
        fails.append(f"final_approval_addendum_no_checked_box: {_checked}")
    _empty = re.findall(r"^- \[ \] ", _add, re.M)
    if len(_empty) != 50:  # 47 A/B/C items + 3 U-1' decision boxes
        fails.append(f"final_approval_addendum_50_empty_checkboxes: got {len(_empty)}")
    for _label in ["- [ ] Setujui 4 langkah di atas persis seperti tertulis",
                   "- [ ] Tolak", "- [ ] Tunda"]:
        if _label not in _add:
            fails.append(f"final_approval_addendum_decision_box_empty: missing {_label!r}")
    _norm = " ".join(_add.split())
    for _phrase in ["Total: **47 item**",
                    "### Default diam = tahan (A1–A21, A23)",
                    "**diam bukan approve, bukan waiver, bukan bukti aman**",
                    "Item yang diam tidak dieksekusi",
                    "**§B dan §C juga tahan bila pemilik diam**",
                    "diam tidak menjalankan B, tidak menutup C",
                    "**Diam pemilik tidak mengakhiri freeze.**",
                    "A22 sudah punya default fail-closed sendiri (NOT_PROVEN)"]:
        if _phrase not in _norm:
            fails.append(f"final_approval_addendum_default_silence_holds: missing {_phrase!r}")
    for _i in range(1, 24):
        if f"| A{_i} |" not in _add:
            fails.append(f"final_approval_addendum_default_silence_holds: table row A{_i} missing")
    _shipped_ok = ["ada klaim menang benchmark, ✅ Shipped",
                   'klaim "33 Published"/Shipped',
                   "flip ✅ Shipped hanya per paket",
                   "Flip label ✅ Shipped",
                   "bukan Published/Shipped"]
    for _i, _line in enumerate(_add.splitlines(), 1):
        if re.search(r"Shipped\s+\d|\b(?:sudah|telah|is|are|now)\s+shipped\b"
                     r"|\bshipped\s+(?:di|ke|pada)\b", _line, re.I):
            fails.append(f"final_approval_addendum_no_shipped_claim: {ADDENDUM}:{_i}: {_line.strip()[:160]}")
        elif "✅ Shipped" in _line and not any(_ok in _line for _ok in _shipped_ok):
            fails.append(f"final_approval_addendum_no_shipped_claim: {ADDENDUM}:{_i}: {_line.strip()[:160]}")
        if re.search(r"@v?\d+\.\d+\.\d+", _line) and \
                "basi tepat 1 baris" not in _line:
            fails.append(f"final_approval_addendum_no_concrete_pin_claim: {ADDENDUM}:{_i}: {_line.strip()[:160]}")
        if "@latest" in _line:
            _prev = _add.splitlines()[_i - 2] if _i >= 2 else ""
            if "tidak ada pin ke tag tak ada" not in _prev + _line:
                fails.append(f"final_approval_addendum_no_concrete_pin_claim: {ADDENDUM}:{_i}: {_line.strip()[:160]}")
    for _m in re.finditer(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", _add):
        _link = _m.group(1)
        if "://" in _link or _link.startswith("mailto:"):
            continue
        if not (root / ADDENDUM).parent.joinpath(_link).exists():
            fails.append(f"final_approval_addendum_no_dead_relative_links: {ADDENDUM}: {_link}")
print(f"checked surfaces={len(texts) + _addendum_checked} include_active={include_active} root={root}")
if fails:
    print(f"FAIL {len(fails)}")
    for f in fails: print(" -", f)
    sys.exit(1)
print("OK all named gates green")

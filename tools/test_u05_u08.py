#!/usr/bin/env python3
"""U05-U08 tests: >=24 enumerated independent checks (D-01..D-24 map).

Run: python3 tools/test_u05_u08.py  (exit 0 = all pass)
"""
import copy
import datetime
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).parent
UMB = HERE.parent
sys.path.insert(0, str(HERE))
from gen_packages_docs import derive_labels, gate_met, outputs  # noqa: E402
from validate_packages import validate, apply_waivers, F  # noqa: E402

passed = failed = 0


def check(name, cond, detail=""):
    global passed, failed
    if cond:
        passed += 1
        print(f"ok {name}")
    else:
        failed += 1
        print(f"FAIL {name} {detail}")


def rules(findings):
    return {i["rule"] for i in findings.items}


packages = json.loads((UMB / "packages.json").read_text())
claims = json.loads((UMB / "benchmarks" / "claims.json").read_text())
by = {p["id"]: p for p in packages["packages"]}
today = datetime.date(2027, 1, 1)

# U05 two-axis structure
check("u05_coverage_42", len(packages["packages"]) == 42)
check("u05_kinds_7_26_1_5_3",
      {k: sum(1 for p in packages["packages"] if p["kind"] == k)
       for k in ("core", "extended", "local", "generic-layer", "internal")}
      == {"core": 7, "extended": 26, "local": 1, "generic-layer": 5,
          "internal": 3})
check("u05_publication_only_typed_axis",
      all("status_claimed" not in p and "label" not in p
          for p in packages["packages"]))
# Gate evidence collected 2027-01-01 (gate-evidence.json): all 33
# listed packages + reference app public with tag/release/CI/
# SHA256SUMS evidence, so shipped derives for exactly those 34.
check("u05_all_listed_public",
      sum(1 for p in packages["packages"] if p["publication"] == "public") == 34
      and all(p["publication"] == "public" for p in packages["packages"]
              if p["kind"] in ("core", "extended", "local")))
check("u05_shipped_derived_34",
      sum(1 for p in packages["packages"] if gate_met(p)) == 34
      and all(gate_met(p) for p in packages["packages"]
              if p["kind"] in ("core", "extended", "local")))
check("u05_core_label_shipped",
      derive_labels(by["bloodstack-i18n"]) == ["✅ Shipped"])
# Mail's dated private-CI FAIL was superseded: it shipped (README
# ecosystem table, v0.2.2) and the README no longer carries a
# private-CI column, so no FAIL label is derived for it.
check("u05_mail_no_fail_label",
      "FAIL (private CI, dated run)" not in derive_labels(by["bloodstack-mail"]))
# Manifest drift since the first snapshot: auth local moved
# 0.4.0 -> 0.5.0; authz/rpc local 0.2.0 became the claimed version,
# so they no longer carry a local_ahead entry.
check("u05_released_versions_match_tags",
      by["bloodstack-auth"]["version_claimed"] == "0.5.1"
      and by["bloodstack-auth"]["version_released"] == "0.5.1"
      and by["bloodstack-auth"]["tag"]["name"] == "v0.5.1"
      and by["bloodstack-crdt"]["version_released"] == "0.1.2"
      and by["bloodstack-template"]["install"]["pin"] == "v0.4.1"
      and all(p["local_ahead"] is None for p in packages["packages"]
              if gate_met(p)))
check("u05_heads_40hex_or_null",
      all(p["head_observed"]["sha"] is None or
          len(p["head_observed"]["sha"]) == 40
          for p in packages["packages"]))
check("u05_version_released_only_shipped",
      all((p["version_released"] is not None) == gate_met(p)
          for p in packages["packages"]))

# U06 generator --check deterministic + drift detection
outs = outputs(UMB.parent, UMB,
               UMB.parent / "bloodstack-packages-manifest" / "packages.json")
check("u06_outputs_match_disk",
      all(path.read_text() == content for path, content in outs.items()))
r = subprocess.run([sys.executable, str(HERE / "gen_packages_docs.py"),
                    "--check"], capture_output=True, text=True)
check("u06_check_exit0", r.returncode == 0, r.stdout + r.stderr)
with tempfile.TemporaryDirectory() as td:
    td = Path(td)
    for path, content in outs.items():
        dest = td / path.relative_to(UMB)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content)
    (td / "BASELINE.json").write_text((UMB / "BASELINE.json").read_text())
    (td / "README.md").write_text((UMB / "README.md").read_text())
    (td / "BENCHMARKS.md").write_text((UMB / "BENCHMARKS.md").read_text())
    table = td / "tools/generated/packages-table.md"
    table.write_text(table.read_text() + "hand edit\n")
    r = subprocess.run([sys.executable, str(HERE / "gen_packages_docs.py"),
                        "--umbrella", str(td), "--check"],
                       capture_output=True, text=True)
    check("u06_hand_edit_check_red", r.returncode == 1 and "DIFF" in r.stdout)

# U07 claims registry
check("u07_claims_11", len(claims["claims"]) == 11)
check("u07_no_headline", claims["headline_claims"] == [] and
      all(not c["headline_allowed"] for c in claims["claims"]))
check("u07_losses_kept",
      {c["id"]: c["ratio_blood_over_ref"] for c in claims["claims"]}
      ["sha256-64kib"] == 4.08)
check("u07_retired_labelled",
      {c["id"]: c["label"] for c in claims["claims"]}
      ["template-6x-retired"] == "retired")
check("u07_claims_ref_resolve",
      all(ref in {c["id"] for c in claims["claims"]}
          for p in packages["packages"]
          for ref in p["benchmark"]["claims_ref"]))

# U08 old-tree fixture red >=24 groups, report non-blocking, gate blocks
old = HERE / "fixtures" / "old-tree"
findings, cov, _ = validate(old, today)
check("u08_old_tree_groups_ge24", len(rules(findings)) >= 24,
      str(sorted(rules(findings))))
for rule in ["BS-VAL-01", "BS-VAL-02", "BS-VAL-03", "BS-VAL-10",
             "BS-VAL-11", "BS-VAL-12", "BS-VAL-13", "BS-VAL-14",
             "BS-VAL-15", "BS-VAL-16", "BS-VAL-20", "BS-VAL-21",
             "BS-VAL-22", "BS-VAL-23", "BS-VAL-24", "BS-VAL-25",
             "BS-VAL-26", "BS-VAL-27", "BS-VAL-28", "BS-VAL-29",
             "BS-VAL-30", "BS-VAL-31", "BS-VAL-32", "BS-VAL-33",
             "BS-VAL-34", "BS-VAL-35", "BS-VAL-36", "BS-VAL-37"]:
    check(f"u08_old_{rule}", rule in rules(findings))
r = subprocess.run([sys.executable, str(HERE / "validate_packages.py"),
                    "--umbrella", str(old), "--mode", "report",
                    "--today", "2026-12-31"], capture_output=True, text=True)
check("u08_report_exit0_red", r.returncode == 0 and "REPORT-RED" in r.stdout)
r = subprocess.run([sys.executable, str(HERE / "validate_packages.py"),
                    "--umbrella", str(old), "--mode", "gate",
                    "--today", "2026-12-31"], capture_output=True, text=True)
check("u08_gate_exit1", r.returncode == 1)

# clean fixture green with coverage (mutations of real tree, drift fixed)
with tempfile.TemporaryDirectory() as td:
    td = Path(td)
    clean = copy.deepcopy(packages)
    for p in clean["packages"]:
        if p["install"]["pin_type"] == "tag":
            p["install"] = {"pin_type": "none", "pin": None, "command": None,
                            "resolvable": False, "verified_at": None}
        if p["tests"]["claimed_readme"] is not None:
            p["tests"]["claimed_readme"] = p["tests"]["declared_static"]
    (td / "packages.json").write_text(json.dumps(clean, indent=2) + "\n")
    (td / "benchmarks").mkdir()
    (td / "benchmarks/claims.json").write_text(
        (UMB / "benchmarks/claims.json").read_text())
    (td / "waivers.json").write_text('{"waivers": []}\n')
    for s in ["README.md", "STATE.md", "ROADMAP.md", "BENCHMARKS.md",
              "CONTRIBUTING.md", "LIMITS.md", "docs/README.md",
              "docs/getting-started.md", "docs/security.md",
              "docs/benchmarks.md", "docs/RELEASE-GATE.md",
              "docs/CI-EVIDENCE.md", "docs/FREEZE.md", "site/index.html",
              "tools/generated/packages-table.md"]:
        dest = td / s
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text("# clean\n33 listed packages.\n")
    findings, cov, _ = validate(td, today)
    check("u08_clean_green_coverage", not findings.items
          and cov["packages"] == 42 and cov["surfaces"] >= 15,
          str(findings.items[:3]))

# waivers: non-waivable rejected, expired/orphan errors, valid waives
f = F(); f.add("BS-VAL-25", "x", "README.md", "pin", "none", "@v0.1.0")
errs = apply_waivers(f, [{"id": "W1", "rule": "BS-VAL-25",
                          "fingerprint": f.items[0]["fingerprint"],
                          "created_at": "2026-12-31", "expires_at": "2027-01-05"}],
                     today)
check("u08_waiver_nonwaivable_rejected", bool(errs))
f = F(); f.add("BS-VAL-24", "x", "CHANGELOG.md", "lag", "0.2.0", "0.1.0")
errs = apply_waivers(f, [{"id": "W2", "rule": "BS-VAL-24",
                          "fingerprint": f.items[0]["fingerprint"],
                          "created_at": "2026-12-01", "expires_at": "2026-12-10"}],
                     today)
check("u08_waiver_expired_error", bool(errs))
f = F(); f.add("BS-VAL-24", "x", "CHANGELOG.md", "lag", "0.2.0", "0.1.0")
errs = apply_waivers(f, [{"id": "W3", "rule": "BS-VAL-24",
                          "fingerprint": f.items[0]["fingerprint"],
                          "created_at": "2026-12-31", "expires_at": "2027-01-10"}],
                     today)
check("u08_waiver_valid_applies", not errs and "waived_by" in f.items[0])

# current tree: gate evidence recorded, validator green in gate mode
findings, cov, _ = validate(UMB, today)
check("u08_current_coverage", cov["packages"] == 42 and cov["claims"] == 11
      and cov["surfaces"] >= 15, str(cov))
check("u08_current_tree_gate_green", not findings.items,
      str(findings.items[:3]))
print(f"current tree findings: {len(findings.items)} "
      f"groups={sorted(rules(findings))}")
print(f"{passed} passed, {failed} failed")
sys.exit(1 if failed else 0)

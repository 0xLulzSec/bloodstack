#!/usr/bin/env python3
"""U08 validator (report mode first) for two-axis packages.json + claims.

Modes: --mode report (default; findings printed grouped, exit 0 --
visible red without blocking, z15 adoption order) and --mode gate
(exit 1 on any unwaived finding). Exit 2 = invalid input/waiver for a
non-waivable rule, 4 = expired/unused/over-budget waiver. Offline only;
unknown != pass. Non-waivable: BS-VAL-01/10/25.

Usage: validate_packages.py [--umbrella DIR] [--mode report|gate]
       [--format text|json] [--today YYYY-MM-DD]
Surfaces scanned (when present): README/STATE/ROADMAP/BENCHMARKS/
CONTRIBUTING/LIMITS, docs/{README,getting-started,security,benchmarks,
RELEASE-GATE,CI-EVIDENCE,FREEZE}.md, docs/guides/*.md, site/index.html,
tools/generated/packages-table.md. Missing surface = finding, not skip
(except optional guides/site in minimal fixtures via --minimal).
"""
import argparse
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from gen_packages_docs import derive_labels, gate_met, CORE

NON_WAIVABLE = {"BS-VAL-01", "BS-VAL-10", "BS-VAL-25"}
TOP_KEYS = {"$schema", "schema_version", "taxonomy_version", "taxonomy",
            "as_of", "toolchain_current", "packages", "waivers"}
PKG_KEYS = {"id", "kind", "repo", "publication", "version_claimed",
            "version_released", "local_ahead", "head_observed",
            "tags_recorded", "tag", "install", "toolchain", "tests",
            "private_ci", "security", "package_lock", "registries",
            "benchmark", "feature_status", "evidence_notes"}
DERIVED_KEYS = {"label", "labels", "status_claimed", "gate", "gate_state",
                "count", "counts", "subtotal", "pending_tag", "pending_tags",
                "headline", "gate_package_count"}
SURFACES = ["README.md", "STATE.md", "ROADMAP.md", "BENCHMARKS.md",
            "CONTRIBUTING.md", "LIMITS.md", "docs/README.md",
            "docs/getting-started.md", "docs/security.md",
            "docs/benchmarks.md", "docs/RELEASE-GATE.md",
            "docs/CI-EVIDENCE.md", "docs/FREEZE.md", "site/index.html",
            "tools/generated/packages-table.md"]
EXPECTED = {"core": 7, "extended": 26, "local": 1,
            "generic-layer": 5, "internal": 3}


class F:
    def __init__(self):
        self.items = []

    def add(self, rule, pkg, surface, msg, expected, actual):
        norm = re.sub(r"\s+", " ", str(actual).strip().lower())[:200]
        fp = hashlib.sha256(f"{rule}|{pkg}|{surface}|{norm}".encode()).hexdigest()
        self.items.append({"rule": rule, "package": pkg, "surface": surface,
                           "message": msg, "expected": expected,
                           "actual": str(actual)[:200],
                           "fingerprint": "sha256:" + fp,
                           "non_waivable": rule in NON_WAIVABLE})


def shipped_claim_backed(line, by_id, data):
    """A ✅ Shipped line is backed only by recorded gate evidence.

    Backed when every listed package named on the line meets the
    six-item gate (gate_met) and every version token on the line is
    that package's released version or the current toolchain; or,
    for aggregate/phase lines naming no package, when all 33 listed
    packages meet the gate. A named package without gate evidence,
    or a version that is not its released version, is never backed.
    """
    named = [pid for pid in by_id if pid in line]
    listed_named = [pid for pid in named
                    if by_id[pid].get("kind") in ("core", "extended", "local")]
    versions = re.findall(r"v?(\d+\.\d+\.\d+)", line)
    toolchain = str(data.get("toolchain_current") or "")
    if listed_named:
        if not all(gate_met(by_id[pid]) for pid in listed_named):
            return False
        allowed = {by_id[pid].get("version_released")
                   for pid in listed_named} | {toolchain}
        return all(v in allowed for v in versions)
    listed = [p for p in by_id.values()
              if p.get("kind") in ("core", "extended")]
    if len(listed) == 33 and all(gate_met(p) for p in listed):
        allowed = {p.get("version_released") for p in by_id.values()} \
            | {toolchain}
        return all(v in allowed for v in versions)
    return False


def validate(umbrella: Path, today, minimal=False):
    f = F()
    coverage = {"surfaces": 0, "packages": 0, "links": 0, "pins": 0,
                "claims": 0}
    pkg_path = umbrella / "packages.json"
    try:
        data = json.loads(pkg_path.read_text())
    except Exception as e:
        f.add("BS-VAL-01", None, "packages.json", "absent/unparseable",
              "valid two-axis packages.json", e)
        return f, coverage, {}
    if set(data) - TOP_KEYS or TOP_KEYS - set(data):
        f.add("BS-VAL-01", None, "packages.json", "top-level keys",
              sorted(TOP_KEYS), sorted(data))
    if set(data) & DERIVED_KEYS:
        f.add("BS-VAL-03", None, "packages.json", "derived field stored",
              "no label/count/headline stored", sorted(set(data) & DERIVED_KEYS))
    if not re.search(r"T\d{2}:\d{2}", str(data.get("as_of", ""))):
        f.add("BS-VAL-22", None, "packages.json", "as_of lacks time",
              "RFC3339 with time", data.get("as_of"))
    pkgs = data.get("packages") or []
    coverage["packages"] = len(pkgs)
    ids = [p.get("id") for p in pkgs if isinstance(p, dict)]
    if len(ids) != len(set(ids)):
        f.add("BS-VAL-01", None, "packages.json", "duplicate id",
              "unique ids", [i for i in ids if ids.count(i) > 1])
    counts = {}
    for p in pkgs:
        if isinstance(p, dict):
            counts[p.get("kind")] = counts.get(p.get("kind"), 0) + 1
    if counts != EXPECTED:
        f.add("BS-VAL-02", None, "packages.json",
              "coverage != 33 listed +1 reference +5 generic +3 internal",
              EXPECTED, counts)
        f.add("BS-VAL-37", None, "packages.json",
              "scope differs from freeze (new/removed entry)",
              "42 frozen entries", f"{len(pkgs)} entries {counts}")
    by_id = {p["id"]: p for p in pkgs if isinstance(p, dict) and p.get("id")}

    # claims registry (U07 / BS-VAL-30)
    claims, claim_ids = {}, set()
    try:
        cdata = json.loads((umbrella / "benchmarks" / "claims.json").read_text())
        for c in cdata.get("claims", []):
            claims[c["id"]] = c
            claim_ids.add(c["id"])
            if c.get("label") == "headline" or c.get("headline_allowed"):
                f.add("BS-VAL-30", None, "benchmarks/claims.json",
                      "headline claim without second-machine reproduction",
                      "headline_allowed=false until reproduced", c["id"])
            if c.get("blood_median_ns") and c.get("comparator_median_ns") \
                    and c.get("ratio_blood_over_ref") is not None:
                calc = c["blood_median_ns"] / c["comparator_median_ns"]
                # ratio is median per-round, not ratio of medians; loose bound
                if abs(calc - c["ratio_blood_over_ref"]) > 0.05:
                    f.add("BS-VAL-30", None, "benchmarks/claims.json",
                          "ratio != medians", round(calc, 3),
                          c["ratio_blood_over_ref"])
        coverage["claims"] = len(claims)
        if cdata.get("headline_claims"):
            f.add("BS-VAL-30", None, "benchmarks/claims.json",
                  "headline_claims non-empty without reproduction",
                  "[]", cdata["headline_claims"])
    except Exception as e:
        f.add("BS-VAL-30", None, "benchmarks/claims.json",
              "claims registry absent/unparseable", "valid claims.json", e)

    for p in pkgs:
        if not isinstance(p, dict):
            f.add("BS-VAL-01", None, "packages.json", "entry not object",
                  "object", repr(p)); continue
        pid = p.get("id")
        if set(p) - PKG_KEYS:
            f.add("BS-VAL-01", pid, "packages.json", "unknown package keys",
                  sorted(PKG_KEYS), sorted(set(p) - PKG_KEYS))
        if set(p) & DERIVED_KEYS:
            f.add("BS-VAL-03", pid, "packages.json", "derived field stored",
                  "label/gate derived, never stored",
                  sorted(set(p) & DERIVED_KEYS))
        if p.get("publication") not in ("public", "local", "planned", "unrecorded"):
            f.add("BS-VAL-12", pid, "packages.json",
                  "publication not two-axis enum (old taxonomy?)",
                  "public/local/planned/unrecorded", p.get("publication"))
        if p.get("publication") == "public" and not p.get("repo"):
            f.add("BS-VAL-14", pid, "packages.json",
                  "publication public without repo", "repo set", None)
        if p.get("repo") is None and gate_met(p):
            f.add("BS-VAL-14", pid, "packages.json",
                  "repo:null derives Shipped", "never shipped", "shipped")
        head = (p.get("head_observed") or {}).get("sha")
        if head is not None and not re.fullmatch(r"[0-9a-f]{40}", head or ""):
            f.add("BS-VAL-22", pid, "packages.json",
                  "head_observed not 40-hex", "40-hex or null", head)
        if head and not re.search(r"T\d{2}:\d{2}",
                                  str((p.get("head_observed") or {})
                                      .get("observed_at") or "")):
            f.add("BS-VAL-22", pid, "packages.json",
                  "observed_at lacks time", "RFC3339 with time",
                  (p.get("head_observed") or {}).get("observed_at"))
        if p.get("version_released") and not (p.get("tag") or {}).get("name"):
            f.add("BS-VAL-26", pid, "packages.json",
                  "version_released without tag+release+SHA256SUMS",
                  "tag recorded or null", p["version_released"])
        install = p.get("install") or {}
        if install.get("pin_type") == "tag":
            coverage["pins"] += 1
            tags = p.get("tags_recorded")
            if not tags or install.get("pin") not in tags:
                f.add("BS-VAL-25", pid, "packages.json",
                      "install pin to absent/unrecorded tag",
                      "pin in tags_recorded or pin removed",
                      f"pin={install.get('pin')} tags={tags}")
        if install.get("pin_type") == "short-name":
            f.add("BS-VAL-25", pid, "packages.json",
                  "short-name pin without registry listing",
                  "listing verified or pin removed", install.get("pin"))
        tc = (p.get("toolchain") or {}).get("pin")
        if tc and data.get("toolchain_current") and \
                tc.lstrip("v") != str(data["toolchain_current"]).lstrip("v"):
            f.add("BS-VAL-27", pid, "packages.json",
                  "toolchain pin != toolchain_current",
                  data["toolchain_current"], tc)
        tests = p.get("tests") or {}
        if tests.get("claimed_readme") is not None and \
                tests.get("declared_static") is not None and \
                tests["claimed_readme"] != tests["declared_static"]:
            f.add("BS-VAL-29", pid, "packages.json",
                  "claimed_readme != declared_static",
                  tests["declared_static"], tests["claimed_readme"])
        if tests.get("ci") and not tests["ci"].get("run_url"):
            f.add("BS-VAL-29", pid, "packages.json",
                  "CI tuple without run_url", "public tuple", tests["ci"])
        for ref in (p.get("benchmark") or {}).get("claims_ref", []):
            if ref not in claim_ids:
                f.add("BS-VAL-30", pid, "packages.json",
                      "benchmark claims_ref not in claims registry",
                      "existing claim id", ref)
        if (p.get("benchmark") or {}).get("headline_allowed"):
            f.add("BS-VAL-30", pid, "packages.json",
                  "headline_allowed without reproduction",
                  "false", True)
        for reg, state in (p.get("registries") or {}).items():
            if state not in ("not-listed", None) and not gate_met(p):
                f.add("BS-VAL-35", pid, "packages.json",
                      f"registry {reg} claimed listed without gate evidence",
                      "not-listed until verified", state)
        if pid in ("bloodstack-auth", "blood-security") and \
                not (p.get("security") or {}).get("security_md") and gate_met(p):
            f.add("BS-VAL-34", pid, "packages.json",
                  "SECURITY.md absent at label rise", "present", "absent")
        caps = (p.get("capabilities") or {})
        if caps.get("caps") is not None and caps.get("needs") and \
                set(caps["needs"]) - set(caps["caps"]):
            f.add("BS-VAL-34", pid, "packages.json",
                  "caps claim omits used capability",
                  caps["needs"], caps["caps"])
        if p.get("changelog_version") and p.get("version_claimed") and \
                p["changelog_version"] != p["version_claimed"]:
            f.add("BS-VAL-24", pid, "CHANGELOG.md",
                  "changelog top != version_claimed",
                  p["version_claimed"], p["changelog_version"])

    # freshness (BS-VAL-31): as_of presented as current beyond window
    try:
        as_of = datetime.datetime.fromisoformat(
            str(data.get("as_of")).replace("Z", "+00:00")).date()
        if (today - as_of).days > 7:
            f.add("BS-VAL-31", None, "packages.json",
                  "as_of stale for core heads (>7d) presented as current",
                  "<=7 days or relabel historical", str(as_of))
    except Exception:
        pass

    # surfaces
    texts = {}
    for s in SURFACES:
        path = umbrella / s
        if path.is_file():
            texts[s] = path.read_text(errors="replace")
            coverage["surfaces"] += 1
        elif not minimal:
            f.add("BS-VAL-28", None, s, "surface missing (unknown != pass)",
                  "present", "absent")
    guides = sorted((umbrella / "docs" / "guides").glob("*.md")) \
        if (umbrella / "docs" / "guides").is_dir() else []
    for g in guides:
        texts[str(g.relative_to(umbrella))] = g.read_text(errors="replace")
        coverage["surfaces"] += 1

    derived = {pid: derive_labels(p) for pid, p in by_id.items()}
    pending = [pid for pid, p in by_id.items()
               if p.get("kind") in ("core", "extended") and not gate_met(p)]
    for s, text in texts.items():
        for i, line in enumerate(text.splitlines(), 1):
            loc = f"{s}:{i}"
            low = line.lower()
            hist = bool(re.search(r"historical|retired|provisional|former claim|relabeled|"
                                  r"must not|do not quote|no longer", low))
            shipped_def = bool(re.search(
                r"only when|only through|nothing is|none yet|not ✅|"
                r"gate|definition|label.*only|flip|only then|rows to|responsible disclosure", low))
            if re.search(r"shipped 0\.1\.0", low) and not hist:
                f.add("BS-VAL-33", None, loc, "forbidden phrase Shipped 0.1.0",
                      "absent outside labelled history", line.strip())
            if re.search(r"✅\s*shipped", low) and not hist \
                    and not shipped_def \
                    and "no published/shipped claim" not in low \
                    and not shipped_claim_backed(line, by_id, data):
                f.add("BS-VAL-10", None, loc, "Shipped claim without gate",
                      "gate evidence in packages.json for the named "
                      "package/version (or all 33 listed shipped)",
                      line.strip())
            if "argon2id is not implemented" in low and not hist:
                f.add("BS-VAL-33", None, loc, "forbidden stale Argon2id phrase",
                      "absent", line.strip())
                f.add("BS-VAL-36", None, loc,
                      "feature_status contradicts surface (Argon2id)",
                      "feature label = surface", line.strip())
            if re.search(r"\bfifteen packages\b|\b15 packages\b", low) and not hist:
                f.add("BS-VAL-20", None, loc, "package count != derived 33",
                      "33 listed (derived)", line.strip())
                f.add("BS-VAL-33", None, loc, "forbidden phrase fifteen packages",
                      "absent", line.strip())
            if re.search(r"\b(513|429|423)\b.*\btests?\b", low) and not hist:
                f.add("BS-VAL-29", None, loc,
                      "cross-definition test total as metric",
                      "no bare total; CI tuple only", line.strip())
                f.add("BS-VAL-03", None, loc, "stored/hand-typed subtotal",
                      "derived only", line.strip())
            if re.search(r"\bci green\b", low) and "public" not in low and not hist \
                    and "must not" not in low and "never" not in low \
                    and "not public" not in low and "no public" not in low:
                f.add("BS-VAL-29", None, loc,
                      "CI green claim without public evidence",
                      "public CI tuple or labelled private", line.strip())
            if re.search(r"local only, or public|experimental.*local 0\.1\.0|"
                         r"🔨\s*=\s*\"?local", low) and not hist:
                f.add("BS-VAL-12", None, loc, "old taxonomy definition",
                      "two-axis publication x gate", line.strip())
            if "still empty" in low and not hist:
                f.add("BS-VAL-33", None, loc,
                      "'still empty' for listed package", "absent", line.strip())
            if re.search(r"reference-app.*local only|local only.*reference",
                         low) and not hist:
                f.add("BS-VAL-33", None, loc,
                      "reference app local-only claim (publication unrecorded)",
                      "unrecorded until observed", line.strip())
            if re.search(r"~6×|~6x|best-of-9", low) and not hist:
                f.add("BS-VAL-30", None, loc,
                      "retired benchmark figure without historical label",
                      "labelled historical/retired or absent", line.strip())
            if re.search(r"\b4[.,]54×", line) and not hist and \
                    "historical" not in low and "loss" not in low \
                    and "0.3.0" not in line:
                f.add("BS-VAL-30", None, loc,
                      "4.54x figure without historical/0.3.0 label",
                      "claims registry label", line.strip())
            m = re.search(r"blood pkg add\s+\S+@(v\d+\.\d+\.\d+)", line)
            if m and "no release tag" not in low:
                coverage["pins"] += 1
                pid = next((x for x in by_id if x in line), None)
                tags = (by_id.get(pid) or {}).get("tags_recorded") if pid else None
                if not tags or m.group(1) not in tags:
                    f.add("BS-VAL-25", pid, loc,
                          "surface install pin to absent tag",
                          "pin removed or tag recorded", line.strip())
            # local-ahead version cited as public (BS-VAL-21/23/32)
            for pid, p in by_id.items():
                la = (p.get("local_ahead") or {}).get("version")
                if la and pid.split("-")[-1] in low and la in line \
                        and "local" not in low and s.startswith("docs/guides"):
                    f.add("BS-VAL-21", pid, loc,
                          "local version without 'local' on same line",
                          f"local {la}", line.strip())
                    f.add("BS-VAL-32", pid, loc,
                          "guide surface != source version",
                          p.get("version_claimed"), line.strip())
            # ecosystem rows: label / FAIL / version / duplicate
            row = re.match(r"\| \[`([a-z0-9-]+)`\].*\| ([^|]+) \| "
                           r"([0-9]+\.[0-9]+\.[0-9]+|unrecorded) \| "
                           r"`([^`]*)`[^|]*\| ([^|]+) \|", line)
            if row and row.group(1) in by_id:
                pid, label, version, head, ci = row.groups()
                p = by_id[pid]
                want_pub = "📦" in " ".join(derived[pid])
                if ("📦" in label) != want_pub and "listed" not in label:
                    f.add("BS-VAL-11", pid, loc,
                          "surface label != derived two-axis label",
                          derived[pid], label.strip())
                if p.get("kind") == "generic-layer" and "📦" in label:
                    f.add("BS-VAL-14", pid, loc, "generic repo:null labelled 📦",
                          "🔨 only", label.strip())
                if (p.get("private_ci") or {}).get("result") == "fail" \
                        and "FAIL" not in ci and "FAIL" not in label:
                    f.add("BS-VAL-15", pid, loc,
                          "FAIL package shown without FAIL on same row",
                          "📦/listed + 🔨 + FAIL", line.strip())
                if p.get("version_claimed") and version != "unrecorded" \
                        and version != p["version_claimed"] \
                        and version != (p.get("local_ahead") or {}).get("version"):
                    f.add("BS-VAL-23", pid, loc,
                          "table version != version_claimed",
                          p["version_claimed"], version)
                want_head = (p.get("head_observed") or {}).get("sha")
                if want_head and head not in ("null", want_head[:7]) \
                        and re.fullmatch(r"[0-9a-f]{7,40}", head or ""):
                    f.add("BS-VAL-22", pid, loc, "table head != head_observed",
                          want_head[:7], head)
        # duplicate rows with different labels / planned phase (BS-VAL-16)
        seen = {}
        for i, line in enumerate(text.splitlines(), 1):
            m = re.match(r"\| \[`([a-z0-9-]+)`\][^|]*\| ([^|]+) \|", line)
            if m:
                if m.group(1) in seen and seen[m.group(1)] != m.group(2).strip():
                    f.add("BS-VAL-16", m.group(1), f"{s}:{i}",
                          "duplicate row with different label",
                          seen[m.group(1)], m.group(2).strip())
                seen[m.group(1)] = m.group(2).strip()
            if "🗓️" in line:
                for pid, p in by_id.items():
                    if pid in line and p.get("publication") == "public":
                        f.add("BS-VAL-16", pid, f"{s}:{i}",
                              "planned phase contains public package",
                              "one phase per package", line.strip())
        # pending-tag list (BS-VAL-13)
        m = re.search(r"pending[- ]tag (?:list|count)[: ]+(\d+)|\b(\d+) pending[- ]tags?\b", text, re.I)
        if m and int(m.group(1) or m.group(2)) != len(pending):
            f.add("BS-VAL-13", None, s, "pending-tag count != derived",
                  len(pending), m.group(1) or m.group(2))
        # dead relative links (BS-VAL-28)
        if s.endswith(".md"):
            for m in re.finditer(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", text):
                link = m.group(1)
                if "://" in link or link.startswith("mailto:"):
                    continue
                coverage["links"] += 1
                if not (umbrella / s).parent.joinpath(link).exists():
                    f.add("BS-VAL-28", None, s, "dead relative link",
                          "existing target", link)
    return f, coverage, data


def apply_waivers(findings, waivers, today):
    errors = []
    if len(waivers or []) > 10:
        errors.append("waiver budget exceeded (>10 active)")
    for w in waivers or []:
        if w.get("rule") in NON_WAIVABLE:
            errors.append(f"waiver {w.get('id')}: {w['rule']} non-waivable")
            continue
        try:
            created = datetime.date.fromisoformat(str(w["created_at"])[:10])
            expires = datetime.date.fromisoformat(str(w["expires_at"])[:10])
        except Exception:
            errors.append(f"waiver {w.get('id')}: bad dates"); continue
        if (expires - created).days > 14:
            errors.append(f"waiver {w.get('id')}: >14 days")
        if expires < today:
            errors.append(f"waiver {w.get('id')}: expired")
        match = [i for i in findings.items
                 if i["fingerprint"] == w.get("fingerprint")]
        if not match:
            errors.append(f"waiver {w.get('id')}: unused/orphan")
        for i in match:
            i["waived_by"] = w.get("id")
    return errors


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--umbrella", default=str(Path.home() / "workspace/bloodstack"))
    ap.add_argument("--mode", choices=("report", "gate"), default="report")
    ap.add_argument("--format", choices=("text", "json"), default="text")
    ap.add_argument("--today", default=None)
    ap.add_argument("--minimal", action="store_true",
                    help="fixtures: missing optional surfaces not findings")
    a = ap.parse_args()
    umbrella = Path(a.umbrella).expanduser()
    today = datetime.date.fromisoformat(a.today) if a.today else datetime.date.today()
    findings, coverage, data = validate(umbrella, today, a.minimal)
    waivers = []
    wpath = umbrella / "waivers.json"
    if wpath.is_file():
        try:
            waivers = json.loads(wpath.read_text()).get("waivers", [])
        except Exception as e:
            print(f"FAIL BS-VAL-01 waivers.json unparseable: {e}")
            return 2
    waivers = waivers or (data.get("waivers") or [])
    werrors = apply_waivers(findings, waivers, today)
    active = [i for i in findings.items if "waived_by" not in i]
    groups = sorted({i["rule"] for i in active})
    if a.format == "json":
        print(json.dumps({"mode": a.mode, "findings": findings.items,
                          "waiver_errors": werrors, "coverage": coverage,
                          "groups": groups}, indent=2, ensure_ascii=False))
    else:
        for i in sorted(findings.items,
                        key=lambda x: (x["rule"], x["package"] or "", x["surface"])):
            tag = f"WAIVED({i['waived_by']})" if "waived_by" in i else "FAIL"
            print(f"{tag} {i['rule']}{'†' if i['non_waivable'] else ''} "
                  f"{i['package'] or '-'} {i['surface']}: {i['message']} "
                  f"expected={i['expected']!r} actual={i['actual']!r}")
        for e in werrors:
            print(f"FAIL waiver: {e}")
        print(f"coverage: surfaces={coverage['surfaces']} "
              f"packages={coverage['packages']} links={coverage['links']} "
              f"pins={coverage['pins']} claims={coverage['claims']}")
        print(f"summary: mode={a.mode} errors={len(active)} "
              f"groups={len(groups)} {groups} waived="
              f"{len(findings.items)-len(active)} waiver_errors={len(werrors)}")
        print("PASS" if not active and not werrors else
              ("REPORT-RED (non-blocking)" if a.mode == "report" else "FAIL"))
    if any("non-waivable" in e for e in werrors):
        return 2
    if werrors:
        return 4
    if a.mode == "gate" and active:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

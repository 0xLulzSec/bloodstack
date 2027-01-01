#!/usr/bin/env python3
"""U05/U06/U07 generator: two-axis packages.json + claims.json + table.

Integrates the existing local manifest (bloodstack-packages-manifest/
packages.json, single-axis x07) with BASELINE.json (verified heads) and
docs/FREEZE.md scope (33+1+5+3). Two-axis taxonomy (y17/z14): the only
typed axis is `publication`; gate state and display labels are DERIVED
by derive_labels() and never stored. Deterministic: as_of comes from
BASELINE.json, no wall clock in output; two runs = empty diff.

Usage:
  gen_packages_docs.py [--root ~/workspace] [--umbrella ~/workspace/bloodstack]
                       [--manifest PATH] [--check]
--check: regenerate in memory, byte-compare packages.json, claims.json
and tools/generated/packages-table.md; exit 1 with a diff summary on
mismatch (non-waivable). Writes nothing in --check mode.
Local only: no network, no git, no execution of package code.
"""
import argparse
import difflib
import json
import re
import sys
from pathlib import Path

CORE = ["blood-security", "bloodstack-auth", "bloodstack-i18n",
        "bloodstack-mail", "bloodstack-orm", "bloodstack-queue",
        "bloodstack-template"]
GENERIC = [
    ("generic-full-stack-framework", "Full-stack framework layer; repository identity not recorded in umbrella table"),
    ("generic-static-site-generation", "Static site generation layer; repository identity not recorded in umbrella table"),
    ("generic-audio", "Audio layer; repository identity not recorded in umbrella table"),
    ("generic-crypto-tooling", "Crypto tooling layer; repository identity not recorded in umbrella table"),
    ("generic-api-tooling", "API tooling layer; repository identity not recorded in umbrella table"),
]
INTERNAL = ["bloodstack-ci", "bloodstack-submissions", "bloodstack-tuning"]
# Public versions from the umbrella ecosystem table (README) for core;
# local manifests ahead of public are local_ahead, never public claims.
PUBLIC_VERSION = {"blood-security": "0.3.0", "bloodstack-auth": "0.3.0",
                  "bloodstack-i18n": "0.2.0", "bloodstack-mail": "0.2.0",
                  "bloodstack-orm": "0.2.0", "bloodstack-queue": "0.3.0",
                  "bloodstack-template": "0.3.0"}


def load_gate_evidence(umbrella):
    """Collected public gate evidence (gate-evidence.json), if present.

    Each entry was observed from public sources at collection time:
    git ls-remote tag/HEAD, a successful public Actions run on
    refs/tags/<tag>, the release page, and SHA256SUMS at the tag.
    Absent evidence = no shipped derivation (unknown != pass).
    """
    path = umbrella / "gate-evidence.json"
    if not path.is_file():
        return {}
    return json.loads(path.read_text())


def gate_met(p):
    """Six-item shipped gate, same version, all verified (z14/z15)."""
    tag = p.get("tag") or {}
    ci = (p.get("tests") or {}).get("ci")
    return bool(p.get("publication") == "public" and p.get("repo")
                and tag.get("name") and tag.get("commit")
                and re.fullmatch(r"[0-9a-f]{40}", tag["commit"] or "")
                and tag.get("release_url") and tag.get("sha256sums_url")
                and ci and ci.get("run_url") and ci.get("failed") == 0
                and (p.get("install") or {}).get("resolvable") is True
                and p.get("version_released"))


def derive_labels(p):
    """Pure two-axis derivation: publication x gate. Never stored."""
    if gate_met(p):
        return ["✅ Shipped"]
    labels = []
    if p.get("publication") == "public":
        labels.append("📦 Published (pre-release)")
    elif p.get("publication") == "unrecorded":
        labels.append("listed, head unverified")
    elif p.get("publication") == "planned":
        labels.append("🗓️ Planned")
    labels.append("🔨 gate not met")
    if (p.get("private_ci") or {}).get("result") == "fail":
        labels.append("FAIL (private CI, dated run)")
    return labels


def readme_rows(umbrella):
    """Ecosystem table rows: id -> (public_version, private_ci_result)."""
    rows = {}
    text = (umbrella / "README.md").read_text(errors="replace") \
        if (umbrella / "README.md").is_file() else ""
    for line in text.splitlines():
        m = re.match(r"\| \[`([a-z0-9-]+)`\].*\| ([0-9]+\.[0-9]+\.[0-9]+) \|"
                     r" `[^`]*`[^|]*\| ([^|]+) \|", line)
        if m:
            ci = m.group(3).strip()
            result = ("fail" if "FAIL" in ci else
                      "pass" if ci == "PASS" else "not-in-run")
            rows[m.group(1)] = (m.group(2), result)
    return rows


def build_packages(root, umbrella, manifest_path):
    baseline = json.loads((umbrella / "BASELINE.json").read_text())
    existing = json.loads(Path(manifest_path).read_text())
    by_id = {p["id"]: p for p in existing["packages"]}
    base_by_repo = {}
    for r in baseline["repos"]:
        base_by_repo[r["repo"].split("/")[-1]] = r
    rows = readme_rows(umbrella)
    evidence = load_gate_evidence(umbrella)
    ev_pkgs = evidence.get("packages") or {}
    pkgs = []
    for pid in sorted(by_id):
        src = by_id[pid]
        base = base_by_repo.get(pid, {})
        is_core = pid in CORE
        is_ref = pid == "bloodstack-reference-app"
        kind = "core" if is_core else ("local" if is_ref else "extended")
        # Typed axis only. Core heads are verified in BASELINE; the 26
        # non-core and the reference app stay unrecorded (FREEZE.md) --
        # the former "33 Published" claim is not re-typed here.
        publication = "public" if is_core else "unrecorded"
        public_version, ci_result = rows.get(pid, (None, "not-in-run"))
        if is_core:
            public_version = PUBLIC_VERSION[pid]
        local_version = src.get("version_claimed")
        local_ahead = None
        if public_version and local_version and local_version != public_version:
            local_ahead = {"version": local_version,
                           "note": "local manifest ahead of public head; "
                                   "label local wherever cited"}
        ev = ev_pkgs.get(pid)
        entry = {
            "id": pid, "kind": kind,
            "repo": f"0xLulzSec/{pid}" if not is_ref else None,
            "publication": publication,
            "version_claimed": public_version or local_version,
            "version_released": None,
            "local_ahead": local_ahead,
            "head_observed": {
                "sha": base.get("head_sha"),
                "observed_at": base.get("observed_at"),
                "source": base.get("source")},
            "tags_recorded": src.get("tags_recorded"),
            "tag": None,
            "install": src.get("install"),
            "toolchain": src.get("toolchain"),
            "tests": src.get("tests"),
            "private_ci": {"result": ci_result,
                           "run_date": "2026-12-31",
                           "note": "dated private run; not public CI evidence"},
            "security": src.get("security"),
            "package_lock": src.get("package_lock"),
            "registries": src.get("registries"),
            "benchmark": {"claims_ref": [], "headline_allowed": False},
            "feature_status": {},
            "evidence_notes": [
                "integrated from bloodstack-packages-manifest/packages.json "
                f"(updated_at {existing.get('updated_at')}); single-axis "
                "status_claimed dropped, publication is the typed axis"],
        }
        if ev:
            # Public shipped-gate evidence supersedes the pre-gate
            # manifest snapshot for this package (see gate-evidence.json
            # method/collected_at). Only observed values are recorded.
            entry["repo"] = f"0xLulzSec/{pid}"
            entry["publication"] = "public"
            entry["version_claimed"] = ev["version"]
            entry["version_released"] = ev["version"]
            entry["local_ahead"] = None
            entry["head_observed"] = {
                "sha": ev.get("head"),
                "observed_at": evidence.get("collected_at"),
                "source": "gate-evidence.json (git ls-remote HEAD)"}
            entry["tags_recorded"] = [ev["tag"]]
            entry["tag"] = {"name": ev["tag"], "commit": ev.get("tag_commit"),
                            "release_url": ev.get("release_url"),
                            "sha256sums_url": ev.get("sha256sums_url")}
            entry["install"] = {
                "pin_type": "tag", "pin": ev["tag"],
                "command": f"blood pkg add github:0xLulzSec/{pid}@{ev['tag']}",
                "resolvable": bool(ev.get("tag_commit")),
                "verified_at": evidence.get("collected_at")}
            entry["toolchain"] = {
                "pin": evidence.get("toolchain"),
                "tested": evidence.get("toolchain"),
                "artifact_sha256": evidence.get("toolchain_artifact_sha256")}
            tests = dict(src.get("tests") or {})
            ci = ev.get("ci") or {}
            tests["ci"] = {"run_url": ci.get("run_url"),
                           "run_id": ci.get("run_id"),
                           "conclusion": ci.get("conclusion"),
                           "ref": ci.get("ref"), "failed": ci.get("failed")}
            entry["tests"] = tests
            entry["evidence_notes"] = entry["evidence_notes"] + [
                f"shipped gate evidence collected "
                f"{evidence.get('collected_at')}: tag {ev['tag']} at "
                f"{(ev.get('tag_commit') or '')[:7]}, public CI success "
                f"on refs/tags/{ev['tag']} ({ci.get('run_url')}), "
                f"release + SHA256SUMS at tag HTTP "
                f"{ev.get('release_http')}/{ev.get('sha256sums_http')}"]
        pkgs.append(entry)
    for gid, note in GENERIC:
        pkgs.append(_blank(gid, "generic-layer", "unrecorded", note))
    for iid in INTERNAL:
        pkgs.append(_blank(iid, "internal", "local",
                           "internal support directory; never counted as a package"))
    # Benchmark claim refs (U07): numbers live only in claims.json.
    refs = {"bloodstack-template": ["template-cached-render",
                                    "template-fresh-parse-render",
                                    "template-cached-0-3-0-historical",
                                    "template-6x-retired"],
            "blood-security": ["sha256-64kib", "sha256-64b", "sha256-32b",
                               "hmac-sha256-32b", "pbkdf2-hmac-sha256-10k",
                               "scrypt-n1024"]}
    for p in pkgs:
        if p["id"] in refs:
            p["benchmark"]["claims_ref"] = refs[p["id"]]
    pkgs.sort(key=lambda p: (p["kind"] not in ("core", "extended"),
                             p["kind"], p["id"]))
    return {
        "$schema": "packages.schema.json",
        "schema_version": "2.0.0",
        "taxonomy_version": 2,
        "taxonomy": "two-axis publication x derived-gate (y17/z14); "
                    "labels/counts/pending-tag derived, never stored",
        "as_of": evidence.get("collected_at") or baseline["as_of"],
        "toolchain_current": evidence.get("toolchain")
        or baseline["toolchain"]["version"],
        "packages": pkgs,
        "waivers": [],
    }


def _blank(pid, kind, publication, note):
    return {"id": pid, "kind": kind, "repo": None,
            "publication": publication, "version_claimed": None,
            "version_released": None, "local_ahead": None,
            "head_observed": {"sha": None, "observed_at": None, "source": None},
            "tags_recorded": None, "tag": None,
            "install": {"pin_type": "none", "pin": None, "command": None,
                        "resolvable": False, "verified_at": None},
            "toolchain": {"pin": None, "tested": None, "artifact_sha256": None},
            "tests": {"claimed_readme": None, "declared_static": None,
                      "declared_at_sha": None, "declared_basis": None,
                      "env_gated": None, "ci": None, "integration": None},
            "private_ci": {"result": "not-in-run", "run_date": None,
                           "note": "not in dated private run"},
            "security": {"security_md": False},
            "package_lock": "absent",
            "registries": {"bloodbank": "not-listed",
                           "blood_supply": "not-listed",
                           "awesome_blood": "not-listed"},
            "benchmark": {"claims_ref": [], "headline_allowed": False},
            "feature_status": {}, "evidence_notes": [note]}


CANONICAL_IDS = {
    "Template cached render": "template-cached-render",
    "Template fresh parse+render": "template-fresh-parse-render",
    "SHA-256, 64 KiB": "sha256-64kib", "SHA-256, 64 B": "sha256-64b",
    "SHA-256, 32 B": "sha256-32b", "HMAC-SHA256, 32 B": "hmac-sha256-32b",
    "PBKDF2-HMAC-SHA256, 10k iterations": "pbkdf2-hmac-sha256-10k",
    "scrypt, n=1024, r=8, p=1": "scrypt-n1024",
}


def build_claims(umbrella, baseline_as_of):
    """Parse the canonical table in BENCHMARKS.md; add labelled history."""
    text = (umbrella / "BENCHMARKS.md").read_text(errors="replace")
    claims = []
    in_canonical = False
    for i, line in enumerate(text.splitlines(), 1):
        if line.startswith("### Canonical numbers"):
            in_canonical = True
            continue
        if in_canonical and line.startswith("## "):
            break
        if not in_canonical:
            continue
        m = re.match(r"\| ([^|]+?) \| ([\d,]+) \| ([^|]+?) ([\d,]+) \| "
                     r"(Win|Loss), ([\d.]+)× \(preliminary\) \|", line)
        if not m:
            continue
        metric = re.sub(r" \(.*?\)$", "", m.group(1).strip())
        cid = CANONICAL_IDS.get(metric)
        if not cid:
            continue
        claims.append({
            "id": cid, "metric": m.group(1).strip(),
            "blood_median_ns": int(m.group(2).replace(",", "")),
            "comparator": m.group(3).strip(),
            "comparator_median_ns": int(m.group(4).replace(",", "")),
            "ratio_blood_over_ref": float(m.group(6)),
            "label": "preliminary", "headline_allowed": False,
            "package_version": ("template 0.4.0 local (public 0.3.0)"
                                if cid.startswith("template")
                                else "security 0.3.0 public"),
            "session": "dedicated-machine canonical rerun 2026-12-31, "
                       "one machine, seven interleaved rounds",
            "source": f"BENCHMARKS.md:{i}",
            "limitations": "old protocol; no second-machine reproduction; "
                           "not a headline claim",
        })
    claims += [
        {"id": "template-cached-0-3-0-historical",
         "metric": "Template cached render, public 0.3.0",
         "blood_median_ns": 615431, "comparator": "Jinja2",
         "comparator_median_ns": 135536, "ratio_blood_over_ref": 4.54,
         "label": "historical", "headline_allowed": False,
         "package_version": "template 0.3.0 public",
         "session": "canonical rerun 2026-12-31 (regression since fixed in 0.4.0 local)",
         "source": "BENCHMARKS.md canonical rerun section",
         "limitations": "historical loss; do not quote as current"},
        {"id": "template-6x-retired",
         "metric": "Template ~6x tuning-round claim",
         "blood_median_ns": None, "comparator": "Jinja2",
         "comparator_median_ns": None, "ratio_blood_over_ref": None,
         "label": "retired", "headline_allowed": False,
         "package_version": "superseded tuning round",
         "session": "retired 2026-12-31",
         "source": "BENCHMARKS.md retired-claim section",
         "limitations": "retired; must not be quoted"},
        {"id": "template-1-9x-historical",
         "metric": "Template cached render, first tuning round",
         "blood_median_ns": 73918, "comparator": "Jinja2",
         "comparator_median_ns": 140012, "ratio_blood_over_ref": 0.53,
         "label": "historical", "headline_allowed": False,
         "package_version": "superseded",
         "session": "first results 2026-12-31 (superseded)",
         "source": "BENCHMARKS.md historical section",
         "limitations": "historical; do not quote as current"},
    ]
    return {"$schema": "claims.schema.json", "schema_version": "1.0.0",
            "as_of": baseline_as_of,
            "ratio_def": "median per-round Blood time / reference time; "
                         "<1.00 means Blood faster on that workload only",
            "headline_claims": [],
            "claims": claims}


def build_table(packages):
    lines = ["<!-- bloodstack:generated by tools/gen_packages_docs.py; "
             "do not hand-edit; regenerate instead -->",
             "", "| Package | Kind | Derived label | Version | Head |",
             "|---|---|---|---|---|"]
    for p in packages["packages"]:
        head = (p["head_observed"]["sha"] or "null")[:7] \
            if p["head_observed"]["sha"] else "null (unverified)"
        version = p["version_claimed"] or "unrecorded"
        if p.get("local_ahead"):
            version += f" (local {p['local_ahead']['version']})"
        lines.append(f"| `{p['id']}` | {p['kind']} | "
                     f"{' · '.join(derive_labels(p))} | {version} | `{head}` |")
    counts = {}
    for p in packages["packages"]:
        counts[p["kind"]] = counts.get(p["kind"], 0) + 1
    lines += ["", f"Derived counts: {counts}; listed packages = "
              f"{counts.get('core',0)+counts.get('extended',0)}; "
              f"shipped = {sum(1 for p in packages['packages'] if gate_met(p))}.",
              "<!-- /bloodstack:generated -->", ""]
    return "\n".join(lines)


def outputs(root, umbrella, manifest_path):
    packages = build_packages(root, umbrella, manifest_path)
    claims = build_claims(umbrella, packages["as_of"])
    return {
        umbrella / "packages.json":
            json.dumps(packages, indent=2, ensure_ascii=False) + "\n",
        umbrella / "benchmarks" / "claims.json":
            json.dumps(claims, indent=2, ensure_ascii=False) + "\n",
        umbrella / "tools" / "generated" / "packages-table.md":
            build_table(packages),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", default=str(Path.home() / "workspace"))
    ap.add_argument("--umbrella", default=None)
    ap.add_argument("--manifest", default=None)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    root = Path(a.root).expanduser()
    umbrella = Path(a.umbrella).expanduser() if a.umbrella else root / "bloodstack"
    manifest = Path(a.manifest).expanduser() if a.manifest else \
        root / "bloodstack-packages-manifest" / "packages.json"
    outs = outputs(root, umbrella, manifest)
    if a.check:
        bad = 0
        for path, content in outs.items():
            current = path.read_text(errors="replace") if path.is_file() else ""
            if current != content:
                bad += 1
                print(f"DIFF {path} (generated != on disk; regenerate, "
                      f"do not hand-edit)")
                diff = list(difflib.unified_diff(
                    current.splitlines(), content.splitlines(),
                    "on-disk", "generated", lineterm=""))[:40]
                print("\n".join(diff))
        print(f"generate --check: {'FAIL' if bad else 'OK'} "
              f"({len(outs)} outputs compared byte-for-byte)")
        return 1 if bad else 0
    for path, content in outs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        print(f"wrote {path} ({len(content)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/bin/sh
# Reproducible runner for the Bloodstack own-workload benchmark suite.
#
# Builds bench/harness/main.blood in --release mode against the template
# and security packages, runs it RUNS times (default 3), and writes
# bench/results.json via collect.py.
#
# Package locations: by default the sibling checkouts next to this
# repository (../../bloodstack-template and ../../blood-security
# relative to bench/). Override with BLOODSTACK_TEMPLATE_DIR /
# BLOODSTACK_SECURITY_DIR. Blood binary: $BLOOD, else `blood` on PATH,
# else ~/.blood/bin/blood.
set -eu

BENCH_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
TEMPLATE_DIR=${BLOODSTACK_TEMPLATE_DIR:-"$BENCH_DIR/../../bloodstack-template"}
SECURITY_DIR=${BLOODSTACK_SECURITY_DIR:-"$BENCH_DIR/../../blood-security"}
RUNS=${RUNS:-3}
OUT=${OUT:-"$BENCH_DIR/results.json"}

if [ -n "${BLOOD:-}" ]; then
    :
elif command -v blood >/dev/null 2>&1; then
    BLOOD=blood
elif [ -x "$HOME/.blood/bin/blood" ]; then
    BLOOD="$HOME/.blood/bin/blood"
else
    echo "error: blood binary not found; set BLOOD=/path/to/blood" >&2
    exit 1
fi

for dir in "$TEMPLATE_DIR" "$SECURITY_DIR"; do
    if [ ! -f "$dir/package.blood" ]; then
        echo "error: package not found at $dir (no package.blood)" >&2
        echo "clone the template and security packages as siblings of this" >&2
        echo "repository, or set BLOODSTACK_TEMPLATE_DIR / BLOODSTACK_SECURITY_DIR" >&2
        exit 1
    fi
done
TEMPLATE_DIR=$(CDPATH= cd -- "$TEMPLATE_DIR" && pwd)
SECURITY_DIR=$(CDPATH= cd -- "$SECURITY_DIR" && pwd)

# Blood path dependencies must resolve to workspace members, so the
# package sources are copied verbatim into a temporary workspace.
# The original checkouts are never modified.
BUILD_DIR=$(mktemp -d)
trap 'rm -rf "$BUILD_DIR"' EXIT INT TERM
mkdir -p "$BUILD_DIR/bloodstack-template" "$BUILD_DIR/blood-security" "$BUILD_DIR/harness"
# Copy library modules only. Since the 0.4.0 packages, a blanket
# *.blood copy also dragged in the nested workspace.blood (a second
# workspace root inside a member), tests.blood / fuzz_tests.blood /
# *_tests.blood (test-only modules the harness must not build).
copy_package() {
    src=$1; dst=$2
    for f in "$src"/*.blood; do
        case "$(basename -- "$f")" in
            workspace.blood|tests.blood|fuzz_tests.blood|*_tests.blood) ;;
            *) cp -- "$f" "$dst/" ;;
        esac
    done
}
copy_package "$TEMPLATE_DIR" "$BUILD_DIR/bloodstack-template"
copy_package "$SECURITY_DIR" "$BUILD_DIR/blood-security"
cp "$BENCH_DIR/harness/main.blood" "$BUILD_DIR/harness/main.blood"
# In a workspace, `toolchain` is root-only: strip it from the copies
# (workspace.blood below declares it); originals keep theirs.
# Portable in-place edit (BSD sed -i needs an argument, GNU does not):
# filter through a temp file instead.
for pkg in "$BUILD_DIR/bloodstack-template/package.blood" \
           "$BUILD_DIR/blood-security/package.blood"; do
    grep -v '^[[:space:]]*toolchain:' "$pkg" > "$pkg.tmp" || true
    mv -- "$pkg.tmp" "$pkg"
done
cat > "$BUILD_DIR/workspace.blood" <<'EOF'
Workspace {
    toolchain: "0.0.28"
    members: ["bloodstack-template", "blood-security", "harness"]
}
EOF
cat > "$BUILD_DIR/harness/package.blood" <<'EOF'
Package {
    name: "bloodstack_bench"
    version: "0.1.0"
    entry: "bloodstack_bench.main"
    caps: [.Stdio]
    deps: [
        Dep { name: "bloodstack_template", source: .Path { path: "../bloodstack-template" }, caps: [] }
        Dep { name: "blood_security", source: .Path { path: "../blood-security" }, caps: [] }
    ]
}
EOF

echo "blood: $("$BLOOD" --version)"
echo "template package: $TEMPLATE_DIR"
echo "security package: $SECURITY_DIR"
(cd "$BUILD_DIR/harness" && "$BLOOD" build --release -o "$BUILD_DIR/bench-bin")

python3 "$BENCH_DIR/collect.py" \
    --bin "$BUILD_DIR/bench-bin" \
    --runs "$RUNS" \
    --out "$OUT" \
    --blood-version "$("$BLOOD" --version)" \
    --template-dir "$TEMPLATE_DIR" \
    --security-dir "$SECURITY_DIR" \
    --harness "$BENCH_DIR/harness/main.blood"

# Benchmark harnesses

Reproducible harnesses for the numbers in [../BENCHMARKS.md](../BENCHMARKS.md).
Each harness prints a correctness sample first; a timing is only valid when
the samples from both sides are byte-identical.

## Template rendering (`template/`)

Same base/page templates and same 50-user context on both sides: layout
inheritance, blocks, a loop with `loop.index`, conditionals, `upper` and
`length` filters, and HTML autoescaping. Output is 2,922 bytes.

- `bench_template.py` — Python + Jinja2, `autoescape=True`. Cached mode
  renders a template obtained once from the environment; fresh mode calls
  `env.from_string(page)` on every iteration.
- `bench_template.blood` — Blood. Cached mode registers both templates once
  with `Engine.add` and renders in a loop; fresh mode builds a new engine
  and registers both templates on every iteration.

Run the Blood side by placing `bench_template.blood` as `main.blood` in a
small package that depends on the template package by path, inside a
workspace that declares both packages:

```text
workspace.blood          members: ["bloodstack-template", "tpl-bench"]
bloodstack-template/     the template package
tpl-bench/
  package.blood          entry tpl_bench.main, caps [.Stdio, .Clock],
                         path dependency on ../bloodstack-template
  main.blood             bench_template.blood from this directory
```

```bash
blood build --release -o tpl-bench-bin && ./tpl-bench-bin
python3 bench_template.py        # needs Jinja2 installed
```

## Hashing (`hash/`)

SHA-256 (64 KiB, 64 B, and 32 B inputs, deterministic byte pattern),
HMAC-SHA256 (32-byte key and data), PBKDF2-HMAC-SHA256 (10,000
iterations, 32-byte output), and scrypt (n=1024, r=8, p=1, 32-byte
output), with published test vectors checked before timing.

- `bench_hash.py` — Python `hashlib` (OpenSSL).
- `bench_hash.blood` — Blood; place as `main.blood` in a copy of the
  security package (add `.Clock` to its caps) and `blood build --release`.

## Protocol

Warm-up iterations first, then a timed in-process loop (process start-up
excluded). Seven rounds, sides interleaved round by round so machine-load
drift hits both sides. Report the median, the full range, and the median
of the per-round ratios.

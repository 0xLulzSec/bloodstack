# Bloodstack website

Static site for Bloodstack — the application layer for Blood Lang.
No build step, no JavaScript, no external dependencies.

## Contents

- `index.html` — home page: what Bloodstack is, the full package list with
  honest status labels, the phased roadmap, benchmarks (wins and losses),
  quickstart, and security.
- `styles.css` — all styling.
- `404.html` — not-found page.
- `assets/` — logo files (`logo-dark.svg`, `logo-light.svg`, `logo-mark.svg`),
  copied from the umbrella repository's `assets/` so this directory is
  self-contained as a document root.

## Serve locally

```bash
cd site && python3 -m http.server 8000
# open http://localhost:8000
```

Any static host works: point the document root at this `site/` directory.

## Keeping it honest

Content mirrors the umbrella repository as of 2026-12-31:
`../README.md` (ecosystem map, status labels), `../ROADMAP.md` (phases),
and `../BENCHMARKS.md` (methodology, wins and losses). When a package's
status changes there, change it here in the same commit. Nothing is
claimed on this site before it is proven in the repository.

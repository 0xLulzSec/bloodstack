# Template Guide — bloodstack-template

| | |
|---|---|
| Status | 📦 Published (pre-release) 0.3.0 public (0.4.0 local, IN_QC, not public) |
| Blood toolchain | 0.0.28 or newer |
| Tests | Not pinned here (suites grow; counts copied into guides went stale the same day) — run `blood test --list` in the package clone for its current suite |
| Capabilities | `.Stdio` — as documented here, unverified against the current manifest; check `package.blood` at the head you vendor and grant only what it declares |
| Dependencies | None. Pure Blood, no FFI |
| Repository | <https://github.com/0xLulzSec/bloodstack-template> |

A Jinja-class template engine in pure Blood: autoescaping HTML by
default, layout inheritance, includes, loops, conditionals, and
filters. Templates compile once when registered with `Engine.add`
into a node tree with pre-parsed expressions; rendering walks the
tree without re-scanning source.

## Install

No registry/tag install exists yet (no release tag; short-name `blood pkg add …` does not resolve). Vendor the package and add it as a path dependency in
`package.blood`, granting the `.Stdio` capability it declares.

## Quick start

```blood
namespace app

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let e = bloodstack_template.Engine.new()
    e.add("base", "<html><title>{% block title %}Default{% endblock %}</title><body>{% block content %}{% endblock %}</body></html>")
    e.add("page", "{% extends \"base\" %}{% block title %}{{ title }}{% endblock %}{% block content %}<h1>{{ title | upper }}</h1>{% endblock %}")

    let c = bloodstack_template.ctx()
    c.insert("title", bloodstack_template.text("Bloodstack"))

    let html = match e.render("page", c) { .Ok(v) => v, .Err(m) => "error: ${m}" }
    std.sys.Stdio.write_out("${html}\n")?
}
```

One-off rendering without an engine:

```blood
let out = bloodstack_template.render("Hi {{ name }}!", context)
```

Register templates once at startup and render many times: the
compile-on-add design is what the cached-render benchmark measures.
Scoped evidence, honestly: on the benchmark workload (466-byte
base+page source, 50-user context, 2,922-byte output; median of
seven interleaved rounds; Blood 0.0.28 vs Jinja2 3.1.6) the
earlier package measured about 1.9× faster cached and about 14×
faster fresh on the second machine, but a canonical rerun against
template 0.3.0 found cached rendering regressed to a 4.54× loss
on that workload, so no cached-render win is claimed for the
current package (fresh parse+render still wins there, about
1.7×). See the [benchmark guide](../benchmarks.md) for method,
versions, and limits.

## Context values

Context is a `Map<str, Value>`. Build values with the helpers:

| Helper | Value |
|---|---|
| `text("Ana")` | string |
| `int(7)` | integer |
| `boolean(true)` | boolean |
| `list(vec_of_values)` | list |
| `.Map(map)` | nested object |
| `.Float(1.5)`, `.Null` | float / null |

Nested access uses dot paths: `{{ user.name }}`, `{{ items.0 }}`.

## Output and autoescaping

```jinja
{{ name }}            {# HTML-escaped #}
{{ html | raw }}      {# unescaped, explicit choice #}
{{ html | escape }}   {# explicit escape #}
```

Autoescaping is the safe default. Turning it off for a value is a
visible `| raw` in the template, reviewed like code.

## Filters

| Filter | Example | Result |
|---|---|---|
| `upper` / `lower` / `capitalize` | `{{ name \| upper }}` | `ANA` |
| `length` (aliases `len`, `count`) | `{{ items \| length }}` | `3` |
| `default("none")` | `{{ nickname \| default("none") }}` | `none` when unset |
| `join("-")` | `{{ tags \| join("-") }}` | `a-b` |
| `date("%Y-%m-%d")` | `{{ ts \| date("%Y-%m-%d %H:%M:%S") }}` | UTC, unix seconds |
| `raw` / `safe`, `escape` / `e` | | |

Filters chain: `{{ name | lower | capitalize }}`.

## Conditionals

```jinja
{% if user.admin %}admin{% elif user %}member{% else %}guest{% endif %}
{% if a and b %}...{% endif %}
{% if not banned %}...{% endif %}
{% if n > 10 %}big{% endif %}
```

Comparisons: `==`, `!=`, `>`, `<`, `>=`, `<=`. Truthiness: `null`,
`false`, `0`, empty string, empty list, and empty map are falsy.

## Loops

```jinja
{% for u in users %}
  {{ loop.index }}. {{ u.name }}{% if loop.last %}!{% endif %}
{% endfor %}
```

`loop.index` (1-based), `loop.index0`, `loop.first`, `loop.last`,
and `loop.length` are available inside the loop. Loops nest.

## Includes and layout inheritance

```jinja
{% include "partials/card" %}

{% extends "base" %}
{% block title %}My page{% endblock %}
{% block content %}...{% endblock %}
```

Blocks that a page does not override keep the parent content.
Inheritance chains work: a page can extend a layout that extends
another layout.

## Comments, set, whitespace control

```jinja
{# not rendered #}
{% set total = items | length %}
a  {{- name -}}  b   {# trims surrounding whitespace #}
```

## Errors

Rendering returns `Result<str, str>`. An unknown template, an
unknown include or parent, an unclosed tag, an unknown tag, and
excessive recursion are errors carrying a message — never a panic.
Handle the `.Err` branch and log the message with the template name.

## Verify it yourself

```bash
blood check .
blood test .  # suite size not pinned here; blood test --list
blood check . && blood test .  # library package: no runnable root; do not `blood run` here
```

## Honest limits

- ⚠️ Blood is pre-alpha; this package's API may change with the
  language. Pin the package and toolchain versions together.
- Templates are registered from strings you supply. Loading template
  files from disk, watching them for changes, and sandboxing
  untrusted template authors are application concerns outside this
  package.
- `| raw` output is exactly as safe as the value you pass. The
  engine cannot tell trusted markup from user input once you opt out
  of escaping.

## License

MIT. Back to the [documentation index](../README.md) or
[getting started](../getting-started.md).

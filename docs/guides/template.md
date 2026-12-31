# Template Guide — bloodstack-template

| | |
|---|---|
| Status | ✅ Shipped 0.1.0 |
| Blood toolchain | 0.0.28 or newer |
| Tests | 18, in the package repository (`blood test`) |
| Capabilities | `.Stdio` |
| Dependencies | None. Pure Blood, no FFI |
| Repository | <https://github.com/0xLulzSec/bloodstack-template> |

A Jinja-class template engine in pure Blood: autoescaping HTML by
default, layout inheritance, includes, loops, conditionals, and
filters. Templates compile once when registered with `Engine.add`
into a node tree with pre-parsed expressions; rendering walks the
tree without re-scanning source.

## Install

```bash
blood pkg add bloodstack_template
```

Or vendor the package and add it as a path dependency in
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
Scoped evidence: on the benchmark workload (466-byte base+page
source, 50-user context, 2,922-byte output; median of seven
interleaved rounds; Blood 0.0.28 vs Jinja2 3.1.6, reproduced on two
machines) cached render measured about 1.9× faster and fresh
parse+render about 14× faster than Jinja2 3.1.6 on the second
machine. That describes that workload only; see the
[benchmark guide](../benchmarks.md) for method and limits.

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
blood check
blood test    # 18 tests
blood run     # example app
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

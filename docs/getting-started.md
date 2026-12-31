# Getting Started with Bloodstack

| | |
|---|---|
| Status | 🔨 No package is Shipped yet; 7 core 📦 Published (pre-release), 26 listed/head-unverified — see [../STATE.md](../STATE.md) |
| Blood toolchain | 0.0.28 (the version current packages are tested against) |
| Caveat | ⚠️ Blood is pre-alpha: pin exact versions; APIs may change |

Bloodstack is the application layer for Blood Lang. This page takes
you from an empty machine to a running Blood program using a
Bloodstack package, and explains the three habits that keep a
pre-alpha stack predictable: pin versions, grant only the
capabilities a package declares, and run the package tests before
you build on it.

## 1. Install Blood

```bash
asset=blood-0.0.28-linux-x86_64.tar.gz
curl -fsSL -o "$asset" "https://github.com/anomalyco/blood/releases/download/v0.0.28/$asset"
echo "6722f48ec0407017595c0539682077132385607710f1657e3766884a6483365b  $asset" | sha256sum --check --strict -
mkdir -p "$HOME/.local/opt/blood-0.0.28"
tar -xzf "$asset" -C "$HOME/.local/opt/blood-0.0.28" --strip-components=1
export PATH="$HOME/.local/opt/blood-0.0.28:$PATH"  # adjust if the tarball nests bin/
blood --version  # must print 0.0.28; stop if it does not
```

Confirm the version prints `0.0.28` or the exact version your chosen
package states in its guide. Bloodstack releases name the toolchain
they were built and tested against; a different toolchain is an
untested combination until the package tests pass on it.

## 2. Create a project

```bash
blood new hello && cd hello
blood test
blood run
```

A new project carries a `package.blood` manifest: name, version,
capabilities, and dependencies. Capabilities are how Blood keeps
authority explicit — a package can only use what it declares and
what you grant it.

## 3. Add a Bloodstack package

There is no registry/tag install today (no package has a release tag, so a short-name `blood pkg add …` or a pinned `@vX.Y.Z` command does not resolve). Vendor the package next to your project and add it as a path
dependency in `package.blood`, granting only the capabilities that
package declares:

```blood
Package {
    name: "hello"
    version: "0.1.0"
    caps: [.Stdio]
    deps: [
        Dep { name: "bloodstack_template", source: .Path { path: "../bloodstack-template" }, caps: [.Stdio] }
    ]
}
```

Each package guide lists the exact capabilities to grant. Granting
more than a package declares defeats the point of the declaration;
granting less fails closed, which is the safe direction.

## 4. Run the package tests

Before building on a package, run its own suite on your toolchain:

```bash
cd ../bloodstack-template
blood check .
blood test .
```

Library packages have no runnable root program — do not `blood run`
in a library clone; an example, where present, is its own workspace
member. Every Bloodstack package carries a `blood test` suite in its
repository, and a release without passing tests does not happen.
Green tests on your machine are the proof that the package and your
toolchain agree.

## 5. First render

Back in your project, render a page with layout inheritance and
autoescaping:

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

```bash
blood run
```

Output values are HTML-escaped by default; unescaped output is an
explicit `| raw` choice in the template, never the default. The
[template guide](guides/template.md) covers the full syntax.

## 6. Pick your next layer

| You need | Guide |
|---|---|
| Server-rendered pages | [Template guide](guides/template.md) |
| Sending email | [Mail guide](guides/mail.md) |
| Database access | [ORM guide](guides/orm.md) |
| Sign-in, sessions, CSRF | [Auth guide](guides/auth.md) |
| Background jobs | [Queue guide](guides/queue.md) |
| Localized UI | [i18n guide](guides/i18n.md) |
| Passwords, headers, rate limits | [Security package guide](guides/security.md) |

Then read the [security guide](security.md) before anything faces
real users, and the [benchmark guide](benchmarks.md) before quoting
any performance number.

## Habits that keep this stack predictable

1. **Pin versions.** Blood is pre-alpha with no backward-compatibility
   guarantee before 1.0. Pin the Blood toolchain and every package
   version, and upgrade deliberately, tests first.
2. **Grant declared capabilities only.** Each guide states its
   package's capability surface. Nothing reaches for more than it
   declares.
3. **Read the limits section.** Every guide ends with honest limits:
   what the package does not do yet, what is unaudited, and what your
   deployment still owns.
4. **Secrets stay out.** Credentials come from your deployment
   environment through declared capabilities — never from source
   code, repositories, or logs.

## License

MIT. See [LICENSE](../LICENSE). Back to the
[documentation index](README.md).

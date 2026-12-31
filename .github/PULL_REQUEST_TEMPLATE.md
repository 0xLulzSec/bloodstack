<!--
Thanks for contributing to Bloodstack. Keep the change focused, and
fill in every section below; "not applicable, because ..." is a valid
answer where a section truly does not apply. Standards:
CONTRIBUTING.md, SECURITY.md, docs/standards/.
-->

## What changed

<!-- Summary of the change and the files or packages it touches. -->

## Why

<!-- The problem this solves. Link the issue it closes, if any: Closes #NN -->

## Status honesty

<!-- Does this change any shipped / in-progress / planned / experimental
     label, roadmap item, or public claim? State the new label and the
     evidence behind it. A target is never presented as a result. -->

## Evidence

- Blood toolchain version tested (`blood --version`):
- Tests run, and their result:
- New behavior has a test / bug fix has a regression test: yes / no, because
- Benchmarks (only if performance is claimed): harness, hardware,
  methodology, and metrics lost as well as won:

## Standards checklist

- [ ] Documentation updated in this pull request (README, changelog,
      and any affected standard or roadmap entry).
- [ ] No silent substitution: every FFI bridge or external service is
      named, pinned to an exact version, and replaceable; no vendored
      binary without source and license.
- [ ] Capabilities declared and not exceeded (network, filesystem, FFI).
- [ ] Safe defaults preserved; any protection turned off is explicit
      and documented.
- [ ] Secrets kept out of code, tests, logs, and this description.
- [ ] Security impact considered; vulnerability fixes were coordinated
      privately per SECURITY.md, not disclosed here first.
- [ ] Audit status stated plainly wherever cryptography or TLS is
      touched; nothing unaudited is presented as audited.
- [ ] License: contribution is offered under MIT, and any third-party
      material keeps its license and attribution.

## Reviewer notes

<!-- Anything a reviewer should look at first, known limitations, and
     follow-up work deliberately left out of this change. -->

# Documentation Standard

Documentation is part of the shipped product. A package whose
quickstart does not work on the stated toolchain version is not
shipped, however good the code is.

## Every package README

In this order, adapted only where a section genuinely does not apply
(and then the omission is stated, not silent):

1. **Name and one-sentence purpose.** What it is, for whom.
2. **Status label.** Shipped, in progress, planned, or experimental,
   with the tested Blood toolchain version for anything shipped.
3. **Install.** Exact commands or manifest entries, with versions
   pinned. No unpinned "latest" in instructions meant to be copied.
4. **Quickstart.** The smallest end-to-end example that proves the
   package works, runnable as written on the stated toolchain.
5. **Usage.** The main API or workflow, with examples for the common
   cases rather than an exhaustive dump.
6. **Capabilities and dependencies.** Declared capabilities, every FFI
   bridge and external service named and pinned, and what data leaves
   the machine.
7. **Limitations, honestly.** What it does not do, what is
   experimental, audit status wherever cryptography or TLS is used,
   and known performance losses where benchmarks exist.
8. **Security.** A link to the security policy and the private
   reporting route. Never instructions to report vulnerabilities in
   public.
9. **Contributing and license.** Links to the contributing guide, the
   code of conduct, and the MIT license.

## Guides and reference

- HTTP services ship machine-readable API documentation (OpenAPI)
  generated from or checked against the implementation, so docs and
  behavior cannot drift apart silently.
- Every public function, type, and configuration option is documented
  with its purpose, inputs, outputs, errors, and defaults. A default
  that affects safety (escaping, CSRF, rate limiting, headers) is
  called out as a safety default.
- Examples are tested where the toolchain allows it, or run manually
  against the stated toolchain version before release. A broken
  example is a bug with the same priority as broken code.
- Error messages are documentation too: an error names what failed,
  where, and what to change. Documentation describes the errors a
  user is most likely to meet and how to fix each one.

## Honest claims

- Status words mean what the umbrella README defines: shipped is
  released, tested, and documented; planned is scoped and not
  started; experimental may change without notice.
- Performance, security, and footprint claims link to their evidence:
  benchmark harness and raw output, the named security test, the
  measurement command. No evidence, no claim — label it a target.
- Comparisons name the compared version, configuration, and date, and
  publish losses alongside wins.
- Dates and versions in documentation are exact. "Soon", "fast", and
  "secure" without a number, a date, or a test behind them do not
  ship.

## Style

- Plain language, short sentences, present tense. Write for a reader
  who is competent and busy, not for a reader who already knows the
  internals.
- Code blocks state the language and are copy-paste runnable, or are
  marked as fragments.
- Links are relative inside the repository, so they keep working in
  forks and offline copies. External links point at canonical sources
  and are checked when documentation changes.
- One term per concept across the ecosystem: capability, bridge,
  package, release, advisory. New terms are defined at first use.

## Keeping documentation true

- Documentation changes land in the same pull request as the behavior
  change they describe. A pull request that changes behavior without
  documentation is incomplete, and reviewers say so.
- Each release re-checks the quickstart against the toolchain version
  in its release notes, and the changelog records documentation fixes
  that change what users were told.
- When documentation and behavior disagree, that is a bug in one of
  them; file it, fix it, and note the correction in the changelog if
  users may have acted on the wrong text.

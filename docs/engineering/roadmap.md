# md2word engineering backlog

Inspected 9 September 2026. This is a prioritized record of findings and review work, not a feature schedule. The documentation revision does not repair conversion logic.

## Source preservation before overwrite

**Priority: high.** In `cli.main`, the source/target identity check is inside the branch that runs only when `--force` is absent. Supplying the input as the forced output therefore reaches the write path.

Acceptance: reject equal source/target identities before saving, with and without `--force`, including symlink and hard-link aliases. Preserve source bytes and test batch behavior. Update the CLI reference after the repair. Until then, always select a separate `.docx` output.

## Configuration consistency

**Priority: medium.** Reproduced with source 1.0.0 during this revision:

- `theme: classic` in YAML leaves the body font at Calibri because the initial default palette is already populated. Acceptance: an explicitly selected YAML theme supplies its defaults, while intentional font/colour overrides retain their precedence. Include reference-style cases.
- YAML `lang: de-DE` with CLI `--lang en-US` produces German smart quotes despite the CLI language setting. Acceptance: resolve the effective language once for parser typography and generated document text; test aliases and CLI precedence.

Also investigate abbreviated CLI options and invalid/unknown YAML diagnostics. These are follow-up review areas, not reproduced repairs. Avoid silently tightening the accepted input contract without documenting the change.

## Distribution readiness

Completed: commit `b8d2fff` adds the [MIT license text](../../LICENSE), matching the declared license. Remaining distribution work:

- Establish an explicit supported platform/Python matrix through fresh checks on target environments.
- Rebuild packages from the intended source revision and test installation/removal on a separate target.
- Complete signing/notarization and publish verified hashes only as part of an authorized release.
- Confirm an actual private security-reporting channel before advertising one.

Acceptance: each release statement links to dated evidence and distinguishes source, built package, installed package and public availability.

## Document compatibility and resource boundaries

Inspect representative output in Microsoft Word, including contents updates, native footnotes, equations and reference styles. Record application/font versions. Assess image resource limits and path/network boundaries before exposing conversion to untrusted uploads in a service. The current local CLI is not documented as a sandbox.

## Documentation maintenance

Keep both public languages aligned, retain old SPEC entry points, and rerun local link and example checks after changes. Date evidence rather than scattering timeless test counts. New features need working examples and an explicit limitation statement where coverage is partial.

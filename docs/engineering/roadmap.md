# md2word engineering backlog

Inspected 9 September 2026. This is a prioritized record of findings and review work, not a feature schedule.

## Completed for source version 1.0.1

- Source/target identity is rejected before overwrite handling, with and without `--force`, including symlink and hard-link aliases. Regression tests preserve the source bytes.
- A front-matter theme now supplies its palette while explicit YAML and CLI font/colour overrides retain precedence.
- Explicit CLI language now controls both parser typography and generated document strings; `lang` and `language` aliases are covered.
- Unique long-option abbreviations accepted by argparse now count as explicit CLI values during configuration merging.
- Existing non-separator footnotes are removed from reference-document content, and generic footnote package parts are upgraded before processing.
- Representative direct and reference-based outputs were inspected in Microsoft Word 16.112.3 after updating fields.
- GitHub private vulnerability reporting is enabled and linked from the security policy.

Regression coverage and public references were updated with the repairs. Invalid or unknown YAML diagnostics remain a possible usability improvement; avoid silently tightening the accepted input contract without documenting a future change.

## Distribution readiness

Completed: the [MIT license text](../../LICENSE) matches package metadata; all declared Python versions passed in Linux containers; the current macOS/Python suite passed; Word review and the private security channel are complete. Wheel, source archive, standalone bundle and macOS package were rebuilt and inspected. The exact wheel passed a clean install/conversion, and the package payload passed installation, execution and removal on an isolated APFS volume.

Remaining distribution work:

- Add native Windows and Intel macOS evidence when those targets are available.
- Exercise the macOS Installer engine and receipt removal on a separate administrator-authorized system; the isolated payload test cannot create a real receipt.
- Complete signing/notarization and publish verified hashes only as part of an authorized release.
- Select and verify an owned Python distribution name before PyPI publication. The normalized name [`md2word`](https://pypi.org/project/md2word/) belongs to a different project, so these artifacts must not be uploaded there.

Acceptance: each release statement links to dated evidence and distinguishes source, built package, installed package and public availability.

## Document compatibility and resource boundaries

Assess image resource limits and path/network boundaries before exposing conversion to untrusted uploads in a service. The current local CLI is not documented as a sandbox.

## Documentation maintenance

Keep both public languages aligned, retain old SPEC entry points, and rerun local link and example checks after changes. Date evidence rather than scattering timeless test counts. New features need working examples and an explicit limitation statement where coverage is partial.

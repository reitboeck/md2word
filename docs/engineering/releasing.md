# md2word release checklist

This is a procedure for a future authorized release. Completing documentation does not authorize uploading, signing, installing system-wide, committing or pushing.

## 1. Select the source

Record the branch and exact commit. Review pending changes and separate unrelated work. Keep the version in `pyproject.toml` and `md2word/__init__.py` consistent. Check that the distribution includes the [license text](../../LICENSE) and verify the intended support and reporting statements. Update both public status pages and source notes.

## 2. Validate

Run from the prepared environment:

```shell
python3 -m pytest
python3 scripts/check_documentation.py
python3 scripts/verify_examples.py
git diff --check
```

In a source archive without Git, omit only the last command. Record Python, OS, architecture and resolved dependency versions. Inspect output using the visual checklist in [testing](testing.md). A clean link check is not a content review.

## 3. Build and inspect the distribution

Use `python3 make_exe.py --clean` on each intended target platform. Run the program from outside the repository so imports cannot accidentally come from the source tree. For macOS, run `python3 make_pkg.py --rebuild` and retain payload-verification results. A source installation and a frozen package are distinct checks.

If distributing a Python wheel or source archive, build and install that exact artifact in a fresh environment and run a representative conversion. Do not infer package completeness from an editable install.

## 4. Test installation and signing

Use a separate target environment. Check paths, command discovery, version, conversion and removal. Apply the platform’s signing process with authorized credentials; validate both the installer and embedded executable as appropriate. Record notarization separately. No signing identity or notarization success is assumed by the current scripts or this document.

## 5. Publish and verify

Only publish when authorized. Record the actual remote release/tag, artifact names, architecture, size and cryptographic hashes. Download and verify the published artifacts before describing them as available. Do not turn a local `dist/` file into a download claim.

## Evidence record

For each release, retain source commit, date, environment, commands and results, known failures or skipped checks, visual-review notes, artifact hashes, signature status and publication location. Keep secrets and machine-specific private paths out of public evidence. Use the [platform matrix](../en/platforms.md) to expose remaining gaps.

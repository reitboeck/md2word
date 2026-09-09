# Build md2word from source

[English](../en/build-from-source.md) | [Deutsch](../de/build-from-source.md)


## Development environment

Work in the repository or extracted source archive. [Installation](installation.md) explains the virtual environment; then run:

```shell
python3 -m pip install -e ".[dev]"
python3 -m pytest
python3 scripts/check_documentation.py
python3 scripts/verify_examples.py
```

Also run `git diff --check` in a Git checkout. Use the Windows Python commands from the installation guide where applicable. Local documentation checks need neither Git nor additional CI.

## Standalone executable

```shell
python3 make_exe.py
```

The default is a directory at `dist/md2word/`. `--onefile` produces a single file that unpacks its runtime on every invocation. `--clean` removes previous build outputs; those outputs must not contain the only copy of important data. Builds are tied to the host platform and runtime. Produce Windows executables on Windows and Linux executables on Linux.

The script runs a smoke conversion and checks document components. This does not replace visual inspection or installation on an independent target system. Earlier README measurements of about 0.3 seconds for the directory build and 6.5 seconds for the single-file build came from a local Apple Silicon run; they are not current cross-platform performance guarantees.

## macOS installer

On macOS, `pkgbuild` and `pkgutil` must be available:

```shell
python3 make_pkg.py --rebuild
```

`--rebuild` regenerates the executable. Without it, an existing bundle can be reused. For this source version, the result is named `dist/md2word-1.0.1-macos-<arch>.pkg`. The script expands it again, checks the executable, relative command symlink and runtime data, then converts a test document with the extracted program.

| Path | Contents |
| --- | --- |
| `/usr/local/lib/md2word/` | Program and runtime data |
| `/usr/local/bin/md2word` | Symlink to `../lib/md2word/md2word` |

The package is architecture-specific. `--sign "Developer ID Installer: Name (TEAMID)"` passes an existing installer identity to `pkgbuild`; replace the placeholder. This option does not automatically sign every embedded executable or perform notarization. Signed public distribution remains a separate, outstanding release step.

## Manually remove a macOS package

Only for the installation described above, after checking the paths:

```shell
sudo rm -rf /usr/local/lib/md2word
sudo rm /usr/local/bin/md2word
sudo pkgutil --forget de.indianerbande.md2word
```

This removes the bundle, symlink and package receipt. Other installation methods have different ownership. These commands are instructions, not part of building or checking documentation.

## Before distribution

Follow the [release checklist](../engineering/releasing.md), recording architecture, Python version, source commit, signing, installation tests and document checks separately. A package in a development output folder does not establish a published release.


---

[Documentation index](README.md)

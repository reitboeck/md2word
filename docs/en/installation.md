# Install md2word

[English](../en/installation.md) | [Deutsch](../de/installation.md)


md2word is a terminal application. Conversion requires neither Microsoft Word nor Pandoc. Use Word or a compatible application to inspect and edit the result.

## Install from the repository

Package metadata requires Python 3.9 or newer. The current local check uses Python 3.14.6 on macOS; see the [platform matrix](platforms.md) for the evidence boundaries.

Clone the repository or extract its GitHub source archive and open a terminal in the project folder. The Python steps also work without Git in an extracted source archive.

```shell
git clone https://github.com/indianerbande/md2word.git
cd md2word
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install .
md2word --version
md2word examples/quickstart/report-en.md --theme classic --output-dir build/examples
```

On Windows, use `python` instead of `python3` and activate the environment with `.venv\Scripts\Activate.ps1` in PowerShell. If corporate policy prevents activation, call the environment directly:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install .
.venv\Scripts\python.exe -m md2word examples/quickstart/report-en.md --theme classic --output-dir build/examples
```

The result is `build/examples/report-en.docx`. For a repeat run, choose another target or deliberately add `--force`.

## Alternatives

With pipx already installed, `pipx install .` exposes the command through its own environment. To run directly from source, install `python3 -m pip install -r requirements.txt`, then invoke `python3 -m md2word file.md` from the project folder. For development, follow [building from source](build-from-source.md).

## Standalone program and macOS package

A PyInstaller bundle includes the Python runtime, so the target machine needs no separate Python installation. A macOS `.pkg` installs the bundle to `/usr/local/lib/md2word/` and the command symlink to `/usr/local/bin/md2word`.

A freshly verified but unsigned ARM64 package exists in the local development output. This is not a promise of a published download. Check that a received package has the appropriate architecture, provenance and signature for its destination. See [building](build-from-source.md) and [project status](project-status.md) for packaging and outstanding delivery checks. This guide does not change Gatekeeper or corporate policies.

## Optional SVG support

```shell
python3 -m pip install ".[svg]"
```

This extra uses CairoSVG and needs its native Cairo dependency. System installation is platform-specific. Without the extra, SVG images are omitted with a note. With it, SVG is converted to PNG before embedding; it is not a native output format of this converter.

## Update and remove

After selecting a new source revision, run `python3 -m pip install .` again in the same environment. For pipx, use `pipx reinstall md2word` if its recorded source is still correct. Check `md2word --version` and convert a representative document afterwards.

Remove a Python installation with `python3 -m pip uninstall md2word` in its environment, or a pipx installation with `pipx uninstall md2word`. A macOS package owns the two system paths above and is not removed by uninstalling the Python package. See [building from source](build-from-source.md) for its exact manual removal procedure.


---

[Documentation index](README.md)

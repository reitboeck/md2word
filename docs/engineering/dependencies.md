# md2word dependencies and updates

The dependency declarations in [pyproject.toml](../../pyproject.toml) are authoritative for package installation. [requirements.txt](../../requirements.txt) supports direct source use and must remain consistent. Versions are lower bounds, not a locked environment; two fresh installations can resolve different dependency versions.

| Dependency | Role |
| --- | --- |
| markdown-it-py, mdit-py-plugins, linkify-it-py | Markdown parsing and extensions |
| python-docx | Word document object model and base template |
| lxml | HTML/XML trees and OOXML manipulation |
| Pygments | Lexer and syntax colours |
| PyYAML | Safe loading of front matter |
| requests | Remote image fetching |
| Pillow | Image metadata fallback |
| latex2mathml | LaTeX to MathML translation |
| CairoSVG, optional `svg` extra | SVG rasterization; requires native Cairo |
| pytest, `dev` extra | Automated tests |
| PyInstaller, `dev`/`build` extras | Standalone packaging |
| build and Twine, `release` extra | wheel/source builds and metadata checks |

The new documentation checker uses installed markdown-it-py and Python’s standard library. Example verification reuses project conversion and validation helpers. LibreOffice/Poppler are external visual-review tools, not dependencies of md2word conversion.

## Review an update

Record the reason, current and proposed versions, upstream compatibility notes and affected features. Install into an isolated environment, run the suite and example checks, and inspect changed output if parsing, formulas, styles or images are affected. Runtime changes that touch collected data or imports also need a fresh standalone build and its smoke test.

Record exact Python and resolved package versions with `python3 --version` and `python3 -m pip freeze` in the release evidence. Avoid publishing machine-specific private paths from an editable-install line. Review dependency licensing when assembling a distributable bundle; this file does not certify the license inventory or absence of vulnerabilities.

## Packaging data

`md2word.spec` collects python-docx templates, the `docx/parts` path placeholder, latex2mathml’s `unimathsymbols.txt`, and dynamically selected Pygments modules. Removing apparently unused data can break frozen executables while source tests remain green. `make_pkg.py` adds payload and command-symlink checks.

No dependency-update automation or CI is introduced by this documentation revision.

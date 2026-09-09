# md2word testing and evidence

## Current checkpoint

Release-readiness checkpoint: 9 September 2026. Source version: 1.0.1; this evidence accompanies the release-readiness commit.

| Check | Environment and result | What it establishes |
| --- | --- | --- |
| `python3 -m pytest` | macOS ARM64, Python 3.14.6; 276 passed in seven test files | current automated regression suite |
| Linux Python matrix | official `python:3.9-slim` through `python:3.14-slim` containers on an ARM64 Docker host; 276 passed per version | declared Python versions execute the complete source suite under Linux |
| `python3 scripts/check_documentation.py` | local documentation pass | local links/anchors, language counterparts and CLI/YAML key coverage |
| `python3 scripts/verify_examples.py` | local example pass | every declared example converts, package invariants hold and selected features exist |
| Report previews | LibreOfficeDev 26.8.0.0.alpha0; German and English reports, one page each, both inspected | representative visual output in that renderer |
| Microsoft Word | Word 16.112.3 on macOS; direct and reference-based review documents, every page inspected after updating fields | native rendering of title page, contents, page fields, table, OMML equation, footnote and reference styles |
| Wheel and source archive | `python -m build`; `twine check` passed; exact final wheel installed in a fresh Python 3.14.6 environment outside the repository and converted the English report | Python artifact metadata, contents, clean installation and representative execution |
| Standalone executable | macOS 26.6.2 ARM64, Python 3.14.6, PyInstaller 6.21.0; fresh directory build and built-in smoke conversion passed | host-specific bundle works directly from its build output |
| macOS installer payload | fresh 22,192,980-byte ARM64 `.pkg`; expanded package checks passed; payload copied to an isolated APFS volume, version and conversion passed, then paths were removed and absence verified | packaged files, relative command link, runtime data, execution and payload removal |
| Installer engine | `installer` correctly requested root authorization; no administrator password was supplied | actual Installer receipt creation and system removal were not exercised |
| Signing and notarization | zero valid code-signing identities; package unsigned, embedded executable ad-hoc signed; `notarytool` 1.1.2 present but no submission attempted | public macOS trust chain remains blocked on authorized Apple credentials |
| Dependency audit | `pip-audit` 2.10.1 against `requirements.txt`; no known vulnerabilities found | current public advisory data for the resolved runtime requirements |
| Windows / Intel Mac | not exercised in this revision | no current native platform evidence |

Counts are dated observations and should be updated with the evidence, not treated as a required number of tests. The Linux matrix does not prove Windows behavior, Intel macOS packaging or identical document pagination.

## Automated suite

```shell
python3 -m pytest
```

| File | Main coverage |
| --- | --- |
| `tests/test_blocks.py` | headings, lists, quotes, tables and code |
| `tests/test_inline.py` | formatting, links, images, raw HTML and footnotes |
| `tests/test_document.py` | metadata, document frame, styles and reference documents |
| `tests/test_edge_cases.py` | malformed/empty input, deep nesting and unusual text |
| `tests/test_i18n.py` | document language and generated text |
| `tests/test_math.py` | supported OMML constructs and fallback behavior |
| `tests/test_cli.py` | paths, batches, exit behavior and argument handling |

`validate_package` in `tests/conftest.py` checks XML well-formedness, content types, relationships, style references, numbering, bookmarks, footnotes and field pairing. Many document tests invoke it via `assert_valid`; other tests make narrower assertions. This is a selected invariant validator, not a full OOXML schema validator or a Word rendering engine.

## Documentation checks

```shell
python3 scripts/check_documentation.py
python3 scripts/verify_examples.py
```

The checker walks project Markdown without requiring Git, parses actual Markdown links outside code examples, validates local targets and heading fragments, and checks reciprocal links between English/German counterparts. CLI option spellings and accepted front-matter keys must appear in their references. Runtime dependency names must agree between `pyproject.toml` and `requirements.txt`. The check does not fetch external websites or determine translation quality. Negative checks during this revision deliberately broke a file link, heading target, reciprocal language link, CLI option entry, YAML key entry and runtime dependency entry; each failed as expected. Removing the required image from a disposable example edit also made example verification fail. All temporary edits were restored.

Example verification writes into a temporary directory by default. Use `--output-dir build/examples` to keep generated documents. It invokes the project CLI, checks package invariants, and verifies expected tables, equations, footnotes and images where declared. Existing output files are rejected; choose an empty directory. Generated Word files are ignored by Git, while Markdown sources and reviewed PNG previews are maintained.

## Visual review

Generate the two report examples with `--theme classic`; the example verifier uses that setting. Render each document with LibreOffice or open it in Word and inspect every page at readable scale. For a native Word release check, record the exact Word version and fonts.

Check heading hierarchy, wrapping, table widths and header rows, equation glyphs and alignment, footnote anchor/body pairing, page-number fields, clipped images and unexpected blank pages. Update fields before judging contents or pagination. Do not manually beautify an output and then present it as an unmodified converter result.

The tracked preview images are the first pages of the generated report sources. Their provenance and regeneration commands are in [assets](../assets/README.md). Visual evidence does not generalize to every possible Markdown document.

## Changes and regression scope

For a behavior repair, reproduce the failure first and add a focused regression test. For documentation-only changes, run documentation and example checks; run the existing suite when claims depend on current behavior. For rendering changes, inspect affected outputs. For packaging changes, rebuild and test the extracted program as well as source execution.

Before completing work, review the full diff and run `git diff --check` in a checkout. Do not add hosted CI or publish artifacts as a side effect of these local procedures.

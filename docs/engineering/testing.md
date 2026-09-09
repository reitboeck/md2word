# md2word testing and evidence

## Current checkpoint

Documentation revision: 9 September 2026. Implementation baseline: `4ce2ee9`, version 1.0.0. The conversion implementation is unchanged by this revision.

| Check | Environment and result | What it establishes |
| --- | --- | --- |
| `python3 -m pytest` | macOS, Python 3.14.6; 263 passed in seven test files | current automated regression suite |
| `python3 scripts/check_documentation.py` | local documentation pass | local links/anchors, language counterparts and CLI/YAML key coverage |
| `python3 scripts/verify_examples.py` | local example pass | every declared example converts, package invariants hold and selected features exist |
| Report previews | LibreOfficeDev 26.8.0.0.alpha0; German and English reports, one page each, both inspected | representative visual output in that renderer |
| Microsoft Word | not rerun for this revision | no fresh native Word compatibility claim |
| Standalone executable / installer | local artifacts exist; no fresh build/install during documentation work | existence only |
| Windows / Linux / Intel Mac | not exercised in this revision | no new native platform evidence |

Historical Python 3.9.6 and packaging observations in the previous README are not fresh checks. Counts are dated observations and should be updated with the evidence, not treated as a required number of tests.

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

The checker walks project Markdown without requiring Git, parses actual Markdown links outside code examples, validates local targets and heading fragments, and checks reciprocal links between English/German counterparts. CLI option spellings and accepted front-matter keys must appear in their references. The check does not fetch external websites or determine translation quality. Negative checks during this revision deliberately broke a file link, heading target, reciprocal language link, CLI option entry and YAML key entry; each failed as expected. Removing the required image from a disposable example edit also made example verification fail. All temporary edits were restored.

Example verification writes into a temporary directory by default. Use `--output-dir build/examples` to keep generated documents. It invokes the project CLI, checks package invariants, and verifies expected tables, equations, footnotes and images where declared. Existing output files are rejected; choose an empty directory. Generated Word files are ignored by Git, while Markdown sources and reviewed PNG previews are maintained.

## Visual review

Generate the two report examples with `--theme classic`; the example verifier uses that setting. Render each document with LibreOffice or open it in Word and inspect every page at readable scale. For a native Word release check, record the exact Word version and fonts.

Check heading hierarchy, wrapping, table widths and header rows, equation glyphs and alignment, footnote anchor/body pairing, page-number fields, clipped images and unexpected blank pages. Update fields before judging contents or pagination. Do not manually beautify an output and then present it as an unmodified converter result.

The tracked preview images are the first pages of the generated report sources. Their provenance and regeneration commands are in [assets](../assets/README.md). Visual evidence does not generalize to every possible Markdown document.

## Changes and regression scope

For a behavior repair, reproduce the failure first and add a focused regression test. For documentation-only changes, run documentation and example checks; run the existing suite when claims depend on current behavior. For rendering changes, inspect affected outputs. For packaging changes, rebuild and test the extracted program as well as source execution.

Before completing work, review the full diff and run `git diff --check` in a checkout. Do not add hosted CI or publish artifacts as a side effect of these local procedures.

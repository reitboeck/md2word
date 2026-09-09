# md2word project status

[English](../en/project-status.md) | [Deutsch](../de/project-status.md)


**Source version 1.0.0, documentation dated 9 September 2026.** md2word is an implemented Markdown-to-Word converter with a local test suite and build tools. Its version number does not establish a published package download or validation on every target system.

## Implemented capabilities

Markdown paragraphs, headings, lists, tables, links, images, quotes, code, footnotes and formulas are converted to editable OOXML. Styles, reference documents, front matter, title pages, contents, page numbers and batch conversion are also available. See the [user guide](user-guide.md) for details and boundaries.

## Current evidence

The local suite on macOS with Python 3.14.6 has 263 passing tests in seven test files. This is a dated count, not a permanent target. Documentation and example checks, including the limits of visual inspection, are recorded in [testing](../engineering/testing.md).

Commit `4ce2ee9` adds the macOS installer; `b8d2fff` adds the [MIT license text](../../LICENSE). Local build output includes an ARM64 package of about 21 MB. Its existence does not establish a fresh package check or publication. Remote release and upload state were not queried for this documentation pass.

## Known boundaries

- Front-matter themes and CLI language precedence have the deviations described in [configuration](configuration.md).
- A target used with `--force` must differ from the source; the existing protection does not reliably cover that case.
- Endnotes mode produces collected text notes, not native Word endnotes.
- Valid package structure does not establish full OOXML schema conformance or identical rendering in every text application.


The [engineering backlog](../engineering/roadmap.md) records findings and acceptance criteria. It is not a schedule or a promise of additional features.


---

[Documentation index](README.md)

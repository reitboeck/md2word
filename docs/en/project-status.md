# md2word project status

[English](../en/project-status.md) | [Deutsch](../de/project-status.md)


**Source version 1.0.1, checked 9 September 2026.** md2word is an implemented Markdown-to-Word converter with a local test suite and build tools. Its version number does not establish a published package download or validation on every target system.

## Implemented capabilities

Markdown paragraphs, headings, lists, tables, links, images, quotes, code, footnotes and formulas are converted to editable OOXML. Styles, reference documents, front matter, title pages, contents, page numbers and batch conversion are also available. See the [user guide](user-guide.md) for details and boundaries.

## Current evidence

The complete suite has 276 passing tests on macOS with Python 3.14.6 and in Linux containers with Python 3.9 through 3.14. Microsoft Word 16.112.3 opened and rendered representative output, including updated contents, fields, a table, an equation, a native footnote and reused reference styles. This is dated evidence, not a permanent test-count target or a claim about every platform. Documentation and example checks are recorded in [testing](../engineering/testing.md).

Commit `4ce2ee9` added the macOS installer; `b8d2fff` added the [MIT license text](../../LICENSE). Version 1.0.1 wheel, source archive, standalone ARM64 bundle and macOS package were freshly built and checked. The package payload ran on an isolated APFS target and was removed again; the Installer engine was blocked by its expected administrator-password requirement. GitHub private vulnerability reporting is enabled. No public release or tag existed when checked. Detailed build, installation and signing evidence is tracked separately in [testing](../engineering/testing.md).

## Known boundaries

- Endnotes mode produces collected text notes, not native Word endnotes.
- Valid package structure does not establish full OOXML schema conformance or identical rendering in every text application.
- Windows and Intel macOS have no current native test evidence.
- The PyPI distribution name `md2word` is owned by a different project; publishing there requires a distinct owned distribution name.


The [engineering backlog](../engineering/roadmap.md) records findings and acceptance criteria. It is not a schedule or a promise of additional features.


---

[Documentation index](README.md)

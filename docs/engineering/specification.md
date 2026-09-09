# md2word behavior specification

Scope: source version 1.0.1, inspected 9 September 2026. This document describes the implemented contract and its boundaries. The [architecture](architecture.md) explains how the contract is implemented.

## Product boundary

md2word is a local command-line converter from UTF-8 Markdown to `.docx`. It is not a document editor, a browser renderer, a general LaTeX compiler or a chapter-merging tool. Word and Pandoc are not conversion dependencies. Network access is possible when sources reference remote images.

## Input and output

`convert_file` reads with `utf-8-sig`, accepting a BOM, and sets the image base directory from the source location. Standard input uses the working directory. The CLI expands supported glob patterns and processes inputs in sequence. Each source produces an independent output; duplicate basenames are not disambiguated automatically.

The CLI skips existing outputs unless `--force` is supplied. Before that decision it rejects an output that identifies the source, including normalized paths, symlinks and hard links. The lower-level Python functions save directly and do not implement CLI overwrite protection.

Exit codes are `0` for completed processing, `1` when any input fails or is skipped, and `2` for argument errors or no input. Renderer warnings do not necessarily change the exit code. See [CLI reference](../en/cli-reference.md).

## Markdown and document structure

The parser uses markdown-it-py with tables, strikethrough, linkification, typographic replacements, footnotes, definition lists, task lists and dollar-delimited math enabled. Raw HTML is parsed into the intermediate tree; supported structures are rendered, not laid out as an arbitrary web page. `--strip-html` suppresses raw HTML tokens.

Headings map to Word heading styles. Lists use Word numbering definitions up to nine levels. Tables use repeated header rows. Code blocks preserve whitespace and optionally use Pygments. Internal links rely on generated heading bookmarks. Native footnotes use a separate OOXML part. Endnotes mode appends text notes; it does not create a native endnotes part.

Math is converted from LaTeX to MathML and then OMML. Supported constructs become editable equations. A failed conversion can retain formatted source with a warning. Parsing or translation success does not prove mathematical equivalence for every expression.

## Configuration contract

The public CLI is defined by `build_parser` in `md2word/cli.py`. YAML accepts only `_META_KEYS` and `_OPTION_KEYS` in `converter.py`; Python `Config` contains additional fields. Aliases and defaults are listed in [configuration](../en/configuration.md). Unknown keys and invalid coercions do not currently produce user-facing diagnostics.

The merge is explicit CLI values over accepted YAML values over defaults. A YAML theme applies its palette before explicit YAML font or colour fields; explicit CLI settings retain final precedence. Parser typography uses the same effective language rule as the generated document. Full CLI option names remain the clearest interface for scripts; unique argparse abbreviations are recognized as explicit for precedence.

A reference document contributes styles and final section properties after body removal. Existing body content and non-separator footnote definitions are discarded. Existing styles are not overwritten by ordinary font settings. Explicit CLI page/margin settings can still change layout. A margin override sets the complete margin group, using configuration values for unspecified sides. Other package data can remain; the reference path is not a privacy scrub.

## Images and external resources

Images can come from local paths, `file://` paths, data URIs and remote sources. Relative paths are resolved as described above; they are not confined to the source directory. Remote fetching defaults to enabled, with a request timeout of 10 seconds. There is no documented byte-size quota, destination allowlist or sandbox. `--no-remote-images` disables the top-level remote-image path, but does not constitute general resource isolation, especially for optional SVG processing.

SVG is converted through optional CairoSVG. A missing or unusable image may be omitted with a warning. Fonts are referenced by name, not embedded.

## Validation and compatibility

Package checks verify selected OPC/OOXML invariants; they do not run the complete OOXML schema or Microsoft Word. Contents and page fields need evaluation by a viewing application. Rendering can vary with fonts and application versions. The [platform matrix](../en/platforms.md) distinguishes declared portability, local evidence and untested targets.

## Change acceptance

A contract change needs a focused regression case, matching public language updates, and relevant checks from [testing](testing.md). An output-layout change also needs visual review. Deferred work belongs in the [backlog](roadmap.md), with a reproducible trigger and an acceptance condition.

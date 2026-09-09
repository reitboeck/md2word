# md2word troubleshooting

[English](../en/troubleshooting.md) | [Deutsch](../de/troubleshooting.md)


Start with `md2word --version` and repeat a failing command with `--verbose`. Record the command, Python version, operating system and a minimal, sanitized Markdown example.

## The output already exists

Existing files are skipped and the overall exit code is `1`. Choose a new name or deliberately use `--force`. Batch conversion does not merge files; equal basenames need separate targets. Never use the source file as a forced output target.

## The table of contents has no page numbers

The contents are a Word field that the viewing application must evaluate. In Word, use the contents context menu to update the entire table, then save. Pagination depends on available fonts and the text application. Structural validity does not guarantee identical pagination everywhere.

## Fonts or layout differ

First check whether the viewing machine has the selected fonts. md2word names fonts in styles but does not embed font files. Existing styles retain their definitions with `--reference-doc`. Select a theme on the CLI, for example `--theme classic`; see [configuration](configuration.md) for the known front-matter deviation.

## An image is missing

Relative image paths resolve against the Markdown file’s directory, or the working directory for standard input. Check existence, readability and format. Remote images need network access and are deliberately skipped with `--no-remote-images`. SVG requires the optional extra. Read stderr notes: a missing image can produce a warning while the overall conversion returns `0`.

## A formula remains text

Use `$x^2$` or a separate `$$` block. Inline delimiters must touch their content without surrounding spaces. `--math text` deliberately disables OMML. Unsupported constructs can fall back to text. Reduce a problem to a short formula and inspect notes. Successful translation does not replace checking the mathematical meaning of complex equations.

## Language or YAML settings do not apply

The YAML block must be at the start of the file. Use only [accepted keys](configuration.md), real YAML booleans and complete CLI option names. Unknown keys do not produce warnings. Avoid different language values in the CLI and front matter.

## Word reports a damaged document

Keep both source and output. Repeat without the reference document, then with the smallest possible content. For development, the helper in `tests/conftest.py` inspects package structure; see [testing](../engineering/testing.md). Do not share confidential templates or documents in public bug reports.

## A standalone program will not start

Check the bundle’s operating system and architecture. Run it in a terminal so errors remain visible. A macOS CLI bundle is not a windowed application. For missing runtime data, rebuild with the supplied scripts and inspect their smoke-test output. Check [platform boundaries](platforms.md) before assuming a general installation failure.


---

[Documentation index](README.md)

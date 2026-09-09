# md2word user guide

[English](../en/user-guide.md) | [Deutsch](../de/user-guide.md)

This guide takes a Markdown source to an editable Word document. Start with [installation](installation.md). Commands assume the installed `md2word` command; from the source directory, `python3 -m md2word` is an alternative.

[What it converts](#what-it-converts) · [Usage](#usage) · [Formulas](#formulas) · [Limitations](#limitations) · [Templates and boundaries](#templates-and-boundaries) · [Next steps](#next-steps)

## What it converts

| Markdown | Result in the Word document |
|:---------|:----------------------------|
| `#` through `######` | *Heading 1–6* styles, each with a bookmark for cross-references |
| `**bold**`, `*italic*`, `~~strikethrough~~` | Character formatting |
| `` `code` `` | *Verbatim Char* style with a monospace font and shading |
| ` ```python ` | Code block with syntax highlighting (Pygments), border and background |
| `- item` / `1. item` | Real Word lists, a fresh numbering sequence per list, up to 9 levels |
| `- [x] task` | Task list rendered with ☒/☐ |
| `> quote` | Quote style with a coloured bar, indented further when nested |
| `\| table \|` | Word table with a repeating header row, column alignment and fitted column widths |
| `[text](url)` | External hyperlink |
| `[text](#section)` | Internal link to the heading |
| `![image](file.png)` | Embedded image, scaled to the text width |
| `text[^1]` | A **real Word footnote** at the bottom of the page (not just superscript text) |
| `Term\n: Definition` | Definition list |
| `---` | Horizontal rule |
| `$a^2$`, `$$…$$` | **Real Word equations** (OMML), inline and as centred display blocks |
| `<b>HTML</b>` | Raw HTML is carried through (disable with `--strip-html`) |
| `<!-- pagebreak -->` | Hard page break |

On top of that: title page, table of contents, numbered headings, headers and
footers with page numbers, four themes, free choice of fonts and colours, paper
sizes from A5 to Legal, batch conversion, and document properties taken from the
front matter.

## Usage

### The simplest case

```bash
md2word report.md
```

Writes `report.docx` next to the source file. An existing target file is **not**
overwritten — that takes `--force`.

### Choosing an output file or directory

```bash
md2word report.md -o ~/Desktop/Quarterly-Report.docx
```

```bash
md2word report.md --output-dir build
```

### Several files at once

```bash
md2word chapters/*.md --output-dir build --force
```

### Reading from a pipe

```bash
cat notes.md | md2word - -o notes.docx
```

### A fully equipped document

```bash
md2word manual.md --title-page --toc --number-headings --page-numbers --break-on-h1 --theme modern
```

That yields: a title page built from the metadata, a table of contents on its own
page, numbered headings (1., 1.1, 1.1.1), page numbers in the footer, and a page
break before every top-level chapter.

> **A note on the table of contents:** Word only evaluates field codes when the
> document is opened. md2word sets the flag that asks it to, so Word will offer
> to update the fields on first open — answer *Yes*. You can also do it any time
> later: right-click the table of contents → *Update Field* (or `Ctrl`/`Cmd` + `A`,
> then `F9`).

### Applying your own corporate design

The most elegant route is a reference document: an empty `.docx` in which the
*Normal*, *Heading 1–6*, *Quote* and similar styles already look the way you
want them.

```bash
md2word report.md --reference-doc template.docx
```

md2word adopts every style it finds there, along with the page layout, and only
adds what is missing (the code-block style, for instance). The template's
content is discarded. The style IDs follow Pandoc reference-document conventions. An existing template can be a starting point; check its concrete styles and page layout in the output.

### Setting the appearance from the command line

```bash
md2word text.md --body-font "Georgia" --heading-font "Helvetica Neue" --font-size 11.5 --line-spacing 1.3 --accent 8C1D40
```

```bash
md2word text.md --page-size a5 --margin 15 --pygments-style dracula
```

List the available syntax colour schemes:

```bash
md2word --list-pygments-styles
```

## Formulas

Markdown has no notation of its own for mathematics, so md2word supports LaTeX expressions between dollar signs.

```markdown
Inline: $E = mc^2$ in the middle of a sentence.

$$
\sum_{i=1}^{n} i = \frac{n(n+1)}{2}
$$
```

Inline formulas become an equation inside the paragraph, `$$…$$` a centred one
on its own line. Both are **real Word equations** — click one and the equation
editor opens.

**Only what stands between the delimiters is read as LaTeX.** A `\frac{a}{b}`
in running text without dollar signs stays literal text; this is a notation for
formulas, not LaTeX support for the whole document.

**A dollar sign is not a delimiter unless it hugs its content.** The opening
`$` must be followed directly by the formula and the closing one preceded
directly by it. This keeps the following currency examples as text:

| Input | Result |
|:------|:-------|
| `$E = mc^2$` | equation |
| `$x$` | equation |
| `It costs $100 and the rest $50.` | plain text — no space-crossing match |
| `Price $19.99` | plain text |
| `\$100` | plain text, escaped |
| `$ x $` | plain text — the delimiters do not hug |

Write `\$` whenever a literal dollar sign might be mistaken for a delimiter.

**Not every formula can be translated.** The converter covers fractions, roots,
sub- and superscripts, sums and integrals with limits, delimiters, accents,
limits, matrices, function names and Greek letters. Anything beyond that — own
macros, `\begin{align}` with alignment points, chemistry packages — stays
readable as formatted text, and md2word names the formula in a note:

```
Note: formula kept as text - LaTeX did not parse: \myMacro{x}
```

`--math text` turns equations off entirely and renders every formula that way.

## Limitations

- **Formulas** become real Word equations, editable in the equation editor. The
  translator covers the common ground — fractions, roots, sub- and
  superscripts, sums and integrals with limits, delimiters, accents, matrices,
  function names and Greek letters. Exotic LaTeX (custom macros, `\begin{align}`
  with alignment points, chemistry packages) is not understood; such a formula
  stays readable as formatted text and md2word says which one it was. Use
  `--math text` to switch equations off entirely.
- **SVG** is converted to PNG by md2word through optional `cairosvg`. Without this extra, the converter omits the image.
- **Nested quotes** are rendered through increasing indentation, because Word
  has no real notion of nested block quotes.
- **Very wide tables** get squeezed into the text area. Beyond roughly ten
  columns, consider `--landscape` or a smaller `--font-size`.
- **Lists** support up to nine levels — that is Word's own limit. Deeper nesting
  collapses onto level nine.
- Word only refreshes the **table of contents and page numbers** when the
  document is opened or on request; that is by design, not a malfunction.

## Templates and boundaries

Existing styles in the reference document retain their definitions. Explicit CLI paper-size and margin options can still change its page layout. A margin override resets the whole margin group: unspecified sides take configuration values. Prefer the template’s own layout when fidelity matters. Using a reference document does not scrub confidential metadata or existing headers and footers.

`--footnotes endnotes` creates a collected notes section with text references, not native Word endnotes. `--strip-html` removes raw HTML tokens; it is neither a CSS renderer nor a security sandbox.

Select themes with `--theme` for consistent fonts. Avoid conflicting front-matter and CLI language settings. See the [configuration reference](configuration.md).

## Next steps

- [Options and exit codes](cli-reference.md)
- [Front matter and precedence](configuration.md)
- [Runnable examples](../../examples/README.md)
- [Troubleshooting](troubleshooting.md)

---

[Documentation index](README.md)

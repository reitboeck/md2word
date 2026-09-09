# md2word CLI reference

[English](../en/cli-reference.md) | [Deutsch](../de/cli-reference.md)

[Command options](#command-options) · [File names and exit codes](#file-names-and-exit-codes)

## Command options

### Input and output

| Option | Meaning |
|:-------|:--------|
| `FILE …` | One or more Markdown files; `-` reads from standard input |
| `-o`, `--output PATH` | Target file (only with exactly one input file) |
| `-d`, `--output-dir DIR` | Target directory for all output, created if needed |
| `-f`, `--force` | Overwrite existing target files |
| `-q`, `--quiet` | Suppress status messages |
| `-v`, `--verbose` | Verbose output including full tracebacks |
| `-h`, `--help` | Show help |
| `--version` | Print the version |

### Page layout

| Option | Default | Meaning |
|:-------|:--------|:--------|
| `--page-size {a3,a4,a5,letter,legal}` | `a4` | Paper size |
| `--landscape` | off | Landscape orientation |
| `--margin MM` | 25 | All four page margins |
| `--margin-top`, `--margin-bottom`, `--margin-left`, `--margin-right` (`MM`) | 25 | A single margin; beats `--margin` |

### Typography

| Option | Default | Meaning |
|:-------|:--------|:--------|
| `--theme {default,classic,modern,mono}` | `default` | Colour and font scheme |
| `--body-font NAME` | from the theme | Body text font |
| `--heading-font NAME` | from the theme | Heading font |
| `--code-font NAME` | from the theme | Font for source code |
| `--font-size PT` | 11 | Base font size |
| `--code-font-size PT` | 9.5 | Font size inside code |
| `--line-spacing FACTOR` | 1.15 | Line spacing |
| `--accent HEX` | from the theme | Accent colour for rules and quote bars |
| `--link-color HEX` | from the theme | Hyperlink colour |
| `--code-bg HEX` | from the theme | Background of code blocks |

The four themes: `default` (Calibri, blue), `classic` (Times New Roman, black),
`modern` (Segoe UI, strong blue), `mono` (Arial, greyscale).

### Document structure

Switches default to off; header and footer text default to empty. `--toc-depth` also limits the automatically numbered heading levels.

| Option | Meaning |
|:-------|:--------|
| `--toc` | Prepend a table of contents on its own page |
| `--toc-depth N` | Heading levels to include (default 3) |
| `--toc-title TEXT` | Heading above the table of contents (default follows `--lang`) |
| `--title-page` | Build a title page from title, subtitle, author and date |
| `--number-headings` | Number headings automatically (1., 1.1, 1.1.1) |
| `--page-numbers` | Page numbers as "page / total" in the footer |
| `--header-text TEXT` | Header text |
| `--footer-text TEXT` | Footer text |
| `--break-on-h1` | Page break before every level-1 heading |

### Content

| Option | Default | Meaning |
|:-------|:--------|:--------|
| `--no-highlight` | off | Turn off syntax highlighting |
| `--pygments-style NAME` | `friendly` | Colour scheme for source code |
| `--list-pygments-styles` | – | List the available colour schemes |
| `--no-remote-images` | off | Do not fetch images from `http(s)` addresses |
| `--max-image-width MM` | text width | Upper bound for image widths |
| `--captions {title,alt,none}` | `title` | What image captions are made from |
| `--footnotes {footnotes,endnotes}` | `footnotes` | Real footnotes, or notes collected at the end |
| `--math {omml,text}` | `omml` | Formulas as real Word equations, or as formatted text |
| `--strip-html` | off | Ignore raw HTML instead of carrying it through |
| `--lang CODE` | `en-US` | Document language; drives quotation marks and built-in headings |

On `--captions`: by default only the quoted title becomes a caption, so
`![alt](image.png "Figure 1")` → *Figure 1*. With `alt` the alternative text is
used as a fallback caption; with `none` there are no captions at all.

`--lang` does two things. It picks the quotation marks the typographer
inserts — `de` and related languages get „German“ ones, `fr` French « ones with
a narrow space », `es`, `it`, `ru` and others «guillemets without the space»,
everything else “English” ones. Non-breaking spaces in the source are preserved
either way.

It also selects the language of the handful of strings md2word writes *into* the
document: the table-of-contents heading, the endnotes heading, and the
placeholder shown for an image that could not be loaded. English, German,
French, Spanish and Italian are translated; any other language falls back to
English. Adding one is a single dictionary entry in `md2word/i18n.py`.

```bash
md2word bericht.md --lang de-DE    # „Inhaltsverzeichnis“, German quotes
```

### Metadata

`--title`, `--subtitle`, `--author`, `--date`, `--subject`, `--keywords`

Title, subtitle, author and date can appear on the title page; subject and keywords populate document properties. Values given on the command line take precedence over the front matter.

### Advanced

`--reference-doc FILE` — use an existing `.docx` as a style template.

## File names and exit codes

Without output options, `<name>.docx` is written beside the input. For `-`, the default is `document.docx` in the working directory. `--output` accepts exactly one input and takes precedence over `--output-dir`. Batch conversion writes one document per source; it does not combine chapters. Equal source basenames from different folders can collide in a shared output folder.

| Code | Meaning |
| --- | --- |
| `0` | All inputs processed; warnings may still exist |
| `1` | At least one input was missing, skipped or failed |
| `2` | Invalid invocation or no input |

A batch continues after a file fails. `--quiet` suppresses status lines, not errors or notes. `--verbose` adds a traceback for conversion failures. Use complete option names in scripts for clarity. Uniquely abbreviated long options accepted by argparse are treated as explicit values for configuration precedence.

**Target protection:** The CLI rejects an output that resolves to the Markdown source, including through a symlink or hard link, before applying `--force`.

Accepted YAML keys form a separate, smaller set: see [configuration](configuration.md). `--help` displays the current CLI.

---

[Documentation index](README.md)

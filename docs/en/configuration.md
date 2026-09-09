# md2word configuration

[English](../en/configuration.md) | [Deutsch](../de/configuration.md)

[YAML front matter](#yaml-front-matter) · [Complete keys and types](#complete-keys-and-types) · [Precedence and known deviations](#precedence-and-known-deviations)

## YAML front matter

Metadata and selected layout options can live in the YAML block at the start of the file. Select the theme separately on the CLI, for example `--theme modern`; known precedence deviations are explained below:

```markdown
---
title: Quarterly Report Q3
subtitle: Status of the work packages
author: Jane Doe
date: 2026-08-07
keywords: project, report, Q3
lang: en-US

toc: true
toc_depth: 2
title_page: true
page_numbers: true
number_headings: true
page_size: a4
footer_text: Confidential — internal use only
---

# Background

The actual text starts here.
```

Recognised metadata: `title`, `subtitle`, `author` (a list works too), `date`,
`subject`/`description`, `keywords`/`tags`, `comments`, `lang`/`language`.
Recognised options: `toc`, `toc_depth`, `toc_title`, `title_page`,
`number_headings`, `page_numbers`, `header_text`, `footer_text`, `break_on_h1`,
`page_size`, `landscape`, `theme`, `font_size`, `body_font`, `heading_font`,
`code_font`, `highlight` and `pygments_style`.

Unknown keys are ignored silently, so your own project fields do nothing but sit
there. Explicit CLI fields win in the final configuration merge, subject to the theme and parser-language deviations below.

## Complete keys and types

| Group | Keys | Values |
| --- | --- | --- |
| Metadata | `title`, `subtitle`, `author`, `authors`, `date`, `subject`, `description`, `keywords`, `tags`, `comments`, `lang`, `language` | Text; lists become comma-separated text; YAML dates use ISO format |
| Switches | `toc`, `title_page`, `titlepage`, `number_headings`, `numbered_headings`, `page_numbers`, `break_on_h1`, `landscape`, `highlight` | preferably `true` or `false` |
| Numbers | `toc_depth`, `font_size` | integer and point size respectively |
| Text options | `toc_title`, `header_text`, `footer_text`, `page_size`, `theme`, `body_font`, `heading_font`, `code_font`, `pygments_style` | text |

Aliases: `authors` → `author`, `description` → `subject`, `tags` → `keywords`, `language` → `lang`, `titlepage` → `title_page`, `numbered_headings` → `number_headings`. Use one spelling per setting. Option keys are lowercased and hyphens converted to underscores.

Margins, `reference_doc`, `math_mode`, `footnote_mode`, `download_images`, `line_spacing`, colours and `code_font_size` are **not** accepted YAML options. Use the corresponding CLI options. A field in Python’s `Config` does not automatically become a YAML key.

## Precedence and known deviations

Accepted front-matter values apply unless the matching field was explicitly set on the CLI. Individual margins beat `--margin`. Existing reference styles keep their definitions even when CLI font options are supplied.

Two deviations were reproduced against the source on 9 September 2026:

1. **Front-matter theme:** `theme: classic` changes the theme name but does not fully replace fonts and colours already filled by the default theme. Use `--theme classic`.
2. **Language:** The Markdown parser reads `lang`/`language` before the final CLI precedence check. With `lang: de-DE` and `--lang en-US`, quotation marks remain German while generated document text can be English. Set the language once, or keep both values identical.

Unknown or unconvertible option values are retained as extra data without a warning. Invalid YAML can produce empty metadata. A successful invocation therefore does not validate your configuration. Inspect the resulting title, layout and warnings. General negative CLI counterparts such as `--no-toc` do not exist; set `toc: false` in front matter instead.


---

[Documentation index](README.md)

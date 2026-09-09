# md2word technical specification

The technical documentation now has distinct authoritative sources:

- [Behavior specification](docs/engineering/specification.md)
- [Architecture and OOXML implementation](docs/engineering/architecture.md)
- [Testing and evidence](docs/engineering/testing.md)
- [Engineering index](docs/engineering/README.md)

The original implementation explanation is preserved in the architecture document. The headings below retain entry points for earlier links; edit the authoritative documents above.

## Contents

[Continue in the architecture document](docs/engineering/architecture.md#contents)

## 1. The pipeline at a glance

[Continue in the architecture document](docs/engineering/architecture.md#1-the-pipeline-at-a-glance)

## 2. What a .docx file actually is

[Continue in the architecture document](docs/engineering/architecture.md#2-what-a-docx-file-actually-is)

## Why python-docx and not lxml directly?

[Continue in the architecture document](docs/engineering/architecture.md#why-python-docx-and-not-lxml-directly)

## 3. Module layout

[Continue in the architecture document](docs/engineering/architecture.md#3-module-layout)

## 4. Stage 1: Markdown → HTML

[Continue in the architecture document](docs/engineering/architecture.md#4-stage-1-markdown--html)

## 4.1 Front matter before the parser

[Continue in the architecture document](docs/engineering/architecture.md#41-front-matter-before-the-parser)

## 4.2 Page-break markers

[Continue in the architecture document](docs/engineering/architecture.md#42-page-break-markers)

## 4.3 The preset trap

[Continue in the architecture document](docs/engineering/architecture.md#43-the-preset-trap)

## 4.4 Quotation marks by language

[Continue in the architecture document](docs/engineering/architecture.md#44-quotation-marks-by-language)

## 4.5 `--strip-html`

[Continue in the architecture document](docs/engineering/architecture.md#45---strip-html)

## 5. Stage 2: HTML tree → Word document

[Continue in the architecture document](docs/engineering/architecture.md#5-stage-2-html-tree--word-document)

## 5.1 Why go through HTML at all?

[Continue in the architecture document](docs/engineering/architecture.md#51-why-go-through-html-at-all)

## 5.2 Two passes before rendering proper

[Continue in the architecture document](docs/engineering/architecture.md#52-two-passes-before-rendering-proper)

## 5.3 Block and inline levels

[Continue in the architecture document](docs/engineering/architecture.md#53-block-and-inline-levels)

## 5.4 `InlineFormat`: formatting accumulates on the way down

[Continue in the architecture document](docs/engineering/architecture.md#54-inlineformat-formatting-accumulates-on-the-way-down)

## 5.5 `RenderState`: where writing happens

[Continue in the architecture document](docs/engineering/architecture.md#55-renderstate-where-writing-happens)

## 5.6 Post-process rather than plan ahead

[Continue in the architecture document](docs/engineering/architecture.md#56-post-process-rather-than-plan-ahead)

## 6. The hand-written OOXML

[Continue in the architecture document](docs/engineering/architecture.md#6-the-hand-written-ooxml)

## 6.1 Styles: `styleId` is not the name

[Continue in the architecture document](docs/engineering/architecture.md#61-styles-styleid-is-not-the-name)

## 6.2 Lists: writing `numbering.xml` by hand

[Continue in the architecture document](docs/engineering/architecture.md#62-lists-writing-numberingxml-by-hand)

## 6.3 Real footnotes

[Continue in the architecture document](docs/engineering/architecture.md#63-real-footnotes)

## 6.4 Field codes

[Continue in the architecture document](docs/engineering/architecture.md#64-field-codes)

## 6.5 Hyperlinks and bookmarks

[Continue in the architecture document](docs/engineering/architecture.md#65-hyperlinks-and-bookmarks)

## 6.6 Code blocks

[Continue in the architecture document](docs/engineering/architecture.md#66-code-blocks)

## 6.7 Tables

[Continue in the architecture document](docs/engineering/architecture.md#67-tables)

## 6.8 Images

[Continue in the architecture document](docs/engineering/architecture.md#68-images)

## 6.9 Whitespace

[Continue in the architecture document](docs/engineering/architecture.md#69-whitespace)

## 6.10 Two kinds of language

[Continue in the architecture document](docs/engineering/architecture.md#610-two-kinds-of-language)

## 6.11 Formulas as real equations

[Continue in the architecture document](docs/engineering/architecture.md#611-formulas-as-real-equations)

## 7. Resolving configuration

[Continue in the architecture document](docs/engineering/architecture.md#7-resolving-configuration)

## 8. Units of measure

[Continue in the architecture document](docs/engineering/architecture.md#8-units-of-measure)

## 9. PyInstaller: the three pitfalls

[Continue in the architecture document](docs/engineering/architecture.md#9-pyinstaller-the-three-pitfalls)

## One directory or one file

[Continue in the architecture document](docs/engineering/architecture.md#one-directory-or-one-file)

## 10. Validation and test strategy

[Continue in the architecture document](docs/engineering/architecture.md#10-validation-and-test-strategy)

## 11. Extension points

[Continue in the architecture document](docs/engineering/architecture.md#11-extension-points)

## 12. Deliberate trade-offs

[Continue in the architecture document](docs/engineering/architecture.md#12-deliberate-trade-offs)

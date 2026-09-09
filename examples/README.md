# md2word examples · Beispiele

[English documentation](../docs/en/README.md) | [Deutsche Dokumentation](../docs/de/README.md)

These sources are executable examples, not instructions for an agent. All report data is fictional. Die Berichte enthalten ausschließlich fiktive Beispieldaten.

| Source / Quelle | Purpose / Zweck |
| --- | --- |
| [German report](quickstart/report-de.md) | German metadata, table, equation and native footnote |
| [English report](quickstart/report-en.md) | Equivalent English report |
| [Equations](quickstart/formulas.md) | Inline/display math, matrix and escaped currency |
| [Local image](quickstart/images.md) | Relative raster source and caption |
| [Full demo](demo.md) | Existing comprehensive feature demonstration |

From the project folder / aus dem Projektordner:

```shell
md2word examples/quickstart/report-de.md --theme classic --output-dir build/examples
md2word examples/quickstart/report-en.md --theme classic --output-dir build/examples
md2word examples/quickstart/formulas.md --output-dir build/examples
md2word examples/quickstart/images.md --no-remote-images --output-dir build/examples
md2word examples/demo.md --toc --page-numbers --title-page --output-dir build/examples
```

Use distinct output files; existing files are skipped unless `--force` is deliberately supplied. Verwende getrennte Zieldateien; `--force` überschreibt vorhandene Ausgaben bewusst.

For all examples with structural and content checks, run `python3 scripts/verify_examples.py`. Add `--output-dir build/examples` to retain results in an empty output directory. Für alle Beispiele mit Struktur- und Inhaltsprüfung denselben Prüfbefehl verwenden. Generated documents are ignored by Git.

Report previews and their provenance are described under [documentation assets](../docs/assets/README.md). They are rendered outputs, not hand-edited illustrations.

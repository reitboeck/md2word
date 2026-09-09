# Documentation image provenance

The report images are first-page renders of actual md2word output. They are not manually reformatted documents or mockups.

| Image | Source | Conversion |
| --- | --- | --- |
| [German report](report-de.png) | [report-de.md](../../examples/quickstart/report-de.md) | `--theme classic` |
| [English report](report-en.png) | [report-en.md](../../examples/quickstart/report-en.md) | `--theme classic` |

Generate into an empty directory with `python3 scripts/verify_examples.py --output-dir build/examples`. Render `report-de.docx` and `report-en.docx` with LibreOffice and export their first pages as PNG. The documentation revision used a bundled LibreOffice renderer through `render_docx.py`; that helper is not a repository dependency. Record the renderer and date when replacing these assets.

Current assets: 9 September 2026, LibreOfficeDev 26.8.0.0.alpha0 (build `2c87e51eeaa2b413ff4ae097b2705eea1995d8e5`); each report has one page, and both pages were inspected. Word pagination may differ. The images intentionally show the converter’s actual styles without post-processing the document. The small [image fixture](../../examples/quickstart/marker.png) was created locally for path/caption checks and contains no third-party artwork.

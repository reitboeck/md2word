# md2word Konfiguration

[English](../en/configuration.md) | [Deutsch](../de/configuration.md)

[YAML-Front-Matter](#yaml-front-matter) · [Vollständige Schlüssel und Typen](#vollständige-schlüssel-und-typen) · [Vorrang und bekannte Abweichungen](#vorrang-und-bekannte-abweichungen)

## YAML-Front-Matter

Metadaten und ausgewählte Layoutoptionen lassen sich im YAML-Block am Dateianfang speichern. Verwende das Schema zusätzlich auf der CLI, etwa `--theme modern`; die bekannten Vorrangabweichungen sind weiter unten beschrieben:

```markdown
---
title: Quartalsbericht Q3
subtitle: Stand der Arbeitspakete
author: Jane Doe
date: 2026-08-07
keywords: Projekt, Bericht, Q3
lang: de-DE

toc: true
toc_depth: 2
title_page: true
page_numbers: true
number_headings: true
page_size: a4
footer_text: Vertraulich – nur für den internen Gebrauch
---

# Ausgangslage

Der eigentliche Text beginnt hier.
```

Erkannte Metadaten: `title`, `subtitle`, `author` (auch als Liste), `date`,
`subject`/`description`, `keywords`/`tags`, `comments`, `lang`/`language`.
Erkannte Optionen: `toc`, `toc_depth`, `toc_title`, `title_page`,
`number_headings`, `page_numbers`, `header_text`, `footer_text`, `break_on_h1`,
`page_size`, `landscape`, `theme`, `font_size`, `body_font`, `heading_font`,
`code_font`, `highlight` und `pygments_style`.

Unbekannte Schlüssel werden stillschweigend ignoriert – eigene Projektfelder
stören also nicht. Was auf der Kommandozeile ausdrücklich angegeben wird,
hat bei der abschließenden Konfiguration Vorrang. Die unten beschriebenen Abweichungen gelten für Schema und Parser-Sprache.

## Vollständige Schlüssel und Typen

| Gruppe | Schlüssel | Werte |
| --- | --- | --- |
| Metadaten | `title`, `subtitle`, `author`, `authors`, `date`, `subject`, `description`, `keywords`, `tags`, `comments`, `lang`, `language` | Text; Listen werden mit Komma verbunden; YAML-Datumswerte als ISO-Datum |
| Schalter | `toc`, `title_page`, `titlepage`, `number_headings`, `numbered_headings`, `page_numbers`, `break_on_h1`, `landscape`, `highlight` | vorzugsweise `true` oder `false` |
| Zahlen | `toc_depth`, `font_size` | ganze Zahl bzw. Punktgröße |
| Textoptionen | `toc_title`, `header_text`, `footer_text`, `page_size`, `theme`, `body_font`, `heading_font`, `code_font`, `pygments_style` | Text |

`authors` ist ein Alias für `author`, `description` für `subject`, `tags` für `keywords`, `language` für `lang`, `titlepage` für `title_page` und `numbered_headings` für `number_headings`. Benutze pro Einstellung nur eine Schreibweise. Optionsschlüssel werden kleingeschrieben und Bindestriche in Unterstriche übersetzt.

Ränder, `reference_doc`, `math_mode`, `footnote_mode`, `download_images`, `line_spacing`, Farben und `code_font_size` gehören **nicht** zur YAML-Freigabeliste. Verwende dafür die vorhandenen CLI-Optionen. Ein Feld in der Python-Klasse `Config` ist nicht automatisch ein YAML-Schlüssel.

## Vorrang und bekannte Abweichungen

Die Konfiguration übernimmt akzeptierte Front-Matter-Werte, soweit das zugehörige Feld nicht explizit auf der CLI gesetzt wurde. Einzelränder schlagen `--margin`. Vorhandene Referenzformatvorlagen behalten ihre Definition auch bei Schriftoptionen auf der CLI.

Zwei Abweichungen sind am Quellstand vom 9. September 2026 reproduziert:

1. **Schema im Front Matter:** `theme: classic` ändert den Schemanamen, ersetzt aber die bereits gesetzten Standardschriften und Farben nicht vollständig. Verwende `--theme classic`.
2. **Sprache:** Der Markdown-Parser liest `lang`/`language` vor der abschließenden CLI-Vorrangprüfung. Bei `lang: de-DE` und `--lang en-US` bleiben Anführungszeichen deutsch, während Dokumenttexte Englisch verwenden können. Setze die Sprache an einer Stelle oder in beiden identisch.

Unbekannte oder nicht konvertierbare Optionswerte werden ohne Warnung als Zusatzdaten abgelegt. Ungültiges YAML kann zu leeren Metadaten führen. Ein erfolgreicher Aufruf ist deshalb keine Validierung deiner Konfiguration. Prüfe Titel, Layout und Warnungen am Ergebnis. Für Schalter fehlen allgemeine negative CLI-Gegenstücke wie `--no-toc`; ändere `toc: false` im Front Matter.


---

[Dokumentationsübersicht](README.md)

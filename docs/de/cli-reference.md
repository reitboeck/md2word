# md2word CLI-Referenz

[English](../en/cli-reference.md) | [Deutsch](../de/cli-reference.md)

[Befehlsoptionen](#befehlsoptionen) · [Dateinamen und Rückgabecodes](#dateinamen-und-rückgabecodes)

## Befehlsoptionen

### Ein- und Ausgabe

| Option | Bedeutung |
|:-------|:----------|
| `DATEI …` | Eine oder mehrere Markdown-Dateien; `-` liest von der Standardeingabe |
| `-o`, `--output PFAD` | Zieldatei (nur bei genau einer Eingabedatei) |
| `-d`, `--output-dir ORDNER` | Zielordner für alle Ausgaben, wird bei Bedarf angelegt |
| `-f`, `--force` | Vorhandene Zieldateien überschreiben |
| `-q`, `--quiet` | Keine Statusmeldungen |
| `-v`, `--verbose` | Ausführliche Ausgabe samt vollständigem Fehlerbericht |
| `-h`, `--help` | Hilfe anzeigen |
| `--version` | Version ausgeben |

### Seitenlayout

| Option | Standard | Bedeutung |
|:-------|:---------|:----------|
| `--page-size {a3,a4,a5,letter,legal}` | `a4` | Papierformat |
| `--landscape` | aus | Querformat |
| `--margin MM` | 25 | Alle vier Seitenränder |
| `--margin-top`, `--margin-bottom`, `--margin-left`, `--margin-right` (`MM`) | 25 | Einzelner Rand; schlägt `--margin` |

### Typografie

| Option | Standard | Bedeutung |
|:-------|:---------|:----------|
| `--theme {default,classic,modern,mono}` | `default` | Farb- und Schriftschema |
| `--body-font NAME` | aus dem Schema | Schriftart des Fließtextes |
| `--heading-font NAME` | aus dem Schema | Schriftart der Überschriften |
| `--code-font NAME` | aus dem Schema | Schriftart für Quelltext |
| `--font-size PT` | 11 | Grundschriftgröße |
| `--code-font-size PT` | 9.5 | Schriftgröße im Code |
| `--line-spacing FAKTOR` | 1.15 | Zeilenabstand |
| `--accent HEX` | aus dem Schema | Akzentfarbe für Linien und Zitatbalken |
| `--link-color HEX` | aus dem Schema | Farbe für Hyperlinks |
| `--code-bg HEX` | aus dem Schema | Hintergrund von Codeblöcken |

Die vier Schemata: `default` (Calibri, Blau), `classic` (Times New Roman,
Schwarz), `modern` (Segoe UI, kräftiges Blau), `mono` (Arial, Graustufen).

### Dokumentstruktur

Die Schalter sind standardmäßig aus; Kopf- und Fußzeilentext sind leer. `--toc-depth` begrenzt außerdem die automatisch nummerierten Überschriftenebenen.

| Option | Bedeutung |
|:-------|:----------|
| `--toc` | Inhaltsverzeichnis auf eigener Seite voranstellen |
| `--toc-depth N` | Erfasste Überschriftenebenen (Standard 3) |
| `--toc-title TEXT` | Überschrift des Verzeichnisses (Standard richtet sich nach `--lang`) |
| `--title-page` | Titelseite aus Titel, Untertitel, Verfasser und Datum |
| `--number-headings` | Überschriften automatisch nummerieren (1., 1.1, 1.1.1) |
| `--page-numbers` | Seitenzahlen als „Seite / Gesamt“ in die Fußzeile |
| `--header-text TEXT` | Text der Kopfzeile |
| `--footer-text TEXT` | Text der Fußzeile |
| `--break-on-h1` | Seitenumbruch vor jeder Überschrift der Ebene 1 |

### Inhalte

| Option | Standard | Bedeutung |
|:-------|:---------|:----------|
| `--no-highlight` | aus | Syntaxhervorhebung abschalten |
| `--pygments-style NAME` | `friendly` | Farbschema für Quelltext |
| `--list-pygments-styles` | – | Verfügbare Farbschemata auflisten |
| `--no-remote-images` | aus | Bilder von `http(s)`-Adressen nicht laden |
| `--max-image-width MM` | Textbreite | Obergrenze für Bildbreiten |
| `--captions {title,alt,none}` | `title` | Woraus Bildunterschriften entstehen |
| `--footnotes {footnotes,endnotes}` | `footnotes` | Echte Fußnoten oder gesammelte Anmerkungen am Ende |
| `--math {omml,text}` | `omml` | Formeln als echte Word-Gleichungen oder als formatierter Text |
| `--strip-html` | aus | Rohes HTML ignorieren statt übernehmen |
| `--lang CODE` | `en-US` | Dokumentsprache; steuert Anführungszeichen und eingebaute Überschriften |

Zu `--captions`: Standardmäßig wird nur der Titel in Anführungszeichen zur
Bildunterschrift, also `![alt](bild.png "Abbildung 1")` → *Abbildung 1*. Mit
`alt` dient ersatzweise der Alternativtext als Unterschrift, mit `none` gibt es
gar keine.

`--lang` tut zweierlei. Es bestimmt die Anführungszeichen, die der Typograf
setzt – `de` und verwandte Sprachen bekommen „deutsche“, `fr` französische
« mit schmalem Abstand », `es`, `it`, `ru` und weitere «Guillemets ohne
Abstand», alle übrigen “englische”. Geschützte Leerzeichen aus der Quelle
bleiben in jedem Fall erhalten.

Außerdem wählt es die Sprache der wenigen Zeichenketten, die md2word *in* das
Dokument schreibt: die Überschrift des Inhaltsverzeichnisses, die der
Anmerkungen und den Platzhalter für ein nicht ladbares Bild. Übersetzt sind
Englisch, Deutsch, Französisch, Spanisch und Italienisch; jede andere Sprache
fällt auf Englisch zurück. Eine weitere hinzuzufügen ist ein einzelner
Wörterbuch-Eintrag in `md2word/i18n.py`.

```bash
md2word bericht.md --lang de-DE    # „Inhaltsverzeichnis“, deutsche Anführungszeichen
```

### Metadaten

`--title`, `--subtitle`, `--author`, `--date`, `--subject`, `--keywords`

Titel, Untertitel, Autor und Datum können auf der Titelseite erscheinen; Betreff und Schlüsselwörter werden als Dokumenteigenschaften gespeichert. Explizite CLI-Metadaten haben Vorrang vor dem Front Matter.

### Erweitert

`--reference-doc DATEI` – ein bestehendes `.docx` als Formatvorlage verwenden.

## Dateinamen und Rückgabecodes

Ohne Zieloption entsteht `<name>.docx` neben der Eingabe. Bei `-` als Eingabe ist das Standardziel `document.docx` im aktuellen Verzeichnis. `--output` gilt für genau eine Eingabe und hat Vorrang vor `--output-dir`. Stapelverarbeitung erzeugt je Quelle ein eigenes Dokument; sie verbindet keine Kapitel. Gleichnamige Quellen aus verschiedenen Ordnern können im gemeinsamen Zielordner kollidieren.

| Code | Bedeutung |
| --- | --- |
| `0` | Alle Eingaben verarbeitet; Warnungen sind trotzdem möglich |
| `1` | Mindestens eine Eingabe fehlt, wurde übersprungen oder scheiterte |
| `2` | Aufruffehler oder keine Eingabe |

Ein Stapel läuft nach einem Dateifehler weiter. `--quiet` unterdrückt Statuszeilen, nicht Fehler oder Hinweise. `--verbose` ergänzt bei Konvertierungsfehlern den Stacktrace. Verwende in Skripten der Klarheit halber vollständige Optionsnamen. Eindeutige, von argparse akzeptierte Abkürzungen langer Optionen gelten bei den Vorrangregeln als explizite Werte.

**Zielschutz:** Die CLI weist ein Ziel zurück, das auf die Markdown-Quelle zeigt, auch über einen Symlink oder Hardlink und bevor `--force` greift.

Die erlaubten YAML-Schlüssel sind eine eigene, kleinere Menge: siehe [Konfiguration](configuration.md). `--help` zeigt die aktuelle CLI.

---

[Dokumentationsübersicht](README.md)

# md2word Benutzerhandbuch

[English](../en/user-guide.md) | [Deutsch](../de/user-guide.md)

Dieses Handbuch führt von einer Markdown-Datei zu einem bearbeitbaren Word-Dokument. Installiere zuerst md2word nach der [Installationsanleitung](installation.md). Alle Aufrufe setzen den installierten Befehl `md2word` voraus. Alternativ funktioniert im Quellverzeichnis `python3 -m md2word`.

[Was konvertiert wird](#was-konvertiert-wird) · [Aufruf](#aufruf) · [Formeln](#formeln) · [Grenzen](#grenzen) · [Vorlagen und Grenzen](#vorlagen-und-grenzen) · [Weiterarbeiten](#weiterarbeiten)

## Was konvertiert wird

| Markdown | Ergebnis im Word-Dokument |
|:---------|:--------------------------|
| `#` bis `######` | Formatvorlagen *Überschrift 1–6*, jeweils mit Lesezeichen für Querverweise |
| `**fett**`, `*kursiv*`, `~~durchgestrichen~~` | Zeichenformatierung |
| `` `Code` `` | Zeichenformat *Verbatim Char* mit Monospace-Schrift und Hintergrund |
| ` ```python ` | Codeblock mit Syntaxhervorhebung (Pygments), Rahmen und Hintergrund |
| `- Punkt` / `1. Punkt` | Echte Word-Listen, eigene Nummerierung je Liste, bis zu 9 Ebenen |
| `- [x] Aufgabe` | Aufgabenliste mit ☒/☐ |
| `> Zitat` | Zitatformat mit farbigem Balken, bei Verschachtelung stärker eingerückt |
| `\| Tabelle \|` | Word-Tabelle mit wiederholter Kopfzeile, Spaltenausrichtung und passenden Spaltenbreiten |
| `[Text](url)` | Externer Hyperlink |
| `[Text](#abschnitt)` | Interner Verweis auf die Überschrift |
| `![Bild](datei.png)` | Eingebettetes Bild, auf die Textbreite skaliert |
| `Text[^1]` | Eine **echte Word-Fußnote** am Seitenende (nicht nur hochgestellter Text) |
| `Begriff\n: Erklärung` | Definitionsliste |
| `---` | Trennlinie |
| `$a^2$`, `$$…$$` | **Echte Word-Formeln** (OMML), inline und als zentrierter Block |
| `<b>HTML</b>` | Rohes HTML wird übernommen (abschaltbar mit `--strip-html`) |
| `<!-- pagebreak -->` | Harter Seitenumbruch |

Dazu kommen: Titelseite, Inhaltsverzeichnis, nummerierte Überschriften,
Kopf- und Fußzeilen mit Seitenzahlen, vier Farbschemata, freie Schrift- und
Farbwahl, Papierformate A3, A4, A5, Letter und Legal, Stapelverarbeitung und
Dokumenteigenschaften aus dem Front Matter.

## Aufruf

### Der einfachste Fall

```bash
md2word bericht.md
```

Erzeugt `bericht.docx` neben der Quelldatei. Eine vorhandene Zieldatei wird
**nicht** überschrieben – dafür braucht es `--force`.

### Zieldatei oder Zielordner angeben

```bash
md2word bericht.md -o ~/Desktop/Quartalsbericht.docx
```

```bash
md2word bericht.md --output-dir build
```

### Mehrere Dateien auf einmal

```bash
md2word kapitel/*.md --output-dir build --force
```

### Aus einer Pipe lesen

```bash
cat notizen.md | md2word - -o notizen.docx
```

### Ein vollständig ausgestattetes Dokument

```bash
md2word handbuch.md --title-page --toc --number-headings --page-numbers --break-on-h1 --theme modern --lang de-DE
```

Das ergibt: eine Titelseite aus den Metadaten, ein Inhaltsverzeichnis auf eigener
Seite, durchnummerierte Überschriften (1., 1.1, 1.1.1), Seitenzahlen in der
Fußzeile und einen Seitenumbruch vor jedem Hauptkapitel.

Das Inhaltsverzeichnis ist eine Feldfunktion. md2word setzt die Anforderung, Felder beim Öffnen zu aktualisieren; das Verhalten hängt vom Textprogramm und seinen Einstellungen ab. Aktualisiere in Word bei Bedarf das gesamte Verzeichnis über dessen Kontextmenü und speichere die Datei.

### Ein eigenes Corporate Design verwenden

Am elegantesten über ein Referenzdokument: eine leere `.docx`, in der die
Formatvorlagen *Standard*, *Überschrift 1–6*, *Zitat* und so weiter bereits so
aussehen, wie sie sollen.

```bash
md2word bericht.md --reference-doc vorlage.docx
```

md2word übernimmt daraus jede vorhandene Formatvorlage samt Seitenlayout und
ergänzt nur, was fehlt (etwa das Codeblock-Format). Der Inhalt der Vorlage wird
verworfen. Die verwendeten Format-IDs orientieren sich an Pandoc-Referenzdokumenten. Eine vorhandene Vorlage kann deshalb als Ausgangspunkt dienen; prüfe deren konkrete Formatvorlagen und Seitenlayout am Ergebnis.

### Aussehen direkt auf der Kommandozeile bestimmen

```bash
md2word text.md --body-font "Georgia" --heading-font "Helvetica Neue" --font-size 11.5 --line-spacing 1.3 --accent 8C1D40
```

```bash
md2word text.md --page-size a5 --margin 15 --pygments-style dracula
```

Verfügbare Farbschemata für Quelltext auflisten:

```bash
md2word --list-pygments-styles
```

## Formeln

Markdown hat keine eigene Notation für Mathematik. md2word unterstützt LaTeX-Ausdrücke zwischen Dollarzeichen.

```markdown
Inline: $E = mc^2$ mitten im Satz.

$$
\sum_{i=1}^{n} i = \frac{n(n+1)}{2}
$$
```

Aus einer Inline-Formel wird eine Gleichung im Absatz, aus `$$…$$` eine
zentrierte auf eigener Zeile. Beides sind **echte Word-Formeln** – ein Klick
darauf öffnet den Formeleditor.

**Als LaTeX gelesen wird nur, was zwischen den Begrenzern steht.** Ein
`\frac{a}{b}` im Fließtext ohne Dollarzeichen bleibt wörtlicher Text; es ist
eine Notation für Formeln, keine LaTeX-Unterstützung für das ganze Dokument.

**Ein Dollarzeichen begrenzt nur, wenn es direkt am Inhalt klebt.** Auf das
öffnende `$` muss unmittelbar die Formel folgen, dem schließenden unmittelbar
vorausgehen. Damit werden die folgenden Geldbeträge als Text gelesen:

| Eingabe | Ergebnis |
|:--------|:---------|
| `$E = mc^2$` | Formel |
| `$x$` | Formel |
| `Das kostet $100 und der Rest $50.` | Text – kein Treffer über das Leerzeichen hinweg |
| `Preis $19,99` | Text |
| `\$100` | Text, maskiert |
| `$ x $` | Text – die Begrenzer kleben nicht |

Wo ein wörtliches Dollarzeichen als Begrenzer missverstanden werden könnte,
schreibt man `\$`.

**Nicht jede Formel lässt sich übersetzen.** Abgedeckt sind Brüche, Wurzeln,
Hoch- und Tiefstellung, Summen und Integrale mit Grenzen, Klammern, Akzente,
Limites, Matrizen, Funktionsnamen und griechische Buchstaben. Alles darüber
hinaus – eigene Makros, `\begin{align}` mit Ausrichtungspunkten,
Chemie-Pakete – bleibt als formatierter Text lesbar, und md2word nennt die
Formel im Hinweis:

```
Note: formula kept as text - LaTeX did not parse: \meinMakro{x}
```

Mit `--math text` lassen sich Gleichungen ganz abschalten; jede Formel wird
dann so dargestellt.

## Grenzen

- **Formeln** werden zu echten Word-Gleichungen, die sich im Formeleditor
  bearbeiten lassen. Der Übersetzer deckt das Gängige ab – Brüche, Wurzeln,
  Hoch- und Tiefstellung, Summen und Integrale mit Grenzen, Klammern, Akzente,
  Matrizen, Funktionsnamen und griechische Buchstaben. Exotisches LaTeX (eigene
  Makros, `\begin{align}` mit Ausrichtungspunkten, Chemie-Pakete) versteht er
  nicht; eine solche Formel bleibt als formatierter Text lesbar, und md2word
  nennt sie im Hinweis. Mit `--math text` lassen sich Gleichungen ganz
  abschalten.
- **SVG** wird von md2word mit dem optionalen Paket `cairosvg` in PNG umgewandelt. Ohne diese Erweiterung lässt der Konverter das Bild aus.
- **Verschachtelte Zitate** werden über zunehmende Einzüge dargestellt, weil
  Word keine echte Zitatverschachtelung kennt.
- **Sehr breite Tabellen** werden auf den Satzspiegel gestaucht. Ab etwa zehn
  Spalten empfiehlt sich `--landscape` oder ein kleinerer `--font-size`.
- **Listen** unterstützen bis zu neun Ebenen – das ist Words eigene Grenze.
  Tiefere Verschachtelungen laufen auf Ebene neun zusammen.
- Word aktualisiert **Inhaltsverzeichnis und Seitenzahlen** erst beim Öffnen
  oder auf Anforderung; das ist so vorgesehen und keine Fehlfunktion.

## Vorlagen und Grenzen

Vorhandene Formatvorlagen der Referenzdatei behalten ihre Definition. Explizite CLI-Optionen für Papierformat und Ränder können das Seitenlayout dennoch ändern. Bei Rändern wird die gesamte Randgruppe neu gesetzt: Nicht explizit angegebene Seiten erhalten dabei Konfigurationswerte. Nutze für präzise Vorlagen möglichst deren eigenes Seitenlayout. Die Vorlage ist keine Anweisung zur Bereinigung vertraulicher Metadaten oder vorhandener Kopf- und Fußzeilen.

`--footnotes endnotes` erzeugt einen gesammelten Anmerkungsabschnitt mit Textverweisen. Das sind keine nativen Word-Endnoten. `--strip-html` entfernt rohe HTML-Tokens; es ist weder ein CSS-Renderer noch eine Sicherheits-Sandbox.

Für einheitliche Schriften wähle das Schema mit `--theme`. Vermeide widersprüchliche Sprachangaben in Front Matter und CLI. Details stehen in der [Konfigurationsreferenz](configuration.md).

## Weiterarbeiten

- [Optionen und Rückgabecodes](cli-reference.md)
- [Front Matter und Vorrangregeln](configuration.md)
- [Ausführbare Beispiele](../../examples/README.md)
- [Fehlerhilfe](troubleshooting.md)

---

[Dokumentationsübersicht](README.md)

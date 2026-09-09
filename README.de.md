# md2word

[English](README.md) | [Deutsch](README.de.md)


md2word verwandelt Markdown-Dateien in **bearbeitbare Word-Dokumente**: mit Formatvorlagen, Tabellen, echten Fußnoten und Word-Formeln. Die Konvertierung läuft lokal in Python, ohne installiertes Word und ohne Pandoc.

Für Autoren, technische Redaktionen und Teams, die ihre Quellen als Text pflegen und Ergebnisse als Word-Dateien weitergeben möchten.

**Quellversion 1.0.0.** Funktionen, Prüfumfang und Grenzen beschreibt der [Projektstatus](docs/de/project-status.md). Das Repository enthält Build-Werkzeuge; ein vorhandenes lokales Paket ist kein Nachweis eines veröffentlichten Downloads.

## Von Markdown zu Word

Das folgende Ergebnis stammt aus dem ausführbaren [Berichtsbeispiel](examples/quickstart/report-de.md). Die Vorschau wurde mit LibreOffice gerendert; Word kann abhängig von Schriften und Version anders umbrechen.

![Mit md2word erzeugter Bericht mit Überschriften, Tabelle, Formel und Fußnote](docs/assets/report-de.png)

## In wenigen Schritten beginnen

Nach dem Klonen oder Entpacken des Repositories im Projektordner:

```shell
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install .
md2word examples/quickstart/report-de.md --theme classic --output-dir build/examples
```

Das Ergebnis liegt unter `build/examples/report-de.docx`. Vorhandene Ziele werden übersprungen; `--force` erlaubt bewusstes Überschreiben. Windows-Aufrufe, pipx und eigenständige Programme erklärt die [Installation](docs/de/installation.md).

## Was das Ergebnis enthält

- Änderbare Absatz- und Zeichenformate statt einer bloßen Textabbildung.
- Überschriften, Listen, Tabellen, Links, Bilder und hervorgehobenen Quellcode.
- Native Word-Fußnoten und mathematische Gleichungen als OMML.
- Metadaten, Titelblatt, Inhaltsverzeichnis und Seitenzahlfelder nach Bedarf.
- Eigene Vorlagen und mehrere Einzelkonvertierungen in einem Aufruf.

Inhaltsverzeichnis und Seitenfelder müssen im Textprogramm ausgewertet werden. Komplexes LaTeX und beliebige HTML/CSS-Seiten sind nicht vollständig abgedeckt. Die [Fehlerhilfe](docs/de/troubleshooting.md) und [Konfigurationsreferenz](docs/de/configuration.md) erklären weitere Grenzen und bekannte Abweichungen.

## Dokumentation

[Übersicht](docs/de/README.md) · [Benutzerhandbuch](docs/de/user-guide.md) · [CLI-Referenz](docs/de/cli-reference.md) · [Beispiele](examples/README.md) · [Build](docs/de/build-from-source.md)

Für Entwicklung: [Mitwirken](CONTRIBUTING.de.md), [Architektur und Spezifikation](docs/engineering/README.md), [Testnachweise](docs/engineering/testing.md) und [Sicherheit](SECURITY.de.md). Die [Erklärung zur KI-gestützten Arbeit](docs/de/ai-assisted-development.md) beschreibt diese Dokumentationsüberarbeitung und ihre Prüfgrenzen.

## Lizenzstatus

md2word steht unter der [MIT-Lizenz](LICENSE).

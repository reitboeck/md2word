# md2word Fehlerhilfe

[English](../en/troubleshooting.md) | [Deutsch](../de/troubleshooting.md)


Beginne mit `md2word --version` und wiederhole einen fehlgeschlagenen Aufruf mit `--verbose`. Halte den verwendeten Befehl, Python-Version, Betriebssystem und ein minimales, bereinigtes Markdown-Beispiel fest.

## Das Ziel existiert schon

Das Programm überspringt vorhandene Dateien und meldet insgesamt Code `1`. Wähle einen neuen Namen oder nutze bewusst `--force`. Stapelverarbeitung verbindet keine Dateien; gleiche Basisnamen brauchen getrennte Ziele. Gib niemals die Quelldatei als erzwungenes Ziel an.

## Das Inhaltsverzeichnis zeigt keine Seiten

Das Verzeichnis enthält eine Word-Feldfunktion. Das Textprogramm muss sie auswerten. Aktualisiere in Word das gesamte Verzeichnis über dessen Kontextmenü und speichere das Dokument. Seitenzahlen und Umbrüche hängen von den verfügbaren Schriften und dem Textprogramm ab. Ein strukturell gültiges Dokument garantiert keine identische Paginierung in jedem Programm.

## Schrift oder Layout sehen anders aus

Prüfe zuerst, ob die gewählten Schriften auf dem betrachtenden Rechner vorhanden sind. md2word nennt die Schriften in den Formatvorlagen, bettet aber keine Schriftdateien ein. Bei `--reference-doc` behalten bestehende Formatvorlagen ihre Definition. Setze ein Farbschema auf der CLI, etwa `--theme classic`; die bekannte Front-Matter-Abweichung steht unter [Konfiguration](configuration.md).

## Ein Bild fehlt

Relative Bildpfade beziehen sich auf den Ordner der Markdown-Datei, bei Standardeingabe auf das aktuelle Arbeitsverzeichnis. Prüfe Existenz, Lesbarkeit und Format. Remote-Bilder benötigen Netzwerkzugriff und werden mit `--no-remote-images` absichtlich ausgelassen. SVG benötigt die optionale Erweiterung. Beachte die Hinweise auf stderr: Ein fehlendes Bild kann einen Hinweis erzeugen, obwohl die Dokumentkonvertierung Code `0` zurückgibt.

## Eine Formel bleibt Text

Verwende `$x^2$` oder einen eigenen `$$`-Block. Bei Inline-Formeln dürfen direkt nach dem öffnenden und vor dem schließenden Dollarzeichen keine Leerzeichen stehen. `--math text` deaktiviert OMML absichtlich. Nicht unterstützte Konstrukte können auf Text zurückfallen. Reduziere ein Problem auf eine kurze Formel und kontrolliere die Hinweise. Die erfolgreiche Übersetzung ersetzt keine fachliche Kontrolle komplexer Gleichungen.

## Sprache oder YAML greifen nicht

Der YAML-Block muss am Anfang der Datei stehen. Verwende nur die [erlaubten Schlüssel](configuration.md), echte YAML-Schalter und vollständige CLI-Optionsnamen. Unbekannte Schlüssel erzeugen keine Warnung. Vermeide unterschiedliche Sprachwerte in CLI und Front Matter.

## Word meldet ein beschädigtes Dokument

Bewahre Quelle und Ausgabe auf. Wiederhole die Konvertierung ohne Referenzdokument, dann mit möglichst kleinem Inhalt. Für Entwicklung lässt sich das Paket mit dem Helfer aus `tests/conftest.py` untersuchen; siehe [Teststrategie](../engineering/testing.md). Teile keine vertraulichen Vorlagen oder Dokumente in einem öffentlichen Fehlerbericht.

## Ein gebautes Programm startet nicht

Kontrolliere Betriebssystem und Architektur des Bundles. Nutze es im Terminal, damit Fehlermeldungen sichtbar bleiben. Ein macOS-CLI-Bundle ist keine Fensteranwendung. Bei fehlenden Laufzeitdaten baue mit den vorhandenen Skripten neu und beachte deren Probelauf. Prüfe die [Plattformgrenzen](platforms.md), bevor du von einem allgemeinen Installationsfehler ausgehst.


---

[Dokumentationsübersicht](README.md)

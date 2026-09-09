# md2word Projektstatus

[English](../en/project-status.md) | [Deutsch](../de/project-status.md)


**Quellversion 1.0.0, Dokumentationsstand 9. September 2026.** md2word ist ein implementierter Markdown-zu-Word-Konverter mit lokaler Testsuite und Build-Werkzeugen. Die Versionsnummer ist keine Aussage über einen veröffentlichten Paketdownload oder die Prüfung sämtlicher Zielsysteme.

## Vorhandene Funktionen

Markdown-Absätze, Überschriften, Listen, Tabellen, Links, Bilder, Zitate, Code, Fußnoten und Formeln werden in bearbeitbares OOXML übertragen. Dazu kommen Formatvorlagen, Referenzdokumente, Front Matter, Titelblatt, Inhaltsverzeichnis, Seitennummern und Stapelverarbeitung. Details und Grenzen stehen im [Benutzerhandbuch](user-guide.md).

## Aktuell nachgewiesen

Die lokale Testsuite mit Python 3.14.6 auf macOS enthält 263 bestandene Tests in sieben Testdateien. Das ist der datierte Prüfumfang, keine dauerhaft festgeschriebene Testzahl. Dokumentations- und Beispielprüfungen sowie die Abgrenzung der Sichtprüfung werden in der [Testdokumentation](../engineering/testing.md) geführt.

Commit `4ce2ee9` ergänzt den macOS-Installer; `b8d2fff` ergänzt den [MIT-Lizenztext](../../LICENSE). Lokale Build-Ausgaben enthalten ein ARM64-Paket von etwa 21 MB. Dessen bloße Existenz belegt keine frische Paketprüfung oder Veröffentlichung. Remote-Release- und Uploadstatus wurden für diese Dokumentation nicht abgefragt.

## Bekannte Grenzen

- YAML-Schema und CLI-Sprache haben die in der [Konfigurationsreferenz](configuration.md) beschriebenen Abweichungen.
- Ein mit `--force` erzwungenes Ziel muss von der Quelle verschieden sein; der bestehende Schutz deckt diesen Fall nicht zuverlässig ab.
- Endnotenmodus bedeutet gesammelte Textanmerkungen, keine nativen Word-Endnoten.
- Eine valide Dokumentstruktur belegt keine vollständige OOXML-Schemakonformität und keine identische Darstellung in jedem Textprogramm.


Die [technische Aufgabenliste](../engineering/roadmap.md) hält Befunde und Abnahmekriterien fest. Sie ist keine Zusage für Termine oder neue Funktionen.


---

[Dokumentationsübersicht](README.md)

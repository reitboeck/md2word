# md2word Projektstatus

[English](../en/project-status.md) | [Deutsch](../de/project-status.md)


**Quellversion 1.0.1, geprüft am 9. September 2026.** md2word ist ein implementierter Markdown-zu-Word-Konverter mit lokaler Testsuite und Build-Werkzeugen. Die Versionsnummer ist keine Aussage über einen veröffentlichten Paketdownload oder die Prüfung sämtlicher Zielsysteme.

## Vorhandene Funktionen

Markdown-Absätze, Überschriften, Listen, Tabellen, Links, Bilder, Zitate, Code, Fußnoten und Formeln werden in bearbeitbares OOXML übertragen. Dazu kommen Formatvorlagen, Referenzdokumente, Front Matter, Titelblatt, Inhaltsverzeichnis, Seitennummern und Stapelverarbeitung. Details und Grenzen stehen im [Benutzerhandbuch](user-guide.md).

## Aktuell nachgewiesen

Die vollständige Testsuite besteht auf macOS mit Python 3.14.6 und in Linux-Containern mit Python 3.9 bis 3.14 jeweils mit 276 Tests. Microsoft Word 16.112.3 öffnete und renderte repräsentative Ausgaben einschließlich aktualisiertem Inhaltsverzeichnis, Feldern, Tabelle, Formel, nativer Fußnote und wiederverwendeten Referenzformaten. Das ist ein datierter Nachweis, kein dauerhaftes Testzahlziel und keine Aussage über jede Plattform. Dokumentations- und Beispielprüfungen stehen in der [Testdokumentation](../engineering/testing.md).

Commit `4ce2ee9` ergänzte den macOS-Installer; `b8d2fff` ergänzte den [MIT-Lizenztext](../../LICENSE). Wheel, Quellarchiv, eigenständiges ARM64-Programm und macOS-Paket der Version 1.0.1 wurden frisch gebaut und geprüft. Der Paketinhalt lief auf einem isolierten APFS-Ziel und wurde wieder entfernt; der Installer-Prozess blieb an seiner erwarteten Administratorpasswort-Anforderung stehen. Die private GitHub-Schwachstellenmeldung ist aktiviert. Bei der Prüfung gab es keinen öffentlichen Release und keinen Tag. Detaillierte Build-, Installations- und Signierungsnachweise stehen in der [Testdokumentation](../engineering/testing.md).

## Bekannte Grenzen

- Endnotenmodus bedeutet gesammelte Textanmerkungen, keine nativen Word-Endnoten.
- Eine valide Dokumentstruktur belegt keine vollständige OOXML-Schemakonformität und keine identische Darstellung in jedem Textprogramm.
- Für Windows und Intel-macOS liegt kein aktueller nativer Testnachweis vor.
- Der PyPI-Distributionsname `md2word` gehört einem anderen Projekt; eine Veröffentlichung dort benötigt einen eigenen, unterscheidbaren Distributionsnamen.


Die [technische Aufgabenliste](../engineering/roadmap.md) hält Befunde und Abnahmekriterien fest. Sie ist keine Zusage für Termine oder neue Funktionen.


---

[Dokumentationsübersicht](README.md)

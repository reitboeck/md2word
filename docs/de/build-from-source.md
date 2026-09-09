# md2word aus dem Quellcode bauen

[English](../en/build-from-source.md) | [Deutsch](../de/build-from-source.md)


## Entwicklungsumgebung

Arbeite im Repository oder im entpackten Quellarchiv. Die [Installation](installation.md) erklärt die virtuelle Umgebung; danach:

```shell
python3 -m pip install -e ".[dev]"
python3 -m pytest
python3 scripts/check_documentation.py
python3 scripts/verify_examples.py
```

In einem Git-Checkout zusätzlich `git diff --check`. Unter Windows gelten die Python-Aufrufe aus der Installationsanleitung. Die lokalen Dokumentationsprüfungen benötigen kein Git und keine zusätzliche CI.

## Eigenständiges Programm

```shell
python3 make_exe.py
```

Standard ist ein Verzeichnis unter `dist/md2word/`. `--onefile` erzeugt eine einzelne Datei, die ihre Laufzeit bei jedem Start entpackt. `--clean` entfernt vorherige Build-Ausgaben; Änderungen an diesen Ausgaben dürfen nicht die einzige Kopie wichtiger Daten sein. Der Build ist an die Plattform und die verwendete Laufzeit gebunden. Ein Windows-Programm entsteht unter Windows, ein Linux-Programm unter Linux.

Das Skript führt einen Probelauf aus und kontrolliert Bestandteile des erzeugten Dokuments. Das ersetzt keine Sichtprüfung oder Installation auf einem unabhängigen Zielsystem. Ältere README-Messungen von etwa 0,3 Sekunden für das Verzeichnis und 6,5 Sekunden für die Einzeldatei stammen von einem lokalen Apple-Silicon-Lauf; sie sind keine aktuelle plattformübergreifende Leistungszusage.

## macOS-Installer

Auf macOS werden `pkgbuild` und `pkgutil` benötigt:

```shell
python3 make_pkg.py --rebuild
```

`--rebuild` baut das Programm neu. Ohne diese Option kann ein vorhandenes Bundle wiederverwendet werden. Für diesen Quellstand heißt das Ergebnis `dist/md2word-1.0.1-macos-<arch>.pkg`. Das Skript packt es erneut aus, prüft das Programm, den relativen Befehls-Symlink und Laufzeitdaten und konvertiert mit dem entpackten Programm ein Testdokument.

| Pfad | Inhalt |
| --- | --- |
| `/usr/local/lib/md2word/` | Programm und Laufzeitdaten |
| `/usr/local/bin/md2word` | Symlink auf `../lib/md2word/md2word` |

Das Paket ist architekturspezifisch. `--sign "Developer ID Installer: Name (TEAMID)"` reicht eine vorhandene Installer-Identität an `pkgbuild` weiter; der Platzhalter muss ersetzt werden. Diese Option signiert nicht automatisch jedes enthaltene Programm und führt keine Notarisierung durch. Signierte öffentliche Auslieferung bleibt ein eigener, offener Release-Schritt.

## Manuelle Entfernung eines macOS-Pakets

Nur für die oben beschriebene Installation und nach Prüfung der Pfade:

```shell
sudo rm -rf /usr/local/lib/md2word
sudo rm /usr/local/bin/md2word
sudo pkgutil --forget de.indianerbande.md2word
```

Dies entfernt Bundle, Symlink und Paketbeleg. Andere Installationswege haben andere Zuständigkeiten. Die Befehle sind eine Anleitung, kein Teil des Builds oder der Dokumentationsprüfung.

## Vor einer Weitergabe

Prüfe die [Release-Checkliste](../engineering/releasing.md) und halte Architektur, Python-Version, Quellcommit, Signatur, Installationstest und Dokumentprüfung getrennt fest. Ein vorhandenes Paket im Entwicklungsordner belegt noch keine veröffentlichte Version.


---

[Dokumentationsübersicht](README.md)

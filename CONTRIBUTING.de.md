# An md2word mitwirken

[English](CONTRIBUTING.md) | [Deutsch](CONTRIBUTING.de.md)


Beginne mit [Projektstatus](docs/de/project-status.md), [Spezifikation](docs/engineering/specification.md) und [offenen Aufgaben](docs/engineering/roadmap.md). Beschreibe bei größeren Änderungen zuerst Problem, vorgeschlagenes Verhalten und Auswirkungen auf bestehende Dokumente.

## Lokal arbeiten

Richte die Umgebung nach der [Build-Anleitung](docs/de/build-from-source.md) ein. Halte Änderungen fokussiert und erhalte fremde, noch nicht übernommene Arbeit. Konvertierungsfehler brauchen eine möglichst kleine, bereinigte Markdown-Quelle und den genauen Aufruf.

```shell
python3 -m pytest
python3 scripts/check_documentation.py
python3 scripts/verify_examples.py
git diff --check
```

Der letzte Befehl gilt für Git-Checkouts. Bei Layoutänderungen ergänze eine Sichtprüfung der betroffenen Dokumente, bei Paketierungsänderungen einen frischen Build und dessen Probelauf. Die [Teststrategie](docs/engineering/testing.md) erklärt die Grenzen jedes Nachweises.

## Dokumentation und Pull Requests

Pflege öffentliche Verhaltensänderungen in beiden Sprachen. Technische Grundlagen stehen maßgeblich auf Englisch unter `docs/engineering/`. Beispiele müssen tatsächlich konvertierbar sein; geplante Funktionen sind als offen zu kennzeichnen.

Beschreibe im Pull Request das konkrete Problem, das neue Verhalten, die relevanten Prüfungen und verbleibende Grenzen. Prüfe den vollständigen Diff. Committe keine vertraulichen Quellen, Zugangsdaten, lokalen Umgebungen oder ungeprüften Build-Ausgaben. Für KI-gestützte Beiträge gelten dieselben Anforderungen an Verständnis und Prüfung; siehe [Arbeitsweise](docs/de/ai-assisted-development.md).

## Lizenz und Sicherheitsmeldungen

Die [MIT-Lizenz](LICENSE) liegt im Repository vor. Änderungen an Lizenzbedingungen oder Supportzusagen benötigen eine Entscheidung des Projektverantwortlichen. Vermutete Sicherheitsprobleme gehören in den in der [Sicherheitsdokumentation](SECURITY.de.md) beschriebenen vertraulichen Abstimmungsweg.

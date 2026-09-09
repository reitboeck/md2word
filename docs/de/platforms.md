# md2word Plattformen und Nachweise

[English](../en/platforms.md) | [Deutsch](../de/platforms.md)


Stand: 9. September 2026. „Deklariert“ bezeichnet eine Eigenschaft der Paketmetadaten, „vorhanden“ ein lokales Artefakt und „geprüft“ einen beschriebenen Nachweis. Diese Zustände sind nicht austauschbar.

| Umgebung | Stand | Grenze |
| --- | --- | --- |
| Python 3.9–3.14 unter Linux | vollständige Suite in offiziellen `python:X-slim`-Containern geprüft; je 276 bestanden | Container-Nachweis auf einem ARM64-Docker-Host, keine native Desktop-Paketierung |
| macOS ARM64, Python 3.14.6 | vollständige lokale Suite geprüft; 276 bestanden | Entwicklungsrechner, kein unabhängiges Ziel |
| macOS 26.6.2 ARM64-Bundle und `.pkg` | frisch gebaut; Bundle, entpacktes Paket und Ausführung des Inhalts auf isoliertem Volume geprüft | Installer-Beleg nicht geprüft; Paket unsigniert und öffentliche Signierung nicht nachgewiesen |
| macOS Intel | eigener passender Build erforderlich | kein aktueller Testnachweis in diesem Durchgang |
| Windows | Python-/PyInstaller-Wege beschrieben | hier nicht nativ geprüft |
| LibreOffice-Vorschau | Beispielbilder aus dem Renderlauf | kein Microsoft-Word-Test |
| Microsoft Word 16.112.3 unter macOS | repräsentative direkte und referenzbasierte Dokumente nach Feldaktualisierung geprüft | eine Programmversion und die lokal verfügbaren Schriften |

Betriebssystemunabhängiger Python-Code bedeutet nicht, dass Schriftverfügbarkeit, Paketierung oder Seitenumbrüche überall gleich sind. Erfasse bei einer neuen Prüfung die konkreten Versionen und die verwendeten Beispieldateien. Siehe [Testnachweise](../engineering/testing.md).


---

[Dokumentationsübersicht](README.md)

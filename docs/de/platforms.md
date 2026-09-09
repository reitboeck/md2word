# md2word Plattformen und Nachweise

[English](../en/platforms.md) | [Deutsch](../de/platforms.md)


Stand: 9. September 2026. „Deklariert“ bezeichnet eine Eigenschaft der Paketmetadaten, „vorhanden“ ein lokales Artefakt und „geprüft“ einen beschriebenen Nachweis. Diese Zustände sind nicht austauschbar.

| Umgebung | Stand | Grenze |
| --- | --- | --- |
| Python ab 3.9 | in `pyproject.toml` deklariert | keine hier vollständig geprüfte Versionsmatrix |
| macOS, Python 3.14.6 | lokale Testsuite geprüft | kein unabhängiger Zielrechner |
| Python 3.9.6 | in älterer README als getestet vermerkt | bei dieser Dokumentationsarbeit nicht wiederholt |
| macOS ARM64-Bundle und `.pkg` | lokale Ausgaben vorhanden | nicht frisch gebaut oder installiert; öffentliche Signierung nicht nachgewiesen |
| macOS Intel | eigener passender Build erforderlich | kein aktueller Testnachweis in diesem Durchgang |
| Windows und Linux | Python-/PyInstaller-Wege beschrieben | hier weder gebaut noch nativ geprüft |
| LibreOffice-Vorschau | Beispielbilder aus dem Renderlauf | kein Microsoft-Word-Test |
| Microsoft Word | Ziel ist bearbeitbares OOXML | native Sichtprüfung dieser Überarbeitung offen |

Betriebssystemunabhängiger Python-Code bedeutet nicht, dass Schriftverfügbarkeit, Paketierung oder Seitenumbrüche überall gleich sind. Erfasse bei einer neuen Prüfung die konkreten Versionen und die verwendeten Beispieldateien. Siehe [Testnachweise](../engineering/testing.md).


---

[Dokumentationsübersicht](README.md)

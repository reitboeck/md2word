# md2word installieren

[English](../en/installation.md) | [Deutsch](../de/installation.md)


md2word ist ein Terminalprogramm. Zum Konvertieren braucht es weder Microsoft Word noch Pandoc. Word oder ein kompatibles Textprogramm wird benötigt, um das Ergebnis anzusehen und zu bearbeiten.

## Aus dem Repository installieren

Die Paketmetadaten verlangen Python 3.9 oder neuer. Der aktuelle lokale Prüflauf verwendet Python 3.14.6 auf macOS; weitere Systeme sind in der [Plattformübersicht](platforms.md) eingeordnet.

Klonen oder das GitHub-Quellarchiv entpacken und im Projektordner ein Terminal öffnen. Ein Quellarchiv benötigt für die folgenden Python-Schritte kein Git.

```shell
git clone https://github.com/indianerbande/md2word.git
cd md2word
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install .
md2word --version
md2word examples/quickstart/report-de.md --theme classic --output-dir build/examples
```

Unter Windows verwende `python` statt `python3` und aktiviere die Umgebung in PowerShell mit `.venv\Scripts\Activate.ps1`. Falls Aktivierung durch eine Unternehmensrichtlinie gesperrt ist, nutze direkt die Umgebung:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install .
.venv\Scripts\python.exe -m md2word examples/quickstart/report-de.md --theme classic --output-dir build/examples
```

Die erzeugte Datei liegt unter `build/examples/report-de.docx`. Für Wiederholungen wähle ein neues Ziel oder ergänze bewusst `--force`.

## Alternativen

Mit bereits installiertem pipx macht `pipx install .` den Befehl in einer eigenen Umgebung verfügbar. Für die Arbeit direkt am Quelltext genügt `python3 -m pip install -r requirements.txt`, danach `python3 -m md2word datei.md` aus dem Projektordner. Für Entwicklung verwende die [Build-Anleitung](build-from-source.md).

## Eigenständiges Programm und macOS-Paket

Ein PyInstaller-Bundle enthält die Python-Laufzeit. Auf dem Zielrechner ist dafür keine eigene Python-Installation nötig. Ein macOS-`.pkg` installiert das Bundle nach `/usr/local/lib/md2word/` und den Befehls-Symlink nach `/usr/local/bin/md2word`.

Im lokalen Entwicklungsstand liegt ein frisch geprüftes, aber unsigniertes ARM64-Paket. Das ist keine Zusage eines veröffentlichten Downloads. Architektur, Herkunft und Signatur eines erhaltenen Pakets müssen zum Zielrechner passen. Die Erstellung und die noch offenen Auslieferungsprüfungen stehen unter [Build](build-from-source.md) und [Projektstatus](project-status.md). Diese Anleitung verändert keine Gatekeeper- oder Unternehmensrichtlinien.

## SVG als optionale Erweiterung

```shell
python3 -m pip install ".[svg]"
```

Die Erweiterung nutzt CairoSVG und benötigt dessen native Cairo-Abhängigkeit. Die passende Systeminstallation ist von der Plattform abhängig. Ohne Erweiterung werden SVG-Bilder mit Hinweis ausgelassen. Auch mit Erweiterung ist SVG kein natives Ausgabeformat dieses Konverters: Es wird vor dem Einbetten in PNG umgewandelt.

## Aktualisieren und entfernen

Nach einem bewusst gewählten neuen Quellstand installiere erneut mit `python3 -m pip install .` in derselben Umgebung. Für pipx verwende `pipx reinstall md2word`, sofern dessen gespeicherte Quelle noch stimmt. Prüfe anschließend `md2word --version` und ein eigenes Beispieldokument.

Ein Python-Paket entfernst du in seiner Umgebung mit `python3 -m pip uninstall md2word`, eine pipx-Installation mit `pipx uninstall md2word`. Ein macOS-Paket verwaltet dagegen die beiden oben genannten Systempfade; Python-Deinstallation entfernt es nicht. Die genaue manuelle Entfernung ist in der [Build-Anleitung](build-from-source.md) beschrieben.


---

[Dokumentationsübersicht](README.md)

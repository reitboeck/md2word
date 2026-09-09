# md2word Sicherheit und Meldungen

[English](SECURITY.md) | [Deutsch](SECURITY.de.md)


Diese Seite beschreibt die beobachteten Grenzen des lokalen Konverters. Sie ist kein Sicherheitsaudit und keine Zusage einer Reaktionsfrist.

## Vertrauensgrenzen

Markdown kann lokale Dateien als Bilder referenzieren, auch außerhalb seines eigenen Ordners. Remote-Bilder werden standardmäßig geladen. Referenzdokumente können Metadaten und weitere Paketbestandteile enthalten, die durch die Inhaltsentfernung nicht bereinigt werden. Optionales SVG wird von einer zusätzlichen Bibliothek verarbeitet.

`--no-remote-images` unterbindet den direkten Remote-Bildpfad. Es isoliert weder lokale Dateien noch sämtliche Ressourcen einer optionalen SVG-Verarbeitung. `--strip-html` entfernt rohe HTML-Tokens und ist keine Sandbox. Für einen Dienst mit fremden Uploads müssen Dateisystem-, Netzwerk- und Ressourcenbegrenzung außerhalb des Konverters entworfen und geprüft werden.

Die CLI weist ein Ziel zurück, das auf die Quelle zeigt, auch über Symlinks oder Hardlinks und bevor `--force` greift. Niedrigere Python-Funktionen speichern direkt zum übergebenen Ziel; wer sie aufruft, bleibt für sichere Pfade verantwortlich.

## Eine Schwachstelle vertraulich melden

Veröffentliche keine sensiblen Beispieldateien, Zugangsdaten oder ausnutzbaren Details in einem öffentlichen Issue. Nutze die [private Schwachstellenmeldung von GitHub](https://github.com/indianerbande/md2word/security/advisories/new). GitHub beschränkt den Bericht auf die meldende Person und die Repository-Verantwortlichen. Die Paketmetadaten nennen außerdem `md2word@indianerbande.de` als Projektkontakt; sende dorthin keine vertraulichen Anhänge, bevor ein geschützter Übertragungsweg vereinbart ist.

Hilfreich sind Version/Commit, Betriebssystem, genauer Aufruf, Auswirkungen und eine möglichst kleine synthetische Reproduktion. Für ältere Versionen, Reaktionszeiten oder bereitgestellte Korrekturpakete besteht in dieser Dokumentation keine Wartungszusage. Der [Projektstatus](docs/de/project-status.md) beschreibt den geprüften Quellstand.

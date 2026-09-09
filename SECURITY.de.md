# md2word Sicherheit und Meldungen

[English](SECURITY.md) | [Deutsch](SECURITY.de.md)


Diese Seite beschreibt die beobachteten Grenzen des lokalen Konverters. Sie ist kein Sicherheitsaudit und keine Zusage einer überwachten Meldestelle oder Reaktionsfrist.

## Vertrauensgrenzen

Markdown kann lokale Dateien als Bilder referenzieren, auch außerhalb seines eigenen Ordners. Remote-Bilder werden standardmäßig geladen. Referenzdokumente können Metadaten und weitere Paketbestandteile enthalten, die durch die Inhaltsentfernung nicht bereinigt werden. Optionales SVG wird von einer zusätzlichen Bibliothek verarbeitet.

`--no-remote-images` unterbindet den direkten Remote-Bildpfad. Es isoliert weder lokale Dateien noch sämtliche Ressourcen einer optionalen SVG-Verarbeitung. `--strip-html` entfernt rohe HTML-Tokens und ist keine Sandbox. Für einen Dienst mit fremden Uploads müssen Dateisystem-, Netzwerk- und Ressourcenbegrenzung außerhalb des Konverters entworfen und geprüft werden.

Mit `--force` muss das Ziel von der Quelle verschieden sein. Der aktuelle Schutz verhindert nicht zuverlässig das Überschreiben der Quelle, wenn sie als Ziel angegeben wird. Dieser Befund steht in der [Aufgabenliste](docs/engineering/roadmap.md).

## Ein Problem vertraulich abstimmen

Veröffentliche keine sensiblen Beispieldateien, Zugangsdaten oder ausnutzbaren Details in einem öffentlichen Issue. Die Paketmetadaten nennen `md2word@indianerbande.de` als Projektkontakt. Frage dort zunächst ohne vertrauliche Anhänge nach einem geeigneten privaten Meldeweg. Die Erreichbarkeit, Verschlüsselung und Überwachung dieser Adresse wurden hier nicht überprüft. Eine aktivierte private GitHub-Meldestelle ist ebenfalls nicht verifiziert und wird daher nicht als verfügbar beworben.

Für einen vereinbarten privaten Bericht sind Version/Commit, Betriebssystem, genauer Aufruf, Auswirkungen und eine möglichst kleine synthetische Reproduktion hilfreich. Für ältere Versionen, Reaktionszeiten oder bereitgestellte Korrekturpakete besteht in dieser Dokumentation keine Wartungszusage. Der [Projektstatus](docs/de/project-status.md) beschreibt den geprüften Quellstand.

# Projektzentrale

Die vollständige Oberfläche mit Aufgaben, Projekten, Meilensteinen, Arbeitszeiten und Auswertungen liegt als HTML/CSS/JavaScript auf `iwr-projektzentrale.systeme.io`. Das Google Sheet ist die führende Datenbank für diese Inhalte. GitHub enthält Quellcode, keine zweite Aufgabenverwaltung.

## Aufbau

- `dist/index.html`, `dist/style.css`, `dist/app.js`: entwickelbare lokale Vorschau.
- `scripts/build-systeme.py`: erzeugt `dist/systeme.html`, einen vollständigen HTML-Block für die Systeme.io-Seite. Vor dem Einfügen `__PZ_API_ENDPOINT__` durch die tatsächlich bereitgestellte API-URL ersetzen.
- `apps-script/Code.gs`: an das Google Sheet gebundener Adapter. `doPost` liest und schreibt die `App_*`-Tabellen nach Prüfung eines Zugangsschlüssels. `Index.html` ist nur die private Ansicht des Eigentümers zur Verwaltung der Verbindung.

Der öffentliche Systeme.io-Code enthält keinen Zugangsschlüssel. Er wird einmal in der Oberfläche eingegeben und nur in `sessionStorage` des jeweiligen Browsers gehalten. Der Schlüssel gewährt Lese- und Schreibzugriff auf alle App-Daten im Sheet und darf nicht weitergegeben oder in den Quellcode geschrieben werden. Ein öffentlicher Apps-Script-Endpunkt, der als Eigentümer läuft, erfordert eine bewusste Freigabe. Bis dahin bleibt der existierende private Endpunkt unverändert.

## Datenpflege

Die `App_*`-Tabellen im bestehenden Google Sheet sind die einzige Datenbasis der PZ. Der Adapter prüft Datensätze, lehnt konkurrierende Schreibvorgänge ab und schreibt vor Änderungen eine wiederherstellbare Sicherung nach `App_Backups`. Andere Tabellen im Sheet werden nicht als zweite Aufgabenliste kopiert. Persönliche Sheet-Daten gehören nicht in GitHub.

Arbeitszeit lässt sich starten, stoppen oder nachtragen und wird nach Eigen, Gemeinsam und KI für Tag, Woche und Monat ausgewertet. Ein offener Eintrag hat keine berechnete Dauer, bis das Ende bestätigt wurde.

## Entwicklung

`python3 scripts/build-apps-script.py` erzeugt die private Apps-Script-Ansicht nach Änderungen an `dist/app.js` oder `dist/style.css`. `python3 scripts/build-systeme.py` erzeugt den Systeme.io-Block. Danach `node --test tests/*.test.cjs` und die Syntax des eingebetteten JavaScripts prüfen.

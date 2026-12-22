# Wenn etwas schiefgeht

Suche unten nach der angezeigten Meldung. Jeder Abschnitt erklärt in einfachen Worten, was sie bedeutet und was du tun kannst.

## Fehler auf einen Blick

Wenn ein Aufruf nicht funktioniert, bricht dein Skript mit einem Fehler ab, der einen kurzen Code enthält. Python und Node zeigen einen `CoveError` an, und das Terminal gibt `cove: <code>: <message>` aus.

| Code | Was er bedeutet | Was zu tun ist |
| --- | --- | --- |
| `permission-denied` | Du (oder die Person, die das Skript nutzt) hast eine Berechtigung abgelehnt. | Aktiviere sie unter Einstellungen › Apps › Cove. [Mehr](#permission-denied) |
| `needs-foreground` | Die Methode zeigt etwas auf dem Bildschirm an, aber Cove ist nicht geöffnet. | Öffne Cove und führe das Skript dort aus. [Mehr](#needs-foreground) |
| `capability-unavailable` | Dieses Gerät oder diese iOS-Version unterstützt das nicht. | Prüfe es mit `cove methods`. [Mehr](#capability-unavailable) |
| `timeout` | Es hat zu lange gedauert, daher hat Cove den Vorgang beendet. | Versuche es erneut oder gib dem Aufruf mehr Zeit. [Mehr](#timeout) |
| `invalid-input` | Ein übergebener Wert fehlt, ist falsch geschrieben oder hat den falschen Typ. | Vergleiche ihn mit der Seite der Methode in der Referenz. [Mehr](#invalid-input) |
| `busy` | Etwas anderes verwendet diese Funktion gerade. | Warte einen Moment und versuche es erneut. |
| `cancelled` | Das Programm hat den Aufruf abgebrochen: Ctrl+C oder es wurde zuerst beendet. | Verwende in Node `await` für jeden Aufruf. |
| `unknown-method` | Diese Cove-Version hat diese Methode nicht. | Prüfe die Schreibweise oder aktualisiere Cove. |
| `native-error` | iOS hat ein Problem gemeldet. | Lies die Meldung: Sie gibt wieder, was iOS gemeldet hat. |
| `needs-app` | Das Skript läuft außerhalb von Cove. | Führe es in Cove aus. [Mehr](#needs-app) |

Das Tippen auf Abbrechen in einem Dialog oder einer Auswahl ist kein Fehler. Der Aufruf gibt in Python `None` und in Node `null` zurück – prüfe also darauf.

<a id="permission-denied"></a>

## `permission-denied`: Du hast abgelehnt

iOS fragt einmal nach, bevor Cove auf private Daten zugreifen darf: deine Kalender, Erinnerungen, Kontakte, Fotos, deinen Standort, die Kamera, das Mikrofon usw. Wenn du auf Nicht erlauben getippt hast, schlägt jeder spätere Aufruf mit `permission-denied` fehl, und iOS fragt nicht erneut nach.

Um das zu beheben, öffne die Einstellungen-App, gehe zu **Apps › Cove** und aktiviere die Berechtigung. Führe das Skript danach erneut aus.

> Eine Berechtigung wird nur abgefragt, während Cove auf dem Bildschirm geöffnet ist. Führe ein neues Skript einmal in Cove aus und beantworte die Fragen, bevor du es über ein Widget oder einen Kurzbefehl startest.

<a id="terminal-approval"></a>

## Das Terminal fragt „Terminalprogrammen erlauben, … zu verwenden?“

Im Terminal von Cove kann jedes Linux-Programm ausgeführt werden, einschließlich Programmen, die du selbst installiert hast. Wenn also ein Terminalprogramm zum ersten Mal mit `cove call` auf eine Art privater Daten zugreift – etwa auf deinen Kalender –, fragt Cove dich einmalig. Deine Antwort wird für diese Datenart gespeichert.

- Python- und Node-Skripte in Cove (`python3`, `node`, die Taste Ausführen) fragen nicht nach. Das tun nur andere Terminalprogramme.
- Deine Antworten ansehen: `cove call app.terminalAccess.list`.
- Meinung ändern: `cove call app.terminalAccess.reset` vergisst alle Antworten, sodass du beim nächsten Mal erneut gefragt wirst. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` vergisst nur eine.

Wenn du abgelehnt hast, schlägt der Aufruf mit `permission-denied` fehl.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove ist nicht auf dem Bildschirm

Einige Methoden zeigen etwas an: Hinweise, Listen, Auswahlen, die Kamera oder das Teilen-Menü. Andere benötigen Cove aus anderen Gründen auf dem Bildschirm, etwa für deinen aktuellen Standort oder das Lesen der Zwischenablage. Sie funktionieren nur, während Cove geöffnet ist.

Skripte, die über eine Widget-Taste, ein Aktualisierungsskript eines Widgets oder eine Kurzbefehle-Aktion gestartet werden, die Cove nicht öffnet, laufen ohne Fenster. Dort schlagen diese Methoden mit `needs-foreground` fehl.

- Führe das Skript stattdessen in Cove aus, mit ▶ oder im Terminal.
- Verwende in Kurzbefehlen **Befehl in Cove ausführen**: Dadurch wird Cove zuerst geöffnet.
- Oder prüfe zuerst und mache etwas Unauffälligeres, wie eine Mitteilung. `app.capabilities.get` sagt dir, was gerade funktioniert. Siehe [Vordergrund und Hintergrund](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: Dieses Gerät kann das nicht

Die Methode existiert, aber dieses Gerät oder diese iOS-Version kann sie nicht ausführen. Häufige Gründe:

- Dem Gerät fehlt die Hardware: Ein iPad kann keine NFC-Tags lesen oder haptische Muster abspielen, und der Simulator hat keine Kamera.
- iOS ist zu alt: On-Device-KI (`ai.local`), Übersetzung (`ai.translate`) und Wecker (`pim.alarm`) erfordern iOS 26 oder neuer.
- Eine Einstellung ist deaktiviert: Für On-Device-KI muss Apple Intelligence in den Einstellungen aktiviert sein.
- Es gibt keine Internetverbindung: Wetter und Karten benötigen eine Verbindung.

Gib `cove methods` im Terminal ein, um jede Methode zu sehen und ob sie auf diesem Gerät gerade funktioniert. In einem Skript liefert `app.capabilities.get` dieselbe Liste samt Begründung. Die [Beispiele](examples.md) überspringen eine fehlende Funktion mit einer kurzen Meldung – du kannst dir dort abschauen, wie sie das lösen.

<a id="timeout"></a>

## `timeout`: Es hat zu lange gedauert

Jede Methode hat ein Zeitlimit, damit ein Skript niemals endlos wartet. Hinweise und Auswahlen warten bis zu zehn Minuten auf dich, die meisten anderen Aufrufe 30 Sekunden. Auf der Seite jeder Methode in der Referenz steht ihr jeweiliges Limit.

- Versuche es erneut: Ein langsames Netzwerk oder ein ausgelastetes Gerät ist oft der Grund.
- Webseiten (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` und iCloud-Downloads akzeptieren einen Parameter `timeout`: Gib ihnen mehr Sekunden.

<a id="invalid-input"></a>

## `invalid-input`: Ein Wert ist falsch

Ein Parameter fehlt, ist falsch geschrieben oder hat den falschen Typ (Text, wo eine Zahl hingehört). Prüfe zuerst Folgendes:

- Namen: Python verwendet Unterstriche (`start_date`), Node verwendet camelCase in einem Objekt (`{ startDate }`), und das Terminal verwendet dieselben Namen wie Node, in JSON.
- Datumsangaben sind Text wie `2026-12-15` oder `2026-12-15T09:30`.
- Setze das JSON im Terminal in einfache Anführungszeichen: `cove call ui.toast '{"text":"Hi"}'`.

Die Fehlermeldung nennt den Parameter. Die Seite jeder Methode in der [Referenz](reference/index.md) listet ihre Parameter auf.

## Mitteilungen werden nicht angezeigt

- Mitteilungen könnten für Cove deaktiviert sein. Prüfe Einstellungen › Apps › Cove › Mitteilungen oder führe `cove call extension.notification.getStatus` aus.
- Ein Fokus wie Nicht stören oder Schlafen könnte sie ausblenden.
- Eine Mitteilung mit `delay` oder `date` erscheint später. `extension.notification.getPending` listet alle noch wartenden auf.
- Ein erneutes Senden mit derselben `id` ersetzt die vorherige Mitteilung, statt eine weitere hinzuzufügen.

<a id="files"></a>

## Wo sind meine Dateien?

Dateien, die das SDK für dich erstellt – wie ausgewählte Fotos, Scans, Aufnahmen und Screenshots von Webseiten –, landen in einem Ordner namens `Cove SDK` im Home-Ordner des Terminals: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` usw. Methoden geben den vollständigen Pfad jeder Datei zurück, und dieser Pfad funktioniert in Python, Node und im Terminal.

Die Dateien-App zeigt diesen Ordner nicht an. Um eine Datei zu behalten, verschiebe sie in den Ordner von Cove oder in ein Projekt, oder lass die Person sie mit `data.fileExport.save` sichern. Lösche Dateien, die du nicht mehr brauchst.

Wenn du einer Methode einen Dateipfad übergibst, ist ein vollständiger Pfad am sichersten. Relative Pfade werden unter [Dateien und Pfade](concepts.md#files-and-paths) erklärt.

<a id="needs-app"></a>

## `needs-app` oder „No module named cove“

Das Modul `cove` funktioniert nur innerhalb von Cove auf dem iPhone und iPad.

- Auf einem Computer kann es nicht funktionieren: Dort gibt es kein Gerät, mit dem es sprechen kann. Schreibe das Skript auf dem Computer und führe es dann in Cove aus.
- Führe nicht `pip install cove` oder `npm install cove` aus. Das sind Pakete anderer Leute mit demselben Namen. Das eigene Modul von Cove ist bereits vorhanden.
- Im Terminal von Cove hat das Linux-Programm `node-linux` das Modul nicht (`python3-linux` hingegen schon). Verwende `python3` oder `node` von Cove oder `cove call` aus jedem anderen Linux-Programm.

## Immer noch nicht weitergekommen?

- Führe `cove methods` und `cove call app.capabilities.get` aus und schau dir an, was sie über die Methode sagen.
- Probiere das passende [Beispiel](examples.md) aus. Wenn es funktioniert, vergleiche es mit deinem Skript.
- Frag uns: [Support](https://coveide.app/support/).

# Konzepte

Diese Seite erklärt, wie das Cove SDK funktioniert: wie ein Aufruf abläuft, was schiefgehen kann, welche Berechtigungen nötig sind, was im Hintergrund läuft und wo Dateien landen. Lies sie einmal durch – die Anleitungen und die Referenz bauen darauf auf.

## Wie ein Aufruf funktioniert

Jede Methode hat einen vollständigen Namen, zum Beispiel `pim.calendar.getEvents`. Cove führt eine einzige Tabelle dieser Methoden. Python, Node und das Terminal greifen auf dieselbe Tabelle zu, sodass sich jede Methode überall gleich verhält.

- **Python** (Cove Python: `python3` im Terminal von Cove, die Run-Taste, Notebooks, die Kurzbefehle-Aktionen): `import cove`. Ein Aufruf wartet, bis er abgeschlossen ist, und gibt das Ergebnis zurück. Namen verwenden Unterstriche (`cove.pim.calendar.get_events`) und jeder Parameter wird benannt (`start_date="2026-12-15"`). Während ein Aufruf wartet, laufen andere Python-Threads weiter.
- **Node** (Cove Node: `node` im Terminal von Cove und über die Run-Taste): `import { pim } from 'cove'` oder `const { pim } = require('cove')`. Ein Aufruf gibt ein Promise zurück. Namen verwenden camelCase und die Parameter bilden ein Objekt (`{ startDate: '2026-12-15' }`).
- **Das Terminal**: `cove call <method> '<json>'` gibt das Ergebnis als JSON aus, direkt bereit für `jq`. Ist das Ergebnis null (Abbruch, nichts gefunden), wird nichts ausgegeben, sodass `[ -z "$answer" ]` das erkennt. Es funktioniert aus jeder Sprache und jedem Linux-Programm heraus. Der Exit-Code ist 0 bei Erfolg, 1 bei Fehlschlag, 2 bei falschem Methodennamen oder falschen Parametern und 130 nach Strg+C. Zwei Kurzbefehle: `cove notify "Title" "Text"` und `cove methods`.

Parameter und Ergebnisse sind JSON, eine einfache Art, Daten als Text darzustellen: Text, Zahlen, true und false, Listen und Objekte. Datumsangaben sind ISO-8601-Text, wie `2026-12-15` oder `2026-12-15T09:30` (Ortszeit ohne Zeitzone).

Die meistgenutzten Methoden haben in Python und Node Kurznamen: `cove.notify`, `cove.speak`, `cove.copy` und `cove.paste`.

Das Modul `cove` wird mit Cove mitgeliefert und passt immer zur App. Installiere kein Paket namens `cove` über `pip install` oder `npm install` – das eigene Modul von Cove wird ohnehin zuerst gefunden. Wenn dein Cove neuer ist als eine Methode, die du im Modul brauchst, rufe sie über ihren Namen auf: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` in Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` in Node.

Das Modul funktioniert nur innerhalb von Cove auf iPhone und iPad (`python3`, `python3-linux` und Cove `node`). Auf einem Computer oder im Linux-`node-linux` löst es den Fehler `needs-app` aus. Andere Linux-Programme können `cove call` nutzen.

<a id="errors"></a>

## Fehler

Ein fehlgeschlagener Aufruf löst in Python `cove.CoveError` und in Node `CoveError` aus. Im Terminal gibt `cove call` `cove: <code>: <message>` aus. Der Fehler enthält einen `code`, eine Meldung und `retryable`, was angibt, ob ein späterer Versuch Erfolg haben könnte.

| Code | Was passiert ist | Wiederholbar |
| --- | --- | --- |
| `permission-denied` | Die Nutzerin oder der Nutzer hat es nicht erlaubt (Systemberechtigung oder Terminal-Zugriff). | nein |
| `needs-foreground` | Cove muss auf dem Bildschirm geöffnet sein, ist es aber nicht (Widget-Taste, Kurzbefehl im Hintergrund). | ja |
| `capability-unavailable` | Dieses Gerät oder System kann es nicht: keine Kamera, älteres iOS, Apple Intelligence aus, kein Netzwerk. | nein |
| `invalid-input` | Ein Parameter fehlt, hat den falschen Typ oder einen unzulässigen Wert. | nein |
| `busy` | Etwas anderes nutzt es gerade. | ja |
| `timeout` | Es hat länger gedauert als erlaubt. Cove hat abgebrochen. | ja |
| `cancelled` | Das Programm hat abgebrochen: Strg+C, oder das Programm wurde zuerst beendet. | nein |
| `unknown-method` | Keine solche Methode in diesem Cove. Cove aktualisieren oder Namen prüfen. | nein |
| `native-error` | iOS hat einen Fehler gemeldet. Die Meldung sagt, was passiert ist. | nein |
| `needs-app` | Das Modul läuft außerhalb von Cove. | nein |

Was bei jedem Fehler zu tun ist, einfach erklärt: [Wenn etwas schiefgeht](troubleshooting.md).

Ein Abbruch durch die Nutzerin oder den Nutzer ist kein Fehler. Wenn jemand in einem Dialog auf Abbrechen tippt oder eine Auswahl bzw. das Teilen-Menü schließt, gibt der Aufruf in Python `None` und in Node `null` zurück. Prüfe immer darauf.

```python
import cove

try:
    photo = cove.media.photo_picker.pick_single()
    if photo is None:
        print("No photo chosen.")
except cove.CoveError as error:
    if error.code == "needs-foreground":
        print("Open Cove and run this again.")
    else:
        raise
```

## Abbrechen mit Strg+C

Drückst du im Terminal Strg+C, während ein Aufruf wartet, wird auch der Aufruf abgebrochen: Ein geöffneter Dialog schließt sich, die Sprachausgabe stoppt, eine Webseite lädt nicht weiter. In Python erhältst du den üblichen `KeyboardInterrupt`. `cove call` beendet sich mit 130. Wenn ein Node-Programm endet, werden seine offenen Aufrufe abgebrochen.

Jede Methode hat außerdem ein Zeitlimit. Läuft es ab, bricht Cove den Aufruf ab und er schlägt mit `timeout` fehl. Dialoge und Auswahlen warten bis zu zehn Minuten; die meisten anderen Aufrufe 30 Sekunden. In der Referenz steht das Limit jeder Methode.

## Berechtigungen

Methoden, die persönliche Daten lesen oder Hardware nutzen, benötigen beim ersten Mal die Systemberechtigung: Kalender, Erinnerungen, Kontakte, Standort, Fotos, Kamera, Mikrofon, Spracherkennung, Mitteilungen, Bewegung & Fitness, Bluetooth, Health und Wecker. In der Referenz steht, welche Berechtigung jede Methode braucht.

- Der erste Aufruf zeigt die Systemabfrage. Führe diesen ersten Aufruf durch, während Cove auf dem Bildschirm geöffnet ist, etwa indem du das Skript einmal aus dem Editor startest.
- Lehnt die Nutzerin oder der Nutzer ab, schlagen Aufrufe mit `permission-denied` fehl. Die Einstellung lässt sich unter Einstellungen › Apps › Cove ändern.
- Manche Bereiche haben eine Methode, die nur nachfragt, wie `pim.calendar.requestAccess`. Du brauchst sie nicht: Jeder Aufruf fragt bei Bedarf selbst.

Skripte in Cove gehören dir, daher fragt Cove nicht für jedes Skript erneut. iOS entscheidet einmal für ganz Cove.

### Einmalige Freigabe für das Terminal

Im Terminal von Cove kann jedes Linux-Programm laufen, auch selbst installierte Pakete. Wenn ein Terminal-Programm (`cove call` oder ein Programm, das es aufruft) zum ersten Mal auf eine Art persönlicher Daten zugreift – etwa deinen Kalender oder deinen Standort –, fragt Cove dich: „Allow terminal programs to use calendar?“. Deine Antwort wird für diese Datenart gespeichert.

- Programme in Cove Python und Cove Node (`python3`, `node`, die Run-Taste) brauchen das nicht; nur andere Terminal-Programme.
- Sieh dir deine Antworten mit `cove call app.terminalAccess.list` an. Lösche sie mit `cove call app.terminalAccess.reset`, damit du erneut gefragt wirst.
- Hast du abgelehnt, schlägt der Aufruf mit `permission-denied` fehl. Die Abfrage erfordert Cove auf dem Bildschirm; ohne sie schlägt der Aufruf mit `needs-foreground` fehl.

<a id="foreground-and-background"></a>

## Vorder- und Hintergrund

Manche Methoden zeigen etwas auf dem Bildschirm an: Dialoge, Listen, Auswahlen, das Teilen-Menü, die Kamera, Dateivorschauen. Andere brauchen Cove aus anderen Gründen auf dem Bildschirm, etwa für den aktuellen Standort. Sie funktionieren nur, solange Cove auf dem Bildschirm geöffnet ist.

Skripte können auch ohne Fenster laufen: über eine Kurzbefehle-Aktion, die Cove nicht öffnet, über eine Taste auf einem Home-Bildschirm-Widget oder über das Aktualisierungsskript eines Widgets. Dort schlagen diese Methoden mit `needs-foreground` fehl. Alles andere funktioniert: Mitteilungen, der Kalender (sobald erlaubt), Schreibzugriffe auf die Zwischenablage, der Schlüsselbund, Dateien, Webseiten im Hintergrund, Widgets.

Prüfe vor dem Aufruf. `app.capabilities.get` gibt für jede Methode zurück, ob sie hier und jetzt genutzt werden kann und warum nicht:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Der Grund ist `device` (dieses Gerät hat es nicht), `os` (es braucht ein neueres iOS), `needs-foreground` (Cove ist nicht auf dem Bildschirm) oder `entry` (diese Ausführungsart kann es nicht nutzen). Im Terminal zeigt `cove methods` dieselbe Liste.

<a id="files-and-paths"></a>

## Dateien und Pfade

Dateien, die das SDK für dich erstellt, landen in `~/Cove SDK/<kind>`: dem Ordner Cove SDK im Home-Ordner (`~`) des Terminals, den Linux immer hat, egal welcher Ordner im Editor geöffnet ist. Er liegt innerhalb der App, sodass die Dateien-App ihn nicht anzeigt: Um eine Datei zu behalten, verschiebe sie in den Ordner von Cove oder in ein Projekt, oder lass sie über `data.fileExport.save` speichern. Zum Beispiel:

- `Photos`: ausgewählte Fotos oder die neuesten aus deiner Mediathek.
- `Camera`: aufgenommene Fotos und Videos.
- `Scans`: gescannte Dokumentseiten.
- `Imports`: Dateien, die über die System-Dateiauswahl gewählt wurden.
- `Clipboard`: Bilder aus der Zwischenablage.
- `Recordings`: aufgenommener Ton.

Screenshots von Webseiten (`web.screenshot`) erhalten dort ebenfalls einen Ordner. Methoden geben den vollständigen Pfad jeder Datei zurück. Derselbe Pfad funktioniert in Cove Python, Cove Node und dem Terminal, unabhängig vom geöffneten Ordner. Verschiebe oder lösche diese Dateien, wenn du sie nicht mehr brauchst.

Wenn du einer Methode einen Dateipfad übergibst:

- Vollständige Pfade sind am sichersten: `os.path.abspath("notes.txt")` in Python, `path.resolve('notes.txt')` in Node.
- Parameter, deren Typ in der Referenz `path` ist, werten einen relativen Pfad relativ zum aktuellen Ordner des Programms aus (dem aktuellen Terminal-Ordner bei `cove call`).
- Andere Dateiparameter lesen einen relativen Pfad relativ zum Ordner von Cove (Documents), wie `Scripts/water.py`. Skripte, die über eine Widget-Taste, eine Mitteilung oder einen `cove://run`-Link gestartet werden, funktionieren genauso.
- Vom Terminal aus muss die Datei in einem Ordner liegen, den Cove geöffnet hat (etwa dem eigenen Ordner von Cove oder einem geöffneten Projekt), nicht nur innerhalb von Linux (wie `/tmp`). Der Home-Ordner `~` funktioniert ebenfalls – dort liegen die oben genannten Dateien.

## Woher ein Lauf stammt

Deine Skripte können auch außerhalb des Editors starten: über einen Link, die Taste eines Home-Bildschirm-Widgets, eine angetippte Mitteilung oder Kurzbefehle. Wie das Skript gestartet wurde, erfährt es in `cove.context` (Python) oder `context` (Node). Es wird aus der Umgebungsvariable `COVE_CONTEXT` gelesen, sodass auch Programme in anderen Sprachen darauf zugreifen können. Wenn du ein Skript manuell startest, ist es leer.

| `source` | Gestartet durch | Weitere Felder |
| --- | --- | --- |
| `link` | einen `cove://run?script=...`-Link | `url`, `input` |
| `x-callback-url` | einen `cove://x-callback-url/run?script=...`-Link aus einer anderen App | `url`, `input` |
| `notification` | Tippen auf eine mit `run` gesendete Mitteilung | `notification`: `{ id, action }` |
| `widget` | die Taste eines Widgets oder sein Aktualisierungsskript | `widget`, `action` (`button` oder `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Links:

- `cove://run?script=Scripts/report.py&arg=today` führt das Skript in einem neuen Terminal aus, sodass du die Ausgabe siehst. Wiederhole `arg` für weitere Argumente; sie kommen als `sys.argv[1:]` bzw. `process.argv.slice(2)` an.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` führt es ohne Fenster aus und öffnet `x-success` mit `result=<output>` (`x-error` mit `errorMessage=` bei Fehlschlag). Apps, die x-callback-url unterstützen, können das nutzen.
- Wenn ein Link zum ersten Mal ein Skript nennt, fragt Cove, ob es ausgeführt werden soll. „Immer erlauben“ merkt sich dieses Skript.

Aus Kurzbefehlen heraus starten die Cove-Aktionen „Shell-Befehl ausführen“, „Python-Code ausführen“ und „Python-Skript ausführen“ dein Skript, ohne Cove zu öffnen. Das Skript liest die Eingabe des Kurzbefehls mit `shortcuts.getInput` und setzt das Ergebnis der Aktion mit `shortcuts.setOutput`. Siehe die [Kurzbefehle-Anleitung](guides/shortcuts.md).

## Prüfen, was funktioniert

- `cove methods` im Terminal listet jede Methode auf und zeigt, ob sie gerade nutzbar ist.
- `app.capabilities.get` liefert dasselbe in einem Skript, zusammen mit der SDK-Version und der Systemversion.
- Jeder Referenzeintrag einer Methode nennt, wo sie funktioniert, welche Berechtigung sie braucht, ihr Zeitlimit und die Cove-Version, die sie hinzugefügt hat.

Für alle, die an Cove selbst arbeiten: Das SDK enthält einen Selbsttest in `sdk/tests` im Quellcode von Cove. Er führt jede mögliche Methode in Python, Node und dem Terminal in einem Simulator aus und listet die Prüfungen auf, die nur ein Mensch vornehmen kann.

# Erste Schritte

Dein erstes Cove SDK-Skript ist in wenigen Minuten fertig: Es sendet eine Mitteilung und sagt laut Hallo. Du brauchst nur Cove und sonst nichts: Das `cove`-Modul (der Teil von Cove, mit dem deine Skripte kommunizieren) ist bereits integriert, es muss also nichts installiert werden.

## Python

Erstelle eine Datei namens `hello.py` in einem beliebigen Ordner, den du in Cove geöffnet hast:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Tippe oben rechts im Editor auf ▶ (Ausführen) oder gib `python3 hello.py` im Terminal von Cove ein. Beim ersten Mal fragt iOS, ob Cove Mitteilungen senden darf: Tippe auf „Erlauben“. Danach erscheint die Mitteilung und dein Gerät sagt „Hello from Cove“.

In Python wartet jeder Aufruf, bis er abgeschlossen ist, und gibt das Ergebnis zurück. Namen verwenden Unterstriche, und jeder Parameter (ein Wert, den du an den Aufruf übergibst) ist benannt: `title="..."`.

### Cove Python und Linux Python

Cove enthält zwei Python-Umgebungen, und das `cove`-Modul funktioniert in beiden:

- **Cove Python (`python3`, `pip`, die ▶-Taste „Ausführen“, Notebooks und Kurzbefehle)**: Python 3.14, das nativ in der App läuft. Es startet in Millisekunden, funktioniert offline mit bereits integriertem NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` und `apple_fm_sdk`, und lässt dich reine Python-Pakete mit `pip install` installieren.
- **Linux Python (`python3-linux`, `pip-linux` oder `COVE_PYTHON_DISABLE=1`)**: das vollständige Linux Python in der Terminal-Umgebung von Cove. Nutze es, wenn ein Paket native C-/Rust-Kompilierung oder Linux-Systembibliotheken benötigt oder wenn du mit Dateien außerhalb der Cove-Ordner arbeitest.

## JavaScript und TypeScript

Erstelle eine Datei namens `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Tippe auf ▶ (Ausführen) oder gib `node hello.mjs` im Terminal ein. In Node gibt jeder Aufruf ein Promise zurück – JavaScripts Art zu sagen: „Die Antwort kommt etwas später.“ Schreib `await` vor den Aufruf, um darauf zu warten. Die Parameter werden als einzelnes Objekt übergeben, `{ title: '...' }`. Mit der Endung `.mjs` kannst du `await` direkt auf oberster Ebene der Datei verwenden. In einer `.js`-Datei nutzt du `const { notify } = require('cove')` innerhalb einer `async`-Funktion. Du bevorzugst TypeScript? Nenne die Datei `hello.ts`: Cove führt sie direkt so aus, und der Editor kennt die Typen jeder Methode.

## Das Terminal

Jedes Programm im Terminal von Cove kann das SDK über `cove call` nutzen – so funktioniert es auch aus Bash, PHP, Ruby und Linux-Programmen heraus:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` nimmt den vollständigen Namen der Methode sowie ihre Parameter als JSON (als Text geschriebene Daten wie `{"text":"Hi"}`) entgegen und gibt das Ergebnis als JSON aus. Wenn es kein Ergebnis gibt (`null`, zum Beispiel nach „Abbrechen“), wird nichts ausgegeben. `cove methods` listet jede Methode auf und zeigt an, ob sie gerade verwendet werden kann.

## Eine Frage stellen

Dialoge funktionieren genauso. Dieses Skript fragt nach deinem Namen und begrüßt dich:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

Wenn du auf „Abbrechen“ tippst, gibt der Aufruf in Python `None` und in Node `null` zurück. Das ist kein Fehler.

## Wenn etwas schiefgeht

Ein Aufruf, der nicht funktioniert, löst einen Fehler mit einem Code aus, der den Grund nennt:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

Die häufigsten Codes sind `permission-denied` (du hast eine Berechtigung abgelehnt; ändere das unter Einstellungen › Apps › Cove) und `needs-foreground` (die Methode zeigt etwas auf dem Bildschirm an, daher muss Cove geöffnet sein). Alle Codes – verständlich erklärt und mit Lösungshinweisen – findest du unter [Wenn etwas schiefgeht](troubleshooting.md).

## Sofort ausführbare Beispiele

Cove bringt kurze Beispielskripte für jeden Teil des SDK mit. Wähle in Cove **Datei › Beispiele öffnen** (oder halte das Cove-Symbol gedrückt und wähle **Beispiele & Kurse**), öffne den Ordner `cove-sdk`, öffne eine Datei und tippe auf ▶. Unter [Beispiele](examples.md) sind alle aufgelistet, inklusive Beschreibung und der eventuell abgefragten Berechtigung.

- `hello_device.py`: die obigen Skripte in einer Datei: Geräteinformationen, ein spürbares Tippen, ein gesprochener Satz.
- `dialogs.py`: Textfelder, Listen, Daten, Hinweise und Banner.
- `notifications.py`: eine Mitteilung mit Tasten, die das Skript beim Antippen erneut ausführt.
- `device_status.sh`: dasselbe aus Bash heraus, mit `cove call` und `jq`.

Jedes Beispiel fängt Funktionen, die das Gerät nicht hat (ein Simulator hat zum Beispiel keine Kamera), mit einer kurzen Meldung ab, sodass du alle ausführen kannst.

## Nächste Schritte

- Ein Widget für den Home-Bildschirm erstellen: [Wasser-Widget](guides/water-widget.md).
- Jeden Morgen die heutigen Termine abrufen: [Morgen-Agenda](guides/morning-agenda.md).
- Ein Skript über Kurzbefehle oder Siri ausführen: [Kurzbefehle](guides/shortcuts.md).
- Mit Apples eigenem Python-Paket mit dem lokalen Modell auf dem Gerät sprechen – derselbe Code wie auf dem Mac: [Apples Python-Paket (apple_fm_sdk)](apple-foundation-models.md).
- Einen KI-Assistenten Skripte für dich schreiben lassen: Führe **Cove SDK: Add Instructions for AI to This Project** über die Befehlspalette aus oder lies [Verwendung mit KI-Assistenten](ai-assistants.md).
- Diese Dokumentation direkt aus Cove öffnen: Führe **Cove SDK: Open Documentation** über die Befehlspalette oder das Hilfe-Menü aus. Sie öffnet sich auf der Website in deiner Sprache – oder offline als integrierte englische Kopie in Cove.
- Alle Methoden ansehen: [Referenz](reference/index.md).

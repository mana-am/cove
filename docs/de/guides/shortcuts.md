# Skripte über Kurzbefehle und Links starten

Mit den Cove-Aktionen in „Kurzbefehle“ laufen deine Python-, Node- und Shell-Skripte, ohne Cove zu öffnen. Mit `shortcuts.getInput` und `shortcuts.setOutput` übergibst du Text und gibst ihn zurück. `shortcuts.run` startet einen Kurzbefehl aus einem Skript heraus. Links mit `cove://run` können von überall ein Skript starten.

## Cove-Aktionen in „Kurzbefehle“

| Aktion | Funktion |
| --- | --- |
| **Python-Code ausführen** | Führt den eingegebenen Code in Cove Python aus, ohne Cove zu öffnen. Argumente landen in `sys.argv[1:]`. Gibt die Ausgabe des Codes zurück. |
| **Python-Skript ausführen** | Führt eine `.py`-Datei wie `Scripts/report.py` aus dem Cove-Ordner aus, ohne Cove zu öffnen. Argumente landen in `sys.argv[1:]`. |
| **Shell-Befehl ausführen** | Führt einen Befehl in der Linux-Umgebung von Cove im Cove-Ordner aus, ohne Cove zu öffnen. Die Eingabe wird zur Standardeingabe. Geeignet für Node (`node Scripts/tool.mjs`), Bash und andere Sprachen. |
| **Befehl in Cove ausführen** | Öffnet Cove und führt den Befehl in einem neuen Terminal aus. Dort siehst du die Ausgabe. |

Alle Aktionen funktionieren mit persönlichen Automationen und Siri. Bei den ersten drei kannst du „Bei Fehler stoppen“ aktivieren. Der Kurzbefehl bricht dann ab, wenn das Skript mit einem Fehler endet.

## Eingabe und Ausgabe

`shortcuts.getInput()` liefert den Text aus dem Feld „Eingabe“ der Aktion **Shell-Befehl ausführen**. Wenn der Aufruf nicht aus „Kurzbefehle“ kommt, gibt die Methode `None` (in Node `null`) zurück. Übergib Text bei den Python-Aktionen als Argumente und lies ihn aus `sys.argv`.

`shortcuts.setOutput` legt fest, was die Aktion zurückgibt, und ersetzt damit die gesamte Ausgabe des Skripts. Text wird unverändert zurückgegeben, Listen und Objekte als JSON-Text. Die Methode gibt den Wahrheitswert „falsch“ zurück, wenn der Aufruf nicht aus „Kurzbefehle“ kommt.

Dieses Python-Skript kannst du mit **Shell-Befehl ausführen**, dem Befehl `python3 Scripts/words.py` und einem Text als Eingabe starten.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Der Kurzbefehl erhält `{"words": 12, "characters": 64}`. Lies die Werte mit „Wörterbuch aus Eingabe abrufen“.

Dasselbe geht in Node mit dem Befehl `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

In Bash geht es über den Terminalbefehl.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Was ohne Fenster funktioniert

Die Aktionen oben, Widget-Tasten und Links mit x-callback-url führen dein Skript aus, während Cove geschlossen bleibt. Dabei gilt Folgendes.

- Ohne Fenster funktionieren Mitteilungen, Kalender, Erinnerungen, Kontakte, Dateien, der Schlüsselbund, iCloud, `web.evaluate`, das Modell auf dem Gerät und Widgets.
- Methoden, die etwas anzeigen oder Cove im Vordergrund brauchen, schlagen mit `needs-foreground` fehl. Dazu zählen `ui.*`, Auswahlfenster, die Kamera, das Teilen-Menü, das Lesen der Zwischenablage, der aktuelle Standort, haptisches Feedback und `shortcuts.run`.
- Berechtigungsabfragen erscheinen nur, wenn Cove geöffnet ist. Führe das Skript einmal in Cove aus und beantworte die Fragen, bevor du es automatisierst.
- Apps im Hintergrund bekommen weniger Arbeitsspeicher. Das System kann aufwendige Skripte mit großen NumPy-Arrays oder Pandas-Tabellen beenden. Verwende dafür **Befehl in Cove ausführen**.

Du kannst die Verfügbarkeit vorab prüfen. `cove.app.capabilities.get()["methods"]["ui.alert"]` liefert `{"available": false, "reason": "needs-foreground"}`, wenn kein Fenster verfügbar ist.

## Einen Kurzbefehl aus einem Skript starten

`shortcuts.run` öffnet die App „Kurzbefehle“, führt einen deiner Kurzbefehle anhand seines exakten Namens aus, kehrt zu Cove zurück und liefert die Ausgabe als Text. Cove muss beim Aufruf im Vordergrund sein.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Der Aufruf gibt `None` (`null`) zurück, wenn der Kurzbefehl keine Ausgabe liefert oder du ihn stoppst. Kehrt „Kurzbefehle“ nicht zurück, schlägt der Aufruf mit `timeout` nach `timeout` Sekunden fehl. Standardmäßig sind es 300 Sekunden. `shortcuts.open(name="Log Water")` zeigt den Kurzbefehl lediglich an.

## Ein Skript per Link starten

Jede App, Webseite oder jeder Kurzbefehl mit der Aktion „URLs öffnen“ kann ein Skript im Cove-Ordner starten.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` enthält einen absoluten oder zum Cove-Ordner relativen Pfad. Unterstützt werden Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby und Shell-Skripte.
- Jeder Eintrag `arg` wird zu einem Argument (`sys.argv[1:]`, `process.argv.slice(2)`).
- Mit `input=` übergibst du Text, den das Skript in `cove.context["input"]` findet.
- Cove öffnet sich und führt das Skript in einem neuen Terminal aus. Beim ersten Mal stehen „Ausführen“, „Immer erlauben“ und „Abbrechen“ zur Wahl. Jede Webseite kann so einen Link öffnen. Erlaube dies deshalb nur für Skripte, denen du vertraust.

Mit x-callback-url kannst du ein Skript ohne Terminal starten und seine Ausgabe zurückbekommen.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Endet das Skript mit Status 0, öffnet Cove `x-success` mit `result=<what it printed>`. Andernfalls öffnet Cove `x-error` mit `errorMessage` und `errorCode`.

## Wie das Skript gestartet wurde

`cove.context` (Python) und `context` (Node) zeigen dem Skript, wie es gestartet wurde. Wenn du es selbst startest oder es über eine Aktion in „Kurzbefehle“ läuft, ist der Wert `{}`. Für die Eingabe aus „Kurzbefehle“ verwendest du in diesem Fall `shortcuts.getInput()`.

| `source` | Auslöser | Weitere Angaben im Kontext |
| --- | --- | --- |
| `link` | Ein Link mit `cove://run` | `url`, `input` |
| `x-callback-url` | Ein Link mit `cove://x-callback-url/run` | `url`, `input` |
| `notification` | Antippen einer mit `run` gesendeten Mitteilung | `notification` mit `{id, action}` (`open` oder die ID der Taste) |
| `widget` | Eine Widget-Taste oder ein Aktualisierungsskript | `widget` (die ID des Widgets), `action` (`button` oder `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

Der Kontext steht als JSON in der Umgebungsvariable `COVE_CONTEXT`. So können ihn auch Shell-Skripte und Programme in anderen Sprachen lesen.

## Mögliche Probleme

- Wenn die Aktion leer zurückkommt, hat das Skript weder etwas ausgegeben noch `setOutput` aufgerufen. Schau in Cove unter „Letzte Ausführungen“ nach. Die Übersicht gibt es auch als Widget.
- `needs-foreground` bedeutet, dass das Skript eine Methode aus der Liste oben verwendet hat, für die Cove im Vordergrund sein muss.
- `permission-denied` bedeutet, dass eine Berechtigung verweigert wurde. Aktiviere sie unter „Einstellungen › Apps › Cove“.
- Wenn ein Link nichts auslöst, existiert der Pfad in `script` im Cove-Ordner nicht oder du hast auf „Abbrechen“ getippt.

## Nächste Schritte

- Im Ordner `cove-sdk` der Cove-Beispiele findest du `shortcuts_io.sh` für Ein- und Ausgabe bei „Shell-Befehl ausführen“ und `run_from_link.py`. Letzteres zeigt, wie ein Link mit `cove://run` und ein Spotlight-Eintrag das Skript starten und welche Angaben in `cove.context` stehen.
- [Deine Termine in einer Mitteilung am Morgen](morning-agenda.md) nutzt eine tägliche Automation.
- [Eine Webseite als Markdown speichern](save-web-page.md) nutzt einen Kurzbefehl aus dem Teilen-Menü von Safari.
- Mehr über Berechtigungen, Hintergrundausführung und Fehler steht unter [Grundlagen](../concepts.md).

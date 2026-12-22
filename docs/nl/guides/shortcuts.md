# Voer scripts uit via Opdrachten en links

Met de acties van Cove in Opdrachten voer je Python-, Node- en shellscripts uit zonder Cove te openen. `shortcuts.getInput` en `shortcuts.setOutput` geven tekst door, `shortcuts.run` start een opdracht vanuit een script en met `cove://run`-links kun je overal een script starten.

## Cove-acties in Opdrachten

| Actie | Wat de actie doet |
| --- | --- |
| **Run Python Code** | Voert de code die je typt uit in Cove Python, zonder Cove te openen. Argumenten komen terecht in `sys.argv[1:]`. Geeft terug wat de code afdrukt. |
| **Run Python Script** | Voert een `.py`-bestand uit de Cove-map uit, zoals `Scripts/report.py`, zonder Cove te openen. Argumenten komen terecht in `sys.argv[1:]`. |
| **Run Shell Command** | Voert een commando uit in de Cove-map in de Linux-omgeving van Cove, zonder Cove te openen. Invoer gaat naar de standaardinvoer. Gebruik deze actie voor Node (`node Scripts/tool.mjs`), Bash en andere talen. |
| **Run Command in Cove** | Opent Cove en voert het commando uit in een nieuwe terminal waarin je de uitvoer ziet. |

Alle acties werken met persoonlijke automatiseringen en Siri. Bij de eerste drie kun je Stop if It Fails inschakelen om de opdracht te stoppen als het script met een fout eindigt.

## Invoer en uitvoer

`shortcuts.getInput()` geeft de tekst terug die de opdracht heeft meegegeven via het veld Input van **Run Shell Command**. Als het script buiten Opdrachten is gestart, krijg je `None` terug (in Node `null`). Bij de Python-acties geef je tekst mee via Arguments en lees je `sys.argv` uit.

Met `shortcuts.setOutput` bepaal je welke waarde de actie teruggeeft. Standaard geeft de actie alle tekst terug die het script heeft afgedrukt. Tekst blijft zoals die is. Lijsten en objecten worden JSON-tekst. De methode geeft false terug als het script buiten Opdrachten is gestart.

Gebruik dit Python-script met **Run Shell Command**, het commando `python3 Scripts/words.py` en tekst in het veld Input:

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

De opdracht ontvangt `{"words": 12, "characters": 64}`. Gebruik Haal woordenboek op uit invoer om de waarden uit te lezen.

Hetzelfde in Node, met het commando `node Scripts/words.mjs`:

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

En in Bash, via het terminalcommando:

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Wat werkt zonder venster?

De eerste drie acties hierboven, widgetknoppen en links met x-callback-url voeren je script uit terwijl Cove gesloten blijft.

- Meldingen, agenda’s, herinneringen, contacten, bestanden, de sleutelhanger, iCloud, `web.evaluate`, het model op het apparaat en widgets werken op de achtergrond.
- Methoden die iets tonen of Cove op het scherm nodig hebben, geven `needs-foreground`. Dat geldt voor `ui.*`, kiezers, de camera, het deelmenu, het lezen van het klembord, de huidige locatie, voelbare feedback en `shortcuts.run`.
- Cove kan alleen om toestemming vragen als het geopend is. Voer het script één keer in Cove uit, beantwoord de vragen en automatiseer het daarna.
- Apps op de achtergrond krijgen minder geheugen. Het systeem kan zware scripts stoppen (bijvoorbeeld met grote NumPy-arrays of Pandas-tabellen). Gebruik daarvoor **Run Command in Cove**.

Controleer vooraf of het kan. `cove.app.capabilities.get()["methods"]["ui.alert"]` geeft `{"available": false, "reason": "needs-foreground"}` als er geen venster is.

## Voer een opdracht uit vanuit een script

`shortcuts.run` opent de Opdrachten-app, voert een van je opdrachten uit op basis van de exacte naam en keert terug naar Cove. Je krijgt de uitvoer van de opdracht als tekst terug. Cove moet op het scherm geopend zijn.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Je krijgt `None` (`null`) terug als de opdracht geen uitvoer gaf of als je die hebt gestopt. Keert Opdrachten niet terug, dan krijg je na `timeout` seconden (standaard 300) de fout `timeout`. `shortcuts.open(name="Log Water")` toont de opdracht alleen.

## Start een script met een link

Elke app, webpagina of opdracht (Open URL’s) kan een script in de Cove-map starten:

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` is een pad relatief aan de Cove-map of een absoluut pad. Je kunt Python-, Node- (`.js`, `.mjs`, `.ts`), PHP-, Ruby- en shellscripts uitvoeren.
- Elke `arg` wordt één argument (`sys.argv[1:]`, `process.argv.slice(2)`).
- Met `input=` geef je tekst mee die het script terugvindt in `cove.context["input"]`.
- Cove opent en voert het script uit in een nieuwe terminal. De eerste keer kun je kiezen uit Voer uit, Sta altijd toe en Annuleer. Elke webpagina kan zo’n link openen. Geef daarom alleen toestemming voor scripts die je vertrouwt.

Gebruik de x-callback-url-vorm om een script zonder terminalvenster uit te voeren en de uitvoer terug te krijgen:

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Eindigt het script met status 0, dan opent Cove `x-success` met `result=<what it printed>`. Anders opent het `x-error` met `errorMessage` en `errorCode`.

## Hoe is het script gestart?

`cove.context` (Python) en `context` (Node) vertellen een script hoe het is gestart. Bij handmatige uitvoering en bij acties in Opdrachten bevatten ze `{}`. Gebruik in Opdrachten `shortcuts.getInput()`.

| `source` | Gestart via | Ook in de context |
| --- | --- | --- |
| `link` | een `cove://run`-link | `url`, `input` |
| `x-callback-url` | een `cove://x-callback-url/run`-link | `url`, `input` |
| `notification` | een tik op een melding die met `run` is verstuurd | `notification` met `{id, action}` (`open` of de ID van de knop) |
| `widget` | een widgetknop of vernieuwingsscript | `widget` (de ID), `action` (`button` of `refresh`) |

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

De context staat als JSON in de omgevingsvariabele `COVE_CONTEXT`, zodat shellscripts en programma’s in andere talen die ook kunnen lezen.

## Wat kan er misgaan?

- Geeft de actie niets terug? Het script heeft niets afgedrukt en `setOutput` niet aangeroepen. Bekijk de recente uitvoeringen in Cove (ook beschikbaar als widget) om te zien wat er is gebeurd.
- Bij `needs-foreground` gebruikt het script een methode die Cove op het scherm nodig heeft. Zie de lijst hierboven.
- Bij `permission-denied` is toestemming geweigerd. Geef die alsnog via Instellingen › Apps › Cove.
- Doet een link niets? Het pad in `script` bestaat niet in de Cove-map of je hebt op Annuleer getikt.

## Volgende stappen

- Probeer de voorbeelden in de map `cove-sdk` van Cove. `shortcuts_io.sh` laat invoer en uitvoer met Run Shell Command zien. `run_from_link.py` toont hoe een `cove://run`-link en een Spotlight-item het script starten en wat er in `cove.context` staat.
- [Je dag in één ochtendmelding](morning-agenda.md) draait elke ochtend via een automatisering.
- [Bewaar een webpagina als Markdown](save-web-page.md) draait via een opdracht in het deelmenu van Safari.
- In [Concepten](../concepts.md) lees je meer over toestemmingen, uitvoering op de achtergrond en fouten.

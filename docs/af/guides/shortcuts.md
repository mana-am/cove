# Laat loop skripte vanuit Shortcuts en skakels

Cove se aksies in Shortcuts laat jou Python-, Node- of dopskripte loop sonder om Cove oop te maak. `shortcuts.getInput` en `shortcuts.setOutput` gee teks heen en weer deur, `shortcuts.run` roep ’n kortpad vanuit ’n skrip aan, en `cove://run`-skakels begin ’n skrip van enige plek af.

## Cove se aksies in Shortcuts

| Aksie | Wat dit doen |
| --- | --- |
| **Run Python Code** | Voer die kode wat jy tik in Cove Python uit sonder om Cove oop te maak. Argumente word `sys.argv[1:]`. Gee terug wat die kode uitgedruk het. |
| **Run Python Script** | Laat loop ’n `.py`-lêer uit Cove se vouer, soos `Scripts/report.py`, sonder om Cove oop te maak. Argumente word `sys.argv[1:]`. |
| **Run Shell Command** | Voer ’n opdrag in Cove se Linux-omgewing en in Cove se vouer uit sonder om Cove oop te maak. Die invoer word die standaardinvoer. Gebruik dit vir Node (`node Scripts/tool.mjs`), Bash en ander tale. |
| **Run Command in Cove** | Maak Cove oop en voer die opdrag in ’n nuwe terminaal uit, waar jy die uitvoer kan sien. |

Al dié aksies werk in persoonlike outomatiserings en met Siri. By die eerste drie kan jy Stop if It Fails aanskakel sodat die kortpad stop as die skrip met ’n fout eindig.

## Invoer en uitvoer

`shortcuts.getInput()` gee die teks terug wat die kortpad vir dié uitvoering deurgegee het, naamlik die Input van **Run Shell Command**. Dit gee `None` (`null` in Node) terug as die uitvoering elders begin het. Vir die Python-aksies gee jy teks as Arguments deur en lees jy `sys.argv`.

Met `shortcuts.setOutput` kies jy wat die aksie teruggee in die plek van alles wat die skrip uitgedruk het. Teks kom onveranderd terug en lyste en objekte as JSON-teks. Die metode gee false terug as Shortcuts die uitvoering nie begin het nie.

Hier is ’n Python-skrip vir **Run Shell Command** met die opdrag `python3 Scripts/words.py` en ’n bietjie teks as Input.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Die kortpad kry `{"words": 12, "characters": 64}`. Gebruik Get Dictionary from Input om die waardes te lees.

Hier is dieselfde voorbeeld in Node met die opdrag `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

In Bash gebruik jy die volgende terminaalopdragte.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Wat sonder ’n venster werk

Die aksies hierbo, legstukknoppies en skakels met x-callback-url laat jou skrip loop terwyl Cove toe bly.

- Metodes wat op die agtergrond kan werk, sluit kennisgewings, die kalender, herinneringe, kontakte, lêers, Keychain, iCloud, `web.evaluate`, die model op die toestel en legstukke in.
- Metodes wat iets wys of vereis dat Cove op die skerm oop is, misluk met `needs-foreground`. Dit sluit `ui.*`, kiesers, die kamera, die deelblad, die lees van die knipbord, die huidige ligging, haptiese terugvoer en `shortcuts.run` in.
- Die stelsel vra net vir toestemming terwyl Cove oop is. Laat loop die skrip een keer in Cove, beantwoord die vrae en outomatiseer dit dan.
- Apps kry minder geheue op die agtergrond. Die stelsel kan veeleisende skripte stop, byvoorbeeld dié met groot NumPy-skikkings of Pandas-tabelle. Gebruik **Run Command in Cove** daarvoor.

Jy kan vooraf kyk of ’n metode beskikbaar is. `cove.app.capabilities.get()["methods"]["ui.alert"]` gee `{"available": false, "reason": "needs-foreground"}` wanneer daar geen venster is nie.

## Laat loop ’n kortpad vanuit ’n skrip

`shortcuts.run` maak die Shortcuts-app oop, laat loop een van jou kortpaaie volgens sy presiese naam, keer terug na Cove en gee die kortpad se uitvoer as teks terug. Cove moet op die skerm oop wees.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Dit gee `None` (`null`) terug as die kortpad geen uitvoer lewer nie of jy dit stop. As Shortcuts nooit na Cove terugkeer nie, misluk dit met `timeout` ná `timeout` sekondes (300 by verstek). `shortcuts.open(name="Log Water")` wys slegs die kortpad.

## Begin ’n skrip met ’n skakel

Enige app, webblad of kortpad (Open URLs) kan ’n skrip in Cove se vouer begin.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` is ’n pad relatief tot Cove se vouer of ’n absolute pad. Python-, Node- (`.js`, `.mjs`, `.ts`), PHP-, Ruby- en dopskripte werk.
- Elke `arg` word een argument (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` voeg teks by wat die skrip in `cove.context["input"]` kry.
- Cove maak oop en laat loop die skrip in ’n nuwe terminaal. Die eerste keer bied Cove jou die keuse Run, Always Allow of Cancel. Enige webblad kan so ’n skakel oopmaak, so laat net skripte toe wat jy vertrou om só te loop.

Gebruik die x-callback-url-vorm om ’n skrip sonder ’n terminaalvenster te laat loop en sy uitvoer terug te kry.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

As die skrip met status 0 eindig, maak Cove `x-success` met `result=<what it printed>` oop. Anders maak dit `x-error` met `errorMessage` en `errorCode` oop.

## Hoe ’n skrip begin het

`cove.context` (Python) en `context` (Node) vertel die skrip hoe dit begin het. Hulle is `{}` as jy dit self laat loop het of as ’n Shortcuts-aksie dit begin het. Gebruik in laasgenoemde geval `shortcuts.getInput()`.

| `source` | Begin deur | Ook in die konteks |
| --- | --- | --- |
| `link` | ’n `cove://run`-skakel | `url`, `input` |
| `x-callback-url` | ’n `cove://x-callback-url/run`-skakel | `url`, `input` |
| `notification` | ’n tik op ’n kennisgewing wat met `run` gestuur is | `notification` met `{id, action}` (`open` of die knoppie se ID) |
| `widget` | ’n legstuk se knoppie of verversingskrip | `widget` (sy ID), `action` (`button` of `refresh`) |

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

Die konteks is as JSON in die omgewingsveranderlike `COVE_CONTEXT` beskikbaar, sodat dopskripte en ander tale dit ook kan lees.

## Wat kan skeefloop?

- As die aksie niks teruggee nie, het die skrip niks uitgedruk of `setOutput` aangeroep nie. Kyk onder Recent Runs in Cove (ook as legstuk beskikbaar) om te sien wat gebeur het.
- `needs-foreground` beteken die skrip het ’n metode gebruik wat vereis dat Cove op die skerm oop is. Sien die lys hierbo.
- `permission-denied` beteken toestemming is geweier. Skakel dit aan onder Settings › Apps › Cove.
- As ’n skakel niks doen nie, bestaan die `script`-pad nie in Cove se vouer nie, of jy het op Cancel getik.

## Volgende stappe

- Probeer die voorbeelde in die `cove-sdk`-vouer van Cove se voorbeelde. `shortcuts_io.sh` wys invoer en uitvoer met Run Shell Command. `run_from_link.py` wys hoe ’n `cove://run`-skakel en ’n Spotlight-item die skrip begin en wat `cove.context` teruggee.
- [Jou dag in een oggendkennisgewing](morning-agenda.md) loop elke oggend vanuit ’n outomatisering.
- [Stoor ’n webblad as Markdown](save-web-page.md) loop vanuit Safari se deelkieslys via ’n kortpad.
- Lees meer oor toestemmings, uitvoering in die agtergrond en foute in [Konsepte](../concepts.md).

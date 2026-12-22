# Kör skript från Genvägar och länkar

Med Coves åtgärder i Genvägar kan du köra Python-, Node- och skalskript utan att öppna Cove. Använd `shortcuts.getInput` och `shortcuts.setOutput` för att skicka text in och ut och `shortcuts.run` för att köra en genväg från ett skript. Med `cove://run` kan du starta skript via en länk.

## Coves åtgärder i Genvägar

| Åtgärd | Vad den gör |
| --- | --- |
| **Kör Python-kod** | Kör koden du skriver i Cove Python utan att öppna Cove. Argumenten blir `sys.argv[1:]`. Returnerar det som koden skrev ut. |
| **Kör Python-skript** | Kör en `.py`-fil i Coves mapp, till exempel `Scripts/report.py`, utan att öppna Cove. Argumenten blir `sys.argv[1:]`. |
| **Kör skalkommando** | Kör ett kommando i Coves Linux, i Coves mapp, utan att öppna Cove. Indata skickas till standardindata. Använd åtgärden för Node (`node Scripts/tool.mjs`), Bash och andra språk. |
| **Kör kommando i Cove** | Öppnar Cove och kör kommandot i en ny terminal där du ser utskriften. |

Alla åtgärder fungerar i personliga automatiseringar och med Siri. För de tre första kan du slå på Stoppa vid fel så att genvägen avbryts om skriptet avslutas med ett fel.

## Indata och resultat

`shortcuts.getInput()` returnerar texten som genvägen skickade till den aktuella körningen, alltså fältet Indata i **Kör skalkommando**. Om körningen startades på annat sätt returneras `None` (i Node: `null`). För Python-åtgärderna skickar du texten som Argument och läser `sys.argv`.

`shortcuts.setOutput` anger vilket resultat åtgärden ska returnera i stället för allt skriptet skrev ut. Text returneras som den är. Listor och objekt returneras som JSON-text. Metoden returnerar false om körningen startades utanför Genvägar.

Kör det här Python-skriptet med **Kör skalkommando**. Ange `python3 Scripts/words.py` som kommando och valfri text som Indata:

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Genvägen får `{"words": 12, "characters": 64}`. Använd Hämta ordlista från indata för att läsa värdena.

Samma exempel i Node, med kommandot `node Scripts/words.mjs`:

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Och i Bash, via terminalkommandot:

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Det här fungerar utan ett fönster

Åtgärderna ovan, widgetknappar och länkar som använder x-callback-url kan köra ditt skript medan Cove är stängt. Då gäller följande:

- Metoder som kan köras i bakgrunden fungerar, till exempel notiser, kalendern, påminnelser, kontakter, filer, Nyckelring, iCloud, `web.evaluate`, den lokala modellen och widgetar.
- Metoder som visar något eller behöver Cove på skärmen ger `needs-foreground`. Det gäller `ui.*`, väljare, kameran, delningsbladet, läsning av urklipp, aktuell plats, haptik och `shortcuts.run`.
- Behörighetsfrågor visas bara när Cove är öppet. Kör skriptet en gång i Cove och svara på frågorna innan du automatiserar det.
- Appar i bakgrunden får mindre minne. Systemet kan stoppa krävande skript, till exempel sådana med stora NumPy-arrayer eller Pandas-tabeller. Använd **Kör kommando i Cove** för dem.

Kontrollera i förväg med `cove.app.capabilities.get()["methods"]["ui.alert"]`. När det saknas ett fönster får du `{"available": false, "reason": "needs-foreground"}`.

## Kör en genväg från ett skript

`shortcuts.run` öppnar appen Genvägar, kör en av dina genvägar med dess exakta namn, växlar tillbaka till Cove och returnerar genvägens resultat som text. Cove måste vara öppet på skärmen.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Metoden returnerar `None` (`null`) om genvägen saknar resultat eller om du avbröt den. Om Genvägar aldrig lämnar tillbaka kontrollen får du `timeout` efter `timeout` sekunder (300 som standard). `shortcuts.open(name="Log Water")` visar bara genvägen.

## Starta ett skript med en länk

Vilken app, webbsida eller genväg som helst kan starta ett skript i Coves mapp. Använd åtgärden Öppna URL:er i Genvägar:

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` är en sökväg relativ till Coves mapp eller en absolut sökväg. Python-, Node- (`.js`, `.mjs`, `.ts`), PHP-, Ruby- och skalskript fungerar.
- Varje `arg` blir ett argument (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` lägger till text som skriptet hittar i `cove.context["input"]`.
- Cove öppnas och kör skriptet i en ny terminal. Första gången får du välja Kör, Tillåt alltid eller Avbryt. Vilken webbsida som helst kan öppna en sådan länk, så ge bara skript du litar på tillstånd att köras på det sättet.

Använd formatet x-callback-url för att köra ett skript utan att öppna terminalen och få tillbaka det som skriptet skriver ut:

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Om skriptet avslutas med status 0 öppnar Cove `x-success` med `result=<what it printed>`. Annars öppnas `x-error` med `errorMessage` och `errorCode`.

## Så ser du hur skriptet startades

`cove.context` (Python) och `context` (Node) visar hur skriptet startades. De har värdet `{}` när du kör skriptet själv och när det körs via en åtgärd i Genvägar. Använd `shortcuts.getInput()` för åtgärder i Genvägar.

| `source` | Startades av | Finns också i kontexten |
| --- | --- | --- |
| `link` | en `cove://run`-länk | `url`, `input` |
| `x-callback-url` | en `cove://x-callback-url/run`-länk | `url`, `input` |
| `notification` | ett tryck på en notis som skickades med `run` | `notification`: `{id, action}` (`open` eller knappens id) |
| `widget` | en widgetknapp eller ett uppdateringsskript för en widget | `widget` (widgetens id), `action` (`button` eller `refresh`) |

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

Kontexten finns som JSON i miljövariabeln `COVE_CONTEXT`, så även skalskript och andra språk kan läsa den.

## Om något går fel

- Åtgärden ger inget resultat: skriptet skrev inte ut något och anropade inte `setOutput`. Titta i Senaste körningar i Cove för att se vad som hände. Den vyn finns också som widget.
- `needs-foreground`: skriptet använde en metod som behöver Cove på skärmen. Se listan ovan.
- `permission-denied`: en behörighet nekades. Slå på den under Inställningar › Appar › Cove.
- En länk gör ingenting: sökvägen i `script` finns inte i Coves mapp, eller så tryckte du på Avbryt.

## Nästa steg

- I mappen `cove-sdk` bland Coves exempel hittar du `shortcuts_io.sh` (indata och resultat med Kör skalkommando) och `run_from_link.py` (hur en `cove://run`-länk och en Spotlight-post startar skriptet och vad `cove.context` visar).
- [Dagens agenda i en morgonnotis](morning-agenda.md) körs varje morgon via en automatisering.
- [Spara en webbsida som Markdown](save-web-page.md) körs via en genväg från Safaris delningsmeny.
- Läs mer om behörigheter, bakgrundskörning och fel i [Grundbegrepp](../concepts.md).

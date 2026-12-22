# Kør scripts fra Genveje og links

Med Coves handlinger i Genveje kan du køre scripts i Python, Node eller skallen, mens Cove er lukket. Send tekst ind og ud med `shortcuts.getInput` og `shortcuts.setOutput`, kør en genvej fra et script med `shortcuts.run`, eller start et script hvor som helst med et `cove://run`-link.

## Coves handlinger i Genveje

| Handling | Hvad gør den? |
| --- | --- |
| **Kør Python-kode** | Kører den kode, du indtaster, i Cove Python uden at åbne Cove. Argumenterne bliver til `sys.argv[1:]`. Handlingen returnerer det, koden skrev. |
| **Kør Python-script** | Kører en `.py`-fil fra Coves mappe, f.eks. `Scripts/report.py`, uden at åbne Cove. Argumenterne bliver til `sys.argv[1:]`. |
| **Kør shellkommando** | Kører en kommando i Coves Linux fra Coves mappe uden at åbne Cove. Input sendes som standardinput. Brug handlingen til Node (`node Scripts/tool.mjs`), Bash og andre sprog. |
| **Kør kommando i Cove** | Åbner Cove og kører kommandoen i en ny terminal, hvor du kan se dens output. |

Alle handlingerne virker i personlige automatiseringer og med Siri. For de første tre kan du slå Stop ved fejl til, så genvejen stopper, hvis scriptet afsluttes med en fejl.

## Input og output

`shortcuts.getInput()` returnerer den tekst, genvejen gav denne kørsel via feltet Input i **Kør shellkommando**. Den returnerer `None` (Node: `null`), hvis kørslen blev startet uden for Genveje. I Python-handlingerne skal du sende tekst som Argumenter og læse `sys.argv`.

`shortcuts.setOutput` angiver, hvad handlingen returnerer i stedet for alt det, scriptet skrev. Tekst returneres som den er, mens lister og objekter returneres som JSON-tekst. Metoden returnerer false, hvis Genveje ikke startede kørslen.

Her er et Python-script til **Kør shellkommando** med kommandoen `python3 Scripts/words.py` og noget tekst som input.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Genvejen får `{"words": 12, "characters": 64}`. Brug Hent ordbog fra input til at læse værdierne.

Her er det samme i Node med kommandoen `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Og her er det i Bash via terminalkommandoen.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Hvad virker uden et vindue?

Handlingerne ovenfor, widgetknapper og links med x-callback-url kan køre dit script, mens Cove er lukket. Følgende gælder, når scriptet kører uden et vindue.

- Metoder til notifikationer, kalender, påmindelser, kontakter, filer, nøglering, iCloud og widgets virker. Det samme gælder `web.evaluate` og modellen på enheden.
- Metoder, der viser noget eller kræver Cove på skærmen, giver `needs-foreground`. Det gælder `ui.*`, vælgere, kamera, delingsark, læsning af udklipsholderen, aktuel lokalitet, haptik og `shortcuts.run`.
- Der bliver kun bedt om tilladelse, mens Cove er åben. Kør scriptet én gang i Cove, og svar på spørgsmålene, før du automatiserer det.
- Apps i baggrunden har mindre hukommelse til rådighed. Systemet kan stoppe krævende scripts, f.eks. scripts med store NumPy-arrays eller Pandas-tabeller. Brug **Kør kommando i Cove** til dem.

Du kan tjekke på forhånd. `cove.app.capabilities.get()["methods"]["ui.alert"]` giver `{"available": false, "reason": "needs-foreground"}`, når der ikke er et vindue.

## Kør en genvej fra et script

`shortcuts.run` åbner appen Genveje, kører en af dine genveje ud fra dens nøjagtige navn, vender tilbage til Cove og returnerer genvejens output som tekst. Cove skal være åben på skærmen.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Metoden returnerer `None` (`null`), hvis genvejen ikke gav noget output, eller hvis du stoppede den. Hvis Genveje ikke vender tilbage inden for `timeout` sekunder (som standard 300), får du fejlen `timeout`. `shortcuts.open(name="Log Water")` viser kun genvejen.

## Start et script med et link

Enhver app, webside eller genvej (Åbn URL-adresser) kan starte et script i Coves mappe med et link som dette.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` er en sti relativ til Coves mappe eller en absolut sti. Du kan køre scripts i Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby og skallen.
- Hvert `arg` bliver til ét argument (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` tilføjer tekst, som scriptet finder i `cove.context["input"]`.
- Cove åbner og kører scriptet i en ny terminal. Første gang tilbyder Cove valgene Kør, Tillad altid og Annuller. Alle websider kan åbne sådan et link, så tillad kun scripts, du har tillid til at køre på den måde.

Brug x-callback-url-formatet for at køre et script uden at åbne en terminal og få dets output tilbage.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Når scriptet afsluttes med status 0, åbner Cove `x-success` med `result=<what it printed>`. Ellers åbner Cove `x-error` med `errorMessage` og `errorCode`.

## Se, hvordan et script blev startet

`cove.context` (Python) og `context` (Node) fortæller scriptet, hvordan det blev startet. De er `{}`, når du selv kører scriptet, og ved kørsel via handlingerne i Genveje, hvor du kan bruge `shortcuts.getInput()`.

| `source` | Startet af | Øvrige felter |
| --- | --- | --- |
| `link` | et `cove://run`-link | `url`, `input` |
| `x-callback-url` | et `cove://x-callback-url/run`-link | `url`, `input` |
| `notification` | et tryk på en notifikation sendt med `run` | `notification` indeholder `{id, action}` (`open` eller knappens id) |
| `widget` | en widgetknap eller widgettens opdateringsscript | `widget` (dens id), `action` (`button` eller `refresh`) |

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

Oplysningerne ligger som JSON i miljøvariablen `COVE_CONTEXT`, så scripts i skallen og på andre sprog også kan læse dem.

## Hvad kan gå galt?

- Hvis handlingen ikke returnerer noget, skrev scriptet intet og kaldte ikke `setOutput`. Se, hvad der skete, under Seneste kørsler i Cove. Den visning findes også som widget.
- `needs-foreground` betyder, at scriptet brugte en metode, der kræver Cove på skærmen. Se listen ovenfor.
- `permission-denied` betyder, at en tilladelse blev afvist. Slå den til i Indstillinger › Apps › Cove.
- Hvis et link ikke gør noget, findes stien i `script` ikke i Coves mappe, eller også trykkede du på Annuller.

## Næste trin

- I mappen `cove-sdk` under Eksempler i Cove ligger `shortcuts_io.sh` (input og output med Kør shellkommando) og `run_from_link.py` (start scriptet via et `cove://run`-link eller et Spotlight-emne, og se, hvad `cove.context` indeholder). Begge kan køres med det samme.
- [Dagens program i én morgennotifikation](morning-agenda.md) kører hver morgen via en automatisering.
- [Gem en webside som Markdown](save-web-page.md) kører fra Safaris delingsmenu via en genvej.
- Læs mere om tilladelser, baggrundskørsel og fejl i [Begreber](../concepts.md).

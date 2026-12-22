# Kjør skript fra Snarveier og lenker

Handlingene til Cove i Snarveier kjører Python-, Node- og skallskript uten å åpne Cove. Med `shortcuts.getInput` og `shortcuts.setOutput` sender du tekst inn og ut, med `shortcuts.run` kjører du en snarvei fra et skript, og med `cove://run`-lenker kan du starte skript fra hvor som helst.

## Cove-handlinger i Snarveier

| Handling | Hva den gjør |
| --- | --- |
| **Kjør Python-kode** | Kjører koden du skriver i Cove Python, uten å åpne Cove. Argumentene blir tilgjengelige i `sys.argv[1:]`. Returnerer det koden skrev ut. |
| **Kjør Python-skript** | Kjører en `.py`-fil fra Cove-mappen, for eksempel `Scripts/report.py`, uten å åpne Cove. Argumentene blir tilgjengelige i `sys.argv[1:]`. |
| **Kjør skallkommando** | Kjører en kommando i Linux i Cove-mappen uten å åpne Cove. Inndataene sendes til standard inndata. Bruk den til Node (`node Scripts/tool.mjs`), Bash og andre språk. |
| **Kjør kommando i Cove** | Åpner Cove og kjører kommandoen i en ny terminal der du ser det kommandoen skriver ut. |

Alle fungerer i personlige automatiseringer og med Siri. For de tre første kan du slå på Stopp ved feil, slik at snarveien stopper når skriptet avsluttes med en feil.

## Inndata og utdata

`shortcuts.getInput()` returnerer teksten snarveien sendte til denne kjøringen via Inndata i **Kjør skallkommando**. Metoden returnerer `None` (Node: `null`) når kjøringen ikke ble startet fra Snarveier. I Python-handlingene sender du inn teksten som argumenter og leser `sys.argv`.

`shortcuts.setOutput` angir hva handlingen skal returnere i stedet for alt skriptet skrev ut. Tekst returneres som den er, mens lister og objekter returneres som JSON-tekst. Metoden returnerer false når Snarveier ikke startet kjøringen.

Her er et Python-skript for **Kjør skallkommando** med kommandoen `python3 Scripts/words.py` og litt tekst som inndata.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Snarveien får `{"words": 12, "characters": 64}`. Bruk Hent ordbok fra inndata til å lese verdiene.

Her er det samme i Node med kommandoen `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Slik gjør du det i Bash med terminalkommandoen.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Dette fungerer uten et vindu

Handlingene ovenfor, widgetknapper og x-callback-url-lenker kan kjøre skriptet mens Cove er lukket. Da gjelder følgende.

- Du kan bruke varslinger, kalenderen, påminnelser, kontakter, filer, nøkkelringen, iCloud, `web.evaluate`, modellen på enheten og widgeter.
- Metoder som viser noe eller trenger Cove på skjermen, feiler med `needs-foreground`. Det gjelder `ui.*`, velgere, kameraet, delingsarket, lesing av utklippstavlen, gjeldende posisjon, følbar respons og `shortcuts.run`.
- Cove kan bare be om tillatelse når appen er åpen. Kjør skriptet én gang i Cove og svar på spørsmålene før du automatiserer det.
- Apper i bakgrunnen får mindre minne. Systemet kan stoppe ressurskrevende skript med store NumPy-arrayer eller Pandas-tabeller. Bruk **Kjør kommando i Cove** til slike skript.

Du kan sjekke på forhånd. `cove.app.capabilities.get()["methods"]["ui.alert"]` gir `{"available": false, "reason": "needs-foreground"}` når det ikke finnes et vindu.

## Kjør en snarvei fra et skript

`shortcuts.run` åpner Snarveier-appen, kjører en av snarveiene dine ut fra det nøyaktige navnet, går tilbake til Cove og returnerer resultatet som tekst. Cove må være åpen på skjermen.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Metoden returnerer `None` (`null`) når snarveien ikke ga noe resultat eller du stoppet den. Hvis Snarveier aldri går tilbake til Cove, får du `timeout` etter `timeout` sekunder (300 som standard). `shortcuts.open(name="Log Water")` viser bare snarveien.

## Start et skript med en lenke

En app, en nettside eller en snarvei (Åpne URL-er) kan starte et skript i Cove-mappen.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` er en absolutt sti eller en sti relativ til Cove-mappen. Python-, Node- (`.js`, `.mjs`, `.ts`), PHP-, Ruby- og skallskript støttes.
- Hver `arg` blir ett argument (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` legger til tekst som skriptet finner i `cove.context["input"]`.
- Cove åpnes og kjører skriptet i en ny terminal. Første gang spør Cove om du vil kjøre, alltid tillate eller avbryte. Alle nettsider kan åpne en slik lenke, så gi bare denne tilgangen til skript du stoler på.

Bruk x-callback-url-varianten for å kjøre et skript uten å åpne en terminal og få resultatet tilbake.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Hvis skriptet avsluttes med status 0, åpner Cove `x-success` med `result=<what it printed>`. Ellers åpner Cove `x-error` med `errorMessage` og `errorCode`.

## Finn ut hva som startet skriptet

Med `cove.context` (Python) og `context` (Node) kan skriptet se hvordan det ble startet. Verdien er `{}` når du kjører skriptet selv eller fra en handling i Snarveier. Bruk `shortcuts.getInput()` i Snarveier.

| `source` | Startet av | Også tilgjengelig i konteksten |
| --- | --- | --- |
| `link` | en `cove://run`-lenke | `url`, `input` |
| `x-callback-url` | en `cove://x-callback-url/run`-lenke | `url`, `input` |
| `notification` | et trykk på en varsling sendt med `run` | `notification` med `{id, action}` (`open` eller knappens ID) |
| `widget` | knappen eller oppdateringsskriptet til en widget | `widget` (widgetens ID), `action` (`button` eller `refresh`) |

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

Konteksten ligger som JSON i miljøvariabelen `COVE_CONTEXT`, slik at også skallskript og andre språk kan lese den.

## Dette kan gå galt

- Hvis handlingen ikke returnerer noe, skrev skriptet ikke ut noe og kalte heller ikke `setOutput`. Sjekk Nylige kjøringer i Cove (finnes også som widget) for å se hva som skjedde.
- `needs-foreground` betyr at skriptet brukte en metode som trenger Cove på skjermen. Se listen ovenfor.
- `permission-denied` betyr at en tillatelse ble avslått. Slå den på under Innstillinger › Apper › Cove.
- Hvis en lenke ikke gjør noe, finnes ikke `script`-stien i Cove-mappen, eller du trykket Avbryt.

## Neste steg

- Mappen `cove-sdk` under Eksempler i Cove inneholder de kjøreklare skriptene `shortcuts_io.sh` (inndata og utdata med Kjør skallkommando) og `run_from_link.py` (start fra en `cove://run`-lenke eller et Spotlight-objekt, og se hva `cove.context` inneholder).
- [Dagen din i én morgenvarsling](morning-agenda.md) kjører hver morgen fra en automatisering.
- [Lagre en nettside som Markdown](save-web-page.md) kjører fra delingsmenyen i Safari via en snarvei.
- Les mer om tillatelser, kjøring i bakgrunnen og feil i [Grunnbegreper](../concepts.md).

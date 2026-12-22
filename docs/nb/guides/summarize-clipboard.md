# Oppsummer utklippstavlen med modellen på enheten

`ai.local.generate` svarer på en ledetekst med Apples modell på enheten. Et skript kan dermed lese det du kopierte, oppsummere teksten og legge sammendraget tilbake på utklippstavlen. Alt skjer på enheten uten nett.

## Dette lager du

Kopier en artikkel eller en lang melding og kjør skriptet. En dialog viser et sammendrag på tre setninger. Trykk på Copy for å erstatte innholdet på utklippstavlen med sammendraget.

## Dette trenger du

- iOS eller iPadOS 26 eller nyere, en enhet som støtter Apple Intelligence, og Apple Intelligence slått på i Innstillinger.
- Cove åpen på skjermen, slik at skriptet kan lese utklippstavlen og vise dialogen.
- Skriptet fungerer uten nett og API-nøkkel. Ingen data forlater enheten.

Den lille modellen egner seg til å oppsummere, omskrive og hente ut detaljer fra teksten. Bruk den med varsomhet til faktaspørsmål som krever annen kunnskap.

## Sjekk at modellen er tilgjengelig

```python
import cove

print(cove.ai.local.get_status())
```

`available` er true når modellen kan brukes. Ellers oppgir `reason` årsaken, enten `os` (systemet er eldre enn 26) eller `device`. `detail` gir mer informasjon, for eksempel `appleIntelligenceNotEnabled` eller `modelNotReady` (modellen lastes fortsatt ned). `message` inneholder en setning du kan vise.

<a id="in-python"></a>

## Skriptet i Python

Lagre det som `Scripts/summarize.py`.

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()` og `cove.copy()` er kortnavn for `cove.data.clipboard.read()` og `cove.data.clipboard.write()`.
- `ui.alert` returnerer indeksen til knappen du trykker på. 0 tilsvarer Copy. Hvis du lukker dialogen uten å velge en knapp, returnerer metoden `None`.
- Teksten avkortes til 12 000 tegn. Modellen leser bare en begrenset mengde om gangen, og svært lange tekster gir feil.

<a id="in-node"></a>

## Skriptet i Node

Lagre det som `Scripts/summarize.mjs`.

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## Kjør skriptet

Kopier litt tekst, bytt til Cove og trykk Kjør, eller skriv følgende i terminalen.

```sh
python3 Scripts/summarize.py
```

Systemet kan spørre om Cove får lime inn fra en annen app. Trykk Tillat innliming.

## Strukturerte svar

`ai.local.generate_object` (Node: `ai.local.generateObject`) returnerer data som følger et JSON Schema. Slik kan du for eksempel hente ut oppgaver fra en melding.

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

Svaret følger alltid skjemaet. `description` for hver egenskap gir modellen veiledning.

## Dette kan gå galt

- `capability-unavailable` betyr at modellen ikke kan brukes her. `ai.local.getStatus()` forteller hvorfor.
- `needs-foreground` betyr at Cove må være åpen på skjermen for å lese utklippstavlen og vise dialoger. Dette skriptet kan derfor ikke kjøres fra en widgetknapp eller en snarvei i bakgrunnen. Du kan sende teksten som inndata til snarveien og vise sammendraget som en varsling.
- `invalid-input` betyr at ledeteksten og svaret er for lange for modellen, eller at teksten er på et språk den ikke støtter (`status["languages"]` viser språkene den støtter).

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Neste steg

- I mappen `cove-sdk` under Eksempler i Cove ligger to kjøreklare eksempler. `web_summary.mjs` oppsummerer en nettside eller forklarer hvorfor modellen er utilgjengelig. `clipboard.mjs` rydder opp i den kopierte teksten.
- Oversett sammendraget uten nett med [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Les sammendraget høyt med `cove.speak(text=summary)`.
- Se hvordan du kan hente tekst fra nettsider til oppsummering i [Lagre en nettside som Markdown](save-web-page.md).

# Sammanfatta urklipp med den lokala modellen

`ai.local.generate` besvarar en uppmaning med Apples lokala modell. Ett skript kan läsa det du kopierade, sammanfatta det och lägga tillbaka sammanfattningen i urklipp. Allt sker offline på enheten.

## Det här bygger du

Kopiera en artikel eller ett långt meddelande och kör skriptet. En dialogruta visar en sammanfattning på tre meningar. Tryck på Kopiera så ersätts innehållet i urklipp med sammanfattningen.

## Det här behöver du

- iOS eller iPadOS 26 eller senare och en enhet som stöder Apple Intelligence. Slå på Apple Intelligence i Inställningar.
- Cove öppet på skärmen för att kunna läsa urklipp och visa dialogrutan.
- Du behöver varken nätverk eller API-nyckel. Inget lämnar enheten.

Den lilla modellen passar bra för att sammanfatta, skriva om och plocka ut detaljer ur text. Den är sämre på faktafrågor som kräver förkunskaper.

## Kontrollera att modellen är tillgänglig

```python
import cove

print(cove.ai.local.get_status())
```

`available` är true när modellen kan användas. Annars anger `reason` orsaken, antingen `os` (systemet är äldre än 26) eller `device`. I `detail` finns mer information, till exempel `appleIntelligenceNotEnabled` eller `modelNotReady` (modellen hämtas fortfarande). `message` innehåller en mening som du kan visa.

<a id="in-python"></a>

## Skriptet i Python

Spara det som `Scripts/summarize.py`.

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

- `cove.paste()` och `cove.copy()` är kortnamn för `cove.data.clipboard.read()` och `cove.data.clipboard.write()`.
- `ui.alert` returnerar indexet för knappen du tryckte på. Kopiera har index 0. Om dialogrutan stängs utan något val returneras `None`.
- Skriptet tar bara med de första 12 000 tecknen. Modellen kan läsa en begränsad mängd text åt gången och ger fel för mycket långa texter.

<a id="in-node"></a>

## Skriptet i Node

Spara det som `Scripts/summarize.mjs`.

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

## Kör skriptet

Kopiera en text, växla till Cove och tryck på Kör eller skriv följande i terminalen:

```sh
python3 Scripts/summarize.py
```

Systemet kan fråga om Cove får klistra in från en annan app. Tryck på Tillåt inklistring.

## Strukturerade svar

`ai.local.generate_object` (i Node: `ai.local.generateObject`) returnerar data enligt ett JSON Schema i stället för text. Du kan till exempel plocka ut saker som behöver göras ur ett meddelande:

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

Svaret följer alltid schemat. Varje egenskaps `description` vägleder modellen.

## Om något går fel

- `capability-unavailable`: modellen är inte tillgänglig här. `ai.local.getStatus()` visar varför.
- `needs-foreground`: Cove måste vara öppet på skärmen för att läsa urklipp och visa dialogrutor. Därför går det inte att köra skriptet från en widgetknapp eller en genväg i bakgrunden. Skicka i så fall texten som indata till genvägen och visa sammanfattningen i en notis.
- `invalid-input`: uppmaningen och svaret ryms inte i modellen, eller så är texten på ett språk som modellen saknar stöd för. `status["languages"]` listar språken som stöds.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Nästa steg

- I mappen `cove-sdk` bland Coves exempel finns två färdiga skript: `web_summary.mjs` sammanfattar en webbsida eller förklarar varför modellen inte är tillgänglig, och `clipboard.mjs` snyggar till texten du kopierade.
- Översätt sammanfattningen offline med [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Läs upp den med `cove.speak(text=summary)`.
- Sammanfatta webbsidor med [Spara en webbsida som Markdown](save-web-page.md).

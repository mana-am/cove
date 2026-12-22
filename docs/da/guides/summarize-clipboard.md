# Opsummer udklipsholderen med modellen på enheden

`ai.local.generate` besvarer en prompt med Apples model på enheden. Et script kan læse den tekst, du kopierede, opsummere den og lægge resuméet tilbage på udklipsholderen. Det hele foregår offline på enheden.

## Det laver du

Kopiér en artikel eller en lang besked, og kør scriptet. En dialog viser et resumé på tre sætninger. Tryk på Copy for at erstatte indholdet på udklipsholderen med resuméet.

## Det skal du bruge

- iOS eller iPadOS 26 eller nyere, en enhed, der understøtter Apple Intelligence, og Apple Intelligence slået til i Indstillinger.
- Cove åben på skærmen, så scriptet kan læse udklipsholderen og vise en dialog.
- Hverken netværk eller API-nøgle er nødvendig. Intet forlader enheden.

Modellen er lille. Den er god til at opsummere, omskrive og trække detaljer ud af teksten. Dens egen faktaviden er begrænset.

## Tjek, om modellen er klar

```python
import cove

print(cove.ai.local.get_status())
```

`available` er sand, når modellen kan bruges. Ellers angiver `reason` årsagen, enten `os` (systemet er ældre end version 26) eller `device`. `detail` giver flere oplysninger, f.eks. `appleIntelligenceNotEnabled` eller `modelNotReady` (modellen hentes stadig). `message` er en sætning, du kan vise.

<a id="in-python"></a>

## Scriptet i Python

Gem det som `Scripts/summarize.py`.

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

- `cove.paste()` og `cove.copy()` er korte navne for `cove.data.clipboard.read()` og `cove.data.clipboard.write()`.
- `ui.alert` returnerer indekset for den knap, du trykkede på. 0 svarer til Copy. Den returnerer `None`, hvis du lukker dialogen uden at vælge.
- Teksten afkortes til 12.000 tegn. Modellen kan kun læse en begrænset mængde ad gangen, så meget lange tekster giver fejl.

<a id="in-node"></a>

## Scriptet i Node

Gem det som `Scripts/summarize.mjs`.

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

## Kør scriptet

Kopiér noget tekst, skift til Cove, og tryk på Kør, eller skriv følgende i terminalen.

```sh
python3 Scripts/summarize.py
```

Systemet spørger måske, om Cove må indsætte fra en anden app. Tryk på Tillad indsættelse.

## Strukturerede svar

`ai.local.generate_object` (Node: `ai.local.generateObject`) returnerer strukturerede data, der følger et JSON Schema. Du kan f.eks. trække opgaverne ud af en besked.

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

Svaret følger altid skemaet. Hver egenskabs `description` vejleder modellen.

## Hvad kan gå galt?

- `capability-unavailable` betyder, at modellen ikke kan bruges her. Se hvorfor med `ai.local.getStatus()`.
- `needs-foreground` vises, fordi udklipsholderen og dialoger kræver, at Cove er åben på skærmen. Scriptet kan derfor ikke køre fra en widgetknap eller en genvej i baggrunden. Send i stedet teksten som input til genvejen, og vis resuméet som en notifikation.
- `invalid-input` betyder, at prompten og svaret er for lange til modellen, eller at teksten er på et sprog, modellen ikke understøtter. `status["languages"]` viser de understøttede sprog.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Næste trin

- I mappen `cove-sdk` under Eksempler i Cove ligger `web_summary.mjs`, som opsummerer en webside eller forklarer, hvorfor modellen er utilgængelig, og `clipboard.mjs`, som rydder op i den kopierede tekst. Begge kan køres med det samme.
- Oversæt resuméet offline med [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Læs resuméet højt med `cove.speak(text=summary)`.
- Opsummer websider med guiden [Gem en webside som Markdown](save-web-page.md).

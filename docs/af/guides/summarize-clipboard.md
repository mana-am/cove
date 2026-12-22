# Som die knipbord op met die model op die toestel

`ai.local.generate` beantwoord ’n opdrag met Apple se model op die toestel. ’n Skrip kan dus die teks wat jy gekopieer het, lees en opsom en die opsomming terug op die knipbord plaas. Alles gebeur vanlyn op die toestel.

## Wat jy bou

Kopieer ’n artikel of ’n lang boodskap en laat loop die skrip. ’n Dialoog wys ’n opsomming in drie sinne. Tik op Copy om die teks op die knipbord met die opsomming te vervang.

## Wat jy nodig het

- iOS of iPadOS 26 of later en ’n toestel wat Apple Intelligence ondersteun. Skakel Apple Intelligence in Settings aan.
- Cove moet op die skerm oop wees om die knipbord te lees en die dialoog te wys.
- Geen netwerkverbinding of API-sleutel is nodig nie. Alles bly op die toestel.

Die model is klein. Dit werk goed vir opsomming, herskrywing en die uitlig van besonderhede, maar sukkel met vrae wat feitekennis verg.

## Kyk of die model beskikbaar is

```python
import cove

print(cove.ai.local.get_status())
```

`available` is true wanneer jy die model kan gebruik. Anders gee `reason` die rede as `os` (die stelselweergawe is ouer as 26) of `device`. `detail` gee meer besonderhede, soos `appleIntelligenceNotEnabled` of `modelNotReady` (die model laai nog af). `message` is ’n sin wat jy kan wys.

<a id="in-python"></a>

## Die skrip in Python

Stoor dit as `Scripts/summarize.py`.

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

- `cove.paste()` en `cove.copy()` is kort name vir `cove.data.clipboard.read()` en `cove.data.clipboard.write()`.
- `ui.alert` gee die indeks van die knoppie waarop jy tik terug. Copy is dus 0. Dit gee `None` terug as jy die dialoog sonder ’n keuse toemaak.
- Die skrip sny die teks af by 12 000 karakters. Die model kan net ’n beperkte hoeveelheid teks op een slag lees, en baie lang tekste lei tot ’n fout.

<a id="in-node"></a>

## Die skrip in Node

Stoor dit as `Scripts/summarize.mjs`.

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

## Laat loop die skrip

Kopieer teks, skakel oor na Cove en tik op Run, of tik die volgende in die terminaal.

```sh
python3 Scripts/summarize.py
```

Die stelsel kan vra of Cove uit ’n ander app mag plak. Tik op Allow Paste.

## Gestruktureerde antwoorde

`ai.local.generate_object` (`ai.local.generateObject` in Node) gee data volgens ’n JSON Schema terug. Jy kan dit byvoorbeeld gebruik vir die take wat in ’n boodskap genoem word.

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

Die antwoord volg altyd dié struktuur. Elke eienskap se `description` lei die model.

## Wat kan skeefloop?

- `capability-unavailable` beteken die model is hier onbeskikbaar. `ai.local.getStatus()` gee die rede.
- `needs-foreground` beteken Cove moet vir die knipbord en die dialoog op die skerm oop wees. Hierdie skrip kan dus nie via ’n legstukknoppie of ’n kortpad in die agtergrond loop nie. Gee die teks as invoer aan die kortpad en stuur die opsomming as ’n kennisgewing.
- `invalid-input` beteken die opdrag en antwoord is te lank vir die model, of die teks is in ’n taal wat die model nie ondersteun nie. `status["languages"]` lys die ondersteunde tale.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Volgende stappe

- Probeer die voorbeelde in die `cove-sdk`-vouer van Cove se voorbeelde. `web_summary.mjs` som ’n webblad op of verduidelik waarom die model onbeskikbaar is, en `clipboard.mjs` maak die gekopieerde teks netjies.
- Vertaal die opsomming vanlyn met [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Lees dit hardop met `cove.speak(text=summary)`.
- Som webblaaie op met [Stoor ’n webblad as Markdown](save-web-page.md).

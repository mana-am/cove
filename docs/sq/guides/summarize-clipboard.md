# Përmblidh tekstin e kopjuar me modelin në pajisje

`ai.local.generate` i përgjigjet një kërkese me modelin e Apple në pajisje. Kështu, një skript mund të lexojë tekstin e kopjuar, ta përmbledhë dhe ta vendosë përmbledhjen në kujtesën e përkohshme. Gjithçka bëhet në pajisje, pa internet.

## Çfarë do të krijosh

Kopjo një artikull ose një mesazh të gjatë dhe ekzekuto skriptin. Në ekran shfaqet një përmbledhje me tri fjali. Prek Copy dhe përmbledhja zë vendin e tekstit të kopjuar.

## Çfarë të duhet

- iOS ose iPadOS 26 a më i ri dhe një pajisje që mbështet Apple Intelligence. Aktivizo Apple Intelligence te Settings.
- Cove i hapur në ekran, që skripti të mund të lexojë tekstin e kopjuar dhe të shfaqë përmbledhjen.
- Nuk të duhet lidhje me internetin apo çelës API. Të dhënat qëndrojnë në pajisje.

Modeli është i vogël. Jep rezultate të mira kur përmbledh a rishkruan tekst ose nxjerr hollësi prej tij. Me pyetje që kërkojnë njohuri faktike mund të hasë vështirësi.

## Kontrollo nëse modeli është gati

```python
import cove

print(cove.ai.local.get_status())
```

`available` ka vlerën true kur modeli mund të përdoret. Përndryshe, `reason` tregon arsyen, si `os` (versioni i sistemit është më i hershëm se 26) ose `device`. `detail` jep më shumë hollësi, për shembull `appleIntelligenceNotEnabled` ose `modelNotReady` (modeli ende po shkarkohet). `message` është një fjali që mund ta shfaqësh.

<a id="in-python"></a>

## Skripti në Python

Ruaje si `Scripts/summarize.py`.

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

- `cove.paste()` dhe `cove.copy()` janë emra të shkurtër për `cove.data.clipboard.read()` dhe `cove.data.clipboard.write()`.
- `ui.alert` kthen indeksin e butonit të prekur, kështu që 0 i përket Copy. Nëse e mbyll dialogun pa bërë një zgjedhje, kthen `None`.
- Skripti merr deri në 12 000 karakteret e para. Modeli lexon një sasi të kufizuar teksti njëherësh dhe jep gabim për tekste shumë të gjata.

<a id="in-node"></a>

## Skripti në Node

Ruaje si `Scripts/summarize.mjs`.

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

## Ekzekutoje

Kopjo pak tekst, kalo në Cove dhe prek Run ose shkruaj në terminal:

```sh
python3 Scripts/summarize.py
```

Sistemi mund të të pyesë nëse Cove mund të ngjitë tekst nga një aplikacion tjetër. Prek Allow Paste.

## Përgjigje të strukturuara

`ai.local.generate_object` (në Node, `ai.local.generateObject`) kthen të dhëna sipas një skeme JSON. Për shembull, mund të nxjerrësh detyrat nga një mesazh:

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

Përgjigjja ka gjithmonë atë strukturë. Fusha `description` e çdo vetie udhëzon modelin.

## Çfarë mund të shkojë keq

- `capability-unavailable` — Modeli s’mund të përdoret këtu. `ai.local.getStatus()` tregon arsyen.
- `needs-foreground` — Leximi i tekstit të kopjuar dhe shfaqja e dialogut kërkojnë Cove në ekran, ndaj skripti s’mund të niset nga butoni i një miniaplikacioni ose nga një shkurtore në sfond. Kaloje tekstin si hyrje të shkurtores dhe dërgoje përmbledhjen si njoftim.
- `invalid-input` — Kërkesa dhe përgjigjja janë tepër të gjata për modelin ose teksti është në një gjuhë që modeli nuk e mbështet. `status["languages"]` rendit gjuhët e mbështetura.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Hapat e radhës

- Shembuj gati për ekzekutim në dosjen `cove-sdk` te shembujt e Cove janë `web_summary.mjs` (përmbledh një faqe uebi ose shpjegon pse modeli s’mund të përdoret) dhe `clipboard.mjs` (rregullon tekstin e kopjuar).
- Përktheje përmbledhjen pa internet me [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Lexoje me zë me `cove.speak(text=summary)`.
- Përmblidh faqe uebi me [Ruaj një faqe uebi si Markdown](save-web-page.md).

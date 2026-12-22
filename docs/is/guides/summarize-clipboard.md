# Taktu saman texta af klippiborðinu með líkaninu í tækinu

`ai.local.generate` svarar fyrirmælum með líkani Apple í tækinu. Skripta getur því lesið textann sem þú afritaðir, tekið hann saman og sett samantektina aftur á klippiborðið. Allt gerist í tækinu án nettengingar.

## Það sem þú býrð til

Afritaðu grein eða löng skilaboð og keyrðu skriptuna. Þá birtist samantekt í þremur setningum í glugga. Pikkaðu á Copy til að setja samantektina á klippiborðið í stað fyrri texta.

## Það sem þú þarft

- iOS eða iPadOS 26 eða nýrra og tæki sem styður Apple Intelligence. Kveikt þarf að vera á Apple Intelligence í stillingum.
- Cove opið á skjánum svo hægt sé að lesa klippiborðið og birta gluggann.
- Engin nettenging eða API-lykill er nauðsynlegur. Ekkert fer úr tækinu.

Líkanið er lítið og hentar vel til að taka saman texta, umorða hann og draga fram atriði úr honum. Þekking þess á staðreyndum utan textans er takmörkuð.

## Athugaðu hvort líkanið sé tiltækt

```python
import cove

print(cove.ai.local.get_status())
```

`available` er satt þegar hægt er að nota líkanið. Annars gefur `reason` ástæðuna, annaðhvort `os` (kerfið er eldra en útgáfa 26) eða `device`. `detail` gefur nánari upplýsingar, til dæmis `appleIntelligenceNotEnabled` eða `modelNotReady` (enn er verið að sækja líkanið). `message` er setning sem þú getur birt notandanum.

<a id="in-python"></a>

## Skriptan í Python

Vistaðu hana sem `Scripts/summarize.py`.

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

- `cove.paste()` og `cove.copy()` eru styttri heiti á `cove.data.clipboard.read()` og `cove.data.clipboard.write()`.
- `ui.alert` skilar vísitölu hnappsins sem var valinn, þannig að 0 táknar Copy. Aðferðin skilar `None` ef glugganum er lokað án þess að velja hnapp.
- Textinn er styttur í 12.000 stafi. Líkanið ræður aðeins við takmarkað magn í einu og mjög langur texti veldur villu.

<a id="in-node"></a>

## Skriptan í Node

Vistaðu hana sem `Scripts/summarize.mjs`.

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

## Keyrðu skriptuna

Afritaðu texta, farðu í Cove og pikkaðu á Run eða sláðu eftirfarandi inn í terminalinn.

```sh
python3 Scripts/summarize.py
```

Kerfið gæti spurt hvort Cove megi líma efni úr öðru forriti. Pikkaðu á Allow Paste.

## Svör með skilgreindri uppbyggingu

`ai.local.generate_object` (í Node `ai.local.generateObject`) skilar gögnum með uppbyggingu sem er skilgreind í JSON Schema. Þannig geturðu til dæmis dregið verkefni út úr skilaboðum.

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

Svarið fylgir alltaf skilgreindri uppbyggingu. `description` fyrir hvern eiginleika segir líkaninu hvers konar efni á þar heima.

## Ef eitthvað fer úrskeiðis

- `capability-unavailable` þýðir að líkanið er ekki tiltækt. `ai.local.getStatus()` segir hvers vegna.
- `needs-foreground` kemur upp ef Cove er ekki á skjánum. Lestur klippiborðs og birting glugga þurfa Cove opið, svo skriptan virkar ekki úr græjuhnappi eða flýtileið í bakgrunni. Sendu textann sem inntak flýtileiðarinnar og birtu samantektina í tilkynningu.
- `invalid-input` kemur upp ef fyrirmælin og svarið eru of löng fyrir líkanið eða ef líkanið styður ekki tungumál textans. `status["languages"]` sýnir hvaða tungumál það styður.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Næstu skref

- Í möppunni `cove-sdk` í dæmasafni Cove eru `web_summary.mjs` (tekur saman vefsíðu eða útskýrir hvers vegna líkanið er ekki tiltækt) og `clipboard.mjs` (snyrtir afritaðan texta).
- Þýddu samantektina án nettengingar með [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Lestu hana upphátt með `cove.speak(text=summary)`.
- Til að taka saman vefsíður skaltu skoða [Vistaðu vefsíðu sem Markdown](save-web-page.md).

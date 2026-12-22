# Ibuod ang laman ng clipboard gamit ang model sa device

Sumasagot ang `ai.local.generate` sa prompt gamit ang model ng Apple na tumatakbo sa device. Kaya nitong basahin ang kinopya mo, ibuod ito at ilagay ulit sa clipboard ang buod. Lahat ay ginagawa sa device kahit offline.

## Ang gagawin mo

Kumopya ng artikulo o mahabang mensahe at patakbuhin ang script. May lalabas na alert na may tatlong pangungusap na buod. I-tap ang Copy para mapalitan ng buod ang laman ng clipboard.

## Ang kailangan mo

- iOS o iPadOS 26 o mas bago at device na sumusuporta sa Apple Intelligence. I-on ang Apple Intelligence sa Settings.
- Dapat bukas sa screen ang Cove para mabasa ang clipboard at maipakita ang alert.
- Gumagana ito nang walang internet o API key. Walang data na umaalis sa device.

Maliit ang model. Mahusay ito sa pagbubuod, muling pagsulat at pagkuha ng mga detalye sa teksto. Limitado ang alam nitong mga fact.

## Tiyaking magagamit ang model

```python
import cove

print(cove.ai.local.get_status())
```

True ang `available` kapag magagamit ang model. Kung hindi, nasa `reason` ang dahilan: `os` (mas luma sa 26 ang system) o `device`. May dagdag na paliwanag sa `detail`, gaya ng `appleIntelligenceNotEnabled` o `modelNotReady` (nada-download pa). Ang `message` ay pangungusap na puwede mong ipakita.

<a id="in-python"></a>

## Ang script sa Python

I-save ito bilang `Scripts/summarize.py`.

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

- Ang `cove.paste()` at `cove.copy()` ay maiikling pangalan ng `cove.data.clipboard.read()` at `cove.data.clipboard.write()`.
- Ibinabalik ng `ui.alert` ang index ng button na na-tap, kaya 0 ang katumbas ng Copy. `None` ang ibinabalik kapag isinara ang alert nang walang pinili.
- Hanggang 12,000 character lang ang kinukuha mula sa teksto. Limitado ang kayang basahin ng model sa isang tawag, kaya magkaka-error kapag sobrang haba ng teksto.

<a id="in-node"></a>

## Ang script sa Node

I-save ito bilang `Scripts/summarize.mjs`.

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

## Patakbuhin ang script

Kumopya ng teksto, lumipat sa Cove at i-tap ang Run, o i-type ito sa terminal:

```sh
python3 Scripts/summarize.py
```

Maaaring itanong ng system kung papayagan mong mag-paste ang Cove mula sa ibang app. I-tap ang Allow Paste.

## Mga sagot na may istruktura

Ang `ai.local.generate_object` (sa Node, `ai.local.generateObject`) ay nagbabalik ng data na sumusunod sa JSON Schema. Halimbawa, puwede nitong ilista ang mga kailangang gawin na binanggit sa isang mensahe:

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

Laging sumusunod ang sagot sa istrukturang iyon. Ginagabayan ng `description` ng bawat property ang model.

## Mga posibleng problema

- `capability-unavailable`: Hindi magagamit dito ang model. Tingnan ang dahilan sa `ai.local.getStatus()`.
- `needs-foreground`: Kailangang bukas sa screen ang Cove para magamit ang clipboard at mga alert, kaya hindi puwedeng patakbuhin ang script mula sa button ng widget o sa shortcut na tumatakbo sa background. Ipasa ang teksto bilang input ng shortcut at ipadala ang buod bilang notification.
- `invalid-input`: Masyadong mahaba ang prompt at sagot para sa model, o nasa wikang hindi nito sinusuportahan ang teksto. Nasa `status["languages"]` ang listahan ng mga sinusuportahang wika.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Mga susunod na hakbang

- Mga halimbawang handa nang patakbuhin sa folder na `cove-sdk` sa Examples ng Cove: `web_summary.mjs` (nagbubuod ng web page o nagpapaliwanag kung bakit hindi magamit ang model) at `clipboard.mjs` (inaayos ang kinopyang teksto).
- Isalin offline ang buod gamit ang [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Ipabasa nang malakas ang buod gamit ang `cove.speak(text=summary)`.
- Magbuod ng mga web page. Tingnan ang [Mag-save ng web page bilang Markdown](save-web-page.md).

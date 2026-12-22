# Laburtu arbeleko testua gailuko modeloarekin

`ai.local.generate` metodoak Apple-ren gailuko modeloa erabiltzen du eskaera bati erantzuteko. Hala, script batek kopiatutako testua irakurri, laburtu eta laburpena arbelean jar dezake, gailuan bertan eta sarera konektatu gabe.

## Zer egingo duzu?

Kopiatu artikulu bat edo mezu luze bat eta exekutatu scripta. Alerta batek hiru esaldiko laburpena erakutsiko dizu. Sakatu Copy arbeleko edukia laburpenarekin ordezkatzeko.

## Zer behar duzu?

- iOS edo iPadOS 26 edo berriagoa, eta Apple Intelligence onartzen duen gailua. Aktibatu Apple Intelligence Settings aplikazioan.
- Cove pantailan irekita, arbela irakurtzeko eta alerta erakusteko.
- Ez duzu sareko konexiorik edo API gakorik behar. Datu guztiak gailuan geratzen dira.

Modeloa txikia da. Ondo moldatzen da testuak laburtzen, berridazten eta xehetasunak ateratzen. Gertaerei buruzko galderei erantzuteko, eman behar duen informazioa testuan bertan.

## Egiaztatu modeloa erabilgarri dagoela

```python
import cove

print(cove.ai.local.get_status())
```

Modeloa erabilgarri dagoenean, `available` egiazkoa da. Bestela, `reason` eremuak arrazoia ematen du: `os` (sistemaren bertsioa 26 baino zaharragoa da) edo `device`. `detail` eremuak xehetasun gehiago ematen ditu, adibidez, `appleIntelligenceNotEnabled` edo `modelNotReady` (oraindik deskargatzen ari da). `message` eremuak pantailan erakusteko moduko esaldi bat ematen du.

<a id="in-python"></a>

## Scripta Pythonen

Gorde `Scripts/summarize.py` izenarekin.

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

- `cove.paste()` eta `cove.copy()` dira `cove.data.clipboard.read()` eta `cove.data.clipboard.write()` metodoen izen laburrak, hurrenez hurren.
- `ui.alert` metodoak sakatutako botoiaren indizea itzultzen du. 0 Copy botoiari dagokio. Alerta aukerarik egin gabe ixten bada, `None` itzultzen du.
- Scriptak testua 12.000 karakterera mugatzen du. Modeloak testu kopuru mugatua irakur dezake aldi berean, eta testu luzeegiekin huts egiten du.

<a id="in-node"></a>

## Scripta Node-n

Gorde `Scripts/summarize.mjs` izenarekin.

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

## Exekutatu scripta

Kopiatu testu bat, itzuli Cove-ra eta sakatu Run, edo idatzi terminalean:

```sh
python3 Scripts/summarize.py
```

Sistemak beste aplikazio batetik itsasteko baimena eman nahi diozun galde diezazuke. Sakatu Allow Paste.

## Erantzun egituratuak

`ai.local.generate_object` metodoak (Node-n, `ai.local.generateObject`) JSON Schema batek zehaztutako egiturarekin itzultzen ditu datuak. Adibidez, mezu batean aipatutako egitekoak atera ditzakezu:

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

Erantzunak beti du egitura hori. Propietate bakoitzaren `description` eremuak modeloa gidatzen du.

## Sor daitezkeen arazoak

- `capability-unavailable` jaso duzu modeloa hemen ezin delako erabili. `ai.local.getStatus()` metodoak arrazoia ematen du.
- `needs-foreground` jaso duzu arbela irakurtzeko eta alertak erakusteko Cove pantailan egon behar delako. Horregatik, script hau ezin da widgetaren botoi batetik edo atzeko planoko lasterbide batetik exekutatu. Eman testua lasterbidearen sarrera gisa eta bidali laburpena jakinarazpen batean.
- `invalid-input` jaso duzu eskaera eta erantzuna modeloarentzat luzeegiak direlako, edo testuaren hizkuntza onartuta ez dagoelako. `status["languages"]` eremuak onartutako hizkuntzak zerrendatzen ditu.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Hurrengo urratsak

- Probatu Cove-ren adibideetako `cove-sdk` karpetan dauden `web_summary.mjs` (web-orri bat laburtzen du edo modeloa zergatik ez dagoen erabilgarri azaltzen du) eta `clipboard.mjs` (kopiatutako testua txukuntzen du).
- Itzuli laburpena konexiorik gabe. [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Irakurri laburpena ozen `cove.speak(text=summary)` erabiliz.
- Laburtu web-orriak. [Gorde web-orri bat Markdown formatuan](save-web-page.md).

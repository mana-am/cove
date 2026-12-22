# Crynhoi'r clipfwrdd gyda'r model ar y ddyfais

Mae `ai.local.generate` yn ateb anogwr gyda model Apple ar y ddyfais. Gall sgript ddarllen y testun a gopïoch, ei grynhoi a rhoi'r crynodeb yn ôl ar y clipfwrdd, i gyd ar y ddyfais ac all-lein.

## Beth fyddwch chi'n ei greu

Copïwch erthygl neu neges hir a rhedwch y sgript. Bydd rhybudd yn dangos crynodeb tair brawddeg. Tapiwch Copïo i roi'r crynodeb ar y clipfwrdd yn lle'r testun gwreiddiol.

## Beth sydd ei angen

- iOS neu iPadOS 26 neu'n ddiweddarach, dyfais sy'n cefnogi Apple Intelligence, ac Apple Intelligence wedi'i droi ymlaen yn Settings.
- Cove ar agor ar y sgrin er mwyn darllen y clipfwrdd a dangos y rhybudd.
- Does dim angen rhwydwaith nac allwedd API. Does dim yn gadael y ddyfais.

Mae'r model yn fach. Mae'n dda am grynhoi, ailysgrifennu a thynnu manylion o destun. Gall gael trafferth gydag atebion sy'n dibynnu ar wybodaeth nad yw yn y testun.

## Gwiriwch a yw'r model ar gael

```python
import cove

print(cove.ai.local.get_status())
```

Mae `available` yn true pan fydd y model ar gael. Fel arall, mae `reason` yn rhoi'r rheswm, sef `os` (system hŷn na 26) neu `device`. Mae `detail` yn rhoi rhagor o fanylion, fel `appleIntelligenceNotEnabled` neu `modelNotReady` (wrthi'n lawrlwytho). Brawddeg y gallwch ei dangos yw `message`.

<a id="in-python"></a>

## Y sgript yn Python

Cadwch hi fel `Scripts/summarize.py`.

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

- Mae `cove.paste()` a `cove.copy()` yn enwau byr ar `cove.data.clipboard.read()` a `cove.data.clipboard.write()`.
- Mae `ui.alert` yn dychwelyd mynegai'r botwm y tapiwyd arno, felly 0 yw Copïo. Mae'n dychwelyd `None` os caiff y rhybudd ei gau heb ddewis.
- Torrir y testun i 12,000 o nodau. Mae terfyn ar faint y gall y model ei ddarllen ar y tro, felly bydd testun hir iawn yn achosi gwall.

<a id="in-node"></a>

## Y sgript yn Node

Cadwch hi fel `Scripts/summarize.mjs`.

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

## Rhedeg y sgript

Copïwch rywfaint o destun, newidiwch i Cove ac yna tapiwch Rhedeg, neu deipiwch y gorchymyn hwn yn y derfynell:

```sh
python3 Scripts/summarize.py
```

Efallai y bydd y system yn gofyn a gaiff Cove ludo o ap arall. Tapiwch Caniatáu Gludo.

## Atebion strwythuredig

Mae `ai.local.generate_object` (Node: `ai.local.generateObject`) yn dychwelyd data ar ffurf JSON Schema yn lle testun, er enghraifft rhestr o bethau i'w gwneud sy'n deillio o neges:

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

Mae'r ateb bob amser yn dilyn y strwythur hwnnw. Mae `description` pob priodwedd yn rhoi arweiniad i'r model.

## Beth all fynd o'i le

- `capability-unavailable`: does dim modd defnyddio'r model yma. Mae `ai.local.getStatus()` yn dweud pam.
- `needs-foreground`: mae angen Cove ar y sgrin ar y clipfwrdd a'r rhybuddion, felly ni all y sgript hon redeg o fotwm teclyn nac o lwybr byr yn y cefndir. Pasiwch y testun fel mewnbwn y llwybr byr ac anfonwch y crynodeb fel hysbysiad.
- `invalid-input`: mae'r anogwr a'r ateb yn rhy hir i'r model, neu mae'r testun mewn iaith nad yw'r model yn ei chefnogi (mae `status["languages"]` yn rhestru'r ieithoedd a gefnogir).

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Camau nesaf

- Mae enghreifftiau parod i'w rhedeg yn y ffolder `cove-sdk` yn Enghreifftiau Cove, gan gynnwys `web_summary.mjs` (crynhoi tudalen we neu esbonio pam nad yw'r model ar gael) a `clipboard.mjs` (tacluso'r testun a gopïwyd).
- Cyfieithwch y crynodeb all-lein gyda [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Darllenwch ef yn uchel gyda `cove.speak(text=summary)`.
- I grynhoi tudalennau gwe, gweler [Cadw tudalen we fel Markdown](save-web-page.md).

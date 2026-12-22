# Kopieer die teks uit ’n foto

Met `media.photoPicker.pickSingle` kies jy ’n foto en met `media.scan.text` lees jy die teks op die toestel. Met tien reëls kode kry jy dus kopieerbare teks uit ’n foto van ’n bladsy, bord of kwitansie.

## Wat jy bou

Laat loop die skrip en kies ’n foto. Die skrip wys die teks en kopieer dit na die knipbord.

## Wat jy nodig het

- Cove op ’n iPhone of iPad, oop op die skerm. Die fotokieser gebruik ’n venster.
- Die stelsel se fotokieser deel slegs die foto wat jy kies, sonder enige toestemmings. Die toestel lees die teks sonder ’n netwerkverbinding.

<a id="in-python"></a>

## Die skrip in Python

Stoor dit as `Scripts/photo_text.py`.

```python
import sys

import cove

photo = cove.media.photo_picker.pick_single(type="image")
if photo is None:
    sys.exit("No photo picked.")

result = cove.media.scan.text(path=photo["path"])
if not result["text"]:
    sys.exit("No text found in the photo.")

print(result["text"])
cove.copy(text=result["text"])
cove.ui.toast(text=f"Copied {len(result['lines'])} lines", style="success")
```

- `pick_single` kopieer die foto na `~/Cove SDK/Photos` en gee `{path, type, width, height, ...}` terug. As jy kanselleer, gee dit `None` terug.
- `scan.text` gee `{text, lines}` terug. Elke reël het `text`, `confidence` (0 tot 1) en `box`, die posisie in die prent as breuke gemeet vanaf die boonste linkerhoek.
- Foto’s is dikwels in HEIC-formaat. `scan.text` kan HEIC, JPEG en PNG lees.

<a id="in-node"></a>

## Die skrip in Node

Stoor dit as `Scripts/photo-text.mjs`.

```js
import { data, media, ui } from 'cove';

const photo = await media.photoPicker.pickSingle({ type: 'image' });
if (!photo) {
  console.error('No photo picked.');
  process.exit(1);
}

const result = await media.scan.text({ path: photo.path });
if (!result.text) {
  console.error('No text found in the photo.');
  process.exit(1);
}

console.log(result.text);
await data.clipboard.write({ text: result.text });
await ui.toast({ text: `Copied ${result.lines.length} lines`, style: 'success' });
```

## Laat loop die skrip

Tik op Run in die skripredigeerder of tik die volgende in die terminaal.

```sh
python3 Scripts/photo_text.py
```

Jy kan ook ’n prent wat reeds in Cove se vouer is, vanuit die terminaal lees.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Paaie is absoluut of relatief tot Cove se vouer (On My iPhone › Cove in die Files-app).

## Kry beter resultate

- As jy weet watter tale in die teks voorkom, gee hulle in volgorde van voorkeur met `languages=["en-US", "zh-Hans"]`. Die model bespeur hulle by verstek.
- `level="fast"` werk vinniger vir groot, duidelike teks. Die verstekwaarde `accurate` werk beter vir fynskrif.
- Hou net die reëls waaroor die model seker is met `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Ander maniere om die prent te kry

- Kies verskeie foto’s op een slag met `cove.media.photo_picker.pick(limit=0)`. Dit gee ’n lys terug (0 beteken daar is geen beperking nie).
- Neem ’n nuwe foto met `cove.media.camera.take_photo()`. Die stelsel vra die eerste keer vir kameratoegang.
- Skandeer ’n dokument met `cove.media.scan.document()`. Dit maak die stelsel se dokumentskandeerder oop, maak elke bladsy reguit en gee die paaie na die bladsyprente in volgorde terug. Gee elke pad aan `scan.text`.
- Kry die jongste skermskoot met `cove.media.photo_library.get_latest(limit=1)`. Dit gee die jongste foto’s en skermskote terug sonder ’n kieser. Die stelsel vra die eerste keer vir toegang tot die hele fotobiblioteek.
- Lees QR-kodes en strepieskodes uit ’n prent met `cove.media.scan.barcode_in_image(path=...)`.

## Wat kan skeefloop?

- `needs-foreground` beteken Cove moet op die skerm oop wees vir die kieser. As jy ’n kortpad in die agtergrond laat loop, gee ’n lêer deur en roep net `scan.text` aan. Dit werk sonder ’n venster.
- `invalid-input` beteken die pad wys nie na ’n lêer nie. Paaie is absoluut of relatief tot Cove se vouer.
- `permission-denied` kom net voor as toegang vir die kamera, die dokumentskandeerder of `photo_library.get_latest` afgeskakel is. Skakel dit aan onder Settings › Apps › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Volgende stappe

- Probeer `photo_text.py` in die `cove-sdk`-vouer van Cove se voorbeelde. In dieselfde vouer neem `camera_and_photos.py` ’n foto, stoor ’n prent in Photos en vind die jongste skermskoot.
- Som die teks op of vertaal dit met [Som die knipbord op](summarize-clipboard.md) en [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Stoor die resultaat as ’n herinnering met [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Kry al die skandeermetodes in die [media-verwysing](../reference/media.md#media.scan.text).

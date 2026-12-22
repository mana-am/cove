# Copïo testun o lun

Mae `media.photoPicker.pickSingle` yn gadael i ti ddewis llun, ac mae `media.scan.text` yn darllen y testun ynddo ar y ddyfais. Mae sgript ddeg llinell yn ddigon i gael testun y gelli di ei gopïo o lun o dudalen, arwydd neu dderbynneb.

## Beth fyddi di'n ei greu

Rheda'r sgript a dewisa lun. Bydd y sgript yn argraffu'r testun sydd ynddo ac yn ei gopïo i'r clipfwrdd.

## Beth sydd ei angen

- Cove ar iPhone neu iPad, ar agor ar y sgrin, gan fod y dewiswr lluniau'n ffenestr.
- Mae dewiswr lluniau'r system yn rhannu'r llun rwyt ti'n ei ddewis yn unig, felly does dim angen caniatâd. Mae'r testun yn cael ei ddarllen ar y ddyfais ei hun, felly does dim angen rhwydwaith.

<a id="in-python"></a>

## Y sgript yn Python

Cadwa hi fel `Scripts/photo_text.py`.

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

- Mae `pick_single` yn copïo'r llun i `~/Cove SDK/Photos` ac yn dychwelyd `{path, type, width, height, ...}`. Mae'n dychwelyd `None` pan fyddi di'n canslo.
- Mae `scan.text` yn dychwelyd `{text, lines}`. Mae gan bob llinell `text`, `confidence` (0 i 1) a `box`, sy'n rhoi safle'r llinell yn y llun ar ffurf ffracsiynau o'r gornel chwith uchaf.
- Mae lluniau'n aml ar ffurf HEIC. Gall `scan.text` ddarllen HEIC, JPEG a PNG.

<a id="in-node"></a>

## Y sgript yn Node

Cadwa hi fel `Scripts/photo-text.mjs`.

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

## Rhedeg y sgript

Tapia Run yng ngolygydd y sgript neu deipia hyn yn y derfynell:

```sh
python3 Scripts/photo_text.py
```

Os yw'r llun eisoes yn ffolder Cove, gelli di ei ddarllen o'r derfynell hefyd:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Mae llwybrau'n absoliwt neu'n gymharol i ffolder Cove (On My iPhone › Cove yn yr ap Files).

## Cael canlyniadau gwell

- Os wyt ti'n gwybod pa ieithoedd sydd yn y llun, rhestra nhw yn nhrefn dy ddewis gyda `languages=["en-US", "zh-Hans"]`. Yn ddiofyn, mae'r sgript yn eu hadnabod yn awtomatig.
- Mae `level="fast"` yn gyflymach ar gyfer testun mawr, clir. Mae'r gosodiad diofyn, `accurate`, yn well ar gyfer print mân.
- Cadwa'r llinellau y mae'r model yn hyderus yn eu cylch yn unig: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Ffyrdd eraill o gael llun

- I ddewis sawl llun ar unwaith, defnyddia `cove.media.photo_picker.pick(limit=0)`. Mae'n dychwelyd rhestr (mae 0 yn golygu nad oes terfyn).
- I dynnu llun newydd, defnyddia `cove.media.camera.take_photo()`. Mae'n gofyn am ganiatâd i ddefnyddio'r camera y tro cyntaf.
- I sganio dogfen, defnyddia `cove.media.scan.document()`. Mae'n agor sganiwr dogfennau'r system, yn sythu pob tudalen ac yn dychwelyd llwybrau delweddau'r tudalennau yn eu trefn. Pasa bob llwybr i `scan.text`.
- I gael y sgrinlun diweddaraf, defnyddia `cove.media.photo_library.get_latest(limit=1)`. Mae'n dychwelyd y lluniau a'r sgrinluniau diweddaraf heb agor dewiswr. Mae angen mynediad at y llyfrgell luniau gyfan, felly mae'r system yn gofyn am ganiatâd y tro cyntaf.
- I ddarllen codau QR a chodau bar mewn llun, defnyddia `cove.media.scan.barcode_in_image(path=...)`.

## Beth all fynd o'i le

- `needs-foreground`. Mae angen i Cove fod ar y sgrin i agor y dewiswr. O lwybr byr yn y cefndir, pasa ffeil a galwa `scan.text` ar ei ben ei hun. Gall redeg heb ffenestr.
- `invalid-input`. Nid yw'r llwybr yn pwyntio at ffeil. Mae llwybrau'n absoliwt neu'n gymharol i ffolder Cove.
- `permission-denied`. Mae'r gwall hwn yn berthnasol i'r camera, y sganiwr dogfennau neu `photo_library.get_latest` yn unig, pan fo mynediad wedi'i ddiffodd. Troa fynediad ymlaen yn Settings › Apps › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Camau nesaf

- Mae `photo_text.py` yn barod i'w redeg yn ffolder `cove-sdk` yn Examples Cove. Yn yr un ffolder, mae `camera_and_photos.py` yn tynnu llun, yn cadw llun i Photos ac yn dod o hyd i'r sgrinlun diweddaraf.
- I grynhoi neu gyfieithu'r testun, gweler [Crynhoi'r clipfwrdd](summarize-clipboard.md) ac [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Cadwa'r canlyniad fel nodyn atgoffa. [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Mae'r [cyfeirnod media](../reference/media.md#media.scan.text) yn rhestru'r holl ddulliau sganio.

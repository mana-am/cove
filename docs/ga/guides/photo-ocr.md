# Cóipeáil an téacs ó ghrianghraf

Le `media.photoPicker.pickSingle` roghnaíonn tú grianghraf, agus le `media.scan.text` léann tú an téacs ann ar an ngléas. Le deich líne de script, faigheann tú téacs is féidir a chóipeáil ó ghrianghraf de leathanach, de chomhartha nó d’admháil.

## An rud a dhéanfaidh tú

Rith an script agus roghnaigh grianghraf. Priontálfar an téacs agus cóipeálfar chuig an ngearrthaisce é.

## Na rudaí a bheidh uait

- Cove ar iPhone nó iPad, ar oscailt ar an scáileán (osclaítear fuinneog chun grianghraf a roghnú).
- Ní gá cead ar bith. Ní roinneann roghnóir grianghraf an chórais ach an grianghraf a roghnaíonn tú. Léitear an téacs ar an ngléas féin, gan nasc líonra.

<a id="in-python"></a>

## An script in Python

Sábháil mar `Scripts/photo_text.py` í.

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

- Cóipeálann `pick_single` an grianghraf go `~/Cove SDK/Photos` agus tugann sé `{path, type, width, height, ...}` ar ais. Má chealaíonn tú é, tugann sé `None` ar ais.
- Tugann `scan.text` `{text, lines}` ar ais. Tá `text`, `confidence` (0 go 1) agus `box` i ngach líne. Tugann `box` suíomh na líne san íomhá mar chodáin arna dtomhas ón gcúinne uachtarach ar chlé.
- Bíonn grianghraif i bhformáid HEIC go minic. Léann `scan.text` HEIC, JPEG agus PNG.

<a id="in-node"></a>

## An script in Node

Sábháil mar `Scripts/photo-text.mjs` í.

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

## Rith an script

Tapáil Rith in eagarthóir na scripte nó clóscríobh an méid seo sa teirminéal.

```sh
python3 Scripts/photo_text.py
```

Má tá íomhá i bhfillteán Cove cheana féin, is féidir í a úsáid ón teirminéal freisin.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Is féidir cosáin iomlána nó cosáin i gcoibhneas le fillteán Cove a úsáid (Ar m’iPhone › Cove san aip Comhaid).

## Torthaí níos fearr

- Má tá na teangacha ar eolas agat, tabhair iad in ord tosaíochta le `languages=["en-US", "zh-Hans"]`. De réir réamhshocraithe, braitear go huathoibríoch iad.
- Bíonn `level="fast"` níos tapúla do théacs mór soiléir. Is fearr an réamhshocrú `accurate` do chló beag.
- Coinnigh na línte a bhfuil an tsamhail muiníneach astu le `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Bealaí eile leis an íomhá a fháil

- Chun roinnt grianghraf a roghnú ag an am céanna, úsáid `cove.media.photo_picker.pick(limit=0)`. Tugann sé liosta ar ais (ciallaíonn 0 nach bhfuil teorainn ann).
- Chun grianghraf nua a thógáil, úsáid `cove.media.camera.take_photo()`. Iarrann sé cead an ceamara a úsáid an chéad uair.
- Chun doiciméad a scanadh, úsáid `cove.media.scan.document()`. Osclaíonn sé scanóir doiciméad an chórais, díríonn sé gach leathanach agus tugann sé cosáin íomhánna na leathanach ar ais in ord. Tabhair gach cosán do `scan.text`.
- Chun an ghabháil scáileáin is déanaí a fháil, úsáid `cove.media.photo_library.get_latest(limit=1)`. Tugann sé na grianghraif agus na gabhálacha scáileáin is déanaí ar ais gan roghnóir a oscailt. Teastaíonn rochtain ar an leabharlann iomlán grianghraf, mar sin iarrann an córas cead an chéad uair.
- Chun cóid QR agus barrachóid a léamh ó íomhá, úsáid `cove.media.scan.barcode_in_image(path=...)`.

## Fadhbanna a d’fhéadfadh teacht chun cinn

- `needs-foreground`: ní mór Cove a bheith ar an scáileán chun an roghnóir a oscailt. Má tá aicearra ag rith sa chúlra, tabhair comhad do `scan.text` go díreach. Oibríonn sé gan fuinneog.
- `invalid-input`: ní thagraíonn an cosán do chomhad. Úsáid cosán iomlán nó cosán i gcoibhneas le fillteán Cove.
- `permission-denied`: tarlaíonn sé seo nuair atá rochtain múchta don cheamara, don scanóir doiciméad nó do `photo_library.get_latest` amháin. Cas air arís í faoi Socruithe › Aipeanna › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Na chéad chéimeanna eile

- Tá leagan réidh le rith, `photo_text.py`, san fhillteán `cove-sdk` i Samplaí Cove. Tógann `camera_and_photos.py` san fhillteán céanna grianghraf, sábhálann sé íomhá san aip Grianghraif agus aimsíonn sé an ghabháil scáileáin is déanaí.
- Chun achoimre nó aistriúchán a fháil, féach [Déan achoimre ar an ngearrthaisce](summarize-clipboard.md) agus [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Chun an toradh a shábháil mar mheabhrúchán, féach [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Tá na modhanna scanacháin uile sa [tagairt do na meáin](../reference/media.md#media.scan.text).

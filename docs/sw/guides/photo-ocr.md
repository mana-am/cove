# Nakili maandishi kutoka kwenye picha

`media.photoPicker.pickSingle` hukuwezesha kuchagua picha, na `media.scan.text` husoma maandishi yake kwenye kifaa. Kwa mistari kumi tu ya msimbo unaweza kupata maandishi ya kunakili kutoka kwenye picha ya ukurasa, bango au risiti.

## Utakachounda

Endesha skripti na uchague picha. Maandishi yake yatachapishwa na kunakiliwa kwenye ubao wa kunakili.

## Unachohitaji

- Cove kwenye iPhone au iPad, ikiwa wazi kwenye skrini ili kiteua picha kiweze kufunguka.
- Huhitaji kutoa ruhusa. Kiteua picha cha mfumo hushiriki picha uliyochagua pekee. Maandishi husomwa kwenye kifaa bila intaneti.

<a id="in-python"></a>

## Skripti ya Python

Ihifadhi kama `Scripts/photo_text.py`.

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

- `pick_single` hunakili picha kwenye `~/Cove SDK/Photos` na kurudisha `{path, type, width, height, ...}`. Ukighairi, hurudisha `None`.
- `scan.text` hurudisha `{text, lines}`. Kila mstari una `text`, `confidence` (0 hadi 1) na `box`, inayobainisha nafasi yake kwenye picha kwa sehemu za vipimo kuanzia kona ya juu kushoto.
- Picha nyingi huwa katika umbizo la HEIC. `scan.text` husoma HEIC, JPEG na PNG.

<a id="in-node"></a>

## Skripti ya Node

Ihifadhi kama `Scripts/photo-text.mjs`.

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

## Jinsi ya kuiendesha

Gusa Run kwenye kihariri cha skripti au andika amri hii kwenye terminali:

```sh
python3 Scripts/photo_text.py
```

Unaweza pia kutumia terminali kusoma picha ambayo tayari iko kwenye folda ya Cove:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Tumia njia kamili au njia inayoanzia kwenye folda ya Cove (On My iPhone › Cove katika programu ya Files).

## Jinsi ya kupata matokeo bora

- Ukijua lugha za maandishi, zitaje kwa mpangilio unaopendelea, kwa mfano `languages=["en-US", "zh-Hans"]`. Usipozitaja, zitatambuliwa kiotomatiki.
- `level="fast"` husoma maandishi makubwa na yaliyo wazi kwa haraka zaidi. Chaguo-msingi la `accurate` linafaa zaidi kwa maandishi madogo.
- Bakiza mistari ambayo modeli imeitambua kwa uhakika: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Njia nyingine za kupata picha

- Picha kadhaa kwa wakati mmoja: `cove.media.photo_picker.pick(limit=0)` hurudisha orodha (0 humaanisha hakuna kikomo).
- Piga picha mpya: `cove.media.camera.take_photo()` huomba ruhusa ya kutumia kamera mara ya kwanza.
- Changanua hati: `cove.media.scan.document()` hufungua kichanganuzi cha hati cha mfumo, hunyoosha kila ukurasa na kurudisha njia za picha kwa mpangilio wa kurasa. Pitisha kila njia kwa `scan.text`.
- Picha ya skrini ya karibuni zaidi: `cove.media.photo_library.get_latest(limit=1)` hurudisha picha na picha za skrini za karibuni zaidi bila kufungua kiteua picha. Inahitaji ufikiaji wa maktaba yote ya picha, hivyo mfumo huomba ruhusa mara ya kwanza.
- Misimbo ya QR na misimbopau: `cove.media.scan.barcode_in_image(path=...)` huisoma kwenye picha.

## Matatizo yanayoweza kutokea

- `needs-foreground`: Kiteua picha kinahitaji Cove iwe wazi kwenye skrini. Kwa njia ya mkato inayoendeshwa chinichini, pitisha faili na uite `scan.text` pekee, ambayo haihitaji dirisha.
- `invalid-input`: Njia uliyoandika haielekezi kwenye faili. Tumia njia kamili au njia inayoanzia kwenye folda ya Cove.
- `permission-denied`: Hutokea kwa kamera, kichanganuzi cha hati au `photo_library.get_latest` ikiwa ufikiaji umezimwa. Uwashe kwenye Settings › Apps › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Hatua zinazofuata

- Mfano ulio tayari kuendeshwa ni `photo_text.py` kwenye folda ya `cove-sdk` katika Examples za Cove. `camera_and_photos.py` iliyo humo hupiga picha, huhifadhi picha kwenye Photos na kutafuta picha ya skrini ya karibuni zaidi.
- Fupisha au tafsiri maandishi: [Fupisha maandishi yaliyonakiliwa](summarize-clipboard.md) na [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Hifadhi matokeo kama kikumbusho: [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Mbinu zote za kuchanganua: [Marejeleo ya media](../reference/media.md#media.scan.text).

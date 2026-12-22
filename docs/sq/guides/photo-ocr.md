# Kopjo tekstin nga një foto

Me `media.photoPicker.pickSingle` zgjedh një foto dhe me `media.scan.text` lexon tekstin e saj në pajisje. Kështu, me një skript prej dhjetë rreshtash mund të kopjosh tekstin e një faqeje, tabele apo fature të fotografuar.

## Çfarë do të krijosh

Ekzekuto skriptin dhe zgjidh një foto. Teksti i saj afishohet dhe kopjohet në kujtesën e përkohshme.

## Çfarë të duhet

- Cove në iPhone ose iPad, i hapur në ekran, sepse përzgjedhësi i fotove shfaqet në një dritare.
- Përzgjedhësi i sistemit ndan vetëm foton që zgjedh, ndaj s’të duhet leje. Teksti lexohet në pajisje, pa lidhje me internetin.

<a id="in-python"></a>

## Skripti në Python

Ruaje si `Scripts/photo_text.py`.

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

- `pick_single` kopjon foton te `~/Cove SDK/Photos` dhe kthen `{path, type, width, height, ...}`. Nëse e anulon përzgjedhjen, kthen `None`.
- `scan.text` kthen `{text, lines}`. Çdo rresht ka `text`, `confidence` (nga 0 në 1) dhe `box`, që tregon pozicionin në figurë me koordinata të shprehura si pjesë të përmasave të saj, duke nisur nga këndi i sipërm majtas.
- Fotot shpesh janë në formatin HEIC. `scan.text` lexon HEIC, JPEG dhe PNG.

<a id="in-node"></a>

## Skripti në Node

Ruaje si `Scripts/photo-text.mjs`.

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

## Ekzekutoje

Prek Run në redaktuesin e skriptit ose shkruaj në terminal:

```sh
python3 Scripts/photo_text.py
```

Nëse fotoja ndodhet tashmë në dosjen e Cove, mund ta lexosh edhe nga terminali:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Shtigjet mund të jenë absolute ose relative ndaj dosjes së Cove (On My iPhone › Cove në aplikacionin Files).

## Si të marrësh rezultate më të mira

- Nëse i di gjuhët, jepi sipas rendit të preferencës me `languages=["en-US", "zh-Hans"]`. Si parazgjedhje, ato dallohen automatikisht.
- `level="fast"` është më i shpejtë për tekst të madh e të qartë. Parazgjedhja `accurate` jep rezultate më të mira për shkronja të vogla.
- Mbaj vetëm rreshtat për të cilët modeli ka besim të mjaftueshëm: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Mënyra të tjera për të marrë një figurë

- Për disa foto njëherësh, `cove.media.photo_picker.pick(limit=0)` kthen një listë (0 do të thotë pa kufi).
- Për të bërë një foto të re, përdor `cove.media.camera.take_photo()`. Herën e parë kërkon leje për kamerën.
- Për të skanuar një dokument, përdor `cove.media.scan.document()`. Hap skanerin e dokumenteve të sistemit, drejton çdo faqe dhe kthen me radhë shtigjet e figurave të faqeve. Kaloja secilin shteg metodës `scan.text`.
- Për pamjen më të fundit të ekranit, `cove.media.photo_library.get_latest(limit=1)` kthen fotot dhe pamjet më të fundit të ekranit pa hapur përzgjedhësin. I duhet qasje në gjithë bibliotekën e fotove, ndaj sistemi kërkon leje herën e parë.
- Për kodet QR dhe barkodet, `cove.media.scan.barcode_in_image(path=...)` i lexon nga një figurë.

## Çfarë mund të shkojë keq

- `needs-foreground` — Përzgjedhësi kërkon që Cove të jetë i hapur në ekran. Nga një shkurtore që ekzekutohet në sfond, kalo një skedar dhe thirr vetëm `scan.text`, që punon pa dritare.
- `invalid-input` — Shtegu nuk çon te një skedar. Shtigjet mund të jenë absolute ose relative ndaj dosjes së Cove.
- `permission-denied` — Shfaqet vetëm për kamerën, skanerin e dokumenteve ose `photo_library.get_latest`, kur qasja është çaktivizuar. Aktivizoje te Settings › Apps › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Hapat e radhës

- Një variant gati për ekzekutim është `photo_text.py` në dosjen `cove-sdk` te shembujt e Cove. Në të njëjtën dosje, `camera_and_photos.py` bën një foto, ruan një figurë në Photos dhe gjen pamjen më të fundit të ekranit.
- Përmblidh ose përkthe tekstin me [Përmblidh tekstin e kopjuar](summarize-clipboard.md) dhe [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Ruaj rezultatin si kujtues me [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Për të gjitha metodat e skanimit, shih [referencën për media](../reference/media.md#media.scan.text).

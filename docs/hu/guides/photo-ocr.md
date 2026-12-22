# Szöveg másolása fotóról

A `media.photoPicker.pickSingle` segítségével kiválaszthatsz egy fotót, a `media.scan.text` pedig a készüléken olvassa ki belőle a szöveget. Így egy tízsoros szkript is elég ahhoz, hogy kimásold egy lefotózott oldal, tábla vagy nyugta szövegét.

## Mit készítesz?

Futtasd a szkriptet, válassz ki egy fotót, és a szkript kiírja a felismert szöveget, majd a vágólapra másolja.

## Mire lesz szükséged?

- Cove iPhone-on vagy iPaden, nyitva a képernyőn, hogy megjelenhessen a fotóválasztó ablaka.
- A rendszer fotóválasztója csak a kiválasztott fotót adja át, így engedélyre nincs szükség. A szövegfelismerés a készüléken történik, internetkapcsolat nélkül.

<a id="in-python"></a>

## A szkript Pythonban

Mentsd el `Scripts/photo_text.py` néven.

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

- A `pick_single` a `~/Cove SDK/Photos` mappába másolja a fotót, és a `{path, type, width, height, ...}` adatokat adja vissza. Ha megszakítod a kiválasztást, `None` értéket ad.
- A `scan.text` visszatérési értéke `{text, lines}`. Minden sorban szerepel a `text`, a `confidence` (0 és 1 közötti érték) és a `box`, amely a kép bal felső sarkához képest, arányos koordinátákkal adja meg a sor helyét.
- A fotók gyakran HEIC formátumúak. A `scan.text` a HEIC, JPEG és PNG képeket is olvassa.

<a id="in-node"></a>

## A szkript Node-ban

Mentsd el `Scripts/photo-text.mjs` néven.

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

## Futtatás

Koppints a Futtatás gombra a szerkesztőben, vagy írd be a terminálba a következőt.

```sh
python3 Scripts/photo_text.py
```

Ha a kép már a Cove mappájában van, közvetlenül a terminálból is feldolgozhatod.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Az útvonal lehet abszolút vagy a Cove mappájához viszonyított. A mappát a Fájlok appban a Saját iPhone-on › Cove alatt találod.

## Jobb eredmények

- Ha ismered a szöveg nyelveit, add meg őket fontossági sorrendben, például így: `languages=["en-US", "zh-Hans"]`. Alapértelmezés szerint a felismerés automatikus.
- A `level="fast"` gyorsabb a nagy, jól olvasható szövegnél. Az alapértelmezett `accurate` jobb az apró betűs részekhez.
- Csak a kellő bizonyossággal felismert sorokat tartsd meg: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## A kép kiválasztásának egyéb módjai

- Több fotó egyszerre. A `cove.media.photo_picker.pick(limit=0)` listát ad vissza (a 0 azt jelenti, hogy nincs korlát).
- Új fotó készítése. A `cove.media.camera.take_photo()` az első alkalommal engedélyt kér a kamera használatához.
- Dokumentum beolvasása. A `cove.media.scan.document()` megnyitja a rendszer dokumentumszkennerét, kiegyenesíti az oldalakat, és sorrendben visszaadja a képek útvonalát. Add át őket egyenként a `scan.text` metódusnak.
- A legújabb képernyőfotó. A `cove.media.photo_library.get_latest(limit=1)` választóablak nélkül adja vissza a legfrissebb fotókat és képernyőfotókat. Ehhez a teljes fotókönyvtárhoz kell hozzáférnie, ezért a rendszer az első alkalommal engedélyt kér.
- QR-kódok és vonalkódok. A `cove.media.scan.barcode_in_image(path=...)` képről olvassa be őket.

## Mi okozhat gondot?

- `needs-foreground` – A fotóválasztóhoz a Cove-nak nyitva kell lennie a képernyőn. Háttérben futó parancsból adj át egy fájlt, és csak az ablak nélkül is működő `scan.text` metódust hívd meg.
- `invalid-input` – Az útvonal nem mutat fájlra. Abszolút vagy a Cove mappájához viszonyított útvonalat adj meg.
- `permission-denied` – Ezt a hibát csak a kamera, a dokumentumszkenner vagy a `photo_library.get_latest` jelezheti, ha a hozzáférés ki van kapcsolva. Kapcsold be a Beállítások › Appok › Cove alatt.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Következő lépések

- A Cove példái között, a `cove-sdk` mappában megtalálod a futtatásra kész `photo_text.py` szkriptet. Ugyanott a `camera_and_photos.py` fotót készít, egy képet a Fotókba ment, és megkeresi a legújabb képernyőfotót.
- Foglald össze vagy fordítsd le a szöveget. Lásd [A vágólap szövegének összefoglalása](summarize-clipboard.md) útmutatót és az [ai.translate.translate](../reference/ai.md#ai.translate.translate) metódust.
- Mentsd el az eredményt emlékeztetőként a [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder) metódussal.
- A beolvasási metódusok teljes listája a [media referenciájában](../reference/media.md#media.scan.text) található.

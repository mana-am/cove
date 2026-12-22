# Kopē tekstu no fotoattēla

Ar `media.photoPicker.pickSingle` vari izvēlēties fotoattēlu, un `media.scan.text` nolasa tajā redzamo tekstu pašā ierīcē. Ar desmit skripta rindām vari iegūt kopējamu tekstu no nofotografētas lapas, izkārtnes vai čeka.

## Ko izveidosi

Palaid skriptu un izvēlies fotoattēlu. Skripts izvadīs atpazīto tekstu un nokopēs to starpliktuvē.

## Kas vajadzīgs

- Ekrānā atvērta lietotne Cove iPhone vai iPad ierīcē, jo fotoattēlu izvēlei vajadzīgs logs.
- Sistēmas fotoattēlu atlasītājs kopīgo tikai izvēlēto attēlu, tāpēc atļaujas nav vajadzīgas. Tekstu nolasa ierīcē, tāpēc nav vajadzīgs internets.

<a id="in-python"></a>

## Python skripts

Saglabā to kā `Scripts/photo_text.py`.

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

- `pick_single` kopē fotoattēlu mapē `~/Cove SDK/Photos` un atgriež `{path, type, width, height, ...}`. Ja atcel izvēli, metode atgriež `None`.
- `scan.text` atgriež `{text, lines}`. Katrai rindai ir `text`, ticamības vērtība `confidence` (no 0 līdz 1) un `box`, kas norāda rindas vietu attēlā relatīvās koordinātās no augšējā kreisā stūra.
- Fotoattēli bieži ir HEIC formātā. `scan.text` lasa HEIC, JPEG un PNG.

<a id="in-node"></a>

## Node skripts

Saglabā to kā `Scripts/photo-text.mjs`.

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

## Palaid skriptu

Skripta redaktorā pieskaries Palaist vai terminālī ievadi šo komandu.

```sh
python3 Scripts/photo_text.py
```

Ja attēls jau ir Cove mapē, to var apstrādāt arī no termināļa.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Ceļi var būt absolūti vai relatīvi pret Cove mapi (Manā iPhone › Cove lietotnē Faili).

## Kā uzlabot rezultātus

- Ja zini teksta valodas, norādi tās vēlamajā secībā ar `languages=["en-US", "zh-Hans"]`. Pēc noklusējuma tās nosaka automātiski.
- `level="fast"` ātrāk apstrādā lielu, skaidru tekstu. Sīkai drukai labāk der noklusējuma režīms `accurate`.
- Paturi tikai tās rindas, kuras modelis atpazinis ar pietiekamu ticamību. `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Citi attēla iegūšanas veidi

- Vairāki fotoattēli reizē. `cove.media.photo_picker.pick(limit=0)` atgriež sarakstu. Vērtība 0 atceļ skaita ierobežojumu.
- Jauns fotoattēls. `cove.media.camera.take_photo()` pirmajā reizē lūdz piekļuvi kamerai.
- Dokumenta skenēšana. `cove.media.scan.document()` atver sistēmas dokumentu skeneri, iztaisno katru lapu un atgriež lapu attēlu ceļus secībā. Padod katru ceļu metodei `scan.text`.
- Jaunākais ekrānuzņēmums. `cove.media.photo_library.get_latest(limit=1)` atgriež jaunākos fotoattēlus un ekrānuzņēmumus bez atlases loga. Vajadzīga piekļuve visai fotoattēlu bibliotēkai, tāpēc sistēma pirmajā reizē lūdz atļauju.
- QR kodi un svītrkodi. `cove.media.scan.barcode_in_image(path=...)` nolasa tos no attēla.

## Iespējamās problēmas

- `needs-foreground` nozīmē, ka atlases logam Cove jābūt atvērtai ekrānā. Ja saīsni izpildi fonā, padod failu un izsauc tikai `scan.text`, kam logs nav vajadzīgs.
- `invalid-input` nozīmē, ka norādītais ceļš neved uz failu. Ceļi var būt absolūti vai relatīvi pret Cove mapi.
- `permission-denied` rodas tikai tad, ja liegta piekļuve kamerai, dokumentu skenerim vai `photo_library.get_latest`. Ieslēdz piekļuvi sadaļā Iestatījumi › Lietotnes › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Nākamie soļi

- Cove piemēru mapē `cove-sdk` atradīsi palaišanai gatavu `photo_text.py`. Turpat esošais `camera_and_photos.py` uzņem fotoattēlu, saglabā attēlu lietotnē Fotoattēli un atrod jaunāko ekrānuzņēmumu.
- Apkopo vai tulko tekstu. [Apkopo starpliktuves tekstu](summarize-clipboard.md) un [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Saglabā rezultātu kā atgādinājumu. [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Visas skenēšanas metodes. [media uzziņas](../reference/media.md#media.scan.text).

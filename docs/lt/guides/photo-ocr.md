# Nukopijuokite tekstą iš nuotraukos

`media.photoPicker.pickSingle` leidžia pasirinkti nuotrauką, o `media.scan.text` atpažįsta tekstą pačiame įrenginyje. Maždaug dešimties eilučių scenarijus iš puslapio, iškabos ar kvito nuotraukos išgauna tekstą, kurį galite kopijuoti.

## Ką sukursite

Paleiskite scenarijų ir pasirinkite nuotrauką. Joje rastas tekstas bus išvestas ir nukopijuotas į iškarpinę.

## Ko reikės

- Atidarytos Cove programos iPhone arba iPad, nes nuotraukų rinkiklis rodomas atskirame lange.
- Leidimų nereikia, nes sistemos nuotraukų rinkiklis perduoda tik pasirinktą nuotrauką. Interneto taip pat nereikia, nes tekstas atpažįstamas įrenginyje.

<a id="in-python"></a>

## Scenarijus su Python

Išsaugokite kaip `Scripts/photo_text.py`.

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

- `pick_single` nukopijuoja nuotrauką į `~/Cove SDK/Photos` ir grąžina `{path, type, width, height, ...}`. Atšaukus pasirinkimą grąžinama `None`.
- `scan.text` grąžina `{text, lines}`. Kiekviena eilutė turi laukus `text`, `confidence` (nuo 0 iki 1) ir `box`. Pastarasis nurodo eilutės vietą paveikslėlyje santykinėmis koordinatėmis nuo viršutinio kairiojo kampo.
- Nuotraukos dažnai būna HEIC formato. `scan.text` skaito HEIC, JPEG ir PNG failus.

<a id="in-node"></a>

## Scenarijus su Node

Išsaugokite kaip `Scripts/photo-text.mjs`.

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

## Paleiskite scenarijų

Rengyklėje bakstelėkite „Vykdyti“ arba terminale įveskite šią komandą.

```sh
python3 Scripts/photo_text.py
```

Terminale galite apdoroti ir nuotrauką, kuri jau yra Cove aplanke.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Keliai gali būti absoliutieji arba santykiniai Cove aplanko atžvilgiu (programoje „Failai“ – „Mano iPhone“ › „Cove“).

## Kaip gauti geresnius rezultatus

- Jei žinote teksto kalbas, nurodykite jas pageidaujama tvarka, pavyzdžiui, `languages=["en-US", "zh-Hans"]`. Pagal numatytuosius nustatymus jos aptinkamos automatiškai.
- `level="fast"` greičiau atpažįsta didelį, aiškų tekstą. Smulkiam šriftui geriau tinka numatytoji parinktis `accurate`.
- Pasilikite tik patikimai atpažintas eilutes: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Kiti būdai gauti vaizdą

- Kelios nuotraukos iš karto. `cove.media.photo_picker.pick(limit=0)` grąžina sąrašą (0 reiškia, kad kiekis neribojamas).
- Nauja nuotrauka. Pirmą kartą iškvietus `cove.media.camera.take_photo()` prašoma leidimo naudoti kamerą.
- Nuskaitytas dokumentas. `cove.media.scan.document()` atidaro sistemos dokumentų skaitytuvą, ištiesina kiekvieną puslapį ir eilės tvarka grąžina puslapių vaizdų kelius. Kiekvieną kelią perduokite `scan.text`.
- Naujausia ekrano kopija. `cove.media.photo_library.get_latest(limit=1)` grąžina naujausias nuotraukas ir ekrano kopijas neatidarydamas rinkiklio. Reikia prieigos prie visos nuotraukų bibliotekos, todėl pirmą kartą sistema paprašys leidimo.
- QR ir brūkšniniai kodai. `cove.media.scan.barcode_in_image(path=...)` nuskaito juos iš paveikslėlio.

## Kas gali nepavykti

- `needs-foreground`. Kad rinkiklis veiktų, Cove turi būti atidaryta ekrane. Fone vykdomoje komandoje perduokite failą ir kvieskite tik `scan.text`, kuriam lango nereikia.
- `invalid-input`. Kelias nenurodo failo. Keliai turi būti absoliutieji arba santykiniai Cove aplanko atžvilgiu.
- `permission-denied`. Ši klaida pasitaiko tik naudojant kamerą, dokumentų skaitytuvą arba `photo_library.get_latest`, kai prieiga išjungta. Įjunkite ją pasirinkę „Nustatymai“ › „Programos“ › „Cove“.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Kiti žingsniai

- Paruoštą scenarijų `photo_text.py` rasite Cove pavyzdžių aplanke `cove-sdk`. Tame pačiame aplanke esantis `camera_and_photos.py` fotografuoja, išsaugo vaizdą programoje „Nuotraukos“ ir randa naujausią ekrano kopiją.
- Apibendrinkite arba išverskite tekstą. Žr. [Iškarpinės teksto santrauka](summarize-clipboard.md) ir [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Išsaugokite rezultatą kaip priminimą naudodami [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Visus nuskaitymo metodus rasite [media žinyne](../reference/media.md#media.scan.text).

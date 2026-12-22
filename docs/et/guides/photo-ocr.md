# Teksti kopeerimine fotolt

`media.photoPicker.pickSingle` laseb valida foto ja `media.scan.text` tuvastab sellel oleva teksti otse seadmes. Kümnerealise skriptiga saad leheküljelt, sildilt või kviitungilt teksti kopeerida.

## Mida lood

Käivita skript ja vali foto. Skript kuvab fotol oleva teksti ja kopeerib selle lõikelauale.

## Mida vajad

- Cove iPhone’is või iPadis, ekraanil avatuna, sest fotovalija avaneb aknas.
- Süsteemi fotovalija jagab ainult sinu valitud fotot, seega pole lube vaja. Tekst tuvastatakse seadmes ja võrguühendust pole vaja.

<a id="in-python"></a>

## Skript Pythonis

Salvesta see failina `Scripts/photo_text.py`.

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

- `pick_single` kopeerib foto kausta `~/Cove SDK/Photos` ja tagastab `{path, type, width, height, ...}`. Kui tühistad valiku, tagastab see `None`.
- `scan.text` tagastab `{text, lines}`. Igal real on `text`, `confidence` (kindlus vahemikus 0 kuni 1) ja `box` (rea asukoht pildil, väljendatuna suhteliste koordinaatidena ülemisest vasakust nurgast).
- Fotod on tihti HEIC-vormingus. `scan.text` loeb nii HEIC-, JPEG- kui ka PNG-faile.

<a id="in-node"></a>

## Skript Node’is

Salvesta see failina `Scripts/photo-text.mjs`.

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

## Käivitamine

Puuduta skriptiredaktoris nuppu Käivita või sisesta terminalis järgmine käsk:

```sh
python3 Scripts/photo_text.py
```

Kui pilt on juba Cove kaustas, saad seda töödelda ka terminalist:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Failiteed on absoluutsed või Cove kausta suhtes (rakenduses Files: On My iPhone › Cove).

## Parema tulemuse saamiseks

- Kui tead teksti keeli, märgi need eelistuse järjekorras, näiteks `languages=["en-US", "zh-Hans"]`. Vaikimisi tuvastatakse keeled automaatselt.
- `level="fast"` on suure ja selge teksti puhul kiirem. Vaikimisi kasutatav `accurate` sobib paremini väikese kirja jaoks.
- Jäta alles ainult read, mille tuvastamises on mudel piisavalt kindel: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Muud viisid pildi hankimiseks

- Mitme foto korraga valimiseks kasuta `cove.media.photo_picker.pick(limit=0)`. See tagastab loendi (0 tähendab piiranguta valikut).
- Uue foto tegemiseks kasuta `cove.media.camera.take_photo()`. Esimesel korral küsib see kaamera kasutamise luba.
- Dokumendi skannimiseks kasuta `cove.media.scan.document()`. See avab süsteemi dokumendiskanneri, sirgestab iga lehekülje ja tagastab leheküljepiltide failiteed õiges järjekorras. Anna iga tee meetodile `scan.text`.
- Viimase kuvatõmmise leidmiseks kasuta `cove.media.photo_library.get_latest(limit=1)`. Meetod tagastab uusimad fotod ja kuvatõmmised fotovalijat avamata. See vajab juurdepääsu kogu fotokogule, nii et süsteem küsib esimesel korral luba.
- QR- ja vöötkoodide lugemiseks pildilt kasuta `cove.media.scan.barcode_in_image(path=...)`.

## Kui midagi läheb valesti

- `needs-foreground` tähendab, et fotovalija vajab ekraanil avatud Covet. Taustal töötavast otseteest anna fail otse meetodile `scan.text`, mis töötab ka aknata.
- `invalid-input` tähendab, et failitee ei osuta failile. Kasuta absoluutset teed või Cove kausta suhtes määratud teed.
- `permission-denied` võib ilmneda kaamera, dokumendiskanneri või meetodi `photo_library.get_latest` puhul, kui juurdepääs on välja lülitatud. Lülita see sisse menüüs Seaded › Rakendused › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Järgmised sammud

- Cove näidete kaustas `cove-sdk` leiad käivitusvalmis faili `photo_text.py`. Samas kaustas olev `camera_and_photos.py` teeb foto, salvestab pildi rakendusse Photos ja leiab uusima kuvatõmmise.
- Tee tekstist kokkuvõte või tõlgi see. Vaata juhendit [Lõikelaua teksti kokkuvõte](summarize-clipboard.md) ja meetodit [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Salvesta tulemus meeldetuletusena meetodiga [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Kõik skannimismeetodid leiad [media-mooduli teatmikust](../reference/media.md#media.scan.text).

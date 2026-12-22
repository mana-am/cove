# Kopirajte tekst s fotografije

Metoda `media.photoPicker.pickSingle` omogućava odabir fotografije, a `media.scan.text` čita tekst s nje direktno na uređaju. Tako skripta od desetak redova pretvara fotografiju stranice, natpisa ili računa u tekst koji možete kopirati.

## Šta ćete napraviti

Pokrenite skriptu i odaberite fotografiju. Skripta ispisuje prepoznati tekst i kopira ga u međuspremnik.

## Šta vam treba

- Cove na uređaju iPhone ili iPad, otvoren na ekranu kako bi se prikazao prozor za odabir fotografije.
- Sistemski prozor za odabir dijeli samo fotografiju koju odaberete, pa dozvole nisu potrebne. Tekst se čita na uređaju, bez mrežne veze.

<a id="in-python"></a>

## Skripta u jeziku Python

Sačuvajte je kao `Scripts/photo_text.py`.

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

- Metoda `pick_single` kopira fotografiju u `~/Cove SDK/Photos` i vraća `{path, type, width, height, ...}`. Ako otkažete odabir, vraća `None`.
- Metoda `scan.text` vraća `{text, lines}`. Svaki red sadrži `text`, `confidence` (od 0 do 1) i `box`, položaj na slici izražen razlomcima u odnosu na gornji lijevi ugao.
- Fotografije su često u formatu HEIC. Metoda `scan.text` čita HEIC, JPEG i PNG.

<a id="in-node"></a>

## Skripta u okruženju Node

Sačuvajte je kao `Scripts/photo-text.mjs`.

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

## Pokrenite skriptu

Dodirnite Run u uređivaču skripte ili unesite sljedeću komandu u terminal.

```sh
python3 Scripts/photo_text.py
```

Sliku koja je već u mapi Cove možete obraditi direktno iz terminala.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Putanje mogu biti apsolutne ili relativne u odnosu na mapu Cove (On My iPhone › Cove u aplikaciji Files).

## Kako dobiti bolje rezultate

- Ako znate jezike teksta, navedite ih redom kojim im dajete prednost, recimo `languages=["en-US", "zh-Hans"]`. Prema zadanim postavkama jezici se prepoznaju automatski.
- Postavka `level="fast"` brža je za krupan i jasan tekst. Zadana postavka `accurate` daje bolje rezultate za sitna slova.
- Zadržite samo redove koje je model prepoznao s dovoljnom sigurnošću pomoću izraza `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Drugi načini da dobijete sliku

- Za više fotografija odjednom, `cove.media.photo_picker.pick(limit=0)` vraća listu (0 znači bez ograničenja).
- Za novu fotografiju, `cove.media.camera.take_photo()` pri prvom pozivu traži pristup kameri.
- Za skeniranje dokumenta, `cove.media.scan.document()` otvara sistemski skener dokumenata, ispravlja svaku stranicu i redom vraća putanje do slika stranica. Svaku putanju proslijedite metodi `scan.text`.
- Za najnoviji snimak ekrana, `cove.media.photo_library.get_latest(limit=1)` vraća najnovije fotografije i snimke ekrana bez otvaranja prozora za odabir. Potreban je pristup cijeloj biblioteci fotografija, pa sistem pri prvom pozivu traži dozvolu.
- Za QR kodove i barkodove, `cove.media.scan.barcode_in_image(path=...)` čita ih sa slike.

## Moguće greške

- `needs-foreground` znači da prozor za odabir zahtijeva da Cove bude na ekranu. Iz prečice u pozadini proslijedite datoteku direktno metodi `scan.text`, koja radi bez prozora.
- `invalid-input` znači da putanja ne vodi do datoteke. Putanje mogu biti apsolutne ili relativne u odnosu na mapu Cove.
- `permission-denied` javlja se samo ako je isključen pristup kameri, skeneru dokumenata ili biblioteci za `photo_library.get_latest`. Uključite ga u Settings › Apps › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Šta dalje

- Gotova skripta `photo_text.py` nalazi se u mapi `cove-sdk` među primjerima aplikacije Cove. U istoj mapi `camera_and_photos.py` snima fotografiju, sprema sliku u aplikaciju Photos i pronalazi najnoviji snimak ekrana.
- Sažmite ili prevedite tekst pomoću vodiča [Sažmite sadržaj međuspremnika](summarize-clipboard.md) i metode [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Sačuvajte rezultat kao podsjetnik metodom [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Sve metode skeniranja naći ćete u [referenci za media](../reference/media.md#media.scan.text).

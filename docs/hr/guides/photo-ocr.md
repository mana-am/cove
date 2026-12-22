# Kopiranje teksta s fotografije

`media.photoPicker.pickSingle` omogućuje odabir fotografije, a `media.scan.text` prepoznaje tekst izravno na uređaju. Desetak redaka koda dovoljno je da sa slike stranice, natpisa ili računa dobijete tekst koji možete kopirati.

## Što ćete izraditi

Pokrenite skriptu i odaberite fotografiju. Skripta će ispisati prepoznati tekst i kopirati ga u međuspremnik.

## Što vam treba

- Cove na uređaju iPhone ili iPad, otvoren na zaslonu kako bi se prikazao izbornik fotografija.
- Sustavski izbornik dijeli samo fotografiju koju odaberete, pa dozvole nisu potrebne. Tekst se prepoznaje na uređaju i bez mreže.

<a id="in-python"></a>

## Skripta u jeziku Python

Spremite je kao `Scripts/photo_text.py`.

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

- `pick_single` kopira fotografiju u `~/Cove SDK/Photos` i vraća `{path, type, width, height, ...}`. Ako odustanete, vraća `None`.
- `scan.text` vraća `{text, lines}`. Svaki redak sadrži `text`, `confidence` (od 0 do 1) i `box`, okvir retka izražen relativnim koordinatama od gornjeg lijevog kuta slike.
- Fotografije su često u formatu HEIC. `scan.text` čita HEIC, JPEG i PNG.

<a id="in-node"></a>

## Skripta u Nodeu

Spremite je kao `Scripts/photo-text.mjs`.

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

Dodirnite Pokreni u uređivaču skripte ili upišite sljedeću naredbu u terminal.

```sh
python3 Scripts/photo_text.py
```

Sliku koja je već u mapi aplikacije Cove možete obraditi i iz terminala.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Putanje su apsolutne ili relativne u odnosu na mapu aplikacije Cove (Na mojem iPhone uređaju › Cove u aplikaciji Datoteke).

## Kako dobiti bolje rezultate

- Ako znate jezike teksta, navedite ih redom kojim ih želite primijeniti, primjerice `languages=["en-US", "zh-Hans"]`. Prema zadanim postavkama prepoznaju se automatski.
- `level="fast"` brže obrađuje velik i čitljiv tekst, a zadani način `accurate` bolje prepoznaje sitan tisak.
- Zadržite samo retke koje je model prepoznao s dovoljno pouzdanosti: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Drugi načini dohvaćanja slike

- Za više fotografija odjednom, `cove.media.photo_picker.pick(limit=0)` vraća popis (0 znači da nema ograničenja).
- Za snimanje nove fotografije, `cove.media.camera.take_photo()` pri prvom pozivu traži pristup kameri.
- Za skeniranje dokumenta, `cove.media.scan.document()` otvara sustavski skener dokumenata, poravnava svaku stranicu i redom vraća putanje slika stranica. Svaku predajte metodi `scan.text`.
- Za najnoviju snimku zaslona, `cove.media.photo_library.get_latest(limit=1)` vraća najnovije fotografije i snimke zaslona bez izbornika. Potreban je pristup cijeloj medijateci pa sustav prvi put traži dozvolu.
- Za QR kodove i barkodove koristite `cove.media.scan.barcode_in_image(path=...)`, koji ih očitava sa slike.

## Što može poći po zlu

- `needs-foreground` znači da za prikaz izbornika Cove mora biti na zaslonu. Iz prečaca u pozadini predajte datoteku izravno metodi `scan.text`, koja radi bez prozora.
- `invalid-input` znači da putanja ne vodi do datoteke. Koristite apsolutnu putanju ili onu relativnu u odnosu na mapu aplikacije Cove.
- `permission-denied` javlja se samo za kameru, skener dokumenata ili `photo_library.get_latest` ako je pristup isključen. Uključite ga u Postavke › Aplikacije › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Sljedeći koraci

- Gotovu skriptu `photo_text.py` pronaći ćete u mapi `cove-sdk` među primjerima aplikacije Cove. U istoj je mapi `camera_and_photos.py`, koja snima fotografiju, sprema sliku u Fotografije i pronalazi najnoviju snimku zaslona.
- Sažmite ili prevedite tekst. [Sažimanje teksta iz međuspremnika](summarize-clipboard.md) i [ai.translate.translate](../reference/ai.md#ai.translate.translate)
- Spremite rezultat kao podsjetnik. [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder)
- Pregledajte sve metode skeniranja. [Referentna dokumentacija za media](../reference/media.md#media.scan.text)

# Kopirajte besedilo s fotografije

Z `media.photoPicker.pickSingle` izberete fotografijo, `media.scan.text` pa prebere besedilo neposredno v napravi. Z desetimi vrsticami kode tako dobite besedilo s fotografije strani, napisa ali računa.

## Kaj boste izdelali

Zaženite skript in izberite fotografijo. Skript izpiše njeno besedilo in ga kopira v odložišče.

## Kaj potrebujete

- Cove na napravi iPhone ali iPad mora biti odprt na zaslonu, saj se izbirnik fotografij odpre v oknu.
- Dovoljenj ne potrebujete, saj sistemski izbirnik posreduje samo izbrano fotografijo. Branje poteka v napravi, zato omrežje ni potrebno.

<a id="in-python"></a>

## Skript v jeziku Python

Shranite ga kot `Scripts/photo_text.py`.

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

- `pick_single` kopira fotografijo v `~/Cove SDK/Photos` in vrne `{path, type, width, height, ...}`. Če prekličete izbiro, vrne `None`.
- `scan.text` vrne `{text, lines}`. Vsaka vrstica vsebuje `text`, stopnjo zaupanja `confidence` (od 0 do 1) in `box`, območje na sliki z relativnimi koordinatami od zgornjega levega kota.
- Fotografije so pogosto v obliki HEIC. `scan.text` bere HEIC, JPEG in PNG.

<a id="in-node"></a>

## Skript v okolju Node

Shranite ga kot `Scripts/photo-text.mjs`.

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

## Zagon

V urejevalniku skripta tapnite Zaženi ali v terminal vnesite ta ukaz.

```sh
python3 Scripts/photo_text.py
```

Če je slika že v mapi Cove, jo lahko obdelate tudi iz terminala.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Poti so lahko absolutne ali relativne glede na mapo Cove (Na mojem iPhone › Cove v aplikaciji Datoteke).

## Boljši rezultati

- Če poznate jezike besedila, jih navedite po vrstnem redu prednosti, na primer `languages=["en-US", "zh-Hans"]`. Privzeto jih sistem zazna sam.
- `level="fast"` hitreje prebere velike, jasne črke. Za drobni tisk je primernejši privzeti način `accurate`.
- Obdržite samo vrstice z dovolj visoko stopnjo zaupanja z izrazom `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Drugi načini pridobivanja slike

- Za izbiro več fotografij naenkrat uporabite `cove.media.photo_picker.pick(limit=0)`, ki vrne seznam. Vrednost 0 pomeni, da omejitve ni.
- Za novo fotografijo uporabite `cove.media.camera.take_photo()`. Ob prvi uporabi vas metoda vpraša za dostop do kamere.
- `cove.media.scan.document()` odpre sistemski optični bralnik dokumentov, poravna vsako stran in vrne poti do slik strani po vrstnem redu. Vsako pot podajte metodi `scan.text`.
- `cove.media.photo_library.get_latest(limit=1)` vrne najnovejše fotografije in posnetke zaslona brez izbirnika. Metoda potrebuje dostop do celotne fototeke, zato vas sistem ob prvi uporabi vpraša za dovoljenje.
- `cove.media.scan.barcode_in_image(path=...)` prebere kode QR in črtne kode s slike.

## Možne težave

- `needs-foreground` pomeni, da izbirnik potrebuje Cove na zaslonu. Iz bližnjice v ozadju podajte datoteko in pokličite samo `scan.text`, ki ne potrebuje okna.
- `invalid-input` pomeni, da pot ne kaže na datoteko. Uporabite absolutno pot ali pot glede na mapo Cove.
- `permission-denied` se pojavi le, če je izklopljen dostop za kamero, optični bralnik dokumentov ali `photo_library.get_latest`. Vklopite ga v Nastavitve › Aplikacije › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Naslednji koraki

- V mapi `cove-sdk` med primeri v Cove je pripravljen skript `photo_text.py`. Skript `camera_and_photos.py` v isti mapi zajame fotografijo, shrani sliko v Fotografije in najde najnovejši posnetek zaslona.
- Povzemite ali prevedite besedilo po navodilih v vodniku [Povzemite vsebino odložišča](summarize-clipboard.md) in z metodo [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Shranite rezultat kot opomnik z metodo [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Vse metode za optično branje najdete v [referenci za media](../reference/media.md#media.scan.text).

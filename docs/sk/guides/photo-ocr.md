# Skopírujte text z fotky

Metóda `media.photoPicker.pickSingle` vám umožní vybrať fotku a `media.scan.text` rozpozná text priamo v zariadení. Desaťriadkový skript tak premení fotku strany, nápisu alebo účtenky na text, ktorý môžete kopírovať.

## Čo vytvoríte

Spustíte skript a vyberiete fotku. Skript vypíše rozpoznaný text a skopíruje ho do schránky.

## Čo potrebujete

- Cove na iPhone alebo iPade otvorené na obrazovke, aby sa mohlo zobraziť okno na výber fotky.
- Výber fotky nevyžaduje žiadne oprávnenia. Systém Cove sprístupní iba vybranú fotku. Text sa rozpoznáva priamo v zariadení aj bez pripojenia.

<a id="in-python"></a>

## Skript v jazyku Python

Uložte ho ako `Scripts/photo_text.py`.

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

- Metóda `pick_single` skopíruje fotku do `~/Cove SDK/Photos` a vráti `{path, type, width, height, ...}`. Ak výber zrušíte, vráti `None`.
- Metóda `scan.text` vráti `{text, lines}`. Každý riadok má `text`, mieru istoty `confidence` (od 0 do 1) a `box`, čo je jeho relatívna poloha v obrázku meraná od ľavého horného rohu.
- Fotky sú často vo formáte HEIC. Metóda `scan.text` podporuje HEIC, JPEG aj PNG.

<a id="in-node"></a>

## Skript v prostredí Node

Uložte ho ako `Scripts/photo-text.mjs`.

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

## Spustenie skriptu

V editore skriptu klepnite na Spustiť alebo v termináli zadajte nasledujúci príkaz.

```sh
python3 Scripts/photo_text.py
```

Ak už je obrázok v priečinku Cove, môžete ho spracovať aj z terminálu.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Cesty môžu byť absolútne alebo relatívne k priečinku Cove (Na mojom iPhone › Cove v apke Súbory).

## Presnejšie výsledky

- Ak viete, v akých jazykoch je text, zadajte ich v poradí podľa preferencie, napríklad `languages=["en-US", "zh-Hans"]`. Predvolene sa rozpoznajú automaticky.
- Pri veľkom, dobre čitateľnom texte je `level="fast"` rýchlejšie. Na drobný text sa viac hodí predvolené nastavenie `accurate`.
- Ponechajte iba riadky, ktoré model rozpoznal s dostatočnou istotou: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Ďalšie spôsoby získania obrázka

- Viac fotiek naraz získate cez `cove.media.photo_picker.pick(limit=0)`, ktoré vráti zoznam. Hodnota 0 znamená výber bez obmedzenia.
- Novú fotku urobíte cez `cove.media.camera.take_photo()`. Pri prvom použití sa zobrazí žiadosť o prístup ku kamere.
- Dokument naskenujete cez `cove.media.scan.document()`. Otvorí systémový skener, vyrovná každú stranu a vráti cesty k obrázkom v poradí strán. Každú cestu odovzdajte do `scan.text`.
- Najnovšie fotky a snímky obrazovky získate cez `cove.media.photo_library.get_latest(limit=1)` bez okna na výber. Tento postup vyžaduje prístup k celej fotoknižnici, takže systém sa pri prvom použití opýta na povolenie.
- QR kódy a čiarové kódy z obrázka načíta `cove.media.scan.barcode_in_image(path=...)`.

## Čo sa môže pokaziť

- `needs-foreground` znamená, že okno na výber fotky potrebuje Cove na obrazovke. V skratke na pozadí odovzdajte súbor priamo do `scan.text`, ktoré funguje bez okna.
- `invalid-input` znamená, že cesta neodkazuje na súbor. Cesty môžu byť absolútne alebo relatívne k priečinku Cove.
- `permission-denied` sa týka len kamery, skenera dokumentov alebo `photo_library.get_latest`, keď je prístup vypnutý. Zapnite ho v Nastavenia › Apky › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Ďalšie kroky

- Hotový skript `photo_text.py` nájdete v príkladoch Cove v priečinku `cove-sdk`. Skript `camera_and_photos.py` v tom istom priečinku urobí fotku, uloží obrázok do apky Fotky a vyhľadá najnovšiu snímku obrazovky.
- Zhrňte alebo preložte text podľa návodu [Zhrnutie textu zo schránky](summarize-clipboard.md) a pomocou [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Uložte výsledok ako pripomienku pomocou [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Všetky metódy skenovania nájdete v [referenčnej príručke modulu media](../reference/media.md#media.scan.text).

# Zkopírujte text z fotky

Pomocí `media.photoPicker.pickSingle` vyberete fotku a `media.scan.text` přečte její text přímo v zařízení. Deset řádků kódu tak z fotky stránky, cedule nebo účtenky získá text, který můžete zkopírovat.

## Co vytvoříte

Po spuštění skriptu a výběru fotky se rozpoznaný text vypíše a zkopíruje do schránky.

## Co potřebujete

- Cove na iPhone nebo iPad, otevřenou na obrazovce, aby se mohlo zobrazit okno pro výběr fotky.
- Systémový výběr předá skriptu pouze vybranou fotku a nevyžaduje oprávnění. Text se čte přímo v zařízení i bez připojení k síti.

<a id="in-python"></a>

## Skript v jazyce Python

Uložte ho jako `Scripts/photo_text.py`.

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

- Metoda `pick_single` zkopíruje fotku do `~/Cove SDK/Photos` a vrátí `{path, type, width, height, ...}`. Při zrušení vrátí `None`.
- Metoda `scan.text` vrátí `{text, lines}`. Každý řádek má `text`, míru jistoty `confidence` (od 0 do 1) a obdélník `box` s polohou vyjádřenou poměrně vůči levému hornímu rohu obrázku.
- Fotky bývají ve formátu HEIC. Metoda `scan.text` čte HEIC, JPEG i PNG.

<a id="in-node"></a>

## Skript v Node

Uložte ho jako `Scripts/photo-text.mjs`.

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

## Spuštění

V editoru skriptu klepněte na Spustit nebo zadejte v terminálu:

```sh
python3 Scripts/photo_text.py
```

Pokud je obrázek už ve složce Cove, můžete ho zpracovat přímo z terminálu:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Cesty mohou být absolutní nebo relativní ke složce Cove (V mém iPhonu › Cove v aplikaci Soubory).

## Jak zlepšit výsledky

- Pokud znáte jazyky textu, zadejte je v pořadí podle preference, například `languages=["en-US", "zh-Hans"]`. Jinak se rozpoznají automaticky.
- Volba `level="fast"` je rychlejší u velkého, dobře čitelného textu. Výchozí `accurate` se lépe hodí pro drobné písmo.
- Ponechte jen řádky, které model rozpoznal s dostatečnou jistotou: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Další způsoby, jak získat obrázek

- Více fotek najednou vyberete pomocí `cove.media.photo_picker.pick(limit=0)`, které vrací seznam. Hodnota 0 znamená bez omezení.
- Novou fotku pořídíte pomocí `cove.media.camera.take_photo()`. Při prvním použití požádá o přístup k fotoaparátu.
- Dokument naskenujete pomocí `cove.media.scan.document()`. Otevře systémový skener dokumentů, narovná stránky a vrátí cesty k jejich obrázkům ve správném pořadí. Každou cestu předejte metodě `scan.text`.
- Nejnovější fotky a snímky obrazovky získáte bez otevření výběru pomocí `cove.media.photo_library.get_latest(limit=1)`. Metoda potřebuje přístup k celé knihovně fotek, takže o něj systém poprvé požádá.
- QR kódy a čárové kódy přečtete z obrázku pomocí `cove.media.scan.barcode_in_image(path=...)`.

## Co se může pokazit

- `needs-foreground` znamená, že výběr fotek vyžaduje Cove na obrazovce. Ze zkratky na pozadí předejte soubor a zavolejte přímo `scan.text`, které okno nepotřebuje.
- `invalid-input` znamená, že cesta nevede k souboru. Použijte absolutní cestu nebo cestu relativní ke složce Cove.
- `permission-denied` se objeví jen u fotoaparátu, skeneru dokumentů nebo `photo_library.get_latest`, pokud byl přístup vypnutý. Zapněte ho v Nastavení › Aplikace › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Co dál

- Hotovou ukázku `photo_text.py` najdete mezi ukázkami Cove ve složce `cove-sdk`. Ukázka `camera_and_photos.py` ve stejné složce pořídí fotku, uloží obrázek do Fotek a najde nejnovější snímek obrazovky.
- Text můžete shrnout nebo přeložit. Viz [Shrnutí textu ze schránky](summarize-clipboard.md) a [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Výsledek uložte jako připomínku pomocí [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Všechny metody skenování najdete v [referenční příručce media](../reference/media.md#media.scan.text).

# Kopiera texten från ett foto

Med `media.photoPicker.pickSingle` väljer du ett foto och med `media.scan.text` läser du texten direkt på enheten. Med tio rader kod kan du kopiera texten från en fotograferad sida, skylt eller ett kvitto.

## Det här bygger du

När du kör skriptet och väljer ett foto skrivs texten ut och kopieras till urklippet.

## Det här behöver du

- Cove öppet på skärmen på iPhone eller iPad, eftersom bildväljaren visas i ett fönster.
- Systemets bildväljare delar bara bilden du väljer och kräver ingen behörighet. Texten läses på enheten och fungerar utan nätverk.

<a id="in-python"></a>

## Skriptet i Python

Spara det som `Scripts/photo_text.py`.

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

- `pick_single` kopierar fotot till `~/Cove SDK/Photos` och returnerar `{path, type, width, height, ...}`. Om du avbryter får du `None`.
- `scan.text` returnerar `{text, lines}`. Varje rad har `text`, `confidence` (0 till 1) och `box`, radens position uttryckt som andelar av bildens mått från övre vänstra hörnet.
- Foton är ofta i HEIC-format. `scan.text` läser HEIC, JPEG och PNG.

<a id="in-node"></a>

## Skriptet i Node

Spara det som `Scripts/photo-text.mjs`.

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

## Kör skriptet

Tryck på Kör i redigeraren eller skriv följande i terminalen:

```sh
python3 Scripts/photo_text.py
```

Om bilden redan ligger i Coves mapp kan du också köra följande i terminalen:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Sökvägarna är absoluta eller relativa till Coves mapp (På min iPhone › Cove i appen Filer).

## Få bättre resultat

- Ange språken du känner till med `languages=["en-US", "zh-Hans"]`, i den ordning du föredrar dem. Annars identifieras de automatiskt.
- `level="fast"` går snabbare för stor och tydlig text. Standardläget `accurate` passar bättre för finstilt text.
- Behåll bara de rader som modellen är säker på med `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Fler sätt att hämta en bild

- Välj flera bilder på en gång. `cove.media.photo_picker.pick(limit=0)` returnerar en lista (0 betyder obegränsat).
- Ta ett nytt foto. `cove.media.camera.take_photo()` ber om tillgång till kameran första gången.
- Skanna ett dokument. `cove.media.scan.document()` öppnar systemets dokumentskanner, rätar upp varje sida och returnerar sökvägarna till sidbilderna i ordning. Skicka varje sökväg till `scan.text`.
- Hämta den senaste skärmavbilden. `cove.media.photo_library.get_latest(limit=1)` hämtar de senaste fotona och skärmavbilderna utan att öppna en väljare. Det kräver tillgång till hela bildbiblioteket, så systemet frågar första gången.
- Läs QR-koder och streckkoder från en bild med `cove.media.scan.barcode_in_image(path=...)`.

## När något går fel

- `needs-foreground` betyder att bildväljaren behöver Cove öppet på skärmen. Om en genväg körs i bakgrunden kan du skicka en fil direkt till `scan.text`, som fungerar utan fönster.
- `invalid-input` betyder att sökvägen inte pekar på en fil. Använd en absolut sökväg eller en sökväg relativ till Coves mapp.
- `permission-denied` kan visas om du stängt av åtkomsten för kameran, dokumentskannern eller `photo_library.get_latest`. Slå på åtkomsten i Inställningar › Appar › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Nästa steg

- Kör `photo_text.py` direkt från mappen `cove-sdk` bland Coves exempel. Där finns också `camera_and_photos.py`, som tar ett foto, sparar en bild i Bilder och hittar den senaste skärmavbilden.
- Sammanfatta eller översätt texten. [Sammanfatta urklippet](summarize-clipboard.md) och [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Spara resultatet som en påminnelse med [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Hitta alla skanningsmetoder i [referensen för media](../reference/media.md#media.scan.text).

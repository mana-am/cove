# Kopyahin ang text mula sa litrato

Sa `media.photoPicker.pickSingle`, makakapili ka ng litrato. Binabasa naman ng `media.scan.text` ang text nito mismo sa device. Sa sampung linya ng script, makokopya mo ang text mula sa litrato ng pahina, karatula o resibo.

## Ang gagawin mo

Patakbuhin ang script at pumili ng litrato. Ipi-print ang text nito at kokopyahin sa clipboard.

## Ang kailangan mo

- Cove sa iPhone o iPad, na bukas sa screen para lumabas ang window ng tagapili ng litrato.
- Sapat na ang pagpili ng litrato. Iyon lang ang ibinabahagi ng tagapili ng system. Mismo sa device binabasa ang text, kaya puwede itong gawin offline at walang kailangang pahintulot.

<a id="in-python"></a>

## Ang script sa Python

I-save ito bilang `Scripts/photo_text.py`.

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

- Kinokopya ng `pick_single` ang litrato sa `~/Cove SDK/Photos` at ibinabalik ang `{path, type, width, height, ...}`. Ibinabalik nito ang `None` kapag kinansela mo ang pagpili.
- Ibinabalik ng `scan.text` ang `{text, lines}`. Bawat linya ay may `text`, `confidence` (0 hanggang 1) at `box`, na nagsasaad ng posisyon nito bilang mga fraction mula sa kaliwang sulok sa itaas ng litrato.
- Madalas na HEIC ang format ng mga litrato. Kayang basahin ng `scan.text` ang HEIC, JPEG at PNG.

<a id="in-node"></a>

## Ang script sa Node

I-save ito bilang `Scripts/photo-text.mjs`.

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

## Patakbuhin ang script

I-tap ang Run sa editor ng script o i-type ito sa terminal:

```sh
python3 Scripts/photo_text.py
```

Puwede ring gumamit sa terminal ng litrato na nasa folder na ng Cove:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Gumamit ng absolute path o path na relative sa folder ng Cove (On My iPhone › Cove sa Files app).

## Para sa mas magandang resulta

- Kung alam mo ang mga wika ng text, ilagay ang mga ito ayon sa pagkakasunod-sunod na gusto mo, gaya ng `languages=["en-US", "zh-Hans"]`. Awtomatikong tinutukoy ang mga ito bilang default.
- Mas mabilis ang `level="fast"` para sa malaki at malinaw na text. Mas angkop ang default na `accurate` sa maliliit na letra.
- Panatilihin lang ang mga linyang may sapat na kumpiyansa ang modelo gamit ang `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Iba pang paraan para kumuha ng litrato

- Maramihang pagpili. Nagbabalik ng listahan ang `cove.media.photo_picker.pick(limit=0)` (walang limitasyon kapag 0).
- Pagkuha ng bagong litrato. Humihingi ng pahintulot sa camera ang `cove.media.camera.take_photo()` sa unang beses.
- Pag-scan ng dokumento. Binubuksan ng `cove.media.scan.document()` ang scanner ng system, itinutuwid ang bawat pahina at ibinabalik nang sunod-sunod ang mga path ng larawan ng bawat pahina. Ipasa ang bawat isa sa `scan.text`.
- Pinakabagong screenshot. Ibinabalik ng `cove.media.photo_library.get_latest(limit=1)` ang mga pinakabagong litrato at screenshot nang diretso. Kailangan nito ng access sa buong photo library, kaya magtatanong ang system sa unang beses.
- Mga QR code at barcode. Binabasa ng `cove.media.scan.barcode_in_image(path=...)` ang mga ito mula sa larawan.

## Mga posibleng problema

- `needs-foreground`. Kailangang bukas ang Cove sa screen para makapili ng litrato. Sa shortcut na tumatakbo sa background, magpasa ng file at tawagin lang ang `scan.text`, na gumagana kahit walang window.
- `invalid-input`. Walang file sa ibinigay na path. Gumamit ng absolute path o path na relative sa folder ng Cove.
- `permission-denied`. Para lang ito sa camera, scanner ng dokumento o `photo_library.get_latest` kapag naka-off ang access. I-on ito sa Settings › Apps › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Mga susunod na hakbang

- Nasa folder na `cove-sdk` sa Examples ng Cove ang handa nang patakbuhing `photo_text.py`. Naroon din ang `camera_and_photos.py`, na kumukuha ng litrato, nagsa-save ng larawan sa Photos at naghahanap ng pinakabagong screenshot.
- Ibuod o isalin ang text gamit ang [Ibuod ang laman ng clipboard](summarize-clipboard.md) at [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- I-save ang resulta bilang paalala gamit ang [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Tingnan ang lahat ng method sa pag-scan sa [Sanggunian ng media](../reference/media.md#media.scan.text).

# Afritaðu texta úr mynd

`media.photoPicker.pickSingle` opnar myndavalið og `media.scan.text` les textann í myndinni á tækinu. Með tíu lína skriptu geturðu þannig breytt mynd af blaðsíðu, skilti eða kvittun í texta sem þú getur afritað.

## Það sem þú býrð til

Keyrðu skriptuna og veldu mynd. Textinn birtist í úttakinu og er afritaður á klippiborðið.

## Það sem þú þarft

- Cove á iPhone eða iPad, opið á skjánum svo myndavalið geti birst í glugga.
- Kerfið deilir aðeins myndinni sem þú velur og því þarf engin leyfi. Textinn er lesinn á tækinu sjálfu án nettengingar.

<a id="in-python"></a>

## Skriptan í Python

Vistaðu hana sem `Scripts/photo_text.py`.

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

- `pick_single` afritar myndina í `~/Cove SDK/Photos` og skilar `{path, type, width, height, ...}`. Ef þú hættir við skilar aðferðin `None`.
- `scan.text` skilar `{text, lines}`. Fyrir hverja línu fæst `text`, `confidence` (frá 0 til 1) og `box`, sem lýsir staðsetningu línunnar með hlutföllum miðað við efra vinstra horn myndarinnar.
- Myndir eru oft á HEIC-sniði. `scan.text` les HEIC, JPEG og PNG.

<a id="in-node"></a>

## Skriptan í Node

Vistaðu hana sem `Scripts/photo-text.mjs`.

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

## Keyrðu skriptuna

Pikkaðu á Run í ritlinum eða sláðu eftirfarandi inn í terminalinn.

```sh
python3 Scripts/photo_text.py
```

Þú getur líka lesið mynd sem er þegar í Cove-möppunni beint úr terminalnum.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Slóðir eru annaðhvort fullar eða miðaðar við Cove-möppuna (On My iPhone › Cove í Skrám).

## Betri niðurstöður

- Ef þú veist á hvaða tungumálum textinn er skaltu gefa þau upp í forgangsröð, til dæmis `languages=["en-US", "zh-Hans"]`. Annars eru þau greind sjálfkrafa.
- `level="fast"` er fljótlegra fyrir stóran, skýran texta. Sjálfgefna gildið `accurate` hentar betur fyrir smátt letur.
- Haltu aðeins línum sem líkanið er tiltölulega visst um með `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Aðrar leiðir til að ná í myndina

- Til að velja margar myndir í einu skilar `cove.media.photo_picker.pick(limit=0)` lista (0 þýðir ótakmarkaður fjöldi).
- Til að taka nýja mynd opnar `cove.media.camera.take_photo()` myndavélina og biður um leyfi í fyrsta sinn.
- Til að skanna skjal opnar `cove.media.scan.document()` skjalaskanna kerfisins, réttir af hverja síðu og skilar slóðum að síðunum í röð. Sendu hverja slóð í `scan.text`.
- Til að finna nýjasta skjáskotið sækir `cove.media.photo_library.get_latest(limit=1)` nýjustu myndirnar og skjáskotin án þess að opna myndavalið. Kerfið biður um aðgang að öllu myndasafninu í fyrsta sinn.
- Til að lesa QR-kóða og strikamerki úr mynd skaltu nota `cove.media.scan.barcode_in_image(path=...)`.

## Ef eitthvað fer úrskeiðis

- `needs-foreground` þýðir að Cove þarf að vera á skjánum til að opna myndavalið. Úr flýtileið í bakgrunni geturðu sent skrá beint í `scan.text`, sem þarf engan glugga.
- `invalid-input` þýðir að slóðin vísar ekki á skrá. Notaðu fulla slóð eða slóð miðaða við Cove-möppuna.
- `permission-denied` kemur aðeins upp ef slökkt hefur verið á aðgangi fyrir myndavélina, skjalaskannann eða `photo_library.get_latest`. Kveiktu aftur á aðganginum í Settings › Apps › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Næstu skref

- Þú getur keyrt `photo_text.py` úr möppunni `cove-sdk` í dæmasafni Cove. Þar er líka `camera_and_photos.py`, sem tekur mynd, vistar mynd í Myndum og finnur nýjasta skjáskotið.
- Taktu saman eða þýddu textann með [Samantekt úr klippiborðinu](summarize-clipboard.md) og [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Vistaðu niðurstöðuna sem áminningu með [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Allar aðferðir til að skanna eru í [handbók fyrir media](../reference/media.md#media.scan.text).

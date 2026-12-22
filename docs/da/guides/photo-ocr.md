# Kopiér teksten fra et foto

Med `media.photoPicker.pickSingle` vælger du et foto, og `media.scan.text` læser teksten direkte på enheden. På ti linjer kan et script hente tekst, du kan kopiere, ud af et foto af en side, et skilt eller en kvittering.

## Det laver du

Kør scriptet, og vælg et foto. Scriptet skriver teksten og kopierer den til udklipsholderen.

## Det skal du bruge

- Cove på iPhone eller iPad, åben på skærmen, så fotovælgeren kan vises.
- Systemets fotovælger deler kun det foto, du vælger, så scriptet kan køre uden særlige tilladelser. Teksten læses på enheden, også offline.

<a id="in-python"></a>

## Scriptet i Python

Gem det som `Scripts/photo_text.py`.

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

- `pick_single` kopierer fotoet til `~/Cove SDK/Photos` og returnerer `{path, type, width, height, ...}`. Hvis du annullerer, returnerer metoden `None`.
- `scan.text` returnerer `{text, lines}`. Hver linje har `text`, `confidence` (fra 0 til 1) og `box`, som angiver linjens placering som relative mål fra billedets øverste venstre hjørne.
- Fotos er ofte i HEIC-format. `scan.text` kan læse HEIC, JPEG og PNG.

<a id="in-node"></a>

## Scriptet i Node

Gem det som `Scripts/photo-text.mjs`.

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

## Kør scriptet

Tryk på Kør i editoren, eller skriv følgende i terminalen.

```sh
python3 Scripts/photo_text.py
```

Hvis billedet allerede ligger i Coves mappe, kan du også læse det direkte fra terminalen.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Stier er enten absolutte eller relative til Coves mappe (På min iPhone › Cove i appen Arkiver).

## Få bedre resultater

- Angiv de sprog, du kender, i den rækkefølge, du foretrækker, f.eks. `languages=["en-US", "zh-Hans"]`. Som standard genkendes sprogene automatisk.
- `level="fast"` er hurtigere til stor, tydelig tekst. Standardindstillingen `accurate` er bedre til små bogstaver.
- Behold kun linjer, modellen er sikker på, med `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Andre måder at hente billedet på

- Vælg flere fotos på én gang med `cove.media.photo_picker.pick(limit=0)`, som returnerer en liste (0 betyder ubegrænset).
- Tag et nyt foto med `cove.media.camera.take_photo()`, som beder om adgang til kameraet første gang.
- Scan et dokument med `cove.media.scan.document()`. Den åbner systemets dokumentscanner, retter hver side op og returnerer stierne til sidebillederne i rækkefølge. Giv hver sti til `scan.text`.
- Find det nyeste skærmbillede med `cove.media.photo_library.get_latest(limit=1)`, som henter de nyeste fotos og skærmbilleder direkte. Det kræver adgang til hele fotobiblioteket, så systemet spørger første gang.
- Læs QR-koder og stregkoder på et billede med `cove.media.scan.barcode_in_image(path=...)`.

## Hvad kan gå galt?

- `needs-foreground`: Fotovælgeren kræver, at Cove er synlig på skærmen. Fra en genvej i baggrunden kan du sende en fil direkte til `scan.text`, som virker uden et vindue.
- `invalid-input`: Stien peger ikke på en fil. Brug en absolut sti eller en sti relativ til Coves mappe.
- `permission-denied`: Adgangen er slået fra. Denne fejl gælder kun kameraet, dokumentscanneren og `photo_library.get_latest`. Slå adgangen til under Indstillinger › Apps › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Næste skridt

- Prøv `photo_text.py` i mappen `cove-sdk` under Coves eksempler. Samme sted finder du `camera_and_photos.py`, som tager et foto, gemmer et billede i Fotos og finder det nyeste skærmbillede.
- Opsummér eller oversæt teksten med [Opsummér udklipsholderen](summarize-clipboard.md) og [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Gem resultatet som en påmindelse med [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Find alle scanningsmetoder. [Reference for media](../reference/media.md#media.scan.text).

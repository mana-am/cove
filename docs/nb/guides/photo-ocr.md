# Kopier teksten fra et bilde

Med `media.photoPicker.pickSingle` velger du et bilde. `media.scan.text` leser teksten på enheten, så med et skript på ti linjer kan du kopiere tekst fra et bilde av en side, et skilt eller en kvittering.

## Dette lager du

Kjør skriptet og velg et bilde. Skriptet skriver ut teksten og kopierer den til utklippstavlen.

## Dette trenger du

- Cove på iPhone eller iPad, åpen på skjermen slik at bildevelgeren kan åpnes.
- Systemets bildevelger deler bare bildet du velger, så du slipper å gi tilgang til bildebiblioteket. Teksten leses på enheten uten nett.

<a id="in-python"></a>

## Skriptet i Python

Lagre det som `Scripts/photo_text.py`.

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

- `pick_single` kopierer bildet til `~/Cove SDK/Photos` og returnerer `{path, type, width, height, ...}`. Hvis du avbryter, returnerer den `None`.
- `scan.text` returnerer `{text, lines}`. Hver linje har `text`, `confidence` (0 til 1) og `box`, som angir plasseringen som brøkdeler av bildets bredde og høyde, målt fra øvre venstre hjørne.
- Bilder er ofte i HEIC-format. `scan.text` leser både HEIC, JPEG og PNG.

<a id="in-node"></a>

## Skriptet i Node

Lagre det som `Scripts/photo-text.mjs`.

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

## Kjør skriptet

Trykk Kjør i editoren, eller skriv følgende i terminalen.

```sh
python3 Scripts/photo_text.py
```

Du kan også bruke terminalen til å lese et bilde som allerede ligger i Cove-mappen.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Filstier er absolutte eller relative til Cove-mappen (På min iPhone › Cove i Filer-appen).

## Få bedre resultater

- Oppgi språkene med `languages=["en-US", "zh-Hans"]` i ønsket rekkefølge hvis du kjenner dem. Som standard oppdages de automatisk.
- `level="fast"` er raskere for stor, tydelig tekst. Standardvalget `accurate` fungerer bedre for liten skrift.
- Behold bare linjene modellen er sikker på med `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Andre måter å hente bildet på

- Velg flere bilder samtidig med `cove.media.photo_picker.pick(limit=0)`. Den returnerer en liste (0 betyr ingen grense).
- Ta et nytt bilde med `cove.media.camera.take_photo()`. Du blir bedt om tilgang til kameraet første gang.
- Skann et dokument med `cove.media.scan.document()`. Den åpner systemets dokumentskanner, retter opp hver side og returnerer filstiene til sidebildene i riktig rekkefølge. Send hver filsti til `scan.text`.
- Hent det nyeste skjermbildet med `cove.media.photo_library.get_latest(limit=1)`. Metoden henter de nyeste bildene og skjermbildene uten å åpne en velger. Den trenger tilgang til hele bildebiblioteket, så systemet spør første gang.
- Les QR-koder og strekkoder fra et bilde med `cove.media.scan.barcode_in_image(path=...)`.

## Dette kan gå galt

- `needs-foreground` oppstår når bildevelgeren trenger at Cove er åpen på skjermen. Fra en snarvei som kjører i bakgrunnen, kan du sende inn en fil og bare kalle `scan.text`, som fungerer uten et vindu.
- `invalid-input` betyr at stien ikke peker til en fil. Bruk en absolutt filsti eller en sti relativ til Cove-mappen.
- `permission-denied` gjelder bare kameraet, dokumentskanneren eller `photo_library.get_latest` når tilgangen er slått av. Slå den på under Innstillinger › Apper › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Neste steg

- Du finner den kjøreklare versjonen `photo_text.py` i mappen `cove-sdk` under Eksempler i Cove. Der ligger også `camera_and_photos.py`, som tar et bilde, lagrer et bilde i Bilder og finner det nyeste skjermbildet.
- Oppsummer eller oversett teksten med [Oppsummer utklippstavlen](summarize-clipboard.md) og [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Lagre resultatet som en påminnelse med [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Se alle skannemetodene i [referansen for media](../reference/media.md#media.scan.text).

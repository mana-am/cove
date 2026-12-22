# Kopieer tekst uit een foto

Met `media.photoPicker.pickSingle` kies je een foto en met `media.scan.text` lees je de tekst op het apparaat. Zo haal je met tien regels code tekst uit een foto van een pagina, een bord of een bonnetje en kun je die kopiëren.

## Wat je maakt

Voer het script uit en kies een foto. Het script toont de tekst en kopieert die naar het klembord.

## Wat je nodig hebt

- Cove op iPhone of iPad, geopend op het scherm. De fotokiezer opent een venster.
- De fotokiezer van het systeem deelt alleen de foto die je kiest. Toestemming is daarom overbodig. De tekst wordt op het apparaat herkend, dus dit werkt ook offline.

<a id="in-python"></a>

## Het script in Python

Sla het op als `Scripts/photo_text.py`.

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

- `pick_single` kopieert de foto naar `~/Cove SDK/Photos` en geeft `{path, type, width, height, ...}` terug. Als je annuleert, krijg je `None` terug.
- `scan.text` geeft `{text, lines}` terug. Elke regel heeft `text`, `confidence` (0 tot 1) en `box`, de positie in de afbeelding uitgedrukt in fracties vanaf de linkerbovenhoek.
- Foto’s zijn vaak in HEIC-formaat. `scan.text` kan HEIC, JPEG en PNG lezen.

<a id="in-node"></a>

## Het script in Node

Sla het op als `Scripts/photo-text.mjs`.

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

## Voer het uit

Tik in de editor op Uitvoeren of typ dit in de terminal:

```sh
python3 Scripts/photo_text.py
```

Een afbeelding die al in de Cove-map staat, kun je ook vanuit de terminal verwerken:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Gebruik een absoluut pad of een pad relatief aan de Cove-map (Op mijn iPhone › Cove in de Bestanden-app).

## Betere resultaten

- Geef de talen op als je ze kent, in volgorde van voorkeur, bijvoorbeeld `languages=["en-US", "zh-Hans"]`. Standaard worden ze automatisch herkend.
- `level="fast"` is sneller voor grote, duidelijke tekst. De standaardinstelling `accurate` werkt beter voor kleine letters.
- Houd alleen regels over die het model met voldoende zekerheid heeft herkend met `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Andere manieren om een afbeelding op te halen

- Kies meerdere foto’s tegelijk. `cove.media.photo_picker.pick(limit=0)` geeft een lijst terug (0 staat voor onbeperkt).
- Maak een nieuwe foto. `cove.media.camera.take_photo()` vraagt de eerste keer om toegang tot de camera.
- Scan een document. `cove.media.scan.document()` opent de documentscanner van het systeem, zet elke pagina recht en geeft de paden naar de afbeeldingen in volgorde terug. Geef elk pad door aan `scan.text`.
- Haal de nieuwste schermafbeelding op. `cove.media.photo_library.get_latest(limit=1)` geeft de nieuwste foto’s en schermafbeeldingen terug zonder een kiezer te openen. Hiervoor is toegang tot de hele fotobibliotheek nodig. Het systeem vraagt de eerste keer om toestemming.
- Lees QR-codes en streepjescodes uit een afbeelding met `cove.media.scan.barcode_in_image(path=...)`.

## Wat kan er misgaan?

- `needs-foreground` betekent dat de kiezer Cove op het scherm nodig heeft. Geef vanuit een opdracht op de achtergrond een bestand door en roep alleen `scan.text` aan. Die methode werkt zonder venster.
- Bij `invalid-input` verwijst het pad niet naar een bestand. Gebruik een absoluut pad of een pad relatief aan de Cove-map.
- `permission-denied` kan alleen optreden bij de camera, de documentscanner of `photo_library.get_latest` als de toegang is uitgeschakeld. Zet die aan via Instellingen › Apps › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Volgende stappen

- Voer `photo_text.py` meteen uit vanuit de map `cove-sdk` in de voorbeelden van Cove. In dezelfde map maakt `camera_and_photos.py` een foto, bewaart het een afbeelding in Foto’s en zoekt het de nieuwste schermafbeelding.
- Vat de tekst samen of vertaal die met [Vat het klembord samen](summarize-clipboard.md) en [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Bewaar het resultaat als herinnering met [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Bekijk alle scanmethoden in het [naslagwerk voor media](../reference/media.md#media.scan.text).

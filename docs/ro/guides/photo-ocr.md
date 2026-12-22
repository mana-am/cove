# Copiază textul dintr-o poză

Cu `media.photoPicker.pickSingle` alegi o poză, iar `media.scan.text` îi citește textul direct pe dispozitiv. Un script de zece linii transformă astfel imaginea unei pagini, a unui panou sau a unui bon în text pe care îl poți copia.

## Ce vei construi

Rulează scriptul și alege o poză. Textul din ea este afișat și copiat în clipboard.

## De ce ai nevoie

- Cove deschis pe ecran pe iPhone sau iPad, deoarece selectorul de poze se deschide într-o fereastră.
- Nu ai nevoie de permisiuni. Selectorul sistemului pune la dispoziție doar poza aleasă. Textul este citit pe dispozitiv, fără acces la rețea.

<a id="in-python"></a>

## Scriptul în Python

Salvează-l ca `Scripts/photo_text.py`.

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

- `pick_single` copiază poza în `~/Cove SDK/Photos` și returnează `{path, type, width, height, ...}`. Dacă anulezi, returnează `None`.
- `scan.text` returnează `{text, lines}`. Fiecare rând conține `text`, `confidence` (între 0 și 1) și `box`, poziția în imagine, exprimată în coordonate fracționare față de colțul din stânga sus.
- Pozele sunt adesea în format HEIC. `scan.text` citește fișiere HEIC, JPEG și PNG.

<a id="in-node"></a>

## Scriptul în Node

Salvează-l ca `Scripts/photo-text.mjs`.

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

## Rulează scriptul

Atinge Rulează în editor sau tastează în terminal:

```sh
python3 Scripts/photo_text.py
```

Poți folosi și o imagine aflată deja în dosarul Cove, direct din terminal:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Căile pot fi absolute sau relative la dosarul Cove (Pe iPhone-ul meu › Cove, în aplicația Fișiere).

## Cum obții rezultate mai bune

- Dacă știi limbile textului, specifică-le în ordinea preferată cu `languages=["en-US", "zh-Hans"]`. Implicit, sunt detectate automat.
- `level="fast"` este mai rapid pentru text mare și clar. Valoarea implicită `accurate` este mai potrivită pentru caracterele mici.
- Păstrează doar rândurile pe care modelul le-a recunoscut cu suficientă încredere: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Alte moduri de a obține imaginea

- Mai multe poze odată. `cove.media.photo_picker.pick(limit=0)` returnează o listă (0 înseamnă fără limită).
- O poză nouă. `cove.media.camera.take_photo()` cere acces la cameră la prima rulare.
- Un document scanat. `cove.media.scan.document()` deschide scanerul de documente al sistemului, îndreaptă fiecare pagină și returnează în ordine căile către imaginile paginilor. Transmite fiecare cale către `scan.text`.
- Cea mai recentă captură de ecran. `cove.media.photo_library.get_latest(limit=1)` returnează cele mai recente poze și capturi de ecran fără să deschidă selectorul. Are nevoie de acces la întreaga bibliotecă foto, așa că sistemul cere permisiunea la prima rulare.
- Coduri QR și coduri de bare. `cove.media.scan.barcode_in_image(path=...)` le citește dintr-o imagine.

## Ce poate merge prost

- `needs-foreground`: selectorul are nevoie de Cove deschis pe ecran. Dintr-o scurtătură care rulează în fundal, transmite un fișier și apelează doar `scan.text`, care funcționează fără fereastră.
- `invalid-input`: calea nu indică un fișier. Folosește o cale absolută sau relativă la dosarul Cove.
- `permission-denied`: apare doar pentru cameră, scanerul de documente sau `photo_library.get_latest`, dacă accesul a fost dezactivat. Activează-l în Configurări › Aplicații › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Pașii următori

- Găsești o versiune gata de rulat, `photo_text.py`, în dosarul `cove-sdk` din exemplele Cove. În același dosar, `camera_and_photos.py` face o poză, salvează o imagine în Poze și găsește cea mai recentă captură de ecran.
- Rezumă sau traduce textul cu [Rezumă textul din clipboard](summarize-clipboard.md) și [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Salvează rezultatul ca memento cu [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Găsești toate metodele de scanare în [documentația media](../reference/media.md#media.scan.text).

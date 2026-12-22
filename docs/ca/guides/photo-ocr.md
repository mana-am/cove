# Copia el text d’una foto

`media.photoPicker.pickSingle` et permet triar una foto i `media.scan.text` en llegeix el text al dispositiu. Amb un script de deu línies pots copiar el text de la foto d’una pàgina, un cartell o un rebut.

## Què faràs

Executa l’script i tria una foto. L’script n’imprimeix el text i el copia al porta-retalls.

## Què necessites

- Cove obert a la pantalla de l’iPhone o l’iPad, perquè el selector de fotos s’obre en una finestra.
- El selector de fotos del sistema només comparteix la foto que tries i funciona sense permisos. El text es llegeix al dispositiu, sense connexió.

<a id="in-python"></a>

## L’script en Python

Desa’l com a `Scripts/photo_text.py`.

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

- `pick_single` copia la foto a `~/Cove SDK/Photos` i retorna `{path, type, width, height, ...}`. Si cancel·les, retorna `None`.
- `scan.text` retorna `{text, lines}`. Cada línia té `text`, `confidence` (de 0 a 1) i `box`, que en descriu la posició amb valors fraccionaris a partir de la cantonada superior esquerra.
- Les fotos sovint són en format HEIC. `scan.text` admet HEIC, JPEG i PNG.

<a id="in-node"></a>

## L’script en Node

Desa’l com a `Scripts/photo-text.mjs`.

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

## Executa’l

Toca Executa a l’editor de l’script o escriu al terminal:

```sh
python3 Scripts/photo_text.py
```

Si la imatge ja és a la carpeta de Cove, també la pots llegir des del terminal:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Els camins poden ser absoluts o relatius a la carpeta de Cove (Al meu iPhone › Cove, a l’app Fitxers).

## Millora els resultats

- Si saps en quins idiomes és el text, indica’ls per ordre de preferència amb `languages=["en-US", "zh-Hans"]`. Per defecte es detecten automàticament.
- `level="fast"` és més ràpid amb lletres grans i clares. El valor predeterminat `accurate` va millor amb la lletra petita.
- Queda’t només amb les línies que el model ha llegit amb prou confiança: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Altres maneres d’obtenir la imatge

- Tria diverses fotos alhora. `cove.media.photo_picker.pick(limit=0)` retorna una llista (0 vol dir sense límit).
- Fes una foto nova. `cove.media.camera.take_photo()` demana accés a la càmera la primera vegada.
- Escaneja un document. `cove.media.scan.document()` obre l’escàner de documents del sistema, redreça cada pàgina i retorna en ordre els camins de les imatges. Passa’ls d’un en un a `scan.text`.
- Recupera la captura de pantalla més recent. `cove.media.photo_library.get_latest(limit=1)` retorna les fotos i captures més recents sense obrir cap selector. Necessita accés a tota la fototeca, i el sistema te’l demana la primera vegada.
- Llegeix codis QR i codis de barres. `cove.media.scan.barcode_in_image(path=...)` els llegeix d’una imatge.

## Què pot fallar

- `needs-foreground`: el selector necessita que Cove sigui a la pantalla. Des d’una drecera en segon pla, passa un fitxer directament a `scan.text`, que funciona sense finestra.
- `invalid-input`: el camí no apunta a cap fitxer. Els camins poden ser absoluts o relatius a la carpeta de Cove.
- `permission-denied`: només per a la càmera, l’escàner de documents o `photo_library.get_latest` si s’ha desactivat l’accés. Activa’l a Configuració › Apps › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Passos següents

- Prova `photo_text.py` a la carpeta `cove-sdk` dels exemples de Cove. A la mateixa carpeta, `camera_and_photos.py` fa una foto, desa una imatge a Fotos i troba la captura de pantalla més recent.
- Resumeix o tradueix el text. [Resumeix el porta-retalls](summarize-clipboard.md) i [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Desa el resultat com a recordatori amb [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Consulta tots els mètodes d’escaneig a la [referència de media](../reference/media.md#media.scan.text).

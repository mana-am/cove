# Copia o texto dunha foto

`media.photoPicker.pickSingle` permíteche escoller unha foto e `media.scan.text` le o texto no propio dispositivo. Con só dez liñas de script podes extraer texto dunha foto dunha páxina, dun cartel ou dun recibo e copialo.

## Que vas crear

Executa o script e escolle unha foto. O script imprime o texto e cópiao no portapapeis.

## Que precisas

- Cove aberto na pantalla do iPhone ou do iPad, xa que o selector de fotos abre unha ventá.
- Podes facelo sen permisos nin conexión. O selector do sistema comparte só a foto que escollas e o texto lese no dispositivo.

<a id="in-python"></a>

## O script en Python

Gárdao como `Scripts/photo_text.py`.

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

- `pick_single` copia a foto en `~/Cove SDK/Photos` e devolve `{path, type, width, height, ...}`. Se cancelas, devolve `None`.
- `scan.text` devolve `{text, lines}`. Cada liña inclúe `text`, `confidence` (de 0 a 1) e `box`, a súa posición na imaxe en coordenadas fraccionarias medidas desde a esquina superior esquerda.
- As fotos adoitan estar en HEIC. `scan.text` admite HEIC, JPEG e PNG.

<a id="in-node"></a>

## O script en Node

Gárdao como `Scripts/photo-text.mjs`.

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

## Execútao

Toca Executar no editor do script ou escribe no terminal o seguinte comando.

```sh
python3 Scripts/photo_text.py
```

Tamén podes usar desde o terminal unha imaxe que xa estea no cartafol de Cove.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

As rutas son absolutas ou relativas ao cartafol de Cove (No meu iPhone › Cove, na app Ficheiros).

## Como mellorar os resultados

- Se sabes en que idiomas está o texto, indícaos por orde de preferencia con `languages=["en-US", "zh-Hans"]`. Por defecto detéctanse automaticamente.
- `level="fast"` é máis rápido para texto grande e claro. A opción predeterminada `accurate` vai mellor para a letra pequena.
- Para quedar só coas liñas nas que o modelo ten máis confianza, usa `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Outras formas de obter a imaxe

- Para escoller varias fotos á vez, usa `cove.media.photo_picker.pick(limit=0)`, que devolve unha lista (0 significa sen límite).
- Para facer unha foto nova, usa `cove.media.camera.take_photo()`, que a primeira vez pide acceso á cámara.
- Para dixitalizar un documento, `cove.media.scan.document()` abre o escáner do sistema, endereita cada páxina e devolve en orde as rutas das imaxes. Pasa cada ruta a `scan.text`.
- Para obter a captura de pantalla máis recente, `cove.media.photo_library.get_latest(limit=1)` devolve as fotos e capturas máis recentes sen abrir un selector. Precisa acceso á fototeca enteira, polo que o sistema pide permiso a primeira vez.
- Para ler códigos QR e códigos de barras nunha imaxe, usa `cove.media.scan.barcode_in_image(path=...)`.

## Que pode fallar

- `needs-foreground` indica que o selector precisa que Cove estea na pantalla. Desde un atallo en segundo plano, pasa un ficheiro e chama só a `scan.text`, que funciona sen ventá.
- `invalid-input` indica que a ruta non apunta a un ficheiro. As rutas son absolutas ou relativas ao cartafol de Cove.
- `permission-denied` aparece se se desactivou o acceso á cámara, ao escáner de documentos ou a `photo_library.get_latest`. Activa o permiso en Axustes › Apps › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Próximos pasos

- Atoparás unha versión lista para executar, `photo_text.py`, no cartafol `cove-sdk` dos exemplos de Cove. Nese mesmo cartafol, `camera_and_photos.py` fai unha foto, garda unha imaxe en Fotos e atopa a captura de pantalla máis recente.
- Resume ou traduce o texto con [Resume o portapapeis](summarize-clipboard.md) e [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Garda o resultado como recordatorio con [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Consulta todos os métodos de dixitalización na [referencia de media](../reference/media.md#media.scan.text).

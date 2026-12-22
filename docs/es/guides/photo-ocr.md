# Copia el texto de una foto

`media.photoPicker.pickSingle` te permite elegir una foto y `media.scan.text` reconoce el texto en el propio dispositivo. Con un script de diez líneas puedes copiar el texto de una página, un cartel o un recibo fotografiados.

## Qué vas a crear

Al ejecutar el script y elegir una foto, su texto se imprime y se copia al portapapeles.

## Qué necesitas

- Cove en un iPhone o iPad, abierto en pantalla para mostrar el selector de fotos.
- El selector del sistema solo comparte la foto que elijas, así que puedes usarlo sin permisos. El texto se reconoce en el dispositivo, sin conexión a internet.

<a id="in-python"></a>

## El script en Python

Guárdalo como `Scripts/photo_text.py`.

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

- `pick_single` copia la foto en `~/Cove SDK/Photos` y devuelve `{path, type, width, height, ...}`. Devuelve `None` si cancelas.
- `scan.text` devuelve `{text, lines}`. Cada línea incluye `text`, `confidence` (de 0 a 1) y `box`, su posición en la imagen expresada en fracciones a partir de la esquina superior izquierda.
- Muchas fotos están en formato HEIC. `scan.text` admite HEIC, JPEG y PNG.

<a id="in-node"></a>

## El script en Node

Guárdalo como `Scripts/photo-text.mjs`.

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

## Ejecuta el script

Toca Ejecutar en el editor del script o escribe lo siguiente en la terminal.

```sh
python3 Scripts/photo_text.py
```

Si la imagen ya está en la carpeta de Cove, también puedes usarla desde la terminal.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Puedes usar rutas absolutas o relativas a la carpeta de Cove (En mi iPhone › Cove, en la app Archivos).

## Cómo mejorar los resultados

- Si conoces los idiomas, indícalos por orden de preferencia, como en `languages=["en-US", "zh-Hans"]`. Por omisión, se detectan automáticamente.
- `level="fast"` es más rápido con texto grande y claro. El valor por omisión, `accurate`, da mejores resultados con letra pequeña.
- Para quedarte solo con las líneas que el modelo reconoce con suficiente confianza, usa `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Otras formas de obtener la imagen

- Para elegir varias fotos, usa `cove.media.photo_picker.pick(limit=0)`. Devuelve una lista (0 significa sin límite).
- Para hacer una foto, usa `cove.media.camera.take_photo()`. La primera vez pide acceso a la cámara.
- Para escanear un documento, usa `cove.media.scan.document()`. Abre el escáner del sistema, endereza cada página y devuelve las rutas de las imágenes en orden. Pasa cada ruta a `scan.text`.
- Para obtener la captura más reciente, usa `cove.media.photo_library.get_latest(limit=1)`. Devuelve las fotos y las capturas más recientes sin abrir un selector. Requiere acceso a toda la fototeca, así que el sistema te lo pide la primera vez.
- Para leer códigos QR y de barras en una imagen, usa `cove.media.scan.barcode_in_image(path=...)`.

## Si algo falla

- `needs-foreground` indica que el selector necesita que Cove esté en pantalla. Desde un atajo en segundo plano, pasa un archivo y llama solo a `scan.text`, que funciona sin ventana.
- `invalid-input` indica que la ruta no apunta a un archivo. Usa una ruta absoluta o relativa a la carpeta de Cove.
- `permission-denied` solo se da si desactivaste el acceso a la cámara, al escáner de documentos o a `photo_library.get_latest`. Actívalo en Ajustes › Apps › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Siguientes pasos

- Encontrarás `photo_text.py` listo para ejecutar en la carpeta `cove-sdk` de los ejemplos de Cove. En esa misma carpeta, `camera_and_photos.py` hace una foto, guarda una imagen en Fotos y busca la captura de pantalla más reciente.
- Para resumir o traducir el texto, consulta [Resume el portapapeles](summarize-clipboard.md) y [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Guarda el resultado como recordatorio con [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Consulta todos los métodos de escaneo en la [referencia de media](../reference/media.md#media.scan.text).

# Copiare il testo da una foto

Con `media.photoPicker.pickSingle` scegli una foto e con `media.scan.text` ne riconosci il testo direttamente sul dispositivo. Bastano una decina di righe per ricavare testo copiabile dalla foto di una pagina, di un cartello o di uno scontrino.

## Cosa realizzerai

Avvii lo script, scegli una foto e il testo viene stampato e copiato negli appunti.

## Cosa ti serve

- Cove su iPhone o iPad, aperto sullo schermo per mostrare il selettore di foto.
- Il selettore di sistema condivide solo la foto che scegli e il riconoscimento avviene sul dispositivo. Puoi quindi procedere senza permessi e senza connessione.

<a id="in-python"></a>

## Lo script in Python

Salvalo come `Scripts/photo_text.py`.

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

- `pick_single` copia la foto in `~/Cove SDK/Photos` e restituisce `{path, type, width, height, ...}`. Se annulli l’operazione, restituisce `None`.
- `scan.text` restituisce `{text, lines}`. Ogni riga contiene `text`, `confidence` (da 0 a 1) e `box`, che indica la posizione nell’immagine con valori frazionari a partire dall’angolo in alto a sinistra.
- Le foto sono spesso in formato HEIC. `scan.text` legge HEIC, JPEG e PNG.

<a id="in-node"></a>

## Lo script in Node

Salvalo come `Scripts/photo-text.mjs`.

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

## Esegui lo script

Apri lo script nell’editor e tocca Esegui, oppure digita nel terminale:

```sh
python3 Scripts/photo_text.py
```

Dal terminale puoi anche usare una foto già presente nella cartella di Cove.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

I percorsi possono essere assoluti o relativi alla cartella di Cove (Su iPhone › Cove nell’app File).

## Come migliorare i risultati

- Se conosci le lingue, indicale in ordine di preferenza con `languages=["en-US", "zh-Hans"]`. Per impostazione predefinita vengono rilevate automaticamente.
- `level="fast"` è più veloce per i testi grandi e nitidi. Il valore predefinito `accurate` funziona meglio con i caratteri piccoli.
- Conserva solo le righe che il modello ha riconosciuto con sufficiente sicurezza usando `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Altri modi per ottenere un’immagine

- Scegli più foto insieme con `cove.media.photo_picker.pick(limit=0)`, che restituisce un elenco. Il valore 0 indica che non c’è limite.
- Scatta una foto con `cove.media.camera.take_photo()`, che chiede l’accesso alla fotocamera al primo utilizzo.
- Scansiona un documento con `cove.media.scan.document()`. Apre lo scanner di sistema, raddrizza le pagine e restituisce in ordine i percorsi delle immagini. Passali uno alla volta a `scan.text`.
- Recupera l’ultima istantanea dello schermo con `cove.media.photo_library.get_latest(limit=1)`. Il metodo restituisce le foto e le istantanee più recenti senza aprire un selettore. Serve l’accesso all’intera libreria Foto, che il sistema chiede al primo utilizzo.
- Leggi codici QR e codici a barre da un’immagine con `cove.media.scan.barcode_in_image(path=...)`.

## Cosa può andare storto

- `needs-foreground` indica che il selettore richiede Cove aperto sullo schermo. Da un comando rapido in background, passa un file direttamente a `scan.text`, che funziona senza una finestra.
- `invalid-input` indica che il percorso non punta a un file. Usa un percorso assoluto o relativo alla cartella di Cove.
- `permission-denied` può comparire solo con la fotocamera, lo scanner di documenti o `photo_library.get_latest`, se l’accesso è stato disattivato. Riattivalo in Impostazioni › App › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Passi successivi

- Prova `photo_text.py`, pronto da eseguire nella cartella `cove-sdk` degli esempi di Cove. Nella stessa cartella, `camera_and_photos.py` scatta una foto, salva un’immagine in Foto e trova l’ultima istantanea dello schermo.
- Riassumi o traduci il testo. Vedi [Riassumere il testo negli appunti](summarize-clipboard.md) e [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Salva il risultato come promemoria con [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Scopri tutti i metodi di scansione nella [documentazione di media](../reference/media.md#media.scan.text).

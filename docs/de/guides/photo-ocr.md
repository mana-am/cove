# Text aus einem Foto kopieren

Mit `media.photoPicker.pickSingle` wählst du ein Foto aus. `media.scan.text` erkennt den Text direkt auf dem Gerät. So genügen zehn Zeilen Code, um den Text einer Seite, eines Schilds oder eines Kassenbons zu kopieren.

## Was du erstellst

Starte das Skript und wähle ein Foto aus. Das Skript gibt den erkannten Text aus und kopiert ihn in die Zwischenablage.

## Was du brauchst

- Cove auf dem iPhone oder iPad im Vordergrund, damit sich die Fotoauswahl öffnen kann.
- Die systemeigene Fotoauswahl gibt nur das ausgewählte Foto frei. Die Erkennung funktioniert direkt auf dem Gerät und braucht weder Berechtigungen noch eine Internetverbindung.

<a id="in-python"></a>

## Das Skript in Python

Speichere es als `Scripts/photo_text.py`.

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

- `pick_single` kopiert das Foto nach `~/Cove SDK/Photos` und gibt `{path, type, width, height, ...}` zurück. Wenn du abbrichst, gibt die Methode `None` zurück.
- `scan.text` gibt `{text, lines}` zurück. Jede Zeile enthält `text`, `confidence` (0 bis 1) und `box`. Letzteres beschreibt die Position im Bild mit relativen Koordinaten ab der linken oberen Ecke.
- Fotos liegen häufig als HEIC vor. `scan.text` unterstützt HEIC, JPEG und PNG.

<a id="in-node"></a>

## Das Skript in Node

Speichere es als `Scripts/photo-text.mjs`.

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

## Skript ausführen

Tippe im Editor auf „Ausführen“ oder gib im Terminal Folgendes ein.

```sh
python3 Scripts/photo_text.py
```

Ein Bild, das schon im Cove-Ordner liegt, kannst du auch direkt im Terminal verarbeiten.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Pfade können absolut oder relativ zum Cove-Ordner sein („Auf meinem iPhone › Cove“ in der App „Dateien“).

## Bessere Ergebnisse

- Wenn du die Sprachen kennst, gib sie mit `languages=["en-US", "zh-Hans"]` in der gewünschten Reihenfolge an. Standardmäßig werden sie automatisch erkannt.
- `level="fast"` ist bei großer, gut lesbarer Schrift schneller. Für Kleingedrucktes eignet sich die Voreinstellung `accurate` besser.
- Behalte nur Zeilen, bei denen sich das Modell ausreichend sicher ist. `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`

## Weitere Möglichkeiten, ein Bild zu laden

- Wähle mehrere Fotos auf einmal. `cove.media.photo_picker.pick(limit=0)` gibt eine Liste zurück. Mit 0 ist die Anzahl unbegrenzt.
- Nimm ein neues Foto auf. `cove.media.camera.take_photo()` fragt beim ersten Aufruf nach Kamerazugriff.
- Scanne ein Dokument. `cove.media.scan.document()` öffnet den systemeigenen Dokumentenscanner, richtet jede Seite gerade aus und gibt die Pfade der Seitenbilder in der richtigen Reihenfolge zurück. Übergib jeden Pfad an `scan.text`.
- Rufe den neuesten Screenshot ab. `cove.media.photo_library.get_latest(limit=1)` liefert die neuesten Fotos und Screenshots ohne Auswahlfenster. Dafür ist Zugriff auf die ganze Fotomediathek nötig. Das System fragt beim ersten Aufruf danach.
- Lies QR-Codes und Barcodes mit `cove.media.scan.barcode_in_image(path=...)` aus einem Bild.

## Mögliche Probleme

- `needs-foreground` bedeutet, dass die Fotoauswahl Cove im Vordergrund braucht. Übergib einem Kurzbefehl im Hintergrund stattdessen eine Datei und rufe direkt `scan.text` auf. Dafür ist kein Fenster nötig.
- `invalid-input` bedeutet, dass der Pfad auf keine Datei verweist. Pfade können absolut oder relativ zum Cove-Ordner sein.
- `permission-denied` tritt nur bei der Kamera, dem Dokumentenscanner oder `photo_library.get_latest` auf, wenn der Zugriff deaktiviert ist. Aktiviere ihn unter „Einstellungen › Apps › Cove“.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Nächste Schritte

- Probiere `photo_text.py` im Ordner `cove-sdk` der Cove-Beispiele aus. Dort findest du auch `camera_and_photos.py`. Dieses Skript nimmt ein Foto auf, speichert ein Bild in „Fotos“ und findet den neuesten Screenshot.
- Fasse den Text zusammen oder übersetze ihn. [Zwischenablage zusammenfassen](summarize-clipboard.md) und [ai.translate.translate](../reference/ai.md#ai.translate.translate)
- Speichere das Ergebnis als Erinnerung. [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder)
- Alle Scanmethoden findest du in der [media-Referenz](../reference/media.md#media.scan.text).

# Copy the text from a photo

`media.photoPicker.pickSingle` lets you choose a photo, and `media.scan.text` reads the text in it on the device, so a script of ten lines turns a picture of a page, a sign or a receipt into text you can copy.

## What you build

Run the script, pick a photo, and its text is printed and copied to the clipboard.

## What you need

- Cove on iPhone or iPad, open on screen (the photo picker is a window).
- No permissions: the system photo picker shares only the photo you pick. No network: the text is read on the device.

<a id="in-python"></a>

## The script in Python

Save it as `Scripts/photo_text.py`.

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

- `pick_single` copies the photo into `~/Cove SDK/Photos` and returns `{path, type, width, height, ...}`. It returns `None` when you cancel.
- `scan.text` returns `{text, lines}`. Each line has `text`, `confidence` (0 to 1) and `box`, its place in the picture as fractions from the top left corner.
- Photos are often HEIC. That is fine: `scan.text` reads HEIC, JPEG and PNG.

<a id="in-node"></a>

## The script in Node

Save it as `Scripts/photo-text.mjs`.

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

## Run it

Tap Run in the script's editor, or type in the terminal:

```sh
python3 Scripts/photo_text.py
```

A picture already in Cove's folder works from the terminal too:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Paths are absolute, or relative to Cove's folder (On My iPhone › Cove in the Files app).

## Better results

- Give the languages when you know them: `languages=["en-US", "zh-Hans"]`, in order of preference. By default they are detected.
- `level="fast"` is quicker for large, clear text; the default `accurate` is better for small print.
- Keep only lines the model is sure about: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Other ways to get the picture

- Several photos at once: `cove.media.photo_picker.pick(limit=0)` returns a list (0 means no limit).
- Take a new photo: `cove.media.camera.take_photo()` asks for the camera the first time.
- Scan a document: `cove.media.scan.document()` opens the system document scanner, straightens each page and returns the page images' paths in order. Pass each to `scan.text`.
- The newest screenshot: `cove.media.photo_library.get_latest(limit=1)` returns the newest photos and screenshots without a picker. It needs access to the whole photo library, so the system asks the first time.
- QR codes and barcodes: `cove.media.scan.barcode_in_image(path=...)` reads them from a picture.

## What can go wrong

- `needs-foreground`: the picker needs Cove on screen. From a background shortcut, pass a file instead and call `scan.text` alone, which needs no window.
- `invalid-input`: the path does not point at a file. Paths are absolute, or relative to Cove's folder.
- `permission-denied`: only for the camera, the document scanner or `photo_library.get_latest`, when access was turned off. Turn it on in Settings › Apps › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Next steps

- A ready-to-run version: `photo_text.py` in the `cove-sdk` folder of Cove's Examples. `camera_and_photos.py` there takes a photo, saves a picture to Photos and finds the newest screenshot.
- Summarize or translate the text: [Summarize the clipboard](summarize-clipboard.md) and [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Save the result as a reminder: [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- All scanning methods: [media reference](../reference/media.md#media.scan.text).

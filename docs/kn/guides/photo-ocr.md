# ಫೋಟೋದಲ್ಲಿರುವ ಪಠ್ಯವನ್ನು ನಕಲಿಸಿ

`media.photoPicker.pickSingle` ಮೂಲಕ ಫೋಟೋ ಆಯ್ಕೆ ಮಾಡಬಹುದು. `media.scan.text` ಅದರಲ್ಲಿರುವ ಪಠ್ಯವನ್ನು ಸಾಧನದಲ್ಲೇ ಓದುತ್ತದೆ. ಹತ್ತು ಸಾಲಿನ ಸ್ಕ್ರಿಪ್ಟ್ ಸಾಕು. ಪುಟ, ಫಲಕ ಅಥವಾ ರಸೀದಿಯ ಫೋಟೋದಿಂದ ನಕಲಿಸಬಹುದಾದ ಪಠ್ಯ ಪಡೆಯಬಹುದು.

## ನೀವು ಸಿದ್ಧಪಡಿಸುವುದು

ಸ್ಕ್ರಿಪ್ಟ್ ಚಾಲನೆ ಮಾಡಿ ಫೋಟೋ ಆಯ್ಕೆ ಮಾಡಿದಾಗ ಅದರ ಪಠ್ಯ ಪರದೆಯಲ್ಲಿ ಕಾಣಿಸುತ್ತದೆ ಮತ್ತು ಕ್ಲಿಪ್‌ಬೋರ್ಡ್‌ಗೆ ನಕಲಾಗುತ್ತದೆ.

## ನಿಮಗೆ ಬೇಕಾಗಿರುವುದು

- iPhone ಅಥವಾ iPad‌ನಲ್ಲಿ Cove ತೆರೆದಿರಬೇಕು. ಫೋಟೋ ಆಯ್ಕೆ ಮಾಡಲು ವಿಂಡೋ ತೆರೆಯುತ್ತದೆ.
- ಅನುಮತಿಗಳ ಅಗತ್ಯವಿಲ್ಲ. ಸಿಸ್ಟಂನ ಫೋಟೋ ಆಯ್ಕೆ ಸಾಧನ ನೀವು ಆಯ್ದ ಫೋಟೋವನ್ನು ಮಾತ್ರ ಹಂಚಿಕೊಳ್ಳುತ್ತದೆ. ಪಠ್ಯವನ್ನು ಸಾಧನದಲ್ಲೇ ಓದುವುದರಿಂದ ನೆಟ್‌ವರ್ಕ್ ಕೂಡ ಬೇಕಿಲ್ಲ.

<a id="in-python"></a>

## Python ಸ್ಕ್ರಿಪ್ಟ್

ಇದನ್ನು `Scripts/photo_text.py` ಹೆಸರಿನಲ್ಲಿ ಉಳಿಸಿ.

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

- `pick_single` ಫೋಟೋವನ್ನು `~/Cove SDK/Photos` ಫೋಲ್ಡರ್‌ಗೆ ನಕಲಿಸಿ `{path, type, width, height, ...}` ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಆಯ್ಕೆಯನ್ನು ರದ್ದುಗೊಳಿಸಿದರೆ `None` ಹಿಂತಿರುಗುತ್ತದೆ.
- `scan.text` ಫಲಿತಾಂಶವಾಗಿ `{text, lines}` ನೀಡುತ್ತದೆ. ಪ್ರತಿ ಸಾಲಿನಲ್ಲಿ `text`, `confidence` (0 ರಿಂದ 1) ಮತ್ತು `box` ಇರುತ್ತವೆ. `box` ಚಿತ್ರದ ಮೇಲಿನ ಎಡ ಮೂಲೆಯನ್ನು ಆಧಾರವಾಗಿಟ್ಟುಕೊಂಡು ಸಾಲಿನ ಸ್ಥಾನವನ್ನು ಚಿತ್ರದ ಅಳತೆಯ ಭಾಗಗಳಾಗಿ ಸೂಚಿಸುತ್ತದೆ.
- ಫೋಟೋಗಳು ಹೆಚ್ಚಾಗಿ HEIC ಸ್ವರೂಪದಲ್ಲಿರುತ್ತವೆ. `scan.text` HEIC, JPEG ಮತ್ತು PNG ಎಲ್ಲವನ್ನೂ ಓದುತ್ತದೆ.

<a id="in-node"></a>

## Node ಸ್ಕ್ರಿಪ್ಟ್

ಇದನ್ನು `Scripts/photo-text.mjs` ಹೆಸರಿನಲ್ಲಿ ಉಳಿಸಿ.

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

## ಸ್ಕ್ರಿಪ್ಟ್ ಚಾಲನೆ ಮಾಡಿ

ಸ್ಕ್ರಿಪ್ಟ್ ಎಡಿಟರ್‌ನಲ್ಲಿ Run ಟ್ಯಾಪ್ ಮಾಡಿ ಅಥವಾ ಈ ಆಜ್ಞೆಯನ್ನು ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ನಮೂದಿಸಿ.

```sh
python3 Scripts/photo_text.py
```

Cove ಫೋಲ್ಡರ್‌ನಲ್ಲಿ ಈಗಾಗಲೇ ಇರುವ ಚಿತ್ರವನ್ನೂ ಟರ್ಮಿನಲ್‌ನಿಂದ ಓದಬಹುದು.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

ಫೈಲ್‌ನ ಪೂರ್ಣ ಪಥವನ್ನೋ ಅಥವಾ Cove ಫೋಲ್ಡರ್‌ಗೆ ಸಂಬಂಧಿಸಿದ ಪಥವನ್ನೋ ನೀಡಿ. Files ಆ್ಯಪ್‌ನಲ್ಲಿ ಈ ಫೋಲ್ಡರ್ On My iPhone › Cove ಅಡಿಯಲ್ಲಿದೆ.

## ಉತ್ತಮ ಫಲಿತಾಂಶಕ್ಕಾಗಿ

- ಭಾಷೆಗಳು ಗೊತ್ತಿದ್ದರೆ, ಆದ್ಯತೆಯ ಕ್ರಮದಲ್ಲಿ `languages=["en-US", "zh-Hans"]` ಎಂದು ನೀಡಿ. ಇದನ್ನು ನೀಡದಿದ್ದರೆ ಭಾಷೆಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಗುರುತಿಸಲಾಗುತ್ತದೆ.
- ದೊಡ್ಡದಾದ, ಸ್ಪಷ್ಟವಾದ ಅಕ್ಷರಗಳಿಗೆ `level="fast"` ವೇಗವಾಗಿ ಕೆಲಸ ಮಾಡುತ್ತದೆ. ಸಣ್ಣ ಅಚ್ಚಿನ ಪಠ್ಯಕ್ಕೆ ಡೀಫಾಲ್ಟ್ `accurate` ಉತ್ತಮ.
- ಮಾದರಿ ವಿಶ್ವಾಸದಿಂದ ಗುರುತಿಸಿದ ಸಾಲುಗಳನ್ನು ಮಾತ್ರ ಉಳಿಸಿಕೊಳ್ಳಲು `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]` ಬಳಸಿ.

## ಚಿತ್ರವನ್ನು ಪಡೆಯಲು ಇತರ ಮಾರ್ಗಗಳು

- ಹಲವು ಫೋಟೋಗಳನ್ನು ಒಟ್ಟಿಗೆ ಆಯ್ಕೆ ಮಾಡಲು `cove.media.photo_picker.pick(limit=0)` ಬಳಸಿ. ಇದು ಪಟ್ಟಿಯನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. 0 ಎಂದರೆ ಮಿತಿಯಿಲ್ಲ.
- ಹೊಸ ಫೋಟೋ ತೆಗೆಯಲು `cove.media.camera.take_photo()` ಬಳಸಿ. ಮೊದಲ ಬಾರಿ ಕ್ಯಾಮೆರಾ ಅನುಮತಿ ಕೇಳುತ್ತದೆ.
- ದಾಖಲೆ ಸ್ಕ್ಯಾನ್ ಮಾಡಲು `cove.media.scan.document()` ಬಳಸಿ. ಇದು ಸಿಸ್ಟಂನ ಡಾಕ್ಯುಮೆಂಟ್ ಸ್ಕ್ಯಾನರ್ ತೆರೆದು, ಪ್ರತಿ ಪುಟವನ್ನು ನೇರಗೊಳಿಸಿ, ಪುಟಗಳ ಚಿತ್ರಗಳ ಪಥಗಳನ್ನು ಕ್ರಮವಾಗಿ ನೀಡುತ್ತದೆ. ಪ್ರತಿ ಪಥವನ್ನು `scan.text` ಗೆ ನೀಡಿ.
- ಇತ್ತೀಚಿನ ಸ್ಕ್ರೀನ್‌ಶಾಟ್ ಪಡೆಯಲು `cove.media.photo_library.get_latest(limit=1)` ಬಳಸಿ. ಇದು ಆಯ್ಕೆ ವಿಂಡೋ ತೆರೆಯದೆ ಇತ್ತೀಚಿನ ಫೋಟೋ ಮತ್ತು ಸ್ಕ್ರೀನ್‌ಶಾಟ್‌ಗಳನ್ನು ನೀಡುತ್ತದೆ. ಇದಕ್ಕೆ ಸಂಪೂರ್ಣ ಫೋಟೋ ಲೈಬ್ರರಿಯ ಪ್ರವೇಶ ಬೇಕು. ಮೊದಲ ಬಳಕೆಯಲ್ಲಿ ಸಿಸ್ಟಂ ಅನುಮತಿ ಕೇಳುತ್ತದೆ.
- ಚಿತ್ರದಲ್ಲಿನ QR ಕೋಡ್‌ಗಳು ಮತ್ತು ಬಾರ್‌ಕೋಡ್‌ಗಳನ್ನು ಓದಲು `cove.media.scan.barcode_in_image(path=...)` ಬಳಸಿ.

## ಎದುರಾಗಬಹುದಾದ ಸಮಸ್ಯೆಗಳು

- `needs-foreground`: ಫೋಟೋ ಆಯ್ಕೆ ಮಾಡಲು Cove ಪರದೆಯಲ್ಲಿ ತೆರೆದಿರಬೇಕು. ಹಿನ್ನೆಲೆಯಲ್ಲಿ ಚಾಲನೆಯಾಗುವ ಶಾರ್ಟ್‌ಕಟ್‌ನಿಂದ ಫೈಲ್ ಕಳುಹಿಸಿ, `scan.text` ಅನ್ನು ಮಾತ್ರ ಕರೆ ಮಾಡಿ. ಅದಕ್ಕೆ ವಿಂಡೋ ಬೇಕಿಲ್ಲ.
- `invalid-input`: ಕೊಟ್ಟ ಪಥದಲ್ಲಿ ಫೈಲ್ ಇಲ್ಲ. ಪೂರ್ಣ ಪಥ ಅಥವಾ Cove ಫೋಲ್ಡರ್‌ಗೆ ಸಂಬಂಧಿಸಿದ ಪಥ ನೀಡಿ.
- `permission-denied`: ಕ್ಯಾಮೆರಾ, ಡಾಕ್ಯುಮೆಂಟ್ ಸ್ಕ್ಯಾನರ್ ಅಥವಾ `photo_library.get_latest` ಪ್ರವೇಶವನ್ನು ಆಫ್ ಮಾಡಿದ್ದರೆ ಮಾತ್ರ ಈ ದೋಷ ಬರುತ್ತದೆ. Settings › Apps › Cove ನಲ್ಲಿ ಅನುಮತಿ ನೀಡಿ.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## ಮುಂದಿನ ಹಂತಗಳು

- ನೇರವಾಗಿ ಚಲಾಯಿಸಬಹುದಾದ ಆವೃತ್ತಿ Cove‌ನ Examples ವಿಭಾಗದ `cove-sdk` ಫೋಲ್ಡರ್‌ನಲ್ಲಿ `photo_text.py` ಹೆಸರಿನಲ್ಲಿದೆ. ಅದೇ ಫೋಲ್ಡರ್‌ನ `camera_and_photos.py` ಫೋಟೋ ತೆಗೆಯುತ್ತದೆ, ಚಿತ್ರವನ್ನು Photos‌ನಲ್ಲಿ ಉಳಿಸುತ್ತದೆ ಮತ್ತು ಇತ್ತೀಚಿನ ಸ್ಕ್ರೀನ್‌ಶಾಟ್ ಹುಡುಕುತ್ತದೆ.
- ಪಠ್ಯವನ್ನು ಸಂಕ್ಷಿಪ್ತಗೊಳಿಸಲು ಅಥವಾ ಅನುವಾದಿಸಲು [ಕ್ಲಿಪ್‌ಬೋರ್ಡ್‌ನ ಪಠ್ಯವನ್ನು ಸಂಕ್ಷಿಪ್ತಗೊಳಿಸಿ](summarize-clipboard.md) ಮತ್ತು [ai.translate.translate](../reference/ai.md#ai.translate.translate) ನೋಡಿ.
- ಫಲಿತಾಂಶವನ್ನು ಜ್ಞಾಪನೆಯಾಗಿ ಉಳಿಸಲು [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder) ನೋಡಿ.
- ಸ್ಕ್ಯಾನ್ ಮಾಡುವ ಎಲ್ಲ ಮೆಥಡ್‌ಗಳಿಗೆ [ಮಾಧ್ಯಮ ಉಲ್ಲೇಖ](../reference/media.md#media.scan.text) ನೋಡಿ.

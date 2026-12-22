# ਫ਼ੋਟੋ ਤੋਂ ਲਿਖਤ ਕਾਪੀ ਕਰੋ

`media.photoPicker.pickSingle` ਨਾਲ ਫ਼ੋਟੋ ਚੁਣੋ। `media.scan.text` ਉਸ ਵਿਚਲੀ ਲਿਖਤ ਡਿਵਾਈਸ ’ਤੇ ਹੀ ਪੜ੍ਹਦਾ ਹੈ। ਇੰਝ ਦਸ ਲਾਈਨਾਂ ਦੀ ਸਕ੍ਰਿਪਟ ਕਿਸੇ ਸਫ਼ੇ, ਬੋਰਡ ਜਾਂ ਰਸੀਦ ਦੀ ਤਸਵੀਰ ਤੋਂ ਕਾਪੀ ਕਰਨ ਯੋਗ ਲਿਖਤ ਕੱਢ ਦਿੰਦੀ ਹੈ।

## ਤੁਸੀਂ ਕੀ ਬਣਾਓਗੇ

ਸਕ੍ਰਿਪਟ ਚਲਾਓ ਅਤੇ ਫ਼ੋਟੋ ਚੁਣੋ। ਉਸ ਦੀ ਲਿਖਤ ਆਉਟਪੁੱਟ ਵਿੱਚ ਦਿਸੇਗੀ ਅਤੇ ਕਲਿੱਪਬੋਰਡ ਵਿੱਚ ਕਾਪੀ ਹੋ ਜਾਵੇਗੀ।

## ਤੁਹਾਨੂੰ ਕੀ ਚਾਹੀਦਾ ਹੈ

- iPhone ਜਾਂ iPad ’ਤੇ Cove ਸਕ੍ਰੀਨ ’ਤੇ ਖੁੱਲ੍ਹਾ ਹੋਵੇ, ਕਿਉਂਕਿ ਫ਼ੋਟੋ ਚੋਣਕਾਰ ਇੱਕ ਵਿੰਡੋ ਹੈ।
- ਸਿਸਟਮ ਦਾ ਫ਼ੋਟੋ ਚੋਣਕਾਰ ਸਿਰਫ਼ ਤੁਹਾਡੀ ਚੁਣੀ ਫ਼ੋਟੋ ਸਾਂਝੀ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਇਜਾਜ਼ਤ ਦੀ ਲੋੜ ਨਹੀਂ। ਲਿਖਤ ਡਿਵਾਈਸ ’ਤੇ ਹੀ ਪੜ੍ਹੀ ਜਾਂਦੀ ਹੈ, ਇਸ ਲਈ ਨੈੱਟਵਰਕ ਦੀ ਵੀ ਲੋੜ ਨਹੀਂ।

<a id="in-python"></a>

## Python ਵਿੱਚ ਸਕ੍ਰਿਪਟ

ਇਸ ਨੂੰ `Scripts/photo_text.py` ਵਜੋਂ ਸੇਵ ਕਰੋ।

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

- `pick_single` ਫ਼ੋਟੋ ਨੂੰ `~/Cove SDK/Photos` ਵਿੱਚ ਕਾਪੀ ਕਰਦਾ ਹੈ ਅਤੇ `{path, type, width, height, ...}` ਵਾਪਸ ਦਿੰਦਾ ਹੈ। ਰੱਦ ਕਰਨ ’ਤੇ `None` ਮਿਲਦਾ ਹੈ।
- `scan.text` ਤੋਂ `{text, lines}` ਮਿਲਦਾ ਹੈ। ਹਰੇਕ ਲਾਈਨ ਵਿੱਚ `text`, `confidence` (0 ਤੋਂ 1) ਅਤੇ `box` ਹੁੰਦੇ ਹਨ। ਇਹ ਤਸਵੀਰ ਦੇ ਉੱਪਰਲੇ ਖੱਬੇ ਕੋਨੇ ਤੋਂ ਲਾਈਨ ਦੀ ਥਾਂ ਅਨੁਪਾਤਾਂ ਵਿੱਚ ਦੱਸਦਾ ਹੈ।
- ਫ਼ੋਟੋਆਂ ਅਕਸਰ HEIC ਫਾਰਮੈਟ ਵਿੱਚ ਹੁੰਦੀਆਂ ਹਨ। `scan.text` HEIC, JPEG ਅਤੇ PNG ਪੜ੍ਹ ਸਕਦਾ ਹੈ।

<a id="in-node"></a>

## Node ਵਿੱਚ ਸਕ੍ਰਿਪਟ

ਇਸ ਨੂੰ `Scripts/photo-text.mjs` ਵਜੋਂ ਸੇਵ ਕਰੋ।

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

## ਸਕ੍ਰਿਪਟ ਚਲਾਓ

ਸਕ੍ਰਿਪਟ ਦੇ ਐਡੀਟਰ ਵਿੱਚ ਚਲਾਓ ’ਤੇ ਟੈਪ ਕਰੋ ਜਾਂ ਟਰਮੀਨਲ ਵਿੱਚ ਇਹ ਲਿਖੋ।

```sh
python3 Scripts/photo_text.py
```

ਜੇ ਤਸਵੀਰ ਪਹਿਲਾਂ ਹੀ Cove ਦੇ ਫੋਲਡਰ ਵਿੱਚ ਹੈ, ਤਾਂ ਟਰਮੀਨਲ ਤੋਂ ਇਹ ਵੀ ਚਲਾ ਸਕਦੇ ਹੋ।

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

ਪੂਰਾ ਪਾਥ ਜਾਂ Cove ਦੇ ਫੋਲਡਰ ਦੇ ਮੁਤਾਬਕ ਪਾਥ ਦਿਓ। ਇਹ ਫੋਲਡਰ Files ਐਪ ਵਿੱਚ On My iPhone › Cove ਹੇਠ ਹੈ।

## ਬਿਹਤਰ ਨਤੀਜੇ

- ਜੇ ਭਾਸ਼ਾਵਾਂ ਪਤਾ ਹਨ ਤਾਂ ਤਰਜੀਹ ਦੇ ਕ੍ਰਮ ਵਿੱਚ ਦਿਓ, ਜਿਵੇਂ `languages=["en-US", "zh-Hans"]`। ਮੂਲ ਰੂਪ ਵਿੱਚ ਭਾਸ਼ਾਵਾਂ ਆਪਣੇ ਆਪ ਪਛਾਣੀਆਂ ਜਾਂਦੀਆਂ ਹਨ।
- ਵੱਡੀ ਤੇ ਸਾਫ਼ ਲਿਖਤ ਲਈ `level="fast"` ਤੇਜ਼ ਹੈ। ਨਿੱਕੇ ਅੱਖਰਾਂ ਲਈ ਮੂਲ `accurate` ਬਿਹਤਰ ਹੈ।
- ਸਿਰਫ਼ ਉਹ ਲਾਈਨਾਂ ਰੱਖੋ ਜਿਨ੍ਹਾਂ ਬਾਰੇ ਮਾਡਲ ਨੂੰ ਭਰੋਸਾ ਹੈ। `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`

## ਤਸਵੀਰ ਲੈਣ ਦੇ ਹੋਰ ਤਰੀਕੇ

- ਇੱਕੋ ਵਾਰ ਕਈ ਫ਼ੋਟੋਆਂ ਚੁਣਨ ਲਈ `cove.media.photo_picker.pick(limit=0)` ਵਰਤੋ। ਇਹ ਇੱਕ ਸੂਚੀ ਦਿੰਦਾ ਹੈ (0 ਦਾ ਮਤਲਬ ਕੋਈ ਹੱਦ ਨਹੀਂ)।
- ਨਵੀਂ ਫ਼ੋਟੋ ਖਿੱਚਣ ਲਈ `cove.media.camera.take_photo()` ਵਰਤੋ। ਇਹ ਪਹਿਲੀ ਵਾਰ ਕੈਮਰੇ ਦੀ ਇਜਾਜ਼ਤ ਮੰਗਦਾ ਹੈ।
- ਦਸਤਾਵੇਜ਼ ਸਕੈਨ ਕਰਨ ਲਈ `cove.media.scan.document()` ਸਿਸਟਮ ਦਾ ਸਕੈਨਰ ਖੋਲ੍ਹਦਾ ਹੈ, ਹਰ ਸਫ਼ੇ ਨੂੰ ਸਿੱਧਾ ਕਰਦਾ ਹੈ ਅਤੇ ਸਫ਼ਿਆਂ ਦੀਆਂ ਤਸਵੀਰਾਂ ਦੇ ਪਾਥ ਕ੍ਰਮ ਵਿੱਚ ਦਿੰਦਾ ਹੈ। ਹਰ ਪਾਥ `scan.text` ਨੂੰ ਦਿਓ।
- ਸਭ ਤੋਂ ਨਵੀਆਂ ਫ਼ੋਟੋਆਂ ਤੇ ਸਕ੍ਰੀਨਸ਼ਾਟ ਲੈਣ ਲਈ `cove.media.photo_library.get_latest(limit=1)` ਵਰਤੋ। ਚੋਣਕਾਰ ਖੋਲ੍ਹਣ ਦੀ ਲੋੜ ਨਹੀਂ। ਇਹ ਪੂਰੀ ਫ਼ੋਟੋ ਲਾਇਬ੍ਰੇਰੀ ਤੱਕ ਪਹੁੰਚ ਵਰਤਦਾ ਹੈ, ਇਸ ਲਈ ਸਿਸਟਮ ਪਹਿਲੀ ਵਾਰ ਇਜਾਜ਼ਤ ਮੰਗਦਾ ਹੈ।
- ਤਸਵੀਰ ਵਿੱਚੋਂ QR ਕੋਡ ਤੇ ਬਾਰਕੋਡ ਪੜ੍ਹਨ ਲਈ `cove.media.scan.barcode_in_image(path=...)` ਵਰਤੋ।

## ਕੀ ਗੜਬੜ ਹੋ ਸਕਦੀ ਹੈ

- `needs-foreground` ਉਦੋਂ ਆਉਂਦਾ ਹੈ ਜਦੋਂ ਚੋਣਕਾਰ ਲਈ Cove ਸਕ੍ਰੀਨ ’ਤੇ ਖੁੱਲ੍ਹਾ ਨਾ ਹੋਵੇ। ਪਿਛੋਕੜ ਵਿੱਚ ਚੱਲਦੇ ਸ਼ਾਰਟਕੱਟ ਤੋਂ ਫ਼ਾਈਲ ਦਿਓ ਅਤੇ ਸਿਰਫ਼ `scan.text` ਚਲਾਓ। ਇਸ ਲਈ ਵਿੰਡੋ ਦੀ ਲੋੜ ਨਹੀਂ।
- `invalid-input` ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਪਾਥ ਕਿਸੇ ਫ਼ਾਈਲ ਵੱਲ ਨਹੀਂ ਜਾਂਦਾ। ਪੂਰਾ ਪਾਥ ਜਾਂ Cove ਦੇ ਫੋਲਡਰ ਦੇ ਮੁਤਾਬਕ ਪਾਥ ਦਿਓ।
- `permission-denied` ਸਿਰਫ਼ ਕੈਮਰੇ, ਦਸਤਾਵੇਜ਼ ਸਕੈਨਰ ਜਾਂ `photo_library.get_latest` ਦੀ ਪਹੁੰਚ ਬੰਦ ਹੋਣ ’ਤੇ ਆਉਂਦਾ ਹੈ। Settings › Apps › Cove ਵਿੱਚ ਪਹੁੰਚ ਚਾਲੂ ਕਰੋ।

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## ਅਗਲੇ ਕਦਮ

- ਚਲਾਉਣ ਲਈ ਤਿਆਰ `photo_text.py` Cove ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਦੇ `cove-sdk` ਫੋਲਡਰ ਵਿੱਚ ਹੈ। ਉਸੇ ਫੋਲਡਰ ਵਿੱਚ `camera_and_photos.py` ਫ਼ੋਟੋ ਖਿੱਚਦਾ ਹੈ, ਤਸਵੀਰ Photos ਵਿੱਚ ਸੇਵ ਕਰਦਾ ਹੈ ਅਤੇ ਸਭ ਤੋਂ ਨਵਾਂ ਸਕ੍ਰੀਨਸ਼ਾਟ ਲੱਭਦਾ ਹੈ।
- ਲਿਖਤ ਦਾ ਸਾਰ ਜਾਂ ਅਨੁਵਾਦ ਕਰੋ। [ਕਲਿੱਪਬੋਰਡ ਦੀ ਲਿਖਤ ਦਾ ਸਾਰ](summarize-clipboard.md) ਅਤੇ [ai.translate.translate](../reference/ai.md#ai.translate.translate) ਵੇਖੋ।
- ਨਤੀਜਾ ਰੀਮਾਈਂਡਰ ਵਜੋਂ ਸੇਵ ਕਰਨ ਲਈ [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder) ਵੇਖੋ।
- ਸਕੈਨ ਕਰਨ ਦੇ ਸਾਰੇ ਮੈਥਡਾਂ ਲਈ [ਮੀਡੀਆ ਹਵਾਲਾ](../reference/media.md#media.scan.text) ਵੇਖੋ।

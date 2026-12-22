# ଫଟୋରୁ ଲେଖା କପି କରନ୍ତୁ

`media.photoPicker.pickSingle` ଦ୍ୱାରା ଫଟୋ ବାଛିପାରିବେ। `media.scan.text` ଫଟୋର ଲେଖା ଡିଭାଇସରେ ହିଁ ପଢ଼େ। ଏହିପରି ଦଶ ଧାଡ଼ିର ସ୍କ୍ରିପ୍ଟ ଏକ ପୃଷ୍ଠା, ସୂଚନା ଫଳକ ବା ରସିଦର ଫଟୋରୁ କପି କରିବା ଭଳି ଲେଖା ବାହାର କରେ।

## ଆପଣ କ’ଣ ତିଆରି କରିବେ

ସ୍କ୍ରିପ୍ଟ ଚଲାଇ ଏକ ଫଟୋ ବାଛନ୍ତୁ। ଫଟୋର ଲେଖା ଆଉଟପୁଟ୍‌ରେ ଦେଖାଯିବ ଏବଂ କ୍ଲିପବୋର୍ଡକୁ କପି ହେବ।

## କ’ଣ ଦରକାର

- iPhone କିମ୍ବା iPadର ସ୍କ୍ରିନରେ Cove ଖୋଲା ଥିବା ଦରକାର। ଫଟୋ ବାଛିବା ପାଇଁ ଏକ ୱିଣ୍ଡୋ ଖୋଲେ।
- ସିଷ୍ଟମର ଫଟୋ ଚୟନ ୱିଣ୍ଡୋ କେବଳ ଆପଣ ବାଛିଥିବା ଫଟୋଟି ଦିଏ, ତେଣୁ ଅନୁମତି ଦରକାର ନାହିଁ। ଡିଭାଇସରେ ହିଁ ଲେଖା ପଢ଼ାଯାଏ, ତେଣୁ ନେଟୱର୍କ ମଧ୍ୟ ଦରକାର ନାହିଁ।

<a id="in-python"></a>

## Python ସ୍କ୍ରିପ୍ଟ

`Scripts/photo_text.py` ନାମରେ ସେଭ୍ କରନ୍ତୁ।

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

- `pick_single` ଫଟୋଟିକୁ `~/Cove SDK/Photos`ରେ କପି କରେ ଏବଂ `{path, type, width, height, ...}` ଫେରାଏ। ଚୟନ ବାତିଲ କଲେ `None` ମିଳେ।
- `scan.text` ରୁ `{text, lines}` ମିଳେ। ପ୍ରତି ଧାଡ଼ିରେ `text`, `confidence` (0 ରୁ 1) ଏବଂ `box` ଥାଏ। ଶେଷଟି ଫଟୋର ଉପର ବାମ କୋଣରୁ ଧାଡ଼ିର ସ୍ଥାନକୁ ଭଗ୍ନାଂଶରେ ଦର୍ଶାଏ।
- ଫଟୋ ପ୍ରାୟତଃ HEIC ଫର୍ମାଟରେ ଥାଏ। `scan.text` HEIC, JPEG ଓ PNG ପଢ଼ିପାରେ।

<a id="in-node"></a>

## Node ସ୍କ୍ରିପ୍ଟ

`Scripts/photo-text.mjs` ନାମରେ ସେଭ୍ କରନ୍ତୁ।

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

## ସ୍କ୍ରିପ୍ଟ ଚଲାନ୍ତୁ

ସ୍କ୍ରିପ୍ଟ ଏଡିଟରରେ Run ଟ୍ୟାପ୍ କରନ୍ତୁ କିମ୍ବା ଟର୍ମିନାଲରେ ଏହି କମାଣ୍ଡ ଲେଖନ୍ତୁ।

```sh
python3 Scripts/photo_text.py
```

Cove ଫୋଲ୍ଡରରେ ପୂର୍ବରୁ ଥିବା ଫଟୋକୁ ମଧ୍ୟ ଟର୍ମିନାଲରୁ ପଢ଼ିପାରିବେ।

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

ପୂରା ପାଥ୍ ଦିଅନ୍ତୁ କିମ୍ବା Cove ଫୋଲ୍ଡର ସାପେକ୍ଷ ପାଥ୍ ଦିଅନ୍ତୁ। Files ଆପ୍‌ରେ ଏହି ଫୋଲ୍ଡର On My iPhone › Cove ରେ ମିଳିବ।

## ଭଲ ଫଳ ପାଇଁ

- ଭାଷା ଜାଣିଥିଲେ ପସନ୍ଦ କ୍ରମରେ ଦିଅନ୍ତୁ, ଯେପରି `languages=["en-US", "zh-Hans"]`। ସାଧାରଣତଃ ଭାଷା ଆପେ ଚିହ୍ନଟ ହୁଏ।
- ବଡ଼ ଓ ସ୍ପଷ୍ଟ ଅକ୍ଷର ପାଇଁ `level="fast"` ଶୀଘ୍ର କାମ କରେ। ଛୋଟ ଅକ୍ଷର ପାଇଁ ଡିଫଲ୍ଟ `accurate` ଭଲ।
- ମଡେଲ୍ ଯେଉଁ ଧାଡ଼ିଗୁଡ଼ିକ ବିଷୟରେ ନିଶ୍ଚିତ, କେବଳ ସେଗୁଡ଼ିକୁ ରଖନ୍ତୁ। `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`

## ଫଟୋ ପାଇବାର ଅନ୍ୟ ଉପାୟ

- ଏକାଥରେ ଅନେକ ଫଟୋ ପାଇଁ `cove.media.photo_picker.pick(limit=0)` ଏକ ତାଲିକା ଫେରାଏ (0 ମାନେ ସଂଖ୍ୟାର ସୀମା ନାହିଁ)।
- ନୂଆ ଫଟୋ ଉଠାଇବାକୁ `cove.media.camera.take_photo()` ବ୍ୟବହାର କରନ୍ତୁ। ଏହା ପ୍ରଥମ ଥର କ୍ୟାମେରା ଅନୁମତି ମାଗେ।
- ଦଲିଲ ସ୍କାନ୍ କରିବାକୁ `cove.media.scan.document()` ସିଷ୍ଟମର ସ୍କାନର୍ ଖୋଲେ, ପ୍ରତି ପୃଷ୍ଠାକୁ ସିଧା କରେ ଏବଂ ପୃଷ୍ଠାର ଛବିଗୁଡ଼ିକର ପାଥ୍ କ୍ରମ ଅନୁସାରେ ଫେରାଏ। ପ୍ରତିଟି ପାଥ୍ `scan.text`କୁ ଦିଅନ୍ତୁ।
- ସବୁଠୁ ନୂଆ ସ୍କ୍ରିନସଟ୍ ପାଇଁ `cove.media.photo_library.get_latest(limit=1)` ବ୍ୟବହାର କରନ୍ତୁ। ଚୟନ ୱିଣ୍ଡୋ ଖୋଲିବା ବିନା ଏହା ସଦ୍ୟତମ ଫଟୋ ଓ ସ୍କ୍ରିନସଟ୍ ଫେରାଏ। ପୂରା ଫଟୋ ଲାଇବ୍ରେରିର ଆକ୍ସେସ୍ ଦରକାର, ତେଣୁ ପ୍ରଥମ ଥର ସିଷ୍ଟମ ଅନୁମତି ମାଗେ।
- ଫଟୋରୁ QR କୋଡ୍ ଓ ବାରକୋଡ୍ ପଢ଼ିବା ପାଇଁ `cove.media.scan.barcode_in_image(path=...)` ବ୍ୟବହାର କରନ୍ତୁ।

## କ’ଣ ଭୁଲ ହୋଇପାରେ

- `needs-foreground` ଦେଖାଇଲେ Coveକୁ ସ୍କ୍ରିନରେ ଖୋଲନ୍ତୁ, ଯାହାଦ୍ୱାରା ଚୟନ ୱିଣ୍ଡୋ ଖୋଲିପାରିବ। ବ୍ୟାକଗ୍ରାଉଣ୍ଡରେ ଚାଲୁଥିବା ଶର୍ଟକଟରୁ ଏକ ଫାଇଲ୍ ଦେଇ କେବଳ `scan.text` କଲ୍ କରନ୍ତୁ। ଏଥିପାଇଁ ୱିଣ୍ଡୋ ଦରକାର ନାହିଁ।
- `invalid-input` ମାନେ ଦିଆଯାଇଥିବା ପାଥ୍‌ରେ ଫାଇଲ୍ ନାହିଁ। ପୂରା ପାଥ୍ କିମ୍ବା Cove ଫୋଲ୍ଡର ସାପେକ୍ଷ ପାଥ୍ ଦିଅନ୍ତୁ।
- `permission-denied` କେବଳ କ୍ୟାମେରା, ଦଲିଲ ସ୍କାନର୍ କିମ୍ବା `photo_library.get_latest`ର ଆକ୍ସେସ୍ ବନ୍ଦ ଥିଲେ ଆସେ। Settings › Apps › Coveରେ ଆକ୍ସେସ୍ ଚାଲୁ କରନ୍ତୁ।

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## ପରବର୍ତ୍ତୀ ପଦକ୍ଷେପ

- ସିଧା ଚଲାଇବା ପାଇଁ Coveର ଉଦାହରଣଗୁଡ଼ିକ ଭିତରେ `cove-sdk` ଫୋଲ୍ଡରର `photo_text.py` ଦେଖନ୍ତୁ। ସେହି ଫୋଲ୍ଡରର `camera_and_photos.py` ଏକ ଫଟୋ ଉଠାଏ, Photosରେ ଏକ ଛବି ସେଭ୍ କରେ ଏବଂ ସଦ୍ୟତମ ସ୍କ୍ରିନସଟ୍ ଖୋଜେ।
- ଲେଖାର ସାରାଂଶ ବା ଅନୁବାଦ ପାଇଁ [କ୍ଲିପବୋର୍ଡର ଲେଖାର ସାରାଂଶ](summarize-clipboard.md) ଓ [ai.translate.translate](../reference/ai.md#ai.translate.translate) ଦେଖନ୍ତୁ।
- ଫଳାଫଳକୁ ରିମାଇଣ୍ଡର୍ ଭାବେ ସେଭ୍ କରିବା ପାଇଁ [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder) ଦେଖନ୍ତୁ।
- ସମସ୍ତ ସ୍କାନ୍ ମେଥଡ୍ ପାଇଁ [ମିଡିଆ ସନ୍ଦର୍ଭ](../reference/media.md#media.scan.text) ଦେଖନ୍ତୁ।

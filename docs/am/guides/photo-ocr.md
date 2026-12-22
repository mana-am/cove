# ከፎቶ ጽሑፍ ይቅዱ

`media.photoPicker.pickSingle` ፎቶ እንዲመርጡ ያስችልዎታል፣ `media.scan.text` ደግሞ በፎቶው ውስጥ ያለውን ጽሑፍ በመሣሪያው ላይ ያነባል። በዚህ መንገድ አሥር መስመር ያለው ስክሪፕት የገጽ፣ የምልክት ሰሌዳ ወይም የደረሰኝ ፎቶን ወደሚቀዳ ጽሑፍ ይቀይራል።

## የሚሠሩት

ስክሪፕቱን ያስኪዱና ፎቶ ይምረጡ። ጽሑፉ ይታያል፣ ወደ ቅንጥብ ሰሌዳም ይቀዳል።

## የሚያስፈልግዎት

- በiPhone ወይም iPad ማያ ላይ የተከፈተ Cove። ፎቶ መምረጫው በመስኮት ይታያል።
- የሥርዓቱ ፎቶ መምረጫ የሚያጋራው የመረጡትን ፎቶ ብቻ ስለሆነ ፈቃድ አያስፈልግም። ጽሑፉ የሚነበበው በመሣሪያው ላይ ስለሆነ ኔትወርክም አያስፈልግም።

<a id="in-python"></a>

## ስክሪፕቱ በPython

በ`Scripts/photo_text.py` ስም ያስቀምጡት።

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

- `pick_single` ፎቶውን ወደ `~/Cove SDK/Photos` ይቀዳና `{path, type, width, height, ...}` ይመልሳል። ሲሰርዙ `None` ይመልሳል።
- `scan.text` የሚመልሰው `{text, lines}` ነው። እያንዳንዱ መስመር `text`፣ `confidence` (ከ0 እስከ 1) እና `box` አለው። የመጨረሻው ከምስሉ ላይኛው ግራ ጥግ አንጻር በክፍልፋይ የተገለጸ ቦታው ነው።
- ፎቶዎች ብዙውን ጊዜ HEIC ናቸው። `scan.text` HEIC፣ JPEG እና PNG ያነባል።

<a id="in-node"></a>

## ስክሪፕቱ በNode

በ`Scripts/photo-text.mjs` ስም ያስቀምጡት።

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

## ስክሪፕቱን ያስኪዱ

በስክሪፕቱ አርታዒ ውስጥ Run ን ይንኩ ወይም በተርሚናሉ ውስጥ ይህን ይጻፉ፦

```sh
python3 Scripts/photo_text.py
```

በCove አቃፊ ውስጥ ያለ ምስልም ከተርሚናሉ ሊነበብ ይችላል፦

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

የፋይል መንገዱ ሙሉ መንገድ ወይም ከCove አቃፊ (በFiles መተግበሪያው ውስጥ On My iPhone › Cove) አንጻር የተጻፈ መንገድ ነው።

## የተሻለ ውጤት

- ቋንቋዎቹን ካወቁ በቅድሚያ ቅደም ተከተላቸው ይጥቀሱ፦ `languages=["en-US", "zh-Hans"]`። ካልጠቀሱ በራስ-ሰር ይለያሉ።
- `level="fast"` ትልቅና ግልጽ ጽሑፍን ፈጥኖ ያነባል። ለደቃቅ ጽሑፍ ነባሪው `accurate` ይሻላል።
- ሞዴሉ በበቂ እርግጠኝነት ያነበባቸውን መስመሮች ብቻ ያስቀሩ፦ `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`።

## ምስሉን የማግኛ ሌሎች መንገዶች

- ብዙ ፎቶዎችን በአንድ ጊዜ ይምረጡ። `cove.media.photo_picker.pick(limit=0)` ዝርዝር ይመልሳል (0 ማለት ገደብ የለም)።
- አዲስ ፎቶ ያንሱ። `cove.media.camera.take_photo()` በመጀመሪያ ጊዜ የካሜራ ፈቃድ ይጠይቃል።
- ሰነድ ይቃኙ። `cove.media.scan.document()` የሥርዓቱን ሰነድ መቃኛ ይከፍታል፣ ገጾቹን ያቃናል፣ የገጽ ምስሎቹን መንገዶችም በቅደም ተከተል ይመልሳል። እያንዳንዱን ለ`scan.text` ያስተላልፉ።
- የቅርብ ጊዜውን የማያ ገጽ ቅጽበታዊ ምስል ያግኙ። `cove.media.photo_library.get_latest(limit=1)` መምረጫ ሳይከፍት የቅርብ ጊዜ ፎቶዎችንና የማያ ገጽ ምስሎችን ይመልሳል። ሙሉ የፎቶ ስብስቡን ማየት ስለሚያስፈልገው ሥርዓቱ በመጀመሪያ ጊዜ ፈቃድ ይጠይቃል።
- QR ኮዶችንና ባርኮዶችን ያንብቡ። `cove.media.scan.barcode_in_image(path=...)` ከምስል ያነባቸዋል።

## ሊያጋጥሙ የሚችሉ ችግሮች

- `needs-foreground`፦ መምረጫው Cove በማያ ላይ ክፍት እንዲሆን ይፈልጋል። ከበስተጀርባ ከሚሠራ አቋራጭ ፋይል ያስተላልፉና መስኮት የማያስፈልገውን `scan.text` ብቻ ይጥሩ።
- `invalid-input`፦ መንገዱ ወደ ፋይል አያመለክትም። ሙሉ መንገድ ወይም ከCove አቃፊ አንጻር የተጻፈ መንገድ ይጠቀሙ።
- `permission-denied`፦ የካሜራ፣ የሰነድ መቃኛ ወይም የ`photo_library.get_latest` መዳረሻ ሲጠፋ ብቻ ይታያል። በSettings › Apps › Cove ያብሩት።

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## ቀጣይ እርምጃዎች

- ለማስኬድ ዝግጁ የሆነውን `photo_text.py` በCove ምሳሌዎች ውስጥ ባለው `cove-sdk` አቃፊ ያገኙታል። እዚያ ያለው `camera_and_photos.py` ፎቶ ያነሳል፣ ምስል በPhotos ያስቀምጣል፣ የቅርብ ጊዜውን የማያ ገጽ ምስልም ያገኛል።
- ጽሑፉን ለማጠቃለል ወይም ለመተርጎም [የቅንጥብ ሰሌዳውን ይዘት ማጠቃለል](summarize-clipboard.md) እና [ai.translate.translate](../reference/ai.md#ai.translate.translate) ይመልከቱ።
- ውጤቱን እንደ ማስታወሻ ለማስቀመጥ [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder) ይመልከቱ።
- ሁሉንም የመቃኛ ዘዴዎች በ[ሚዲያ ማጣቀሻው](../reference/media.md#media.scan.text) ያገኛሉ።

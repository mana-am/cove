# ඡායාරූපයක පෙළ පිටපත් කිරීම

`media.photoPicker.pickSingle` මඟින් ඡායාරූපයක් තෝරන්න. `media.scan.text` එහි පෙළ උපාංගයේම කියවයි. මේ අනුව පිටුවක, පුවරුවක හෝ රිසිට්පතක ඡායාරූපයක් පිටපත් කළ හැකි පෙළක් බවට හරවන්න ස්ක්‍රිප්ට් පේළි දහයක් ඇති.

## ඔබ හදන දේ

ස්ක්‍රිප්ට් එක ධාවනය කර ඡායාරූපයක් තෝරන්න. එහි පෙළ ප්‍රතිදානයේ පෙන්වා ක්ලිප්බෝඩ් එකට පිටපත් කරයි.

## අවශ්‍ය දේ

- iPhone හෝ iPad එකක Cove තිරය මත විවෘත කර තබන්න (ඡායාරූප තේරීමේ කවුළුවක් විවෘත වේ).
- පද්ධතියෙන් අවසර ඉල්ලන්න අවශ්‍ය නැහැ. පද්ධතියේ ඡායාරූප තේරීමේ කවුළුව බෙදා දෙන්නේ ඔබ තෝරන ඡායාරූපය පමණයි. පෙළ උපාංගයේම කියවන නිසා ජාල සම්බන්ධතාවක් අවශ්‍ය නැහැ.

<a id="in-python"></a>

## Python ස්ක්‍රිප්ට් එක

`Scripts/photo_text.py` නමින් සුරකින්න.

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

- `pick_single` ඡායාරූපය `~/Cove SDK/Photos` වෙත පිටපත් කර `{path, type, width, height, ...}` ලබා දෙයි. අවලංගු කළ විට `None` ලැබේ.
- `scan.text` මඟින් `{text, lines}` ලැබේ. සෑම පේළියකම `text`, `confidence` (0 සිට 1 දක්වා) සහ `box` ඇත. `box` මඟින් රූපයේ ඉහළ වම් කෙළවරට සාපේක්ෂව පේළියේ පිහිටීම භාග ලෙස දක්වයි.
- ඡායාරූප බොහෝ විට HEIC ආකෘතියෙන් තිබේ. `scan.text` හට HEIC, JPEG සහ PNG කියවිය හැක.

<a id="in-node"></a>

## Node ස්ක්‍රිප්ට් එක

`Scripts/photo-text.mjs` නමින් සුරකින්න.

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

## ධාවනය කරන්න

ස්ක්‍රිප්ට් එක විවෘත කර ඇති සංස්කාරකයේ Run තට්ටු කරන්න, නැත්නම් ටර්මිනලයේ මෙය ටයිප් කරන්න.

```sh
python3 Scripts/photo_text.py
```

Cove ෆෝල්ඩරයේ දැනටමත් ඇති රූපයක් ටර්මිනලයෙන් කියවන්නත් පුළුවන්.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

සම්පූර්ණ ගොනු මාර්ගයක් හෝ Cove ෆෝල්ඩරයට සාපේක්ෂ මාර්ගයක් දෙන්න (Files යෙදුමේ On My iPhone › Cove).

## වඩා හොඳ ප්‍රතිඵල

- භාෂා දන්නවා නම් වැඩිම කැමැත්ත ඇති භාෂාව මුලින් දක්වන්න. උදාහරණයක් ලෙස `languages=["en-US", "zh-Hans"]`. පෙරනිමියෙන් භාෂා ස්වයංක්‍රීයව හඳුනා ගනී.
- විශාල, පැහැදිලි අකුරු සඳහා `level="fast"` වේගවත්. කුඩා මුද්‍රිත අකුරු සඳහා පෙරනිමි `accurate` වඩා සුදුසුයි.
- ආකෘතිය වැඩි විශ්වාසයකින් හඳුනාගත් පේළි පමණක් තබා ගන්න. `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## රූපය ලබාගත හැකි වෙනත් ක්‍රම

- එකවර ඡායාරූප කිහිපයක් තෝරන්න. `cove.media.photo_picker.pick(limit=0)` ලැයිස්තුවක් ලබා දෙයි (0 නම් සීමාවක් නැහැ).
- අලුත් ඡායාරූපයක් ගන්න. `cove.media.camera.take_photo()` පළමු වරට කැමරාවට ප්‍රවේශය ඉල්ලයි.
- ලේඛනයක් ස්කෑන් කරන්න. `cove.media.scan.document()` පද්ධතියේ ලේඛන ස්කෑනරය විවෘත කර, පිටු කෙළින් කර, ඒවායේ රූප මාර්ග පිළිවෙළින් ලබා දෙයි. එක් එක් මාර්ගය `scan.text` වෙත දෙන්න.
- අලුත්ම තිර රුව ගන්න. `cove.media.photo_library.get_latest(limit=1)` තේරීමේ කවුළුවක් විවෘත නොකර අලුත්ම ඡායාරූප හා තිර රූ ලබා දෙයි. සම්පූර්ණ ඡායාරූප පුස්තකාලයට ප්‍රවේශය අවශ්‍ය නිසා පද්ධතිය පළමු වරට අවසර ඉල්ලයි.
- QR කේත සහ තීරු කේත කියවන්න. `cove.media.scan.barcode_in_image(path=...)` ඒවා රූපයකින් කියවයි.

## ඇති විය හැකි ගැටලු

- `needs-foreground` — තේරීමේ කවුළුව සඳහා Cove තිරය මත විවෘතව තිබිය යුතුයි. පසුබිමේ ධාවනය වන shortcut එකකින් ගොනුවක් සපයා `scan.text` පමණක් අමතන්න. එයට කවුළුවක් අවශ්‍ය නැහැ.
- `invalid-input` — මාර්ගය ගොනුවක් වෙත යොමු නොවේ. සම්පූර්ණ මාර්ගයක් හෝ Cove ෆෝල්ඩරයට සාපේක්ෂ මාර්ගයක් දෙන්න.
- `permission-denied` — කැමරාව, ලේඛන ස්කෑනරය හෝ `photo_library.get_latest` සඳහා ප්‍රවේශය අක්‍රිය කළ විට පමණක් මෙය ලැබේ. Settings › Apps › Cove වෙතින් එය සක්‍රිය කරන්න.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## ඊළඟ පියවර

- සූදානම් උදාහරණයක් ධාවනය කරන්න. Cove හි Examples යටතේ `cove-sdk` ෆෝල්ඩරයේ `photo_text.py` තිබේ. එහිම `camera_and_photos.py` ඡායාරූපයක් ගෙන, රූපයක් Photos වෙත සුරකිමින් අලුත්ම තිර රුව සොයා දෙයි.
- පෙළ සාරාංශ කරන්න හෝ පරිවර්තනය කරන්න. [ක්ලිප්බෝඩ් පෙළ සාරාංශ කිරීම](summarize-clipboard.md) සහ [ai.translate.translate](../reference/ai.md#ai.translate.translate) බලන්න.
- ප්‍රතිඵලය සිහිකැඳවීමක් ලෙස සුරකින්න. [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- සියලු ස්කෑන් ක්‍රම සඳහා [මාධ්‍ය යොමුව](../reference/media.md#media.scan.text) බලන්න.

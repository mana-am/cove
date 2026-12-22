# ഫോട്ടോയിലെ ടെക്സ്റ്റ് പകർത്താം

`media.photoPicker.pickSingle` ഉപയോഗിച്ച് ഫോട്ടോ തിരഞ്ഞെടുക്കാം. `media.scan.text` ഉപകരണത്തിൽത്തന്നെ അതിലെ ടെക്സ്റ്റ് വായിക്കും. പത്ത് വരിയുള്ള ഒരു സ്ക്രിപ്റ്റ് മതി, ഒരു പേജിന്റെയോ ബോർഡിന്റെയോ രസീതിന്റെയോ ചിത്രത്തിൽ നിന്ന് ടെക്സ്റ്റ് പകർത്താൻ.

## നിങ്ങൾ തയ്യാറാക്കുന്നത്

സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിച്ച് ഒരു ഫോട്ടോ തിരഞ്ഞെടുക്കുക. അതിലെ ടെക്സ്റ്റ് ഔട്ട്‌പുട്ടിൽ കാണും, ക്ലിപ്പ്ബോർഡിലേക്ക് പകർത്തുകയും ചെയ്യും.

## വേണ്ടത്

- iPhone-ലോ iPad-ലോ Cove സ്ക്രീനിൽ തുറന്നിരിക്കണം. ഫോട്ടോ തിരഞ്ഞെടുക്കാനുള്ള ജാലകം തുറക്കാനാണിത്.
- അനുമതികളൊന്നും വേണ്ട. സിസ്റ്റം നിങ്ങൾ തിരഞ്ഞെടുക്കുന്ന ഫോട്ടോ മാത്രം പങ്കിടും. ടെക്സ്റ്റ് ഉപകരണത്തിൽത്തന്നെ വായിക്കുന്നതിനാൽ നെറ്റ്‌വർക്കും വേണ്ട.

<a id="in-python"></a>

## Python സ്ക്രിപ്റ്റ്

`Scripts/photo_text.py` എന്ന പേരിൽ സേവ് ചെയ്യുക.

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

- `pick_single` ഫോട്ടോ `~/Cove SDK/Photos` എന്നതിലേക്ക് പകർത്തി `{path, type, width, height, ...}` നൽകും. റദ്ദാക്കിയാൽ `None` ലഭിക്കും.
- `scan.text` നൽകുന്നത് `{text, lines}` ആണ്. ഓരോ വരിയിലും `text`, `confidence` (0 മുതൽ 1 വരെ), `box` എന്നിവയുണ്ട്. ചിത്രത്തിന്റെ മുകളിൽ ഇടത് മൂലയിൽ നിന്നുള്ള സ്ഥാനം അനുപാതങ്ങളായാണ് `box` നൽകുന്നത്.
- ഫോട്ടോകൾ പലപ്പോഴും HEIC ഫോർമാറ്റിലാണ്. `scan.text` HEIC, JPEG, PNG എന്നിവ വായിക്കും.

<a id="in-node"></a>

## Node സ്ക്രിപ്റ്റ്

`Scripts/photo-text.mjs` എന്ന പേരിൽ സേവ് ചെയ്യുക.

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

## പ്രവർത്തിപ്പിക്കുക

സ്ക്രിപ്റ്റിന്റെ എഡിറ്ററിൽ Run ടാപ്പ് ചെയ്യുക, അല്ലെങ്കിൽ ടെർമിനലിൽ ഇങ്ങനെ ടൈപ്പ് ചെയ്യുക.

```sh
python3 Scripts/photo_text.py
```

Cove ഫോൾഡറിൽ നേരത്തേയുള്ള ചിത്രവും ടെർമിനലിൽ നിന്ന് ഉപയോഗിക്കാം.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

ഫയലിന്റെ പൂർണ്ണ പാതയോ Cove ഫോൾഡറിൽ നിന്നുള്ള പാതയോ നൽകാം (Files ആപ്പിൽ On My iPhone › Cove).

## മികച്ച ഫലത്തിന്

- ഭാഷകൾ അറിയാമെങ്കിൽ മുൻഗണനാക്രമത്തിൽ നൽകുക. ഉദാഹരണം `languages=["en-US", "zh-Hans"]`. നൽകിയില്ലെങ്കിൽ ഭാഷകൾ സ്വയം തിരിച്ചറിയും.
- വലുതും വ്യക്തവുമായ അക്ഷരങ്ങൾക്ക് `level="fast"` വേഗമാണ്. ചെറിയ അക്ഷരങ്ങൾക്ക് ഡിഫോൾട്ടായ `accurate` കൂടുതൽ അനുയോജ്യമാണ്.
- മോഡലിന് ഉറപ്പുള്ള വരികൾ മാത്രം എടുക്കാൻ `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]` ഉപയോഗിക്കുക.

## ചിത്രം ലഭിക്കാനുള്ള മറ്റു വഴികൾ

- ഒരുമിച്ച് ഒന്നിലധികം ഫോട്ടോകൾ തിരഞ്ഞെടുക്കാൻ `cove.media.photo_picker.pick(limit=0)` ഉപയോഗിക്കുക. ഫോട്ടോകളുടെ പട്ടിക ലഭിക്കും (0 നൽകിയാൽ പരിധിയില്ല).
- പുതിയ ഫോട്ടോ എടുക്കാൻ `cove.media.camera.take_photo()` ഉപയോഗിക്കുക. ആദ്യ തവണ ക്യാമറ ഉപയോഗിക്കാൻ അനുവാദം ചോദിക്കും.
- ഒരു രേഖ സ്കാൻ ചെയ്യാൻ `cove.media.scan.document()` ഉപയോഗിക്കുക. സിസ്റ്റത്തിന്റെ ഡോക്യുമെന്റ് സ്കാനർ തുറന്ന് ഓരോ പേജും നേരെയാക്കി ചിത്രങ്ങളുടെ പാതകൾ ക്രമത്തിൽ നൽകും. ഓരോ പാതയും `scan.text`-ന് നൽകുക.
- ഏറ്റവും പുതിയ സ്ക്രീൻഷോട്ട് കിട്ടാൻ `cove.media.photo_library.get_latest(limit=1)` ഉപയോഗിക്കുക. തിരഞ്ഞെടുക്കാനുള്ള ജാലകം തുറക്കാതെ ഏറ്റവും പുതിയ ഫോട്ടോകളും സ്ക്രീൻഷോട്ടുകളും ലഭിക്കും. ഫോട്ടോ ലൈബ്രറി മുഴുവൻ ആക്‌സസ് ചെയ്യേണ്ടതിനാൽ സിസ്റ്റം ആദ്യ തവണ അനുമതി ചോദിക്കും.
- ചിത്രത്തിലെ QR കോഡുകളും ബാർകോഡുകളും വായിക്കാൻ `cove.media.scan.barcode_in_image(path=...)` ഉപയോഗിക്കുക.

## ഉണ്ടാകാവുന്ന പ്രശ്നങ്ങൾ

- `needs-foreground` — ഫോട്ടോ തിരഞ്ഞെടുക്കാൻ Cove സ്ക്രീനിൽ തുറന്നിരിക്കണം. പശ്ചാത്തലത്തിൽ പ്രവർത്തിക്കുന്ന ഷോർട്ട്കട്ടിൽ നിന്ന് ഫയൽ നൽകി `scan.text` മാത്രം വിളിക്കുക. അതിന് ജാലകം വേണ്ട.
- `invalid-input` — നൽകിയ പാത ഒരു ഫയലിലേക്ക് ചൂണ്ടുന്നില്ല. പൂർണ്ണ പാതയോ Cove ഫോൾഡറിൽ നിന്നുള്ള പാതയോ നൽകുക.
- `permission-denied` — ക്യാമറ, ഡോക്യുമെന്റ് സ്കാനർ, `photo_library.get_latest` എന്നിവയുടെ ആക്‌സസ് ഓഫായിരിക്കുമ്പോൾ മാത്രം. Settings › Apps › Cove വഴി ആക്‌സസ് ഓണാക്കുക.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## അടുത്തതായി

- നേരിട്ട് പ്രവർത്തിപ്പിക്കാവുന്ന `photo_text.py` Cove-ന്റെ ഉദാഹരണങ്ങളിലെ `cove-sdk` ഫോൾഡറിലുണ്ട്. അതേ ഫോൾഡറിലെ `camera_and_photos.py` ഫോട്ടോ എടുക്കുകയും ചിത്രം Photos-ൽ സേവ് ചെയ്യുകയും ഏറ്റവും പുതിയ സ്ക്രീൻഷോട്ട് കണ്ടെത്തുകയും ചെയ്യും.
- ടെക്സ്റ്റ് ചുരുക്കാനോ വിവർത്തനം ചെയ്യാനോ [ക്ലിപ്പ്ബോർഡിലെ ടെക്സ്റ്റ് ചുരുക്കുക](summarize-clipboard.md), [ai.translate.translate](../reference/ai.md#ai.translate.translate) എന്നിവ കാണുക.
- ഫലം ഒരു ഓർമ്മപ്പെടുത്തലായി സേവ് ചെയ്യാൻ [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder) ഉപയോഗിക്കുക.
- എല്ലാ സ്കാനിങ് മെത്തേഡുകൾക്കും [മീഡിയ റഫറൻസ്](../reference/media.md#media.scan.text) കാണുക.

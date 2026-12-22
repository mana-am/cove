# ចម្លងអក្សរពីរូបថត

`media.photoPicker.pickSingle` ឱ្យអ្នកជ្រើសរូបថត ហើយ `media.scan.text` អានអក្សរក្នុងរូបដោយផ្ទាល់លើឧបករណ៍។ ស្គ្រីបប្រហែលដប់បន្ទាត់អាចបម្លែងរូបថតទំព័រ ផ្លាកសញ្ញា ឬបង្កាន់ដៃទៅជាអត្ថបទដែលអ្នកអាចចម្លងបាន។

## អ្វីដែលអ្នកនឹងបង្កើត

ដំណើរការស្គ្រីប រួចជ្រើសរូបថត។ ស្គ្រីបបង្ហាញអត្ថបទ និងចម្លងវាទៅក្តារតម្បៀតខ្ទាស់។

## អ្វីដែលអ្នកត្រូវការ

- បើក Cove លើអេក្រង់ iPhone ឬ iPad ព្រោះផ្ទាំងជ្រើសរូបថតត្រូវការបង្អួច។
- មិនចាំបាច់ផ្តល់សិទ្ធិទេ។ ផ្ទាំងជ្រើសរូបថតរបស់ប្រព័ន្ធចែករំលែកតែរូបដែលអ្នកជ្រើស។ ការអានអក្សរធ្វើឡើងផ្ទាល់លើឧបករណ៍ ដោយមិនចាំបាច់ភ្ជាប់អ៊ីនធឺណិត។

<a id="in-python"></a>

## ស្គ្រីបក្នុង Python

រក្សាទុកជា `Scripts/photo_text.py`។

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

- `pick_single` ចម្លងរូបថតទៅ `~/Cove SDK/Photos` ហើយបញ្ជូន `{path, type, width, height, ...}` មកវិញ។ ពេលអ្នកបោះបង់ វាបញ្ជូន `None`។
- `scan.text` បញ្ជូន `{text, lines}` មកវិញ។ បន្ទាត់នីមួយៗមាន `text`, `confidence` (ពី 0 ដល់ 1) និង `box` ដែលកំណត់ទីតាំងក្នុងរូបជាសមាមាត្រគិតពីជ្រុងខាងឆ្វេងផ្នែកខាងលើ។
- រូបថតច្រើនប្រើទ្រង់ទ្រាយ HEIC។ `scan.text` អាចអាន HEIC, JPEG និង PNG។

<a id="in-node"></a>

## ស្គ្រីបក្នុង Node

រក្សាទុកជា `Scripts/photo-text.mjs`។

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

## ដំណើរការស្គ្រីប

ចុច Run ក្នុងកម្មវិធីកែស្គ្រីប ឬវាយក្នុងស្ថានីយ៖

```sh
python3 Scripts/photo_text.py
```

បើរូបភាពមានស្រាប់ក្នុងថតរបស់ Cove អ្នកក៏អាចអានវាពីស្ថានីយបានដែរ៖

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

ប្រើផ្លូវពេញ ឬផ្លូវធៀបនឹងថតរបស់ Cove (លើ iPhone របស់ខ្ញុំ › Cove ក្នុងកម្មវិធីឯកសារ)។

## ធ្វើឱ្យលទ្ធផលកាន់តែល្អ

- បើស្គាល់ភាសា សូមបញ្ជាក់តាមលំដាប់អាទិភាព ដូចជា `languages=["en-US", "zh-Hans"]`។ តាមលំនាំដើម វារកភាសាដោយស្វ័យប្រវត្តិ។
- `level="fast"` អានអក្សរធំច្បាស់បានលឿនជាង។ លំនាំដើម `accurate` អានអក្សរតូចបានល្អជាង។
- រក្សាទុកតែបន្ទាត់ដែលម៉ូដែលមានទំនុកចិត្ត ដោយប្រើ `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`។

## វិធីផ្សេងទៀតដើម្បីយករូបភាព

- ជ្រើសរូបថតច្រើនក្នុងពេលតែមួយ។ `cove.media.photo_picker.pick(limit=0)` បញ្ជូនបញ្ជីមកវិញ (0 មានន័យថាគ្មានកំណត់)។
- ថតរូបថ្មី។ `cove.media.camera.take_photo()` សុំសិទ្ធិប្រើកាមេរ៉ានៅលើកដំបូង។
- ស្កេនឯកសារ។ `cove.media.scan.document()` បើកមុខងារស្កេនឯកសាររបស់ប្រព័ន្ធ តម្រង់ទំព័រនីមួយៗ និងបញ្ជូនផ្លូវរូបភាពទំព័រតាមលំដាប់។ ផ្តល់ផ្លូវនីមួយៗទៅ `scan.text`។
- យករូបថតអេក្រង់ថ្មីបំផុត។ `cove.media.photo_library.get_latest(limit=1)` យករូបថត និងរូបថតអេក្រង់ថ្មីបំផុតដោយមិនបើកផ្ទាំងជ្រើស។ វាត្រូវការសិទ្ធិចូលបណ្ណាល័យរូបថតទាំងមូល ដូច្នេះប្រព័ន្ធនឹងសួរនៅលើកដំបូង។
- អានកូដ QR និងបារកូដ។ `cove.media.scan.barcode_in_image(path=...)` អានកូដទាំងនេះពីរូបភាព។

## បញ្ហាដែលអាចកើតឡើង

- `needs-foreground`៖ ផ្ទាំងជ្រើសត្រូវការ Cove បើកលើអេក្រង់។ ពីផ្លូវកាត់ដែលដំណើរការក្នុងផ្ទៃខាងក្រោយ សូមផ្តល់ឯកសារ ហើយហៅតែ `scan.text` ដែលអាចដំណើរការដោយគ្មានបង្អួច។
- `invalid-input`៖ ផ្លូវមិនចង្អុលទៅឯកសារ។ ប្រើផ្លូវពេញ ឬផ្លូវធៀបនឹងថត Cove។
- `permission-denied`៖ កើតឡើងពេលសិទ្ធិប្រើកាមេរ៉ា ស្កេនឯកសារ ឬប្រើ `photo_library.get_latest` ត្រូវបានបិទ។ បើកសិទ្ធិនៅ ការកំណត់ › កម្មវិធី › Cove។

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## ជំហានបន្ទាប់

- ស្គ្រីបដែលអាចដំណើរការភ្លាមគឺ `photo_text.py` ក្នុងថត `cove-sdk` នៃឧទាហរណ៍របស់ Cove។ ក្នុងថតនោះក៏មាន `camera_and_photos.py` ដែលថតរូប រក្សាទុករូបក្នុងកម្មវិធីរូបថត និងរករូបថតអេក្រង់ថ្មីបំផុត។
- សង្ខេប ឬបកប្រែអត្ថបទ។ [សង្ខេបអត្ថបទក្នុងក្តារតម្បៀតខ្ទាស់](summarize-clipboard.md) និង [ai.translate.translate](../reference/ai.md#ai.translate.translate)។
- រក្សាទុកលទ្ធផលជាការរំលឹក។ [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder)
- មើលគ្រប់មេតូដសម្រាប់ស្កេន។ [ឯកសារយោង media](../reference/media.md#media.scan.text)

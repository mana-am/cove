# تصویر کا متن کاپی کریں

`media.photoPicker.pickSingle` سے تصویر چنیں اور `media.scan.text` سے اسی ڈیوائس پر اس کا متن پڑھیں۔ دس سطروں کا اسکرپٹ کسی صفحے، سائن بورڈ یا رسید کی تصویر کو ایسے متن میں بدل دیتا ہے جسے آپ کاپی کر سکتے ہیں۔

## آپ کیا بنائیں گے

اسکرپٹ چلائیں اور تصویر چنیں۔ اس کا متن اسکرین پر دکھے گا اور کلپ بورڈ میں کاپی ہو جائے گا۔

## آپ کو کیا چاہیے

- iPhone یا iPad پر Cove اسکرین پر کھلا ہو، کیونکہ تصویر چننے کے لیے ایک ونڈو کھلتی ہے۔
- اجازت درکار نہیں۔ سسٹم صرف آپ کی چنی ہوئی تصویر شیئر کرتا ہے۔ نیٹ ورک بھی درکار نہیں، کیونکہ متن ڈیوائس پر ہی پڑھا جاتا ہے۔

<a id="in-python"></a>

## Python میں اسکرپٹ

اسے `Scripts/photo_text.py` کے نام سے محفوظ کریں۔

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

- `pick_single` تصویر کو `~/Cove SDK/Photos` میں کاپی کرتا ہے اور `{path, type, width, height, ...}` لوٹاتا ہے۔ منسوخ کرنے پر `None` ملتا ہے۔
- `scan.text` سے `{text, lines}` ملتا ہے۔ ہر سطر میں `text`، `confidence` (0 سے 1) اور `box` ہوتا ہے۔ `box` تصویر کے اوپری بائیں کونے سے سطر کی جگہ کو کسری قدروں میں بتاتا ہے۔
- تصاویر اکثر HEIC میں ہوتی ہیں۔ `scan.text`، HEIC، JPEG اور PNG تینوں پڑھتا ہے۔

<a id="in-node"></a>

## Node میں اسکرپٹ

اسے `Scripts/photo-text.mjs` کے نام سے محفوظ کریں۔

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

## اسکرپٹ چلائیں

اسکرپٹ کے ایڈیٹر میں Run پر ٹیپ کریں یا ٹرمینل میں یہ لکھیں۔

```sh
python3 Scripts/photo_text.py
```

اگر تصویر پہلے ہی Cove کے فولڈر میں ہے تو ٹرمینل سے یہ کمانڈ چلائیں۔

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

مکمل پاتھ دیں یا Cove کے فولڈر کے لحاظ سے پاتھ دیں (Files ایپ میں On My iPhone › Cove)۔

## بہتر نتائج

- اگر زبانیں معلوم ہوں تو انہیں ترجیحی ترتیب میں دیں، مثلاً `languages=["en-US", "zh-Hans"]`۔ عام طور پر زبانیں خود پہچانی جاتی ہیں۔
- بڑے، صاف متن کے لیے `level="fast"` تیز ہے۔ چھوٹی چھپائی کے لیے ڈیفالٹ `accurate` بہتر ہے۔
- صرف وہ سطریں رکھیں جن کے بارے میں ماڈل پُراعتماد ہے۔ `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`

## تصویر حاصل کرنے کے دوسرے طریقے

- ایک ساتھ کئی تصاویر چنیں۔ `cove.media.photo_picker.pick(limit=0)` فہرست لوٹاتا ہے (0 کا مطلب ہے کوئی حد نہیں)۔
- نئی تصویر لیں۔ `cove.media.camera.take_photo()` پہلی بار کیمرے کی اجازت مانگتا ہے۔
- دستاویز اسکین کریں۔ `cove.media.scan.document()` سسٹم کا دستاویز اسکینر کھولتا ہے، ہر صفحہ سیدھا کرتا ہے اور صفحوں کی تصاویر کے پاتھ ترتیب سے لوٹاتا ہے۔ ہر پاتھ `scan.text` کو دیں۔
- تازہ ترین اسکرین شاٹ حاصل کریں۔ `cove.media.photo_library.get_latest(limit=1)` چننے کی ونڈو کھولے بغیر تازہ ترین تصاویر اور اسکرین شاٹس لوٹاتا ہے۔ اسے پوری فوٹو لائبریری تک رسائی چاہیے، اس لیے سسٹم پہلی بار اجازت مانگتا ہے۔
- QR کوڈ اور بارکوڈ پڑھیں۔ `cove.media.scan.barcode_in_image(path=...)` انہیں تصویر سے پڑھتا ہے۔

## ممکنہ مسائل

- `needs-foreground`: تصویر چننے کے لیے Cove اسکرین پر کھلا ہونا چاہیے۔ پس منظر میں چلنے والے شارٹ کٹ سے فائل دیں اور صرف `scan.text` کو کال کریں۔ اسے ونڈو کی ضرورت نہیں۔
- `invalid-input`: پاتھ کسی فائل کا نہیں ہے۔ مکمل پاتھ دیں یا Cove کے فولڈر کے لحاظ سے پاتھ دیں۔
- `permission-denied`: یہ صرف کیمرے، دستاویز اسکینر یا `photo_library.get_latest` کے لیے آتا ہے جب رسائی بند ہو۔ Settings › Apps › Cove میں اسے آن کریں۔

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## اگلے قدم

- چلانے کے لیے تیار اسکرپٹ Cove کی مثالوں کے `cove-sdk` فولڈر میں `photo_text.py` کے نام سے موجود ہے۔ وہیں موجود `camera_and_photos.py` تصویر لیتا ہے، اسے Photos میں محفوظ کرتا ہے اور تازہ ترین اسکرین شاٹ ڈھونڈتا ہے۔
- متن کا خلاصہ یا ترجمہ کریں۔ [کلپ بورڈ کا خلاصہ بنائیں](summarize-clipboard.md) اور [ai.translate.translate](../reference/ai.md#ai.translate.translate) دیکھیں۔
- نتیجہ یاددہانی کے طور پر محفوظ کریں۔ [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder) دیکھیں۔
- اسکین کرنے کے تمام طریقوں کے لیے [میڈیا ریفرنس](../reference/media.md#media.scan.text) دیکھیں۔

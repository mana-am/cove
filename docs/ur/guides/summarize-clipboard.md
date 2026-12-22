# ڈیوائس کے ماڈل سے کلپ بورڈ کا خلاصہ بنائیں

`ai.local.generate` ڈیوائس پر موجود Apple کے ماڈل سے ہدایت کا جواب لیتا ہے۔ اس طرح اسکرپٹ آپ کا کاپی کیا ہوا متن پڑھ کر اس کا خلاصہ بنا سکتی ہے اور اسے واپس کلپ بورڈ میں رکھ سکتی ہے۔ سارا کام ڈیوائس پر آف لائن ہوتا ہے۔

## آپ کیا بنائیں گے

کوئی مضمون یا لمبا پیغام کاپی کر کے اسکرپٹ چلائیں۔ ایک الرٹ تین جملوں کا خلاصہ دکھائے گا۔ Copy پر ٹیپ کریں تو کلپ بورڈ میں پرانے متن کی جگہ خلاصہ آ جائے گا۔

## آپ کو کیا چاہیے

- iOS یا iPadOS 26 یا بعد کا ورژن، Apple Intelligence کو سپورٹ کرنے والی ڈیوائس اور Settings میں Apple Intelligence آن ہو۔
- Cove اسکرین پر کھلا ہو۔ کلپ بورڈ پڑھنے اور الرٹ دکھانے، دونوں کے لیے یہ ضروری ہے۔
- نیٹ ورک یا API کلید کی ضرورت نہیں۔ تمام مواد ڈیوائس پر رہتا ہے۔

ماڈل چھوٹا ہے۔ یہ خلاصہ بنانے، متن نئے انداز میں لکھنے اور اس سے تفصیلات نکالنے میں اچھا ہے۔ ایسے حقائق کے لیے اس کی صلاحیت محدود ہے جو دیے گئے متن میں موجود نہ ہوں۔

## ماڈل کی دستیابی دیکھیں

```python
import cove

print(cove.ai.local.get_status())
```

ماڈل قابل استعمال ہو تو `available` کی ویلیو true ہوتی ہے۔ ورنہ `reason` میں وجہ ملتی ہے، جیسے `os` (سسٹم کا ورژن 26 سے پرانا ہے) یا `device`۔ `detail` مزید تفصیل دیتا ہے، جیسے `appleIntelligenceNotEnabled` یا `modelNotReady` (ڈاؤن لوڈ ابھی جاری ہے)۔ `message` میں ایک جملہ ملتا ہے جسے آپ دکھا سکتے ہیں۔

<a id="in-python"></a>

## Python میں اسکرپٹ

اسے `Scripts/summarize.py` کے نام سے محفوظ کریں۔

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()` اور `cove.copy()` بالترتیب `cove.data.clipboard.read()` اور `cove.data.clipboard.write()` کے مختصر نام ہیں۔
- `ui.alert` دبائے گئے بٹن کا انڈیکس دیتا ہے۔ یہاں 0 سے مراد Copy ہے۔ کوئی بٹن منتخب کیے بغیر الرٹ بند کریں تو `None` ملتا ہے۔
- متن کے صرف پہلے 12,000 حروف لیے جاتے ہیں۔ ماڈل ایک وقت میں محدود متن پڑھ سکتا ہے اور بہت لمبا متن دینے پر کال ناکام ہو جاتی ہے۔

<a id="in-node"></a>

## Node میں اسکرپٹ

اسے `Scripts/summarize.mjs` کے نام سے محفوظ کریں۔

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## اسکرپٹ چلائیں

کچھ متن کاپی کریں، Cove پر جائیں، پھر Run پر ٹیپ کریں یا ٹرمینل میں یہ لکھیں۔

```sh
python3 Scripts/summarize.py
```

سسٹم پوچھ سکتا ہے کہ کیا Cove کسی دوسری ایپ سے پیسٹ کر سکتا ہے۔ Allow Paste پر ٹیپ کریں۔

## طے شدہ ساخت والے جواب

`ai.local.generate_object` (Node میں `ai.local.generateObject`) سادہ متن کی جگہ JSON Schema کی طے کردہ ساخت میں ڈیٹا دیتا ہے، جیسے کسی پیغام میں درج کرنے والے کاموں کی فہرست۔

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

جواب ہمیشہ اسی ساخت میں ملتا ہے۔ ہر پراپرٹی کی `description` ماڈل کی رہنمائی کرتی ہے۔

## ممکنہ مسائل

- `capability-unavailable` کا مطلب ہے ماڈل یہاں استعمال نہیں ہو سکتا۔ وجہ `ai.local.getStatus()` بتاتا ہے۔
- `needs-foreground` اس لیے آتا ہے کہ کلپ بورڈ اور الرٹس کے لیے Cove اسکرین پر کھلا ہونا چاہیے۔ اس وجہ سے یہ اسکرپٹ ویجٹ بٹن یا بیک گراؤنڈ شارٹ کٹ سے نہیں چل سکتی۔ ایسے میں متن شارٹ کٹ کے ان پٹ میں دیں اور خلاصہ نوٹیفکیشن کے ذریعے بھیجیں۔
- `invalid-input` کا مطلب ہے کہ ہدایت اور جواب ماڈل کی حد سے زیادہ لمبے ہیں یا متن کسی ایسی زبان میں ہے جسے ماڈل سپورٹ نہیں کرتا۔ دستیاب زبانیں `status["languages"]` میں ملتی ہیں۔

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## اگلے مرحلے

- Cove کے Examples میں `cove-sdk` فولڈر سے تیار مثالیں چلائیں۔ `web_summary.mjs` ویب صفحے کا خلاصہ بناتی ہے یا ماڈل دستیاب نہ ہونے کی وجہ بتاتی ہے، اور `clipboard.mjs` کاپی کیے گئے متن کو صاف کرتی ہے۔
- [ai.translate.translate](../reference/ai.md#ai.translate.translate) سے خلاصے کا آف لائن ترجمہ کریں۔
- خلاصہ بلند آواز میں سننے کے لیے `cove.speak(text=summary)` استعمال کریں۔
- ویب صفحات کے خلاصے کے لیے [ویب صفحہ Markdown میں محفوظ کریں](save-web-page.md) دیکھیں۔

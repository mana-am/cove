# شروعات

آپ کا پہلا Cove SDK اسکرپٹ چند منٹ میں تیار ہو جاتا ہے: یہ ایک اطلاع بھیجتا ہے اور بلند آواز میں سلام کہتا ہے۔ آپ کو صرف Cove کی ضرورت ہے اور کچھ نہیں: `cove` ماڈیول (Cove کا وہ حصہ جس سے آپ کے اسکرپٹس بات کرتے ہیں) پہلے سے شامل ہے، اس لیے کچھ انسٹال کرنے کی ضرورت نہیں۔

## Python

Cove میں کھلے ہوئے کسی بھی فولڈر میں `hello.py` نامی فائل بنائیں:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

ایڈیٹر کے اوپری دائیں کونے میں ▶ (Run) دبائیں، یا Cove کے ٹرمینل میں `python3 hello.py` ٹائپ کریں۔ پہلی بار، iOS پوچھتا ہے کہ آیا Cove اطلاعات بھیج سکتا ہے: Allow پر ٹیپ کریں۔ پھر اطلاع ظاہر ہوتی ہے، اور آپ کا آلہ "Hello from Cove" بولتا ہے۔

Python میں ہر کال مکمل ہونے تک انتظار کرتی ہے اور نتیجہ واپس دیتی ہے۔ ناموں میں انڈرسکور استعمال ہوتے ہیں، اور ہر پیرامیٹر (وہ قدر جو آپ کال کو دیتے ہیں) نامزد ہوتا ہے: `title="..."`۔

### Cove Python اور Linux Python

Cove میں دو Python ماحول شامل ہیں، اور `cove` ماڈیول دونوں میں کام کرتا ہے:

- **Cove Python (`python3`, `pip`, ▶ Run بٹن، نوٹ بکس اور Shortcuts)**: Python 3.14 جو ایپ کے اندر مقامی طور پر چلتا ہے۔ یہ ملی سیکنڈز میں شروع ہوتا ہے، NumPy، pandas، Matplotlib، SciPy، scikit-learn، Pillow، Plotly، SymPy، `scene`، `audio`، `photos`، `coreml`، `pygame` اور `apple_fm_sdk` پہلے سے شامل ہونے کے ساتھ آف لائن کام کرتا ہے، اور آپ کو `pip install` کے ذریعے خالص Python پیکجز انسٹال کرنے دیتا ہے۔
- **Linux Python (`python3-linux`, `pip-linux`, یا `COVE_PYTHON_DISABLE=1`)**: Cove کے ٹرمینل ماحول کے اندر مکمل Linux Python۔ اسے تب استعمال کریں جب کسی پیکج کو مقامی C/Rust کمپائلیشن یا Linux سسٹم لائبریریوں کی ضرورت ہو، یا جب Cove کے فولڈرز سے باہر کی فائلوں پر کام کر رہے ہوں۔

## JavaScript اور TypeScript

`hello.mjs` نامی فائل بنائیں:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (Run) دبائیں، یا ٹرمینل میں `node hello.mjs` ٹائپ کریں۔ Node میں ہر کال ایک Promise لوٹاتی ہے: JavaScript کا یہ کہنے کا طریقہ کہ "جواب تھوڑی دیر بعد آئے گا"۔ اس کا انتظار کرنے کے لیے کال کے آگے `await` لکھیں۔ پیرامیٹرز ایک آبجیکٹ ہیں، `{ title: '...' }`۔ `.mjs` ایکسٹینشن آپ کو فائل کے اوپری حصے میں `await` استعمال کرنے دیتی ہے۔ `.js` فائل میں، `async` فنکشن کے اندر `const { notify } = require('cove')` استعمال کریں۔ TypeScript پسند کرتے ہیں؟ فائل کا نام `hello.ts` رکھیں: Cove اسے جوں کا توں چلاتا ہے، اور ایڈیٹر ہر میتھڈ کی اقسام جانتا ہے۔

## ٹرمینل

Cove کے ٹرمینل میں کوئی بھی پروگرام `cove call` کے ساتھ SDK استعمال کر سکتا ہے، اس لیے یہ Bash، PHP، Ruby اور Linux پروگراموں سے بھی کام کرتا ہے:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` میتھڈ کا پورا نام اور اس کے پیرامیٹرز JSON (ٹیکسٹ کے طور پر لکھا ہوا ڈیٹا، جیسے `{"text":"Hi"}`) کے طور پر لیتا ہے، اور نتیجہ JSON کے طور پر پرنٹ کرتا ہے۔ جب کوئی نتیجہ نہ ہو (`null`، مثلاً Cancel کے بعد)، تو یہ کچھ پرنٹ نہیں کرتا۔ `cove methods` ہر میتھڈ اور یہ بتاتا ہے کہ آیا اسے ابھی استعمال کیا جا سکتا ہے یا نہیں۔

## سوال پوچھیں

ڈائیلاگز بھی اسی طرح کام کرتے ہیں۔ یہ اسکرپٹ آپ کا نام پوچھتا ہے اور آپ کو سلام کہتا ہے:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

جب آپ Cancel پر ٹیپ کرتے ہیں، تو کال Python میں `None` اور Node میں `null` لوٹاتی ہے۔ یہ کوئی خرابی نہیں ہے۔

## جب کوئی چیز غلط ہو جائے

جو کال کام نہ کرے وہ ایک کوڈ کے ساتھ خرابی اٹھاتی ہے جو وجہ بتاتا ہے:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

سب سے عام کوڈز: `permission-denied` (آپ نے اجازت دینے سے انکار کیا؛ اسے Settings › Apps › Cove میں تبدیل کریں) اور `needs-foreground` (میتھڈ اسکرین پر کچھ دکھاتا ہے، اس لیے Cove کھلا ہونا ضروری ہے)۔ ہر کوڈ، سادہ الفاظ میں اور حل کے ساتھ: [جب کوئی چیز غلط ہو جائے](troubleshooting.md)۔

## چلانے کے لیے تیار مثالیں

Cove میں SDK کے ہر حصے کے لیے مختصر مثالی اسکرپٹس موجود ہیں۔ Cove میں **File › Open Examples** منتخب کریں (یا Cove کے آئیکن کو ٹچ کر کے دبائے رکھیں اور **Examples & Courses** منتخب کریں)، `cove-sdk` فولڈر کھولیں، کوئی فائل کھولیں اور ▶ دبائیں۔ [مثالیں](examples.md) ان سب کی فہرست دیتا ہے، اس کے ساتھ کہ ہر ایک کیا کرتا ہے اور کون سی اجازت مانگ سکتا ہے۔

- `hello_device.py`: اوپر دیے گئے اسکرپٹس ایک فائل میں: آلے کی معلومات، ایک ٹیپ جسے آپ محسوس کر سکتے ہیں، اور بلند آواز میں ایک جملہ۔
- `dialogs.py`: ٹیکسٹ فیلڈز، فہرستیں، تاریخیں، الرٹس اور بینرز۔
- `notifications.py`: بٹنوں کے ساتھ ایک اطلاع جو ٹیپ کرنے پر اسکرپٹ کو دوبارہ چلاتی ہے۔
- `device_status.sh`: bash سے یہی سب کچھ، `cove call` اور `jq` کے ساتھ۔

ہر مثال کسی ایسی خصوصیت کو سنبھالتی ہے جو آلے میں نہیں ہے (سمیلیٹر میں کیمرہ نہیں ہوتا) ایک مختصر پیغام کے ساتھ، تاکہ آپ ان سب کو چلا سکیں۔

## اگلے مراحل

- ہوم اسکرین ویجیٹ بنائیں: [پانی کا ویجیٹ](guides/water-widget.md)۔
- ہر صبح آج کے ایونٹس حاصل کریں: [صبح کا ایجنڈا](guides/morning-agenda.md)۔
- Shortcuts یا Siri سے اسکرپٹ چلائیں: [Shortcuts](guides/shortcuts.md)۔
- Apple کے اپنے Python پیکج کے ساتھ Apple کے آن ڈیوائس ماڈل سے بات کریں، وہی کوڈ جو Mac پر چلتا ہے: [Apple کا Python پیکج (apple_fm_sdk)](apple-foundation-models.md)۔
- کسی AI اسسٹنٹ سے اپنے لیے اسکرپٹس لکھوائیں: Command Palette سے **Cove SDK: Add Instructions for AI to This Project** چلائیں، یا [AI اسسٹنٹس کے ساتھ استعمال کریں](ai-assistants.md) دیکھیں۔
- Cove سے یہ دستاویزات کھولیں: Command Palette یا Help مینو سے **Cove SDK: Open Documentation** چلائیں۔ یہ انہیں ویب سائٹ پر آپ کی زبان میں کھولتا ہے، یا جب آپ آف لائن ہوں تو Cove میں شامل انگریزی کاپی کھولتا ہے۔
- ہر میتھڈ دیکھیں: [حوالہ](reference/index.md)۔

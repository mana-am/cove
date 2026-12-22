# Shortcuts اور لنکس سے اسکرپٹس چلائیں

Cove کے Shortcuts ایکشنز آپ کی Python، Node یا شیل اسکرپٹس Cove کھولے بغیر چلاتے ہیں۔ `shortcuts.getInput` سے متن دیں، `shortcuts.setOutput` سے واپس لیں اور `shortcuts.run` سے اسکرپٹ کے اندر سے شارٹ کٹ چلائیں۔ `cove://run` لنکس کہیں سے بھی اسکرپٹ شروع کر سکتے ہیں۔

## Shortcuts میں Cove کے ایکشنز

| ایکشن | کام |
| --- | --- |
| **Run Python Code** | Cove Python میں آپ کا لکھا کوڈ Cove کھولے بغیر چلاتا ہے۔ Arguments، `sys.argv[1:]` میں ملتے ہیں۔ کوڈ کا پرنٹ کیا ہوا متن واپس دیتا ہے۔ |
| **Run Python Script** | Cove کے فولڈر سے `.py` فائل، مثلاً `Scripts/report.py`، Cove کھولے بغیر چلاتا ہے۔ Arguments، `sys.argv[1:]` میں ملتے ہیں۔ |
| **Run Shell Command** | Cove کھولے بغیر اس کے Linux ماحول میں اس کے فولڈر سے کمانڈ چلاتا ہے۔ Input، اسٹینڈرڈ ان پٹ بن جاتا ہے۔ اسے Node (`node Scripts/tool.mjs`)، Bash اور دوسری زبانوں کے لیے استعمال کریں۔ |
| **Run Command in Cove** | Cove کھولتا ہے، نئے ٹرمینل میں کمانڈ چلاتا ہے اور وہیں آؤٹ پٹ دکھاتا ہے۔ |

یہ سب ذاتی آٹومیشنز اور Siri کے ساتھ چلتے ہیں۔ پہلے تین ایکشنز میں Stop if It Fails آن کر سکتے ہیں، تاکہ اسکرپٹ خرابی کے ساتھ ختم ہو تو شارٹ کٹ بھی رک جائے۔

## ان پٹ اور آؤٹ پٹ

`shortcuts.getInput()` اس بار شارٹ کٹ سے آنے والا متن واپس کرتا ہے، یعنی **Run Shell Command** کا Input۔ اگر اسکرپٹ Shortcuts سے نہیں چلی تو `None` (Node میں `null`) ملتا ہے۔ Python ایکشنز میں متن Arguments کے طور پر دیں اور اسے `sys.argv` سے پڑھیں۔

`shortcuts.setOutput` طے کرتا ہے کہ ایکشن اسکرپٹ کے پرنٹ کیے ہوئے تمام متن کی جگہ کیا واپس دے۔ متن جوں کا توں واپس ملتا ہے اور فہرستیں اور آبجیکٹس JSON متن میں ملتے ہیں۔ اگر اسکرپٹ Shortcuts سے شروع نہ ہوئی ہو تو یہ false واپس کرتا ہے۔

**Run Shell Command** میں کمانڈ `python3 Scripts/words.py` اور Input میں کچھ متن دیں۔ اس کے لیے Python اسکرپٹ یہ ہے۔

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

شارٹ کٹ کو `{"words": 12, "characters": 64}` ملتا ہے۔ ویلیوز پڑھنے کے لیے Get Dictionary from Input استعمال کریں۔

Node میں یہی کام `node Scripts/words.mjs` کمانڈ سے کریں۔

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bash میں ٹرمینل کی کمانڈ سے بھی یہ کر سکتے ہیں۔

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## ونڈو کے بغیر کیا چلتا ہے

اوپر کے ایکشنز، ویجٹ بٹن اور x-callback-url والے لنکس Cove کھولے بغیر آپ کی اسکرپٹ چلاتے ہیں۔ اس صورت میں یہ باتیں ذہن میں رکھیں۔

- پس منظر میں نوٹیفکیشن، کیلنڈر، یاد دہانیاں، رابطے، فائلیں، Keychain، iCloud، `web.evaluate`، ڈیوائس پر موجود ماڈل اور ویجٹس کام کرتے ہیں۔
- اسکرین پر کچھ دکھانے والے یا کھلے Cove کے محتاج میتھڈز `needs-foreground` دیتے ہیں۔ ان میں `ui.*`، انتخابی ونڈوز، کیمرا، شیئر شیٹ، کلپ بورڈ پڑھنا، موجودہ مقام، تھرتھراہٹ اور `shortcuts.run` شامل ہیں۔
- اجازت صرف کھلے Cove میں مانگی جاتی ہے۔ اسکرپٹ ایک بار Cove میں چلا کر سوالوں کے جواب دیں، پھر آٹومیشن بنائیں۔
- بیک گراؤنڈ ایپس کو کم میموری ملتی ہے۔ سسٹم بھاری اسکرپٹس روک سکتا ہے، مثلاً بڑی NumPy arrays یا بڑی Pandas ٹیبلز والی اسکرپٹس۔ ان کے لیے **Run Command in Cove** استعمال کریں۔

چلانے سے پہلے چیک کریں۔ ونڈو نہ ہو تو `cove.app.capabilities.get()["methods"]["ui.alert"]` سے `{"available": false, "reason": "needs-foreground"}` ملتا ہے۔

## اسکرپٹ سے شارٹ کٹ چلائیں

`shortcuts.run` ایپ Shortcuts کھولتا ہے، آپ کا شارٹ کٹ اس کے عین نام سے چلاتا ہے، پھر Cove میں لوٹ کر آؤٹ پٹ متن کی شکل میں واپس دیتا ہے۔ Cove اسکرین پر کھلا ہونا چاہیے۔

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

شارٹ کٹ سے آؤٹ پٹ نہ ملے یا آپ اسے روک دیں تو `None` (`null`) ملتا ہے۔ Shortcuts واپس نہ آئے تو `timeout` سیکنڈ بعد (ڈیفالٹ 300) `timeout` کی خرابی آتی ہے۔ `shortcuts.open(name="Log Water")` صرف شارٹ کٹ دکھاتا ہے۔

## لنک سے اسکرپٹ شروع کریں

کوئی بھی ایپ، ویب صفحہ یا شارٹ کٹ (Open URLs) Cove کے فولڈر سے اسکرپٹ شروع کر سکتا ہے۔

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` میں Cove کے فولڈر کے لحاظ سے یا پورا پاتھ دیں۔ Python، Node (`.js`، `.mjs`، `.ts`)، PHP، Ruby اور شیل اسکرپٹس چلتی ہیں۔
- ہر `arg` ایک آرگومنٹ بنتا ہے (`sys.argv[1:]`، `process.argv.slice(2)`)۔
- `input=` سے دیا گیا متن اسکرپٹ کو `cove.context["input"]` میں ملتا ہے۔
- Cove کھلتا ہے اور اسکرپٹ نئے ٹرمینل میں چلاتا ہے۔ پہلی بار Cove میں Run، Always Allow یا Cancel کا انتخاب ملتا ہے۔ ایسا لنک کوئی بھی ویب صفحہ کھول سکتا ہے، اس لیے اس طریقے سے صرف قابل اعتماد اسکرپٹس چلانے کی اجازت دیں۔

ٹرمینل کھولے بغیر اسکرپٹ چلانے اور آؤٹ پٹ واپس لینے کے لیے x-callback-url والی شکل استعمال کریں۔

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

اسکرپٹ اسٹیٹس 0 کے ساتھ ختم ہو تو Cove، `result=<what it printed>` کے ساتھ `x-success` کھولتا ہے۔ دوسری صورت میں یہ `errorMessage` اور `errorCode` کے ساتھ `x-error` کھولتا ہے۔

## اسکرپٹ کہاں سے شروع ہوئی

`cove.context` (Python) اور `context` (Node) اسکرپٹ کو بتاتے ہیں کہ اسے کیسے شروع کیا گیا۔ آپ خود اسکرپٹ چلائیں یا Shortcuts کا ایکشن چلائے تو یہ `{}` ہوتے ہیں۔ Shortcuts ایکشن میں `shortcuts.getInput()` استعمال کریں۔

| `source` | کہاں سے شروع ہوئی | سیاق میں مزید کیا ہے |
| --- | --- | --- |
| `link` | `cove://run` لنک | `url`، `input` |
| `x-callback-url` | `cove://x-callback-url/run` لنک | `url`، `input` |
| `notification` | `run` کے ساتھ بھیجے گئے نوٹیفکیشن پر ٹیپ | `notification` میں `{id, action}` (`open` یا بٹن کی ID) |
| `widget` | ویجٹ کا بٹن یا ریفریش اسکرپٹ | `widget` (ویجٹ کی ID)، `action` (`button` یا `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

سیاق کا JSON، `COVE_CONTEXT` انوائرنمنٹ ویری ایبل میں بھی ملتا ہے، اس لیے شیل اسکرپٹس اور دوسری زبانیں بھی اسے پڑھ سکتی ہیں۔

## ممکنہ مسائل

- ایکشن خالی نتیجہ دے تو اسکرپٹ نے کچھ پرنٹ نہیں کیا اور `setOutput` بھی کال نہیں کیا۔ کیا ہوا، یہ جاننے کے لیے Cove میں Recent Runs دیکھیں۔ یہ ویجٹ کی صورت میں بھی دستیاب ہے۔
- `needs-foreground` کا مطلب ہے اسکرپٹ میں ایسا میتھڈ ہے جسے Cove اسکرین پر کھلا چاہیے۔ اوپر کی فہرست دیکھیں۔
- `permission-denied` کا مطلب ہے کوئی اجازت نہیں دی گئی۔ اسے Settings › Apps › Cove میں آن کریں۔
- لنک سے کچھ نہ ہو تو ممکن ہے Cove کے فولڈر میں `script` والا پاتھ موجود نہ ہو یا آپ نے Cancel پر ٹیپ کیا ہو۔

## اگلے مرحلے

- Cove کے Examples میں `cove-sdk` فولڈر سے تیار مثالیں چلائیں۔ `shortcuts_io.sh`، Run Shell Command میں ان پٹ اور آؤٹ پٹ دکھاتی ہے۔ `run_from_link.py` دکھاتی ہے کہ `cove://run` لنک اور Spotlight آئٹم سے اسے کیسے چلائیں اور `cove.context` میں کیا ملتا ہے۔
- [اپنے دن کی تفصیل صبح کے ایک نوٹیفکیشن میں](morning-agenda.md) والی اسکرپٹ ہر صبح آٹومیشن سے چلتی ہے۔
- [ویب صفحہ Markdown میں محفوظ کریں](save-web-page.md) والی اسکرپٹ شارٹ کٹ کے ذریعے Safari کے شیئر مینو سے چلتی ہے۔
- اجازتوں، بیک گراؤنڈ اور خرابیوں کی تفصیل [بنیادی تصورات](../concepts.md) میں دیکھیں۔

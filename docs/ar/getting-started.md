# البدء

يستغرق إنشاء أول نص برمجي لك باستخدام Cove SDK بضع دقائق فقط: فهو يرسل إشعارًا وينطق عبارة ترحيب بصوت مسموع. لا تحتاج سوى إلى Cove دون أي شيء آخر: فوحدة `cove` (الجزء من Cove الذي تتخاطب معه نصوصك البرمجية) مدمجة بالفعل، لذا لا يوجد ما يلزم تثبيته.

## Python

أنشئ ملفًا باسم `hello.py` في أي مجلد مفتوح لديك في Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

اضغط على ▶ (تشغيل) في أعلى يمين المحرر، أو اكتب `python3 hello.py` في طرفية Cove. في المرة الأولى، يسألك نظام iOS عمّا إذا كان بإمكان Cove إرسال الإشعارات: اضغط على «سماح». بعد ذلك يظهر الإشعار، وينطق جهازك عبارة «Hello from Cove».

في Python، ينتظر كل استدعاء حتى يكتمل ثم يُعيد النتيجة. تستخدم الأسماء الشرطات السفلية، وكل معامل (قيمة تمررها إلى الاستدعاء) يكون مسمّى: `title="..."`.

### Cove Python وLinux Python

يتضمن Cove بيئتي Python، وتعمل وحدة `cove` في كلتيهما:

- **Cove Python (`python3` و`pip` وزر ▶ تشغيل والدفاتر والاختصارات)**: بيئة Python 3.14 تعمل أصليًا داخل التطبيق. تبدأ في أجزاء من الثانية، وتعمل دون اتصال بالإنترنت مع تضمين NumPy وpandas وMatplotlib وSciPy وscikit-learn وPillow وPlotly وSymPy و`scene` و`audio` و`photos` و`coreml` و`pygame` و`apple_fm_sdk` مسبقًا، كما تتيح لك تثبيت حزم Python الخالصة عبر `pip install`.
- **Linux Python (`python3-linux` أو `pip-linux` أو `COVE_PYTHON_DISABLE=1`)**: بيئة Linux Python الكاملة داخل الطرفية في Cove. استخدمها عندما تحتاج حزمة ما إلى تصريف أصلي بلغة C/Rust أو إلى مكتبات نظام Linux، أو عند العمل مع ملفات خارج مجلدات Cove.

## JavaScript وTypeScript

أنشئ ملفًا باسم `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

اضغط على ▶ (تشغيل)، أو اكتب `node hello.mjs` في الطرفية. في Node، يُعيد كل استدعاء كائن Promise: وهي طريقة JavaScript للقول إن «الإجابة ستصل بعد قليل». اكتب `await` أمام الاستدعاء لانتظار النتيجة. تُمرَّر المعاملات في كائن واحد، مثل `{ title: '...' }`. يتيح لك الامتداد `.mjs` استخدام `await` في المستوى الأعلى من الملف. أما في ملف `.js`، فاستخدم `const { notify } = require('cove')` داخل دالة `async`. هل تفضل TypeScript؟ سمِّ الملف `hello.ts`: يشغّله Cove كما هو، ويتعرّف المحرر على أنواع كل دالة.

## الطرفية

يمكن لأي برنامج في طرفية Cove استخدام الحزمة عبر `cove call`، لذا فهي تعمل من Bash وPHP وRuby وبرامج Linux أيضًا:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

يأخذ الأمر `cove call` الاسم الكامل للدالة ومعاملاتها بصيغة JSON (بيانات مكتوبة كنص، مثل `{"text":"Hi"}`)، ويطبع النتيجة بصيغة JSON. عندما لا توجد نتيجة (`null`، مثلًا بعد الضغط على إلغاء)، لا يطبع شيئًا. يسرد الأمر `cove methods` جميع الدوال وما إذا كان بالإمكان استخدامها الآن.

## طرح سؤال

تعمل مربعات الحوار بالطريقة نفسها. يسألك هذا النص البرمجي عن اسمك ثم يرحب بك:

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

عند الضغط على إلغاء، يُعيد الاستدعاء `None` في Python و`null` في Node. وهذا لا يُعد خطأً.

## عندما يحدث خطأ ما

أي استدعاء لا ينجح يطلق خطأً برمز يوضح السبب:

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

أكثر الرموز شيوعًا: `permission-denied` (رفضتَ منح إذن؛ يمكنك تغييره من الإعدادات › التطبيقات › Cove) و`needs-foreground` (تعرض الدالة شيئًا على الشاشة، لذا يجب أن يكون Cove مفتوحًا). كل رمز، بشرح مبسّط وما يجب فعله: [عندما يحدث خطأ ما](troubleshooting.md).

## أمثلة جاهزة للتشغيل

يأتي Cove مع نصوص برمجية قصيرة كأمثلة لكل جزء من الحزمة. اختر **File › Open Examples** في Cove (أو المس مع الاستمرار أيقونة Cove واختر **Examples & Courses**)، ثم افتح مجلد `cove-sdk`، وافتح ملفًا واضغط على ▶. يسرد دليل [الأمثلة](examples.md) جميعها، مع توضيح ما يفعله كل مثال والإذن الذي قد يطلبه.

- `hello_device.py`: النصوص البرمجية السابقة في ملف واحد: معلومات الجهاز، ونقرة ملموسة، وجملة منطوقة.
- `dialogs.py`: حقول نصية، وقوائم، وتواريخ، وتنبيهات، ولافتات.
- `notifications.py`: إشعار مزوّد بأزرار يُعيد تشغيل النص البرمجي عند النقر عليه.
- `device_status.sh`: الأمر نفسه من bash، باستخدام `cove call` و`jq`.

يتعامل كل مثال مع الميزات غير المتوفرة في الجهاز (فالمحاكي لا يحتوي على كاميرا) برسالة قصيرة، لذا يمكنك تشغيلها جميعًا.

## الخطوات التالية

- أنشئ أداة للشاشة الرئيسية: [أداة شرب الماء](guides/water-widget.md).
- احصل على أحداث اليوم كل صباح: [جدول الصباح](guides/morning-agenda.md).
- شغّل نصًا برمجيًا من الاختصارات أو Siri: [الاختصارات](guides/shortcuts.md).
- تواصل مع نموذج Apple على الجهاز باستخدام حزمة Python الرسمية من Apple، بالكود نفسه كما على Mac: [حزمة Python من Apple ‏(apple_fm_sdk)](apple-foundation-models.md).
- دع مساعد الذكاء الاصطناعي يكتب النصوص البرمجية لك: شغّل **Cove SDK: Add Instructions for AI to This Project** من لوحة الأوامر، أو راجع [الاستخدام مع مساعدي الذكاء الاصطناعي](ai-assistants.md).
- افتح هذه الوثائق من داخل Cove: شغّل **Cove SDK: Open Documentation** من لوحة الأوامر أو قائمة المساعدة. ستُفتح على الموقع بلغتك، أو النسخة الإنجليزية المدمجة في Cove عندما تكون غير متصل بالإنترنت.
- استعرض جميع الدوال: [المرجع](reference/index.md).

# تلخيص محتوى الحافظة بالنموذج على الجهاز

تجيب `ai.local.generate` عن الطلب باستخدام نموذج Apple على الجهاز. وبذلك يستطيع السكربت قراءة النص المنسوخ وتلخيصه ووضع الملخص في الحافظة، وكل ذلك على الجهاز ودون اتصال.

## ما ستنشئه

انسخ مقالًا أو رسالة طويلة وشغّل السكربت، فيظهر تنبيه بملخص من ثلاث جمل. اضغط على «نسخ» ليحل الملخص محل النص في الحافظة.

## ما تحتاج إليه

- iOS أو iPadOS 26 أو أحدث، وجهاز يدعم Apple Intelligence، مع تفعيل Apple Intelligence في الإعدادات.
- تطبيق Cove مفتوحًا على الشاشة لقراءة الحافظة وعرض التنبيه.
- تتم المعالجة كلها على الجهاز دون اتصال بالشبكة أو مفتاح API.

حجم النموذج صغير، وهو مناسب للتلخيص وإعادة الصياغة واستخراج التفاصيل من النص. وتعتمد الإجابة عن الحقائق على ما يحتويه النص.

## التحقق من توفر النموذج

```python
import cove

print(cove.ai.local.get_status())
```

تكون قيمة `available` صحيحة عندما يكون النموذج متاحًا. وإلا يوضح `reason` السبب، مثل `os` إذا كان إصدار النظام أقدم من 26 أو `device` إذا كان السبب متعلقًا بالجهاز. ويعطي `detail` مزيدًا من التفاصيل، مثل `appleIntelligenceNotEnabled` أو `modelNotReady` إذا كان تنزيل النموذج مستمرًا. ويحتوي `message` على جملة يمكنك عرضها.

<a id="in-python"></a>

## السكربت بلغة Python

احفظه باسم `Scripts/summarize.py`.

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

- `cove.paste()` و`cove.copy()` اسمان مختصران لـ `cove.data.clipboard.read()` و`cove.data.clipboard.write()`.
- تعيد `ui.alert` فهرس الزر الذي ضغطت عليه، و0 يشير إلى «نسخ». وتعيد `None` عند إغلاق التنبيه دون اختيار.
- يقتصر النص على أول 12,000 حرف. يستطيع النموذج قراءة قدر محدود من النص في المرة الواحدة، لذا يفشل مع النصوص الطويلة جدًا.

<a id="in-node"></a>

## السكربت في Node

احفظه باسم `Scripts/summarize.mjs`.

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

## التشغيل

انسخ نصًا وانتقل إلى Cove، ثم اضغط على «تشغيل» أو اكتب في الوحدة الطرفية:

```sh
python3 Scripts/summarize.py
```

قد يطلب النظام السماح لـ Cove باللصق من تطبيق آخر. اضغط على «السماح باللصق».

## إجابات منظّمة

تعيد `ai.local.generate_object` (وفي Node ‏`ai.local.generateObject`) بيانات منظّمة وفق JSON Schema. يمكنك استخدامها مثلًا لاستخراج المهام المطلوبة من رسالة:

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

تتبع الإجابة هذه البنية دائمًا. ويسترشد النموذج بقيمة `description` لكل خاصية.

## المشكلات المحتملة

- `capability-unavailable` يعني أن النموذج غير متاح هنا. وتوضح `ai.local.getStatus()` السبب.
- `needs-foreground` يعني أن الحافظة والتنبيهات تتطلب ظهور Cove على الشاشة، لذا يتعذر تشغيل السكربت من زر أداة أو اختصار في الخلفية. في هذه الحالة، مرّر النص كإدخال للاختصار وأرسل الملخص في إشعار.
- `invalid-input` يعني أن الطلب والإجابة أطول من الحد الذي يستوعبه النموذج، أو أن لغة النص غير مدعومة. تعرض `status["languages"]` اللغات المدعومة.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## الخطوات التالية

- تجد أمثلة جاهزة للتشغيل في مجلد `cove-sdk` ضمن أمثلة Cove. يلخّص `web_summary.mjs` صفحة ويب أو يوضح سبب عدم توفر النموذج، ويرتّب `clipboard.mjs` النص المنسوخ.
- ترجم الملخص دون اتصال باستخدام [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- اقرأ الملخص بصوت مسموع باستخدام `cove.speak(text=summary)`.
- لتلخيص صفحات الويب، راجع [حفظ صفحة ويب بتنسيق Markdown](save-web-page.md).

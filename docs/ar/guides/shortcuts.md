# تشغيل السكربتات من الاختصارات والروابط

تشغّل إجراءات Cove في تطبيق الاختصارات سكربتات Python وNode وShell دون فتح Cove. تمرّر `shortcuts.getInput` و`shortcuts.setOutput` النص من الاختصار وإليه، وتشغّل `shortcuts.run` اختصارًا من سكربت، وتتيح لك روابط `cove://run` تشغيل سكربت من أي مكان.

## إجراءات Cove في تطبيق الاختصارات

| الإجراء | وظيفته |
| --- | --- |
| **تشغيل شيفرة Python** | يشغّل الشيفرة التي تكتبها في Cove Python دون فتح Cove. تصبح الوسيطات `sys.argv[1:]`، ويعيد الإجراء ما طبعته الشيفرة. |
| **تشغيل سكربت Python** | يشغّل ملف `.py` من مجلد Cove، مثل `Scripts/report.py`، دون فتح Cove. تصبح الوسيطات `sys.argv[1:]`. |
| **تشغيل أمر Shell** | يشغّل أمرًا في بيئة Linux داخل مجلد Cove دون فتح التطبيق. يصبح الإدخال هو الإدخال القياسي. استخدمه مع Node (`node Scripts/tool.mjs`) وBash ولغات أخرى. |
| **تشغيل أمر في Cove** | يفتح Cove ويشغّل الأمر في وحدة طرفية جديدة ترى فيها مخرجاته. |

تعمل الإجراءات كلها مع الأتمتة الشخصية وSiri. ويمكنك تفعيل «إيقاف عند الفشل» في الإجراءات الثلاثة الأولى ليتوقف الاختصار إذا انتهى السكربت بخطأ.

## الإدخال والإخراج

تعيد `shortcuts.getInput()` النص الذي مرّره الاختصار في التشغيل الحالي عبر حقل الإدخال في إجراء **تشغيل أمر Shell**. وتعيد `None` (وفي Node تعيد `null`) عند بدء التشغيل من خارج تطبيق الاختصارات. وفي إجراءات Python، مرّر النص في حقل الوسيطات واقرأ `sys.argv`.

تحدّد `shortcuts.setOutput` ما يعيده الإجراء عوضًا عن إعادة كل ما طبعه السكربت. يعود النص كما هو، وتعود القوائم والكائنات كنص JSON. وتعيد الدالة القيمة false إذا بدأ التشغيل من خارج تطبيق الاختصارات.

إليك سكربت Python لإجراء **تشغيل أمر Shell** باستخدام الأمر `python3 Scripts/words.py` ونص في حقل الإدخال:

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

يتلقى الاختصار `{"words": 12, "characters": 64}`. استخدم إجراء «الحصول على قاموس من الإدخال» لقراءة القيم.

وإليك السكربت نفسه في Node باستخدام الأمر `node Scripts/words.mjs`:

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

وفي Bash، عبر أمر الوحدة الطرفية:

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## ما يعمل دون نافذة

تشغّل الإجراءات أعلاه وأزرار الأدوات وروابط x-callback-url السكربت بينما يظل Cove مغلقًا. في هذه الحالة:

- تعمل الوظائف التي لا تحتاج إلى نافذة، ومنها الإشعارات والتقويم والتذكيرات وجهات الاتصال والملفات وسلسلة المفاتيح وiCloud و`web.evaluate` والنموذج على الجهاز والأدوات.
- تفشل الطرق التي تعرض واجهة أو تتطلب ظهور Cove على الشاشة بالخطأ `needs-foreground`. ومنها `ui.*` وأدوات الاختيار والكاميرا وورقة المشاركة وقراءة الحافظة والموقع الحالي والحس اللمسي و`shortcuts.run`.
- يطلب Cove الإذن فقط عندما يكون مفتوحًا. شغّل السكربت مرة في Cove وأجب عن طلبات الإذن قبل إعداد الأتمتة.
- تحصل التطبيقات في الخلفية على ذاكرة أقل. وقد يوقف النظام السكربتات التي تستهلك ذاكرة كبيرة، مثل تلك التي تستخدم مصفوفات NumPy أو جداول Pandas كبيرة. استخدم لها **تشغيل أمر في Cove**.

يمكنك التحقق مسبقًا. تعيد `cove.app.capabilities.get()["methods"]["ui.alert"]` القيمة `{"available": false, "reason": "needs-foreground"}` عند التشغيل دون نافذة.

## تشغيل اختصار من سكربت

تفتح `shortcuts.run` تطبيق الاختصارات، وتشغّل أحد اختصاراتك باسمه المطابق تمامًا، ثم تعود إلى Cove وتعيد مخرجات الاختصار كنص. يجب أن يكون Cove مفتوحًا على الشاشة.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

تعيد الدالة `None` (`null`) إذا لم يُخرج الاختصار نتيجة أو إذا أوقفته. وإذا لم يعد تطبيق الاختصارات إلى Cove، ينتهي الاستدعاء بالخطأ `timeout` بعد عدد الثواني المحدد في `timeout`، وهو 300 افتراضيًا. وتعرض `shortcuts.open(name="Log Water")` الاختصار فقط.

## تشغيل سكربت من رابط

يمكن لأي تطبيق أو صفحة ويب أو اختصار يستخدم إجراء «فتح عناوين URL» تشغيل سكربت من مجلد Cove:

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` مسار مطلق أو نسبي إلى مجلد Cove. يمكنك تشغيل سكربتات Python وNode (`.js` و`.mjs` و`.ts`) وPHP وRuby وShell.
- كل `arg` يصبح وسيطة واحدة (`sys.argv[1:]` أو `process.argv.slice(2)`).
- يضيف `input=` نصًا يجده السكربت في `cove.context["input"]`.
- يفتح Cove ويشغّل السكربت في وحدة طرفية جديدة. في المرة الأولى يعرض خيارات «تشغيل» و«السماح دائمًا» و«إلغاء». يمكن لأي صفحة ويب فتح رابط كهذا، فاسمح بهذه الطريقة فقط للسكربتات التي تثق بها.

لتشغيل سكربت دون فتح وحدة طرفية والحصول على مخرجاته، استخدم صيغة x-callback-url:

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

إذا انتهى السكربت بالحالة 0، يفتح Cove رابط `x-success` مع `result=<what it printed>`. وفي الحالات الأخرى يفتح `x-error` مع `errorMessage` و`errorCode`.

## مصدر تشغيل السكربت

يخبر `cove.context` في Python و`context` في Node السكربت بكيفية بدء تشغيله. وتكون القيمة `{}` عندما تشغّله بنفسك أو عبر إجراءات تطبيق الاختصارات. في الإجراءات، استخدم `shortcuts.getInput()`.

| `source` | مصدر التشغيل | بيانات أخرى في السياق |
| --- | --- | --- |
| `link` | رابط `cove://run` | `url`، `input` |
| `x-callback-url` | رابط `cove://x-callback-url/run` | `url`، `input` |
| `notification` | الضغط على إشعار أُرسل مع `run` | `notification` يتضمن `{id, action}` (`open` أو معرّف الزر) |
| `widget` | زر أداة أو سكربت تحديثها | `widget` (معرّف الأداة)، `action` (`button` أو `refresh`) |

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

يُحفظ السياق بتنسيق JSON في متغير البيئة `COVE_CONTEXT`، ويمكن لسكربتات Shell واللغات الأخرى قراءته أيضًا.

## المشكلات المحتملة

- إذا لم يُعد الإجراء نتيجة، فالسكربت لم يطبع شيئًا ولم يستدعِ `setOutput`. راجع «عمليات التشغيل الأخيرة» في Cove، وهي متاحة أيضًا كأداة.
- `needs-foreground` يعني أن السكربت استخدم طريقة تتطلب ظهور Cove على الشاشة. راجع القائمة أعلاه.
- `permission-denied` يعني أن إذنًا رُفض. فعّله من الإعدادات › التطبيقات › Cove.
- إذا لم يفعل الرابط شيئًا، فتحقق من وجود المسار `script` في مجلد Cove ومن أنك لم تضغط على «إلغاء».

## الخطوات التالية

- تجد أمثلة جاهزة للتشغيل في مجلد `cove-sdk` ضمن أمثلة Cove. يوضح `shortcuts_io.sh` الإدخال والإخراج مع إجراء «تشغيل أمر Shell»، ويوضح `run_from_link.py` التشغيل من رابط `cove://run` أو عنصر في Spotlight ومحتوى `cove.context`.
- يوضح [يومك في إشعار صباحي واحد](morning-agenda.md) كيفية التشغيل كل صباح عبر الأتمتة.
- يوضح [حفظ صفحة ويب بتنسيق Markdown](save-web-page.md) كيفية التشغيل من قائمة المشاركة في Safari عبر اختصار.
- تجد تفاصيل الأذونات والتشغيل في الخلفية والأخطاء في [المفاهيم](../concepts.md).

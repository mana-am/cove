# نسخ النص من صورة

تتيح لك `media.photoPicker.pickSingle` اختيار صورة، وتقرأ `media.scan.text` النص فيها على الجهاز. وهكذا يحوّل سكربت من عشرة أسطر صورة صفحة أو لافتة أو إيصال إلى نص يمكنك نسخه.

## ما ستنشئه

شغّل السكربت واختر صورة ليطبع النص الموجود فيها وينسخه إلى الحافظة.

## ما تحتاج إليه

- تطبيق Cove مفتوحًا على شاشة iPhone أو iPad، لأن منتقي الصور يظهر في نافذة.
- يشارك منتقي الصور في النظام الصورة التي تختارها فقط، دون طلب أذونات. وتتم قراءة النص على الجهاز دون اتصال بالشبكة.

<a id="in-python"></a>

## السكربت بلغة Python

احفظه باسم `Scripts/photo_text.py`.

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

- تنسخ `pick_single` الصورة إلى `~/Cove SDK/Photos` وتعيد `{path, type, width, height, ...}`. وإذا ألغيت الاختيار، تعيد `None`.
- تعيد `scan.text` القيمة `{text, lines}`. ولكل سطر `text` و`confidence` (من 0 إلى 1) و`box`، وهو موضعه في الصورة بإحداثيات نسبية تبدأ من الزاوية العلوية اليسرى.
- تأتي الصور غالبًا بتنسيق HEIC. وتقرأ `scan.text` هذا التنسيق إلى جانب JPEG وPNG.

<a id="in-node"></a>

## السكربت في Node

احفظه باسم `Scripts/photo-text.mjs`.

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

## التشغيل

اضغط على «تشغيل» في محرر السكربت، أو اكتب في الوحدة الطرفية:

```sh
python3 Scripts/photo_text.py
```

يمكنك أيضًا قراءة صورة موجودة في مجلد Cove من الوحدة الطرفية:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

يمكن أن تكون المسارات مطلقة أو نسبية إلى مجلد Cove (على الـ iPhone الخاص بي › Cove في تطبيق الملفات).

## نتائج أفضل

- إذا كنت تعرف اللغات، فحدّدها حسب ترتيب التفضيل باستخدام `languages=["en-US", "zh-Hans"]`. ويكتشفها النظام تلقائيًا في الوضع الافتراضي.
- الخيار `level="fast"` أسرع للنص الكبير والواضح، والخيار الافتراضي `accurate` أنسب للنص المطبوع بخط صغير.
- للاحتفاظ بالأسطر التي يتعرّف عليها النموذج بدرجة ثقة كافية، استخدم `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## طرق أخرى للحصول على الصورة

- لاختيار عدة صور دفعة واحدة، استخدم `cove.media.photo_picker.pick(limit=0)`. يعيد الاستدعاء قائمة، و0 يعني أن العدد غير محدود.
- لالتقاط صورة جديدة، استخدم `cove.media.camera.take_photo()`. يطلب إذن الكاميرا في المرة الأولى.
- لمسح مستند ضوئيًا، تفتح `cove.media.scan.document()` أداة مسح المستندات في النظام، وتصحح ميل كل صفحة وتعيد مسارات صور الصفحات بالترتيب. مرّر كل مسار إلى `scan.text`.
- للحصول على أحدث لقطة شاشة، تعيد `cove.media.photo_library.get_latest(limit=1)` أحدث الصور ولقطات الشاشة دون فتح منتقي الصور. وتحتاج إلى الوصول إلى مكتبة الصور كاملة، لذا يطلب النظام الإذن في المرة الأولى.
- لقراءة رموز QR والرموز الشريطية من صورة، استخدم `cove.media.scan.barcode_in_image(path=...)`.

## المشكلات المحتملة

- `needs-foreground` يعني أن منتقي الصور يحتاج إلى ظهور Cove على الشاشة. إذا كان الاختصار يعمل في الخلفية، فمرّر ملفًا واستدعِ `scan.text` وحدها، فهي تعمل دون نافذة.
- `invalid-input` يعني أن المسار لا يشير إلى ملف. استخدم مسارًا مطلقًا أو مسارًا نسبيًا إلى مجلد Cove.
- `permission-denied` يظهر فقط عند تعطيل إذن الكاميرا أو ماسح المستندات أو `photo_library.get_latest`. فعّل الإذن من الإعدادات › التطبيقات › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## الخطوات التالية

- تجد نسخة جاهزة للتشغيل باسم `photo_text.py` في مجلد `cove-sdk` ضمن أمثلة Cove. وفي المجلد نفسه، يلتقط `camera_and_photos.py` صورة ويحفظ صورة في تطبيق الصور ويعثر على أحدث لقطة شاشة.
- لتلخيص النص أو ترجمته، راجع [تلخيص محتوى الحافظة](summarize-clipboard.md) و[ai.translate.translate](../reference/ai.md#ai.translate.translate).
- احفظ النتيجة كتذكير باستخدام [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- تجد جميع طرق المسح في [مرجع الوسائط](../reference/media.md#media.scan.text).

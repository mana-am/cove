# تشغيل البرامج النصية من Safari وورقة المشاركة

يأتي Cove مع ملحقين لنظام iOS: **ملحق Safari** (للبرامج النصية للمستخدم التي تعدّل صفحات الويب وبرامج Cove النصية التي تعمل على الصفحة الحالية) و**ملحق المشاركة** (لإرسال النصوص والروابط والصور والملفات من أي تطبيق إلى برامجك النصية).

## أين تُحفظ البرامج النصية

ضع برامجك النصية في مجلدين في أعلى مجلد Cove (على الـ iPhone/iPad الخاص بي › Cove في تطبيق الملفات):

- `Safari Scripts`: برامج نصية لـ Safari (برامج الصفحات `*.user.js` وبرامج Cove النصية `.py` و`.mjs` و`.js` و`.ts` و`.sh`).
- `Share Scripts`: برامج Cove النصية المتاحة في ورقة المشاركة في iOS.

في كل مرة تغادر فيها Cove، ينسخ Cove قائمة البرامج النصية وملفات `*.user.js` إلى ملحقاته. يمكنك أيضًا مزامنة `Safari Scripts` فورًا والتحقق مما يراه الملحق:

```python
import cove
print(cove.extension.safari.get_scripts())
```

```js
import { extension } from 'cove';
console.log(await extension.safari.getScripts());
```

```sh
cove call extension.safari.getScripts
```

## برامج Safari النصية للمستخدم (`*.user.js`)

يعمل ملف `.user.js` الموجود في `Safari Scripts` مباشرةً داخل Safari باستخدام واجهات برمجة تطبيقات المتصفح القياسية.

- **تلقائيًا على المواقع المطابقة**: أضف ترويسة `// ==UserScript==` مع `@match` أو `@include` (بالإضافة إلى `@exclude` أو `@exclude-match` أو `@run-at` أو `@inject-into` اختياريًا).
- **عند الطلب من القائمة**: اترك `@match` و`@include` فارغين. يعمل البرنامج النصي فقط عند اختياره من قائمة ملحقات Safari، وأي قيمة يُرجعها عبر `return` تظهر في القائمة.
- **التسليم إلى Cove**: لا يمكن للبرنامج النصي للصفحة استخدام واجهات برمجة تطبيقات الجهاز مباشرةً، لذا استدعِ cove.run('script.py', data) لفتح Cove وتشغيل برنامج Cove نصي في `Safari Scripts` مع الصفحة الحالية وبيانات `data` الإضافية.

احفظ هذا باسم `Safari Scripts/reading_mode.user.js`:

```js
// ==UserScript==
// @name        Reading mode
// @description Easier-to-read Wikipedia articles
// @match       *://*.wikipedia.org/wiki/*
// @exclude     *://*.wikipedia.org/wiki/Special:*
// @run-at      document-end
// ==/UserScript==

const style = document.createElement('style');
style.textContent = '#mw-content-text { font-size: 1.08em; line-height: 1.7; max-width: 42em; }';
document.head.append(style);

const button = document.createElement('button');
button.textContent = 'Save in Cove';
button.style.cssText = 'position:fixed;right:12px;bottom:16px;z-index:2147483647;padding:8px 12px;border-radius:10px;border:0;background:#0a84ff;color:#fff;font:14px -apple-system,sans-serif';
button.addEventListener('click', () => cove.run('save_from_safari.py', { from: 'reading mode' }));
document.body.append(button);
```

فعّل الملحق مرة واحدة من **الإعدادات › التطبيقات › Safari › الملحقات › Cove**، واسمح له بالعمل على المواقع التي تريدها.

## تشغيل برنامج Cove نصي على صفحة Safari الحالية

يظهر أي برنامج نصي بامتداد `.py` أو `.mjs` أو `.js` أو `.ts` أو `.sh` في `Safari Scripts` ضمن قائمة الصفحة في Safari › **Cove**. يؤدي اختياره إلى إرسال عنوان URL الخاص بالصفحة وعنوانها والنص المحدد والنص العادي وHTML (بحد أقصى 1 ميجابايت لكل منها) إلى Cove وتشغيل البرنامج النصي.

اقرأ الصفحة باستخدام `extension.safari.getInput`، وأرسل ملخصًا (مع JavaScript اختياري لتشغيله في الصفحة عند عودتك إلى Safari) باستخدام `extension.safari.setResult`:

```python
from pathlib import Path
import cove

page = cove.extension.safari.get_input()
if page is None:
    print("Pick this script from Safari's page menu › Cove.")
else:
    out = Path(__file__).resolve().parents[1] / "Web Clips" / "latest.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text(f"# {page['title']}\n\n<{page['url']}>\n\n{page['text']}\n")
    note = f"Saved {len(page['text'].split())} words to Web Clips/latest.md"
    cove.extension.safari.set_result(value=note, js="alert(result);")
```

```js
import { mkdirSync, writeFileSync } from 'node:fs';
import { extension } from 'cove';

const page = await extension.safari.getInput();
if (!page) {
  console.log("Pick this script from Safari's page menu › Cove.");
} else {
  const dir = new URL('../Web Clips/', import.meta.url);
  mkdirSync(dir, { recursive: true });
  writeFileSync(new URL('latest.md', dir), `# ${page.title}\n\n<${page.url}>\n\n${page.text}\n`);
  const note = `Saved ${page.text.split(/\s+/).length} words to Web Clips/latest.md`;
  await extension.safari.setResult({ value: note, js: 'alert(result);' });
}
```

## التعامل مع العناصر المشتركة من أي تطبيق (`Share Scripts`)

ضع برنامجًا نصيًا في `Share Scripts` في أعلى مجلد Cove، ثم غادر Cove مرة واحدة حتى يتعرّف ملحق المشاركة عليه.

1. في الصور أو Safari أو الملاحظات أو الملفات، اضغط على **مشاركة** › **Cove** (ضمن **المزيد** في المرة الأولى) واختر برنامجك النصي.
2. تحفظ ورقة المشاركة العناصر وتطلب منك فتح Cove (لا يمكن لملحقات المشاركة في iOS التبديل بين التطبيقات تلقائيًا).
3. افتح Cove: إذا مرّ أقل من 5 دقائق، يعمل برنامجك النصي فورًا؛ وإذا مرّ ما بين 5 دقائق و24 ساعة، يسألك Cove أولاً.

اقرأ العناصر المشتركة باستخدام `extension.share.getInput`. يحتوي كل عنصر على `type` (`"text"` أو `"url"` أو `"image"` أو `"file"`). وتُنسخ الصور والملفات إلى `~/Cove SDK/Shared`:

```python
import cove

items = cove.extension.share.get_input()
if items is None:
    print("Share text, links, photos or files to Cove and pick this script.")
else:
    for item in items:
        if item["type"] == "text":
            print("Text:", item["text"])
        elif item["type"] == "url":
            print("URL:", item["url"])
        else:
            print(item["type"], item["name"], "->", item["path"])
    cove.ui.toast(text=f"Received {len(items)} item(s)", style="success")
```

```js
import { extension, ui } from 'cove';

const items = await extension.share.getInput();
if (!items) {
  console.log('Share text, links, photos or files to Cove and pick this script.');
} else {
  for (const item of items) {
    if (item.type === 'text') console.log('Text:', item.text);
    else if (item.type === 'url') console.log('URL:', item.url);
    else console.log(item.type, item.name, '->', item.path);
  }
  await ui.toast({ text: `Received ${items.length} item(s)`, style: 'success' });
}
```

## أمثلة جاهزة

يوفر Cove أمثلة كاملة في **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: يعيد تنسيق مقالات ويكيبيديا ويضيف زر حفظ.
- `Safari Scripts/word_count.user.js`: يحسب عدد الكلمات عند الطلب من قائمة ملحقات Safari.
- `Safari Scripts/page_to_markdown.py`: يحفظ صفحة Safari الحالية والنص المحدد بصيغة Markdown ويعرض إشعارًا داخل Safari.
- `Share Scripts/share_inbox.py`: يلحق النصوص والروابط والصور والملفات المشتركة بملف `Share Inbox/Share Inbox.md`.

انسخ هذين المجلدين إلى أعلى مجلد Cove وغادر Cove مرة واحدة لتجربتهما. التفاصيل الكاملة: [extension.safari](../reference/extension.md#extension.safari.getInput) و[extension.share](../reference/extension.md#extension.share.getInput).

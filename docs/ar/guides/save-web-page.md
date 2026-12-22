# حفظ صفحة ويب بصيغة Markdown

يقوم `web.evaluate` بتحميل صفحة في الخلفية ويشغّل JavaScript الخاص بك داخلها؛ وهناك يحوّل نص برمجي صغير المقال إلى Markdown، ثم يحفظه النص البرمجي الخاص بك بـ Python أو Node كملف.

## ما الذي ستبنيه

يكتب `save_page.py https://example.com/post` الملف `Clippings/<page title>.md` في مجلد Cove: العنوان، والرابط، وعناوين المقال وفقراته وقوائمه وروابطه وأكواده.

لتشغيل نص برمجي مباشرة من قائمة إضافات Safari أو ورقة المشاركة في iOS دون اختصار، راجع [تشغيل النصوص البرمجية من Safari وورقة المشاركة](safari-and-share.md). وفيما يلي طريقة الاختصار عندما تريد أن يجلب `web.evaluate` رابطاً في الخلفية.

## ما تحتاج إليه

- Cove على iPhone أو iPad، والاتصال بالشبكة.
- لا توجد أذونات مطلوبة.

## النص البرمجي للصفحة

يشغّل `web.evaluate` لغة JavaScript كجسم لدالة غير متزامنة داخل الصفحة المحمّلة، ويُرجع ما تعيده `return`. احفظ هذا باسم `Scripts/page-to-markdown.js`؛ حيث يستخدمه كل من نص Python ونص Node.

```js
const root = document.querySelector('article') || document.querySelector('main') || document.body;
const skip = new Set(['SCRIPT', 'STYLE', 'NAV', 'FOOTER', 'HEADER', 'ASIDE', 'NOSCRIPT', 'FORM']);
const tick = String.fromCharCode(96);

function inline(node) {
  let out = '';
  for (const child of node.childNodes) {
    if (child.nodeType === Node.TEXT_NODE) { out += child.textContent.replace(/\s+/g, ' '); continue; }
    if (child.nodeType !== Node.ELEMENT_NODE || skip.has(child.tagName)) continue;
    const text = inline(child);
    if (child.tagName === 'A' && child.href) out += '[' + text.trim() + '](' + child.href + ')';
    else if (child.tagName === 'STRONG' || child.tagName === 'B') out += '**' + text + '**';
    else if (child.tagName === 'EM' || child.tagName === 'I') out += '*' + text + '*';
    else if (child.tagName === 'CODE') out += tick + child.textContent + tick;
    else if (child.tagName === 'BR') out += '\n';
    else out += text;
  }
  return out;
}

function block(node, lines) {
  for (const child of node.children) {
    const tag = child.tagName;
    if (skip.has(tag)) continue;
    if (/^H[1-6]$/.test(tag)) lines.push('#'.repeat(Number(tag[1])) + ' ' + inline(child).trim());
    else if (tag === 'P') lines.push(inline(child).trim());
    else if (tag === 'UL' || tag === 'OL') {
      [...child.children].forEach((li, i) => lines.push((tag === 'OL' ? (i + 1) + '. ' : '- ') + inline(li).trim()));
    } else if (tag === 'PRE') lines.push(tick.repeat(3) + '\n' + child.textContent.trimEnd() + '\n' + tick.repeat(3));
    else if (tag === 'IMG' && child.src) lines.push('![' + (child.alt || '') + '](' + child.src + ')');
    else block(child, lines);
  }
  return lines;
}

return { title: document.title, url: location.href, markdown: block(root, []).filter((l) => l.trim()).join('\n\n') };
```

هو قصير عن قصد. قد تحتاج الصفحات التي تبني نفسها باستخدام JavaScript إلى `wait_for` (في Python) أو `waitFor` (في Node): وهو محدّد CSS يُنتظر ظهوره قبل تشغيل النص البرمجي.

<a id="in-python"></a>

## النص البرمجي بلغة Python

احفظه باسم `Scripts/save_page.py`.

```python
import re
import sys
from pathlib import Path

import cove

here = Path(__file__).parent
url = sys.argv[1] if len(sys.argv) > 1 else cove.shortcuts.get_input()
if not url:
    url = cove.ui.prompt(title="Save which page?", fields=[{"placeholder": "https://", "keyboard": "url"}])
if not url:
    sys.exit("No page given.")

page = cove.web.evaluate(url=url.strip(), script=(here / "page-to-markdown.js").read_text(), timeout=60)

name = re.sub(r"[^\w\- ]+", "", page["title"]).strip()[:80] or "page"
folder = here.parent / "Clippings"
folder.mkdir(exist_ok=True)
path = folder / f"{name}.md"
path.write_text(f"# {page['title']}\n\n<{page['url']}>\n\n{page['markdown']}\n")

print(path)
cove.shortcuts.set_output(value=str(path))
```

تأتي الصفحة بالترتيب من: الوسيط الأول، أو مُدخل الاختصار، أو سؤال على الشاشة. يُرجع `ui.prompt` القيمة `None` عند النقر على إلغاء.

إذا كنت تفضل أدوات Python الخاصة، فإن `cove.web.get_html(url=...)` يُرجع HTML الصفحة بعد تشغيل JavaScript الخاص بها، ويمكن لـ Beautiful Soup (المثبتة مسبقاً) تحليله.

<a id="in-node"></a>

## النص البرمجي بلغة Node

احفظه باسم `Scripts/save-page.mjs`.

```js
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { shortcuts, ui, web } from 'cove';

const here = new URL('./', import.meta.url);
let url = process.argv[2] ?? (await shortcuts.getInput());
if (!url) url = await ui.prompt({ title: 'Save which page?', fields: [{ placeholder: 'https://', keyboard: 'url' }] });
if (!url) {
  console.error('No page given.');
  process.exit(1);
}

const script = readFileSync(new URL('page-to-markdown.js', here), 'utf8');
const page = await web.evaluate({ url: url.trim(), script, timeout: 60 });

const name = page.title.replace(/[^\w\- ]+/g, '').trim().slice(0, 80) || 'page';
const folder = new URL('../Clippings/', here);
mkdirSync(folder, { recursive: true });
const path = new URL(encodeURIComponent(name) + '.md', folder);
writeFileSync(path, `# ${page.title}\n\n<${page.url}>\n\n${page.markdown}\n`);

console.log(decodeURIComponent(path.pathname));
await shortcuts.setOutput({ value: decodeURIComponent(path.pathname) });
```

## تشغيله

في طرفية Cove، من مجلد Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

أو افتح النص البرمجي وانقر على تشغيل: سيطلب منك العنوان.

## من قائمة المشاركة في Safari

يمكن وضع اختصار في قائمة المشاركة لتمرير الصفحة إلى النص البرمجي الخاص بك:

1. في تطبيق الاختصارات، أنشئ اختصاراً جديداً. في تفاصيله، فعّل **إظهار في ورقة المشاركة** واسمح له باستقبال عناوين URL.
2. أضف إجراء **Run Shell Command** الخاص بـ Cove. الأمر: `python3 Scripts/save_page.py`. المُدخل: مُدخل الاختصار.
3. اختيارياً، أضف إجراء إظهار النتيجة لرؤية مسار الملف المحفوظ.

في Safari، انقر على مشاركة واختر الاختصار. يعمل الأمر في مجلد Cove دون فتح Cove. يقرأ النص البرمجي العنوان باستخدام `shortcuts.getInput()` ويُرجع المسار باستخدام `shortcuts.set_output()`. للمزيد راجع [تشغيل النصوص البرمجية من الاختصارات](shortcuts.md).

من قائمة المشاركة، لا يملك النص البرمجي نافذة، لذا سيفشل `ui.prompt` بالخطأ `needs-foreground`. ولا يتم الوصول إليه إلا عندما لا يرد أي عنوان.

## الاحتفاظ بنسخة في مكان آخر

عند تشغيله داخل Cove، يمكنك أيضاً إتاحة الملف:

- يتيح لك `cove.data.file_export.save(path=str(path))` حفظ نسخة في أي مكان داخل تطبيق الملفات.
- يفتح `cove.device.share_sheet.share(paths=[str(path)])` ورقة المشاركة (الملاحظات، البريد، AirDrop).

كلاهما يتطلب أن يكون Cove مفتوحاً على الشاشة ويُرجعان `None` عند إغلاقهما.

## ما الذي قد يحدث خطأً

- `timeout`: لم يتم تحميل الصفحة في الوقت المحدد. ارفع قيمة `timeout` (حتى 290 ثانية) أو تحقق من الشبكة.
- `busy`: هناك أكثر من أربع صفحات `web.*` قيد التحميل في وقت واحد. انتظر وحاول مجدداً.
- `invalid-input`: العنوان ليس رابط http أو https.
- ملف Markdown فارغ أو يحتوي على قوائم: تحتفظ الصفحة بنصها خارج `article` و`main`. غيّر السطر الأول من النص البرمجي للصفحة إلى محدّد CSS المناسب.

## الخطوات التالية

- مثال أقصر: يحصل `web_summary.mjs` في مجلد `cove-sdk` ضمن أمثلة Cove على عنوان الصفحة ونصها باستخدام `web.evaluate` ويلخصها على الجهاز.
- التقاط صورة للصفحة بدلاً من ذلك: [web.screenshot](../reference/web.md#web.screenshot).
- تلخيص النص المحفوظ على الجهاز: [تلخيص الحافظة](summarize-clipboard.md).

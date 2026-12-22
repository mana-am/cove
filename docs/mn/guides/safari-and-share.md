# Safari ба Хуваалцах хуудаснаас скрипт ажиллуулах

Cove нь iOS-ийн хоёр өргөтгөлтэй: **Safari өргөтгөл** (вэб хуудсыг өөрчилдөг хэрэглэгчийн скрипт болон одоогийн хуудсан дээр ажилладаг Cove скриптүүдэд зориулсан) ба **Хуваалцах өргөтгөл** (аль ч аппаас текст, холбоос, зураг, файлыг таны скрипт рүү илгээхэд зориулсан).

## Скриптүүд хаана байрладаг вэ

Скриптүүдээ Cove хавтасны дээд хэсэгт байрлах хоёр хавтсанд хийнэ (Файлууд апп дахь Миний iPhone/iPad дээр › Cove):

- `Safari Scripts`: Safari-д зориулсан скриптүүд (`*.user.js` хуудасны скрипт болон `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove скриптүүд).
- `Share Scripts`: iOS хуваалцах хуудсанд харагдах Cove скриптүүд.

Таныг Cove-оос гарах бүрд Cove нь скриптийн жагсаалт болон `*.user.js` файлуудыг өргөтгөлүүд рүүгээ хуулдаг. Мөн та `Safari Scripts`-ийг шууд синк хийж, өргөтгөл юу харж байгааг шалгаж болно:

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

## Safari хэрэглэгчийн скрипт (`*.user.js`)

`Safari Scripts` доторх `.user.js` файл нь стандарт хөтчийн API-уудыг ашиглан Safari дотор шууд ажилладаг.

- **Тохирох сайтууд дээр автоматаар ажиллах**: `@match` эсвэл `@include` (мөн нэмэлтээр `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`) бүхий `// ==UserScript==` толгой хэсгийг нэмнэ.
- **Цэснээс хүссэн үедээ ажиллуулах**: `@match` болон `@include`-ийг орхино. Скрипт нь зөвхөн Safari-ийн өргөтгөлийн цэснээс сонгосон үед ажиллах бөгөөд `return` хийсэн зүйл нь цэсэнд харагдана.
- **Cove руу шилжүүлэх**: хуудасны скрипт нь төхөөрөмжийн API-г шууд ашиглаж чадахгүй тул cove.run('script.py', data) дуудаж Cove-ийг нээгээд одоогийн хуудас болон таны нэмэлт `data`-тай хамт `Safari Scripts` доторх Cove скриптийг ажиллуулна.

Үүнийг `Safari Scripts/reading_mode.user.js` нэрээр хадгална уу:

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

**Тохиргоо › Аппууд › Safari › Өргөтгөлүүд › Cove** хэсэгт өргөтгөлийг нэг удаа асааж, хүссэн сайтууд дээрээ зөвшөөрнө үү.

## Одоогийн Safari хуудсан дээр Cove скрипт ажиллуулах

`Safari Scripts` доторх аливаа `.py`, `.mjs`, `.js`, `.ts` эсвэл `.sh` скрипт нь Safari-ийн хуудасны цэс › **Cove** хэсэгт харагдана. Үүнийг сонгосноор хуудасны URL, гарчиг, сонгосон текст, энгийн текст болон HTML (тус бүр 1 MB хүртэл)-ийг Cove руу илгээж скриптийг ажиллуулна.

Хуудсыг `extension.safari.getInput`-аар уншиж, Safari руу буцахад хуудсан дээр ажиллах хураангуй (мөн нэмэлт JavaScript)-ийг `extension.safari.setResult`-аар илгээнэ:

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

## Аль ч аппаас хуваалцсан зүйлсийг боловсруулах (`Share Scripts`)

Cove хавтасны дээд хэсэгт байрлах `Share Scripts` дотор скриптээ хийгээд, хуваалцах өргөтгөл үүнийг таньж авахын тулд Cove-оос нэг удаа гарна уу.

1. Зураг, Safari, Тэмдэглэл эсвэл Файлууд апп дотроос **Хуваалцах** › **Cove** (анх удаа **Дэлгэрэнгүй** доор байгаа) дээр товшиж скриптээ сонгоно уу.
2. Хуваалцах хуудас зүйлсийг хадгалаад Cove-ийг нээхийг сануулна (iOS-ийн хуваалцах өргөтгөл нь өөрөө апп солих боломжгүй).
3. Cove-ийг нээнэ үү: 5 минутаас бага хугацаа өнгөрсөн бол таны скрипт шууд ажиллана; 5 минутаас 24 цагийн хооронд бол Cove эхлээд асууна.

Хуваалцсан зүйлсийг `extension.share.getInput`-аар уншина. Зүйл бүр `type` (`"text"`, `"url"`, `"image"` эсвэл `"file"`) талбартай. Зураг болон файлууд `~/Cove SDK/Shared` дотор хуулагдана:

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

## Бэлэн жишээнүүд

Cove нь **Examples › cove-sdk** дотор бүрэн жишээнүүдийг агуулдаг:

- `Safari Scripts/reading_mode.user.js`: Wikipedia нийтлэлүүдийн загварыг өөрчилж, Хадгалах товч нэмнэ.
- `Safari Scripts/word_count.user.js`: Safari-ийн өргөтгөлийн цэснээс хүссэн үедээ үг тоолно.
- `Safari Scripts/page_to_markdown.py`: одоогийн Safari хуудас болон сонголтыг Markdown хэлбэрээр хадгалж, Safari дээр мэдэгдэл харуулна.
- `Share Scripts/share_inbox.py`: хуваалцсан текст, холбоос, зураг, файлуудыг `Share Inbox/Share Inbox.md` рүү нэмж бичнэ.

Эдгээр хоёр хавтсыг Cove хавтасны дээд хэсэгт хуулаад, туршиж үзэхийн тулд Cove-оос нэг удаа гарна уу. Дэлгэрэнгүй мэдээлэл: [extension.safari](../reference/extension.md#extension.safari.getInput) болон [extension.share](../reference/extension.md#extension.share.getInput).

# Вэб хуудсыг Markdown болгон хадгалах

`web.evaluate` нь хуудсыг далд ачаалж, дотор нь таны JavaScript-ийг ажиллуулдаг; тэнд байгаа жижиг скрипт нь нийтлэлийг Markdown болгон хувиргаж, харин таны Python эсвэл Node скрипт үүнийг файл болгон хадгална.

## Та юу бүтээх вэ

`save_page.py https://example.com/post` нь Cove-ийн хавтсанд `Clippings/<page title>.md` файлыг бичнэ: гарчиг, хаяг болон нийтлэлийн толгой хэсэг, догол мөр, жагсаалт, холбоос, кодыг агуулна.

Товчлол ашиглахгүйгээр Safari-ийн өргөтгөлийн цэс эсвэл iOS-ийн хуваалцах хуудаснаас скриптийг шууд ажиллуулах бол [Safari болон Хуваалцах хуудаснаас скрипт ажиллуулах](safari-and-share.md) хэсгийг үзнэ үү. Доорх нь `web.evaluate`-ээр холбоосыг ард талд татах үед ашиглах товчлолын арга юм.

## Танд юу хэрэгтэй вэ

- iPhone эсвэл iPad дээрх Cove, мөн сүлжээ.
- Зөвшөөрөл шаардлагагүй.

## Хуудасны скрипт

`web.evaluate` нь JavaScript-ийг ачаалагдсан хуудасны доторх async функцийн үндсэн хэсэг болгон ажиллуулж, `return` хийсэн утгыг нь буцаана. Үүнийг `Scripts/page-to-markdown.js` нэрээр хадгална уу; Python болон Node скрипт хоёулаа үүнийг ашиглана.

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

Үүнийг зориуд богино хийсэн. JavaScript-ээр өөрийгөө бүтээдэг хуудсуудад скрипт ажиллахаас өмнө хүлээх CSS селектор болох `wait_for` (Python) эсвэл `waitFor` (Node) шаардлагатай байж болно.

<a id="in-python"></a>

## Python дээрх скрипт

Үүнийг `Scripts/save_page.py` нэрээр хадгална уу.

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

Хуудас нь дараах дарааллаар орж ирнэ: эхний аргумент, товчлолын оролт, эсвэл дэлгэц дээрх асуулт. Хэрэв та Цуцлах товчийг дарвал `ui.prompt` нь `None` буцаана.

Хэрэв та Python-ы өөрийн хэрэгслийг илүүд үзвэл `cove.web.get_html(url=...)` нь JavaScript ажилласны дараах хуудасны HTML-ийг буцаадаг бөгөөд Beautiful Soup (урьдчилан суулгасан) ашиглан задалж болно.

<a id="in-node"></a>

## Node дээрх скрипт

Үүнийг `Scripts/save-page.mjs` нэрээр хадгална уу.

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

## Ажиллуулах

Cove-ийн терминал дээр, Cove-ийн хавтаснаас:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Эсвэл скриптийг нээгээд Ажиллуулах товчийг дарна уу: энэ нь хаягийг асуух болно.

## Safari-ийн хуваалцах цэснээс

Товчлол нь хуваалцах цэсэнд байрлаж, хуудсыг таны скрипт рүү дамжуулж чадна:

1. Shortcuts дотор шинэ товчлол үүсгэнэ үү. Түүний дэлгэрэнгүй хэсэгт **Show in Share Sheet**-ийг асааж, URL хүлээн авахыг зөвшөөрнө үү.
2. Cove-ийн **Run Shell Command** үйлдлийг нэмнэ үү. Команд: `python3 Scripts/save_page.py`. Оролт: Shortcut Input.
3. Хүсвэл хадгалсан файлын замыг харахын тулд Show Result-ийг нэмнэ үү.

Safari дээр Хуваалцах товчийг дарж товчлолыг сонгоно уу. Команд нь Cove-ийг нээхгүйгээр Cove-ийн хавтсанд ажиллана. Скрипт нь хаягийг `shortcuts.getInput()`-аар уншиж, замыг `shortcuts.set_output()`-аар буцаана. Дэлгэрэнгүйг [Shortcuts-оос скрипт ажиллуулах](shortcuts.md) хэсгээс үзнэ үү.

Хуваалцах цэснээс ажиллах үед скриптэд цонх байхгүй тул `ui.prompt` нь `needs-foreground` алдаагаар унах болно. Энэ нь зөвхөн ямар ч хаяг орж ирээгүй үед л хүрнэ.

## Өөр газар хуулбар хадгалах

Та үүнийг Cove дотор ажиллуулах үед файлаа мөн санал болгож болно:

- `cove.data.file_export.save(path=str(path))` нь Файл апп-ийн аль ч газарт хуулбарыг хадгалах боломжийг олгоно.
- `cove.device.share_sheet.share(paths=[str(path)])` нь хуваалцах хуудсыг нээнэ (Тэмдэглэл, Мэйл, AirDrop).

Хоёулаа дэлгэц дээр Cove нээлттэй байхыг шаарддаг бөгөөд таныг хаах үед `None` буцаана.

## Юу буруу болж болох вэ

- `timeout`: хуудас хугацаандаа ачаалж амжаагүй. `timeout`-ийг (290 секунд хүртэл) нэмэгдүүлэх эсвэл сүлжээгээ шалгана уу.
- `busy`: нэг дор дөрвөөс олон `web.*` хуудас ачаалагдаж байна. Түр хүлээгээд дахин оролдоно уу.
- `invalid-input`: хаяг нь http эсвэл https холбоос биш байна.
- Markdown нь хоосон эсвэл дотор нь цэс орсон байна: хуудас нь текстээ `article` болон `main`-ээс гадуур хадгалдаг. Хуудасны скриптийн эхний мөрийг зөв CSS селектороор солино уу.

## Дараагийн алхмууд

- Илүү богино жишээ: Cove-ийн Жишээнүүдийн `cove-sdk` хавтсанд байгаа `web_summary.mjs` нь `web.evaluate`-ээр хуудасны гарчиг болон текстийг авч, төхөөрөмж дээр хураангуйлдаг.
- Оронд нь хуудасны зургийг авах: [web.screenshot](../reference/web.md#web.screenshot).
- Хадгалсан текстийг төхөөрөмж дээр хураангуйлах: [Санах ойн самбарыг хураангуйлах](summarize-clipboard.md).

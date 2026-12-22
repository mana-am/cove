# Veb-sahifani Markdown sifatida saqlash

`web.evaluate` sahifani ko‘rinmas holda yuklaydi va unda JavaScript kodingizni ishga tushiradi; u yerdagi kichik skript maqolani Markdown'ga o‘giradi, Python yoki Node skriptingiz esa uni fayl sifatida saqlaydi.

## Nima yaratasiz

`save_page.py https://example.com/post` buyrug‘i Cove jildiga `Clippings/<page title>.md` faylini yozadi: sarlavha, manzil hamda maqolaning sarlavhalari, xatboshilari, ro‘yxatlari, havolalari va kodi.

Tezkor buyruqsiz to‘g‘ridan-to‘g‘ri Safari kengaytmalar menyusidan yoki iOS ulashish varag‘idan skriptni ishga tushirish uchun [Safari va Ulashish varag‘idan skriptlarni ishga tushirish](safari-and-share.md) sahifasiga qarang. Quyida `web.evaluate` havolani fonda yuklashini xohlaganingizda ishlatiladigan tezkor buyruq usuli keltirilgan.

## Sizga kerak bo‘ladi

- iPhone yoki iPad'da Cove va tarmoqqa ulanish.
- Ruxsatnomalar talab qilinmaydi.

## Sahifa skripti

`web.evaluate` JavaScript'ni yuklangan sahifa ichida asinxron funksiya tanasi sifatida ishga tushiradi va `return` qilgan qiymatini qaytaradi. Buni `Scripts/page-to-markdown.js` sifatida saqlang; Python va Node skriptlarining ikkalasi ham undan foydalanadi.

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

U ataylab qisqa qilingan. O‘zini JavaScript yordamida quradigan sahifalar uchun `wait_for` (Python) yoki `waitFor` (Node) kerak bo‘lishi mumkin: ya'ni skript ishga tushishidan oldin kutiladigan CSS selektori.

<a id="in-python"></a>

## Python'dagi skript

Uni `Scripts/save_page.py` sifatida saqlang.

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

Sahifa quyidagi tartibda olinadi: birinchi argument, tezkor buyruq kirishi yoki ekrandagi savol. Bekor qilish tugmasini bossangiz, `ui.prompt` `None` qaytaradi.

Agar Python'ning o‘z vositalarini afzal ko‘rsangiz, `cove.web.get_html(url=...)` JavaScript ishga tushgandan keyingi sahifa HTML'ini qaytaradi va Beautiful Soup (oldindan o‘rnatilgan) uni tahlil qilishi mumkin.

<a id="in-node"></a>

## Node'dagi skript

Uni `Scripts/save-page.mjs` sifatida saqlang.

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

## Ishga tushirish

Cove terminalida, Cove jildidan turib:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Yoki skriptni ochib, Ishga tushirish tugmasini bosing: u manzilni so‘raydi.

## Safari'ning ulashish menyusidan

Tezkor buyruq ulashish menyusida turib, sahifani skriptingizga uzatishi mumkin:

1. Tezkor buyruqlar ilovasida yangi tezkor buyruq yarating. Uning tafsilotlarida **Ulashish varag‘ida ko‘rsatish**ni yoqing va URL manzillarini qabul qilishiga ruxsat bering.
2. Cove'ning **Run Shell Command** amalini qo‘shing. Buyruq: `python3 Scripts/save_page.py`. Kirish: Tezkor buyruq kirishi.
3. Ixtiyoriy ravishda saqlangan fayl yo‘lini ko‘rish uchun Natijani ko‘rsatish amalini qo‘shing.

Safari'da Ulashish tugmasini bosing va tezkor buyruqni tanlang. Buyruq Cove'ni ochmasdan Cove jildida ishga tushadi. Skript manzilni `shortcuts.getInput()` bilan o‘qiydi va yo‘lni `shortcuts.set_output()` bilan qaytaradi. Batafsil ma'lumot [Tezkor buyruqlardan skriptlarni ishga tushirish](shortcuts.md) sahifasida.

Ulashish menyusidan ishga tushganda skriptning oynasi bo‘lmaydi, shuning uchun `ui.prompt` `needs-foreground` xatosi bilan muvaffaqiyatsiz tugaydi. Unga faqat hech qanday manzil kelmaganda murojaat qilinadi.

## Boshqa joyda nusxasini saqlash

Uni Cove'da ishga tushirganingizda, faylni taklif qilishingiz ham mumkin:

- `cove.data.file_export.save(path=str(path))` Fayllar ilovasining istalgan joyiga nusxasini saqlash imkonini beradi.
- `cove.device.share_sheet.share(paths=[str(path)])` ulashish varag‘ini (Qaydlar, Pochta, AirDrop) ochadi.

Ikkalasi ham ekranda Cove ochiq bo‘lishini talab qiladi va ularni yopganingizda `None` qaytaradi.

## Nima xato ketishi mumkin

- `timeout`: sahifa o‘z vaqtida yuklanmadi. `timeout` qiymatini oshiring (290 soniyagacha) yoki tarmoqni tekshiring.
- `busy`: bir vaqtning o‘zida to‘rttadan ortiq `web.*` sahifasi yuklanmoqda. Biroz kuting va qayta urinib ko‘ring.
- `invalid-input`: manzil http yoki https havolasi emas.
- Markdown bo‘sh yoki unda menyular bor: sahifa o‘z matnini `article` va `main`dan tashqarida saqlaydi. Sahifa skriptining birinchi qatorini to‘g‘ri CSS selektoriga o‘zgartiring.

## Keyingi qadamlar

- Qisqaroq misol: Cove Misollarining `cove-sdk` jildidagi `web_summary.mjs` `web.evaluate` yordamida sahifa sarlavhasi va matnini oladi hamda qurilmada uning qisqacha mazmunini chiqaradi.
- Buning o‘rniga sahifaning rasmini oling: [web.screenshot](../reference/web.md#web.screenshot).
- Saqlangan matnning qisqacha mazmunini qurilmada chiqaring: [Vaqtinchalik xotira mazmunini qisqartirish](summarize-clipboard.md).

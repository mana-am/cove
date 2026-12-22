# Safari va Ulashish varag‘idan skriptlarni ishga tushirish

Cove ikkita iOS kengaytmasini o‘z ichiga oladi: **Safari kengaytmasi** (veb-sahifalarni o‘zgartiradigan foydalanuvchi skriptlari va joriy sahifada ishlaydigan Cove skriptlari uchun) hamda **Ulashish kengaytmasi** (har qanday ilovadan matn, havola, rasm va fayllarni skriptlaringizga yuborish uchun).

## Skriptlar qayerda saqlanadi

Skriptlaringizni Cove jildining yuqori qismidagi ikkita jildga joylashtiring (Fayllar ilovasida On My iPhone/iPad › Cove):

- `Safari Scripts`: Safari uchun skriptlar (`*.user.js` sahifa skriptlari va `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove skriptlari).
- `Share Scripts`: iOS ulashish varag‘ida taklif qilinadigan Cove skriptlari.

Cove’dan har safar chiqqaningizda, Cove skriptlar ro‘yxati va `*.user.js` fayllarini o‘z kengaytmalariga nusxalaydi. Shuningdek, `Safari Scripts` jildini darhol sinxronlash va kengaytma nimalarni ko‘rayotganini tekshirish mumkin:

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

## Safari foydalanuvchi skriptlari (`*.user.js`)

`Safari Scripts` jildidagi `.user.js` fayli standart brauzer API’lari bilan to‘g‘ridan-to‘g‘ri Safari ichida ishlaydi.

- **Mos saytlarda avtomatik**: `@match` yoki `@include` (shuningdek, ixtiyoriy `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`) bilan `// ==UserScript==` sarlavhasini qo‘shing.
- **Menyudan so‘rov bo‘yicha**: `@match` va `@include` qatorlarini qoldirib keting. Skript faqat Safari kengaytma menyusidan tanlanganingizda ishlaydi va u `return` qilgan narsa menyuda ko‘rsatiladi.
- **Cove’ga uzatish**: sahifa skripti qurilma API’laridan to‘g‘ridan-to‘g‘ri foydalana olmaydi, shuning uchun Cove’ni ochish va joriy sahifa hamda qo‘shimcha `data` bilan `Safari Scripts` ichidagi Cove skriptini ishga tushirish uchun cove.run('script.py', data) ni chaqiring.

Buni `Safari Scripts/reading_mode.user.js` sifatida saqlang:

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

Kengaytmani bir marta **Sozlamalar › Ilovalar › Safari › Kengaytmalar › Cove** bo‘limida yoqing va kerakli saytlarda ruxsat bering.

## Joriy Safari sahifasida Cove skriptini ishga tushirish

`Safari Scripts` jildidagi har qanday `.py`, `.mjs`, `.js`, `.ts` yoki `.sh` skripti Safari sahifa menyusi › **Cove** bo‘limida ko‘rinadi. Uni tanlash sahifaning URL manzili, sarlavhasi, belgilangan matni, oddiy matni va HTML kodini (har biri 1 MB gacha) Cove’ga yuboradi va skriptni ishga tushiradi.

Sahifani `extension.safari.getInput` bilan o‘qing va Safari’ga qaytganingizda sahifada ishga tushadigan qisqacha ma’lumotni (hamda ixtiyoriy JavaScript kodini) `extension.safari.setResult` bilan yuboring:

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

## Har qanday ilovadan ulashilgan elementlarni qayta ishlash (`Share Scripts`)

Cove jildining yuqori qismidagi `Share Scripts` jildiga skript joylashtiring, so‘ngra ulashish kengaytmasi undan xabardor bo‘lishi uchun Cove’dan bir marta chiqing.

1. Photos, Safari, Notes yoki Files ilovasida **Ulashish** › **Cove** (birinchi marta **Yana** ostida) tugmasini bosing va skriptingizni tanlang.
2. Ulashish varag‘i elementlarni saqlaydi va Cove’ni ochishni aytadi (iOS ulashish kengaytmalari ilovalarni mustaqil almashtira olmaydi).
3. Cove’ni oching: agar 5 daqiqadan kam vaqt o‘tgan bo‘lsa, skriptingiz darhol ishga tushadi; 5 daqiqadan 24 soatgacha bo‘lsa, Cove avval so‘raydi.

Ulashilgan elementlarni `extension.share.getInput` bilan o‘qing. Har bir elementda `type` (`"text"`, `"url"`, `"image"` yoki `"file"`) mavjud. Rasmlar va fayllar `~/Cove SDK/Shared` jildiga nusxalanadi:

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

## Tayyor namunalar

Cove **Examples › cove-sdk** bo‘limida to‘liq namunalarni taqdim etadi:

- `Safari Scripts/reading_mode.user.js`: Wikipedia maqolalarining ko‘rinishini yangilaydi va Save tugmasini qo‘shadi.
- `Safari Scripts/word_count.user.js`: Safari kengaytma menyusidan so‘rov bo‘yicha so‘zlarni sanaydi.
- `Safari Scripts/page_to_markdown.py`: joriy Safari sahifasi va belgilangan qismni Markdown sifatida saqlaydi hamda Safari’da bildirishnoma ko‘rsatadi.
- `Share Scripts/share_inbox.py`: ulashilgan matn, havola, rasm va fayllarni `Share Inbox/Share Inbox.md` fayliga qo‘shadi.

Ularni sinab ko‘rish uchun ushbu ikki jildni Cove jildining yuqori qismiga nusxalang va Cove’dan bir marta chiqing. Batafsil ma’lumot: [extension.safari](../reference/extension.md#extension.safari.getInput) va [extension.share](../reference/extension.md#extension.share.getInput).

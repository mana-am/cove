# รันสคริปต์จาก Safari และแผ่นงานแชร์

Cove มาพร้อมส่วนขยาย iOS สองตัว: **ส่วนขยาย Safari** (สำหรับสคริปต์ผู้ใช้ที่ปรับแต่งหน้าเว็บและสคริปต์ Cove ที่ทำงานบนหน้าปัจจุบัน) และ**ส่วนขยายแชร์** (สำหรับส่งข้อความ ลิงก์ รูปภาพ และไฟล์จากแอปใดก็ได้ไปยังสคริปต์ของคุณ)

## ตำแหน่งที่เก็บสคริปต์

วางสคริปต์ของคุณในสองโฟลเดอร์ที่ระดับบนสุดของโฟลเดอร์ Cove (ใน iPhone/iPad ของฉัน › Cove ในแอปไฟล์):

- `Safari Scripts`: สคริปต์สำหรับ Safari (สคริปต์หน้าเว็บ `*.user.js` และสคริปต์ Cove แบบ `.py`, `.mjs`, `.js`, `.ts`, `.sh`)
- `Share Scripts`: สคริปต์ Cove ที่แสดงในแผ่นงานแชร์ของ iOS

ทุกครั้งที่คุณออกจาก Cove แอปจะคัดลอกรายการสคริปต์และไฟล์ `*.user.js` ไปยังส่วนขยาย คุณยังสามารถซิงค์ `Safari Scripts` ได้ทันทีและตรวจสอบสิ่งที่ส่วนขยายมองเห็น:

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

## สคริปต์ผู้ใช้ Safari (`*.user.js`)

ไฟล์ `.user.js` ใน `Safari Scripts` จะทำงานโดยตรงภายใน Safari ด้วย API มาตรฐานของเบราว์เซอร์

- **ทำงานอัตโนมัติบนเว็บไซต์ที่ตรงกัน**: เพิ่มส่วนหัว `// ==UserScript==` พร้อม `@match` หรือ `@include` (และเลือกใส่ `@exclude`, `@exclude-match`, `@run-at`, `@inject-into` ได้)
- **เรียกใช้ตามต้องการจากเมนู**: ไม่ต้องใส่ `@match` และ `@include` สคริปต์จะทำงานเมื่อคุณเลือกจากเมนูส่วนขยายของ Safari เท่านั้น และค่าที่ `return` ออกมาจะแสดงในเมนู
- **ส่งต่อให้ Cove**: สคริปต์หน้าเว็บไม่สามารถใช้ API ของอุปกรณ์ได้โดยตรง ให้เรียก cove.run('script.py', data) เพื่อเปิด Cove และรันสคริปต์ Cove ใน `Safari Scripts` พร้อมหน้าเว็บปัจจุบันและ `data` เพิ่มเติมของคุณ

บันทึกไฟล์นี้เป็น `Safari Scripts/reading_mode.user.js`:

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

เปิดใช้งานส่วนขยายหนึ่งครั้งใน **การตั้งค่า › แอป › Safari › ส่วนขยาย › Cove** แล้วอนุญาตให้ทำงานบนเว็บไซต์ที่คุณต้องการ

## รันสคริปต์ Cove บนหน้า Safari ปัจจุบัน

สคริปต์ `.py`, `.mjs`, `.js`, `.ts` หรือ `.sh` ใดๆ ใน `Safari Scripts` จะปรากฏในเมนูหน้าเว็บของ Safari › **Cove** เมื่อเลือกแล้ว ระบบจะส่ง URL, ชื่อเรื่อง, ข้อความที่เลือก, ข้อความธรรมดา และ HTML ของหน้าเว็บ (อย่างละไม่เกิน 1 MB) ไปยัง Cove แล้วรันสคริปต์

อ่านข้อมูลหน้าเว็บด้วย `extension.safari.getInput` และส่งสรุปผล (พร้อม JavaScript ที่จะรันกลับในหน้าเว็บเมื่อคุณกลับไปที่ Safari ได้ตามต้องการ) ด้วย `extension.safari.setResult`:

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

## จัดการรายการที่แชร์จากแอปใดก็ได้ (`Share Scripts`)

วางสคริปต์ไว้ใน `Share Scripts` ที่ระดับบนสุดของโฟลเดอร์ Cove จากนั้นออกจาก Cove หนึ่งครั้งเพื่อให้ส่วนขยายแชร์รับรู้

1. ในรูปภาพ, Safari, โน้ต หรือแอปไฟล์ แตะ **แชร์** › **Cove** (อยู่ใต้ **เพิ่มเติม** ในครั้งแรก) แล้วเลือกสคริปต์ของคุณ
2. แผ่นงานแชร์จะบันทึกรายการและแจ้งให้เปิด Cove (ส่วนขยายแชร์ของ iOS ไม่สามารถสลับแอปเองได้)
3. เปิด Cove: หากยังไม่เกิน 5 นาที สคริปต์จะรันทันที หากอยู่ระหว่าง 5 นาทีถึง 24 ชั่วโมง Cove จะถามก่อน

อ่านรายการที่แชร์ด้วย `extension.share.getInput` แต่ละรายการจะมี `type` (`"text"`, `"url"`, `"image"` หรือ `"file"`) รูปภาพและไฟล์จะถูกคัดลอกไปยัง `~/Cove SDK/Shared`:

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

## ตัวอย่างสำเร็จรูป

Cove มีตัวอย่างฉบับสมบูรณ์ให้ใน **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: จัดสไตล์บทความ Wikipedia ใหม่และเพิ่มปุ่มบันทึก
- `Safari Scripts/word_count.user.js`: นับคำตามต้องการจากเมนูส่วนขยายของ Safari
- `Safari Scripts/page_to_markdown.py`: บันทึกหน้า Safari ปัจจุบันและข้อความที่เลือกเป็น Markdown พร้อมแสดงแถบแจ้งเตือนกลับใน Safari
- `Share Scripts/share_inbox.py`: ต่อท้ายข้อความ ลิงก์ รูปภาพ และไฟล์ที่แชร์ลงใน `Share Inbox/Share Inbox.md`

คัดลอกสองโฟลเดอร์นั้นไปไว้ที่ระดับบนสุดของโฟลเดอร์ Cove แล้วออกจาก Cove หนึ่งครั้งเพื่อทดลองใช้งาน ดูรายละเอียดเพิ่มเติมได้ที่ [extension.safari](../reference/extension.md#extension.safari.getInput) และ [extension.share](../reference/extension.md#extension.share.getInput)

# บันทึกหน้าเว็บเป็น Markdown

`web.evaluate` จะโหลดหน้าเว็บในเบื้องหลังและรัน JavaScript ของคุณในหน้านั้น สคริปต์ขนาดเล็กในหน้าเว็บจะแปลงบทความเป็น Markdown จากนั้นสคริปต์ Python หรือ Node ของคุณจะบันทึกเป็นไฟล์

## สิ่งที่คุณจะได้สร้าง

`save_page.py https://example.com/post` จะเขียนไฟล์ `Clippings/<page title>.md` ลงในโฟลเดอร์ของ Cove ซึ่งประกอบด้วยชื่อเรื่อง ที่อยู่เว็บ รวมถึงหัวข้อ ย่อหน้า รายการ ลิงก์ และโค้ดของบทความ

หากต้องการรันสคริปต์โดยตรงจากเมนูส่วนขยายของ Safari หรือแผ่นแชร์ของ iOS โดยไม่ต้องใช้คำสั่งลัด โปรดดูที่ [รันสคริปต์จาก Safari และแผ่นแชร์](safari-and-share.md) ด้านล่างนี้เป็นวิธีใช้คำสั่งลัดเมื่อคุณต้องการให้ `web.evaluate` ดึงข้อมูลลิงก์ในเบื้องหลัง

## สิ่งที่ต้องมี

- Cove บน iPhone หรือ iPad และการเชื่อมต่อเครือข่าย
- ไม่ต้องขอสิทธิ์ใดๆ

## สคริปต์หน้าเว็บ

`web.evaluate` จะรัน JavaScript ในรูปแบบเนื้อหาของฟังก์ชัน async ภายในหน้าเว็บที่โหลด และส่งค่าที่ `return` กลับออกมา บันทึกโค้ดนี้เป็น `Scripts/page-to-markdown.js` ซึ่งทั้งสคริปต์ Python และ Node จะเรียกใช้งานไฟล์นี้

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

สคริปต์นี้ตั้งใจเขียนให้สั้นกระชับ หน้าเว็บที่สร้างเนื้อหาด้วย JavaScript อาจต้องใช้ `wait_for` (Python) หรือ `waitFor` (Node) เพื่อระบุ CSS selector ที่ต้องรอก่อนสคริปต์จะเริ่มทำงาน

<a id="in-python"></a>

## สคริปต์ใน Python

บันทึกเป็น `Scripts/save_page.py`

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

สคริปต์จะรับหน้าเว็บตามลำดับดังนี้: อาร์กิวเมนต์ตัวแรก, อินพุตจากคำสั่งลัด หรือคำถามบนหน้าจอ `ui.prompt` จะคืนค่า `None` เมื่อคุณแตะยกเลิก

หากคุณถนัดใช้เครื่องมือของ Python เอง `cove.web.get_html(url=...)` จะคืนค่า HTML ของหน้าเว็บหลังจากรัน JavaScript แล้ว และสามารถใช้ Beautiful Soup (ที่ติดตั้งไว้ล่วงหน้า) เพื่อแยกข้อมูลได้

<a id="in-node"></a>

## สคริปต์ใน Node

บันทึกเป็น `Scripts/save-page.mjs`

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

## การรันสคริปต์

ในเทอร์มินัลของ Cove จากโฟลเดอร์ของ Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

หรือเปิดสคริปต์แล้วแตะ Run ระบบจะถามหาที่อยู่เว็บ

## จากเมนูแชร์ของ Safari

คุณสามารถวางคำสั่งลัดไว้ในเมนูแชร์เพื่อส่งหน้าเว็บให้สคริปต์ได้:

1. ในแอปคำสั่งลัด ให้สร้างคำสั่งลัดใหม่ ในรายละเอียด ให้เปิด **แสดงในแผ่นแชร์** และตั้งค่าให้รับ URL ได้
2. เพิ่มการทำงาน **Run Shell Command** ของ Cove คำสั่ง: `python3 Scripts/save_page.py` อินพุต: ข้อมูลเข้าคำสั่งลัด
3. สามารถเพิ่มการทำงานแสดงผลลัพธ์เพิ่มเติมได้ เพื่อดูพาธของไฟล์ที่บันทึก

ใน Safari ให้แตะแชร์แล้วเลือกคำสั่งลัด คำสั่งจะทำงานในโฟลเดอร์ของ Cove โดยไม่ต้องเปิดแอป Cove ขึ้นมา สคริปต์จะอ่านที่อยู่เว็บด้วย `shortcuts.getInput()` และส่งคืนพาธด้วย `shortcuts.set_output()` ดูเพิ่มเติมได้ที่ [รันสคริปต์จากคำสั่งลัด](shortcuts.md)

เมื่อรันจากเมนูแชร์ สคริปต์จะไม่มีหน้าต่างแสดงผล ดังนั้น `ui.prompt` จะล้มเหลวด้วย `needs-foreground` ซึ่งจะเข้าเงื่อนไขนี้เฉพาะเมื่อไม่มีที่อยู่เว็บส่งเข้ามาเท่านั้น

## เก็บสำเนาไว้ที่อื่น

เมื่อรันใน Cove คุณยังสามารถส่งออกไฟล์ได้ด้วย:

- `cove.data.file_export.save(path=str(path))` ให้คุณบันทึกสำเนาไว้ที่ใดก็ได้ในแอปไฟล์
- `cove.device.share_sheet.share(paths=[str(path)])` เปิดแผ่นแชร์ (โน้ต, เมล, AirDrop)

ทั้งสองวิธีต้องเปิด Cove อยู่บนหน้าจอ และจะคืนค่า `None` เมื่อคุณปิดหน้าต่าง

## สิ่งที่อาจเกิดข้อผิดพลาด

- `timeout`: หน้าเว็บโหลดไม่ทันเวลา ให้เพิ่มค่า `timeout` (สูงสุด 290 วินาที) หรือตรวจสอบเครือข่าย
- `busy`: มีหน้า `web.*` กำลังโหลดพร้อมกันมากกว่าสี่หน้า ให้รอสักครู่แล้วลองใหม่
- `invalid-input`: ที่อยู่ไม่ใช่ลิงก์ http หรือ https
- Markdown ว่างเปล่าหรือมีเมนูติดมาด้วย: หน้าเว็บเก็บข้อความไว้นอก `article` และ `main` ให้เปลี่ยนบรรทัดแรกของสคริปต์หน้าเว็บเป็น CSS selector ที่ถูกต้อง

## ขั้นตอนถัดไป

- ตัวอย่างที่สั้นกว่า: `web_summary.mjs` ในโฟลเดอร์ `cove-sdk` ของตัวอย่างใน Cove จะดึงชื่อเรื่องและข้อความของหน้าเว็บด้วย `web.evaluate` แล้วสรุปผลบนอุปกรณ์
- ถ่ายภาพหน้าเว็บแทน: [web.screenshot](../reference/web.md#web.screenshot)
- สรุปข้อความที่บันทึกไว้บนอุปกรณ์: [สรุปข้อความในคลิปบอร์ด](summarize-clipboard.md)

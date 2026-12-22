# ບັນທຶກໜ້າເວັບເປັນ Markdown

`web.evaluate` ຈະໂຫຼດໜ້າເວັບຢູ່ເບື້ອງຫຼັງ ແລະ ຣັນ JavaScript ຂອງທ່ານໃນໜ້ານັ້ນ; ສະຄຣິບສັ້ນໆຢູ່ໃນນັ້ນຈະປ່ຽນບົດຄວາມເປັນ Markdown, ແລະ ສະຄຣິບ Python ຫຼື Node ຂອງທ່ານຈະບັນທຶກມັນເປັນໄຟລ໌.

## ສິ່ງທີ່ທ່ານຈະສ້າງ

`save_page.py https://example.com/post` ຈະຂຽນໄຟລ໌ `Clippings/<page title>.md` ໄວ້ໃນໂຟນເດີຂອງ Cove: ເຊິ່ງປະກອບມີຊື່ເລື່ອງ, ທີ່ຢູ່ເວັບ ແລະ ຫົວຂໍ້, ຫຍໍ້ໜ້າ, ລາຍການ, ລິ້ງ ແລະ ໂຄ້ດຂອງບົດຄວາມ.

ເພື່ອຣັນສະຄຣິບໂດຍກົງຈາກເມນູສ່ວນຂະຫຍາຍຂອງ Safari ຫຼື ແຜ່ນແຊຣ໌ຂອງ iOS ໂດຍບໍ່ຕ້ອງໃຊ້ຄຳສັ່ງລັດ, ໃຫ້ເບິ່ງທີ່ [ຣັນສະຄຣິບຈາກ Safari ແລະ ແຜ່ນແຊຣ໌](safari-and-share.md). ຂ້າງລຸ່ມນີ້ແມ່ນວິທີໃຊ້ຄຳສັ່ງລັດເມື່ອທ່ານຕ້ອງການໃຫ້ `web.evaluate` ດຶງຂໍ້ມູນລິ້ງໃນພື້ນຫຼັງ.

## ສິ່ງທີ່ທ່ານຕ້ອງການ

- Cove ໃນ iPhone ຫຼື iPad, ແລະ ເຄືອຂ່າຍອິນເຕີເນັດ.
- ບໍ່ຈຳເປັນຕ້ອງມີການອະນຸຍາດ.

## ສະຄຣິບໜ້າເວັບ

`web.evaluate` ຈະຣັນ JavaScript ເປັນຕົວຫຼັກຂອງຟັງຊັນ async ພາຍໃນໜ້າເວັບທີ່ໂຫຼດມາ, ແລະ ສົ່ງຄ່າທີ່ມັນ `return` ກັບຄືນມາ. ບັນທຶກໂຄ້ດນີ້ເປັນ `Scripts/page-to-markdown.js`; ທັງສະຄຣິບ Python ແລະ Node ຈະໃຊ້ໄຟລ໌ນີ້.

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

ມັນສັ້ນໂດຍເຈດຕະນາ. ໜ້າເວັບທີ່ສ້າງຕົວເອງດ້ວຍ JavaScript ອາດຈະຕ້ອງການ `wait_for` (Python) ຫຼື `waitFor` (Node): ເຊິ່ງແມ່ນ CSS selector ເພື່ອລໍຖ້າກ່ອນທີ່ສະຄຣິບຈະຣັນ.

<a id="in-python"></a>

## ສະຄຣິບໃນ Python

ບັນທຶກເປັນ `Scripts/save_page.py`.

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

ໜ້າເວັບຈະມາຈາກ, ຕາມລຳດັບ: ອາກິວເມັນທຳອິດ, ອິນພຸດຂອງຄຳສັ່ງລັດ, ຫຼື ຄຳຖາມໃນໜ້າຈໍ. `ui.prompt` ຈະສົ່ງຄ່າ `None` ກັບຄືນເມື່ອທ່ານແຕະຍົກເລີກ.

ຖ້າທ່ານມັກເຄື່ອງມືຂອງ Python ເອງ, `cove.web.get_html(url=...)` ຈະສົ່ງຄ່າ HTML ຂອງໜ້າເວັບກັບຄືນຫຼັງຈາກ JavaScript ຂອງມັນຣັນແລ້ວ, ແລະ Beautiful Soup (ທີ່ຕິດຕັ້ງມາພ້ອມແລ້ວ) ສາມາດແຍກສ່ວນມັນໄດ້.

<a id="in-node"></a>

## ສະຄຣິບໃນ Node

ບັນທຶກເປັນ `Scripts/save-page.mjs`.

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

## ຣັນມັນ

ໃນເທີມິນອນຂອງ Cove, ຈາກໂຟນເດີຂອງ Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

ຫຼື ເປີດສະຄຣິບແລ້ວແຕະ Run: ມັນຈະຖາມຫາທີ່ຢູ່ເວັບ.

## ຈາກເມນູແຊຣ໌ຂອງ Safari

ຄຳສັ່ງລັດສາມາດຢູ່ໃນເມນູແຊຣ໌ ແລະ ສົ່ງໜ້າເວັບໄປໃຫ້ສະຄຣິບຂອງທ່ານ:

1. ໃນຄຳສັ່ງລັດ, ສ້າງຄຳສັ່ງລັດໃໝ່. ໃນລາຍລະອຽດຂອງມັນ, ເປີດ **Show in Share Sheet** ແລະ ອະນຸຍາດໃຫ້ມັນຮັບ URL.
2. ເພີ່ມຄຳສັ່ງ **Run Shell Command** ຂອງ Cove. ຄຳສັ່ງ: `python3 Scripts/save_page.py`. ອິນພຸດ: Shortcut Input.
3. ທາງເລືອກເພີ່ມເຕີມ: ເພີ່ມ Show Result ເພື່ອເບິ່ງເສັ້ນທາງຂອງໄຟລ໌ທີ່ບັນທຶກໄວ້.

ໃນ Safari, ແຕະແຊຣ໌ ແລະ ເລືອກຄຳສັ່ງລັດ. ຄຳສັ່ງຈະຣັນໃນໂຟນເດີຂອງ Cove ໂດຍບໍ່ຕ້ອງເປີດ Cove. ສະຄຣິບຈະອ່ານທີ່ຢູ່ເວັບດ້ວຍ `shortcuts.getInput()` ແລະ ສົ່ງເສັ້ນທາງກັບຄືນດ້ວຍ `shortcuts.set_output()`. ເບິ່ງເພີ່ມເຕີມໄດ້ທີ່ [ຣັນສະຄຣິບຈາກຄຳສັ່ງລັດ](shortcuts.md).

ຈາກເມນູແຊຣ໌, ສະຄຣິບຈະບໍ່ມີໜ້າຕ່າງ, ດັ່ງນັ້ນ `ui.prompt` ຈະລົ້ມເຫຼວດ້ວຍ `needs-foreground`. ມັນຈະໄປເຖິງຈຸດນັ້ນກໍຕໍ່ເມື່ອບໍ່ມີທີ່ຢູ່ເວັບສົ່ງເຂົ້າມາເທົ່ານັ້ນ.

## ເກັບສຳເນົາໄວ້ບ່ອນອື່ນ

ເມື່ອທ່ານຣັນມັນໃນ Cove, ທ່ານຍັງສາມາດສົ່ງອອກໄຟລ໌ໄດ້:

- `cove.data.file_export.save(path=str(path))` ຊ່ວຍໃຫ້ທ່ານບັນທຶກສຳເນົາໄວ້ບ່ອນໃດກໍໄດ້ໃນແອັບ Files.
- `cove.device.share_sheet.share(paths=[str(path)])` ຈະເປີດແຜ່ນແຊຣ໌ (Notes, Mail, AirDrop).

ທັງສອງຢ່າງນີ້ຕ້ອງເປີດ Cove ຢູ່ໜ້າຈໍ ແລະ ຈະສົ່ງຄ່າ `None` ກັບຄືນເມື່ອທ່ານປິດພວກມັນ.

## ສິ່ງທີ່ອາດຈະຜິດພາດ

- `timeout`: ໜ້າເວັບບໍ່ໄດ້ໂຫຼດທັນເວລາ. ເພີ່ມຄ່າ `timeout` (ສູງສຸດ 290 ວິນາທີ) ຫຼື ກວດສອບເຄືອຂ່າຍ.
- `busy`: ມີໜ້າ `web.*` ຫຼາຍກວ່າສີ່ໜ້າກຳລັງໂຫຼດພ້ອມກັນ. ລໍຖ້າແລ້ວລອງໃໝ່.
- `invalid-input`: ທີ່ຢູ່ເວັບບໍ່ແມ່ນລິ້ງ http ຫຼື https.
- Markdown ຫວ່າງເປົ່າ ຫຼື ມີເມນູຢູ່ໃນນັ້ນ: ໜ້າເວັບເກັບຂໍ້ຄວາມໄວ້ນອກ `article` ແລະ `main`. ໃຫ້ປ່ຽນແຖວທຳອິດຂອງສະຄຣິບໜ້າເວັບເປັນ CSS selector ທີ່ຖືກຕ້ອງ.

## ຂັ້ນຕອນຕໍ່ໄປ

- ຕົວຢ່າງທີ່ສັ້ນກວ່າ: `web_summary.mjs` ໃນໂຟນເດີ `cove-sdk` ຂອງ Examples ໃນ Cove ຈະດຶງຊື່ເລື່ອງ ແລະ ຂໍ້ຄວາມຂອງໜ້າເວັບດ້ວຍ `web.evaluate` ແລະ ສະຫຼຸບມັນຢູ່ໃນອຸປະກອນ.
- ຖ່າຍຮູບໜ້າເວັບແທນ: [web.screenshot](../reference/web.md#web.screenshot).
- ສະຫຼຸບຂໍ້ຄວາມທີ່ບັນທຶກໄວ້ໃນອຸປະກອນ: [ສະຫຼຸບຄລິບບອດ](summarize-clipboard.md).

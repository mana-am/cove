# ເປີດໃຊ້ສະຄຣິບຈາກ Safari ແລະໜ້າຈໍແບ່ງປັນ

Cove ມາພ້ອມກັບສ່ວນຂະຫຍາຍ iOS ສອງຢ່າງຄື: **ສ່ວນຂະຫຍາຍ Safari** (ສຳລັບສະຄຣິບຜູ້ໃຊ້ທີ່ປັບແຕ່ງໜ້າເວັບ ແລະສະຄຣິບ Cove ທີ່ເຮັດວຽກກັບໜ້າປັດຈຸບັນ) ແລະ **ສ່ວນຂະຫຍາຍການແບ່ງປັນ** (ສຳລັບສົ່ງຂໍ້ຄວາມ, ລິ້ງ, ຮູບພາບ ແລະໄຟລ໌ຈາກແອັບໃດກໍໄດ້ໄປຫາສະຄຣິບຂອງທ່ານ).

## ບ່ອນເກັບສະຄຣິບ

ວາງສະຄຣິບຂອງທ່ານໄວ້ໃນສອງໂຟນເດີທີ່ດ້ານເທິງສຸດຂອງໂຟນເດີ Cove (ຢູ່ໃນ iPhone/iPad ຂອງຂ້ອຍ › Cove ໃນແອັບ ໄຟລ໌):

- `Safari Scripts`: ສະຄຣິບສຳລັບ Safari (ສະຄຣິບໜ້າເວັບ `*.user.js` ແລະສະຄຣິບ Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: ສະຄຣິບ Cove ທີ່ສະແດງໃນໜ້າຈໍແບ່ງປັນຂອງ iOS.

ທຸກຄັ້ງທີ່ທ່ານອອກຈາກ Cove, Cove ຈະສຳເນົາລາຍຊື່ສະຄຣິບ ແລະໄຟລ໌ `*.user.js` ໄປຍັງສ່ວນຂະຫຍາຍຂອງມັນ. ທ່ານຍັງສາມາດຊິງຄ໌ `Safari Scripts` ທັນທີ ແລະກວດສອບສິ່ງທີ່ສ່ວນຂະຫຍາຍເຫັນໄດ້:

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

## ສະຄຣິບຜູ້ໃຊ້ Safari (`*.user.js`)

ໄຟລ໌ `.user.js` ໃນ `Safari Scripts` ຈະເຮັດວຽກໂດຍກົງພາຍໃນ Safari ດ້ວຍ API ມາດຕະຖານຂອງບຣາວເຊີ.

- **ອັດຕະໂນມັດໃນເວັບໄຊທີ່ກົງກັນ**: ເພີ່ມສ່ວນຫົວ `// ==UserScript==` ພ້ອມ `@match` ຫຼື `@include` (ບວກກັບ `@exclude`, `@exclude-match`, `@run-at`, `@inject-into` ຖ້າຕ້ອງການ).
- **ຕາມຄວາມຕ້ອງການຈາກເມນູ**: ບໍ່ຕ້ອງໃສ່ `@match` ແລະ `@include`. ສະຄຣິບຈະເຮັດວຽກສະເພາະເມື່ອທ່ານເລືອກມັນໃນເມນູສ່ວນຂະຫຍາຍຂອງ Safari, ແລະສິ່ງໃດກໍຕາມທີ່ມັນ `return` ຈະຖືກສະແດງຢູ່ໃນເມນູ.
- **ສົ່ງຕໍ່ໃຫ້ Cove**: ສະຄຣິບໜ້າເວັບບໍ່ສາມາດໃຊ້ API ຂອງອຸປະກອນໂດຍກົງໄດ້, ດັ່ງນັ້ນໃຫ້ເອີ້ນ cove.run('script.py', data) ເພື່ອເປີດ Cove ແລະເປີດໃຊ້ສະຄຣິບ Cove ໃນ `Safari Scripts` ພ້ອມກັບໜ້າປັດຈຸບັນ ແລະ `data` ເພີ່ມເຕີມຂອງທ່ານ.

ບັນທຶກອັນນີ້ເປັນ `Safari Scripts/reading_mode.user.js`:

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

ເປີດສ່ວນຂະຫຍາຍໜຶ່ງຄັ້ງໃນ **ການຕັ້ງຄ່າ › ແອັບ › Safari › ສ່ວນຂະຫຍາຍ › Cove**, ແລະອະນຸຍາດໃຫ້ມັນໃຊ້ງານໃນເວັບໄຊທີ່ທ່ານຕ້ອງການ.

## ເປີດໃຊ້ສະຄຣິບ Cove ໃນໜ້າ Safari ປັດຈຸບັນ

ສະຄຣິບ `.py`, `.mjs`, `.js`, `.ts` ຫຼື `.sh` ໃດກໍຕາມໃນ `Safari Scripts` ຈະປາກົດຢູ່ໃນເມນູໜ້າເວັບຂອງ Safari › **Cove**. ການເລືອກມັນຈະສົ່ງ URL, ຊື່ເລື່ອງ, ຂໍ້ຄວາມທີ່ເລືອກ, ຂໍ້ຄວາມທຳມະດາ ແລະ HTML ຂອງໜ້ານັ້ນ (ສູງສຸດ 1 MB ຕໍ່ລາຍການ) ໄປຫາ Cove ແລະເປີດໃຊ້ສະຄຣິບ.

ອ່ານໜ້າເວັບດ້ວຍ `extension.safari.getInput`, ແລະສົ່ງບົດສະຫຼຸບ (ພ້ອມ JavaScript ເພີ່ມເຕີມເພື່ອເປີດໃຊ້ກັບຄືນໃນໜ້າເວັບເມື່ອທ່ານກັບໄປທີ່ Safari) ດ້ວຍ `extension.safari.setResult`:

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

## ຈັດການລາຍການທີ່ແບ່ງປັນຈາກແອັບໃດກໍໄດ້ (`Share Scripts`)

ວາງສະຄຣິບໄວ້ໃນ `Share Scripts` ທີ່ດ້ານເທິງສຸດຂອງໂຟນເດີ Cove, ຈາກນັ້ນອອກຈາກ Cove ໜຶ່ງຄັ້ງເພື່ອໃຫ້ສ່ວນຂະຫຍາຍການແບ່ງປັນຮັບຮູ້ມັນ.

1. ໃນ ຮູບພາບ, Safari, ໂນດ ຫຼື ໄຟລ໌, ແຕະ **ແບ່ງປັນ** › **Cove** (ຢູ່ໃຕ້ **ເພີ່ມເຕີມ** ໃນຄັ້ງທຳອິດ) ແລະເລືອກສະຄຣິບຂອງທ່ານ.
2. ໜ້າຈໍແບ່ງປັນຈະບັນທຶກລາຍການຕ່າງໆ ແລະບອກໃຫ້ເປີດ Cove (ສ່ວນຂະຫຍາຍການແບ່ງປັນຂອງ iOS ບໍ່ສາມາດສະຫຼັບແອັບດ້ວຍຕົວມັນເອງໄດ້).
3. ເປີດ Cove: ຖ້າຜ່ານໄປບໍ່ເກີນ 5 ນາທີ, ສະຄຣິບຂອງທ່ານຈະເຮັດວຽກທັນທີ; ລະຫວ່າງ 5 ນາທີ ຫາ 24 ຊົ່ວໂມງ, Cove ຈະຖາມທ່ານກ່ອນ.

ອ່ານລາຍການທີ່ແບ່ງປັນດ້ວຍ `extension.share.getInput`. ແຕ່ລະລາຍການມີ `type` (`"text"`, `"url"`, `"image"` ຫຼື `"file"`). ຮູບພາບ ແລະໄຟລ໌ຕ່າງໆຈະຖືກສຳເນົາໄປໃສ່ `~/Cove SDK/Shared`:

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

## ຕົວຢ່າງສຳເລັດຮູບ

Cove ມີຕົວຢ່າງທີ່ສົມບູນໃນ **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: ປັບຮູບແບບບົດຄວາມ Wikipedia ແລະເພີ່ມປຸ່ມ Save.
- `Safari Scripts/word_count.user.js`: ນັບຈຳນວນຄຳຕາມຄວາມຕ້ອງການຈາກເມນູສ່ວນຂະຫຍາຍຂອງ Safari.
- `Safari Scripts/page_to_markdown.py`: ບັນທຶກໜ້າ Safari ປັດຈຸບັນ ແລະຂໍ້ຄວາມທີ່ເລືອກເປັນ Markdown ແລ້ວສະແດງການແຈ້ງເຕືອນກັບຄືນໃນ Safari.
- `Share Scripts/share_inbox.py`: ເພີ່ມຂໍ້ຄວາມ, ລິ້ງ, ຮູບພາບ ແລະໄຟລ໌ທີ່ແບ່ງປັນຕໍ່ທ້າຍລົງໃນ `Share Inbox/Share Inbox.md`.

ສຳເນົາສອງໂຟນເດີນັ້ນໄປໄວ້ດ້ານເທິງສຸດຂອງໂຟນເດີ Cove ແລະອອກຈາກ Cove ໜຶ່ງຄັ້ງເພື່ອລອງໃຊ້. ລາຍລະອຽດເຕັມ: [extension.safari](../reference/extension.md#extension.safari.getInput) ແລະ [extension.share](../reference/extension.md#extension.share.getInput).

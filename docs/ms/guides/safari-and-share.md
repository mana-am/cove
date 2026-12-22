# Jalankan skrip daripada Safari dan Helaian Kongsi

Cove menyertakan dua sambungan iOS: **sambungan Safari** (untuk skrip pengguna yang mengubah suai halaman web dan skrip Cove yang beroperasi pada halaman semasa) dan **sambungan Kongsi** (untuk menghantar teks, pautan, foto dan fail daripada mana-mana app ke skrip anda).

## Lokasi skrip

Letakkan skrip anda di dalam dua folder di bahagian atas folder Cove (Di iPhone/iPad Saya › Cove dalam app Fail):

- `Safari Scripts`: skrip untuk Safari (skrip halaman `*.user.js` dan skrip Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: skrip Cove yang ditawarkan dalam helaian kongsi iOS.

Setiap kali anda meninggalkan Cove, Cove akan menyalin senarai skrip dan fail `*.user.js` ke sambungannya. Anda juga boleh menyegerakkan `Safari Scripts` serta-merta dan menyemak perkara yang dilihat oleh sambungan tersebut:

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

## Skrip pengguna Safari (`*.user.js`)

Fail `.user.js` dalam `Safari Scripts` dijalankan secara terus di dalam Safari menggunakan API pelayar standard.

- **Automatik pada tapak yang sepadan**: tambah pengepala `// ==UserScript==` dengan `@match` atau `@include` (serta pilihan `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Atas permintaan daripada menu**: abaikan `@match` dan `@include`. Skrip hanya dijalankan apabila anda memilihnya dalam menu sambungan Safari, dan apa sahaja nilai yang dipulangkan (`return`) akan dipaparkan dalam menu.
- **Menyerahkan kepada Cove**: skrip halaman tidak boleh menggunakan API peranti secara terus, jadi panggil cove.run('script.py', data) untuk membuka Cove dan menjalankan skrip Cove dalam `Safari Scripts` dengan halaman semasa serta `data` tambahan anda.

Simpan ini sebagai `Safari Scripts/reading_mode.user.js`:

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

Hidupkan sambungan sekali dalam **Seting › App › Safari › Sambungan › Cove**, dan benarkannya pada tapak yang anda mahukan.

## Jalankan skrip Cove pada halaman Safari semasa

Mana-mana skrip `.py`, `.mjs`, `.js`, `.ts` atau `.sh` dalam `Safari Scripts` akan muncul dalam menu halaman Safari › **Cove**. Memilihnya akan menghantar URL, tajuk, teks yang dipilih, teks biasa dan HTML halaman (sehingga 1 MB setiap satu) ke Cove lalu menjalankan skrip tersebut.

Baca halaman dengan `extension.safari.getInput`, dan hantar ringkasan (serta JavaScript pilihan untuk dijalankan semula dalam halaman apabila anda kembali ke Safari) dengan `extension.safari.setResult`:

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

## Kendalikan item yang dikongsi daripada mana-mana app (`Share Scripts`)

Letakkan skrip dalam `Share Scripts` di bahagian atas folder Cove, kemudian tinggalkan Cove sekali supaya sambungan kongsi mengenalinya.

1. Dalam Foto, Safari, Nota atau Fail, ketik **Kongsi** › **Cove** (di bawah **Lagi** untuk kali pertama) dan pilih skrip anda.
2. Helaian kongsi menyimpan item tersebut dan meminta anda membuka Cove (sambungan kongsi iOS tidak boleh bertukar app dengan sendiri).
3. Buka Cove: jika kurang daripada 5 minit telah berlalu, skrip anda dijalankan serta-merta; antara 5 minit hingga 24 jam, Cove akan bertanya terlebih dahulu.

Baca item yang dikongsi dengan `extension.share.getInput`. Setiap item mempunyai `type` (`"text"`, `"url"`, `"image"` atau `"file"`). Imej dan fail disalin ke dalam `~/Cove SDK/Shared`:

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

## Contoh sedia ada

Cove menyertakan contoh lengkap dalam **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: menggayakan semula artikel Wikipedia dan menambah butang Simpan.
- `Safari Scripts/word_count.user.js`: mengira perkataan atas permintaan daripada menu sambungan Safari.
- `Safari Scripts/page_to_markdown.py`: menyimpan halaman Safari semasa dan pilihan teks sebagai Markdown serta memaparkan makluman ringkas semula dalam Safari.
- `Share Scripts/share_inbox.py`: menambah teks, pautan, foto dan fail yang dikongsi ke dalam `Share Inbox/Share Inbox.md`.

Salin kedua-dua folder tersebut ke bahagian atas folder Cove dan tinggalkan Cove sekali untuk mencubanya. Butiran penuh: [extension.safari](../reference/extension.md#extension.safari.getInput) dan [extension.share](../reference/extension.md#extension.share.getInput).

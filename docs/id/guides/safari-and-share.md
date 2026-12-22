# Jalankan skrip dari Safari dan Lembar Berbagi

Cove menyertakan dua ekstensi iOS: **ekstensi Safari** (untuk skrip pengguna yang mengubah halaman web dan skrip Cove yang bekerja pada halaman saat ini) serta **ekstensi Berbagi** (untuk mengirim teks, tautan, foto, dan file dari aplikasi mana pun ke skrip Anda).

## Tempat menyimpan skrip

Letakkan skrip Anda di dua folder pada bagian atas folder Cove (Di iPhone/iPad Saya › Cove di aplikasi File):

- `Safari Scripts`: skrip untuk Safari (skrip halaman `*.user.js` dan skrip Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: skrip Cove yang tersedia di lembar berbagi iOS.

Setiap kali Anda keluar dari Cove, Cove menyalin daftar skrip dan file `*.user.js` ke ekstensinya. Anda juga dapat langsung menyinkronkan `Safari Scripts` dan memeriksa apa yang dilihat oleh ekstensi:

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

File `.user.js` di `Safari Scripts` berjalan langsung di dalam Safari dengan API browser standar.

- **Otomatis di situs yang cocok**: tambahkan header `// ==UserScript==` dengan `@match` atau `@include` (ditambah `@exclude`, `@exclude-match`, `@run-at`, `@inject-into` opsional).
- **Sesuai permintaan dari menu**: hilangkan `@match` dan `@include`. Skrip hanya berjalan saat Anda memilihnya di menu ekstensi Safari, dan apa pun yang di-`return` akan ditampilkan di menu.
- **Menyerahkan ke Cove**: skrip halaman tidak dapat menggunakan API perangkat secara langsung, jadi panggil cove.run('script.py', data) untuk membuka Cove dan menjalankan skrip Cove di `Safari Scripts` dengan halaman saat ini dan `data` tambahan Anda.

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

Aktifkan ekstensi satu kali di **Pengaturan › App › Safari › Ekstensi › Cove**, lalu izinkan pada situs yang Anda inginkan.

## Menjalankan skrip Cove pada halaman Safari saat ini

Skrip `.py`, `.mjs`, `.js`, `.ts`, atau `.sh` apa pun di `Safari Scripts` akan muncul di menu halaman Safari › **Cove**. Memilihnya akan mengirim URL, judul, teks yang dipilih, teks biasa, dan HTML halaman (masing-masing hingga 1 MB) ke Cove lalu menjalankan skrip.

Baca halaman dengan `extension.safari.getInput`, dan kirim ringkasan (ditambah JavaScript opsional untuk dijalankan kembali di halaman saat Anda kembali ke Safari) dengan `extension.safari.setResult`:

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

## Menangani item yang dibagikan dari aplikasi mana pun (`Share Scripts`)

Letakkan skrip di `Share Scripts` pada bagian atas folder Cove, lalu keluar dari Cove satu kali agar ekstensi berbagi mengenalinya.

1. Di Foto, Safari, Catatan, atau File, ketuk **Bagikan** › **Cove** (di bawah **Lainnya** untuk pertama kalinya) dan pilih skrip Anda.
2. Lembar berbagi menyimpan item dan meminta untuk membuka Cove (ekstensi berbagi iOS tidak dapat berpindah aplikasi sendiri).
3. Buka Cove: jika belum lewat 5 menit, skrip Anda langsung berjalan; antara 5 menit dan 24 jam, Cove akan bertanya terlebih dahulu.

Baca item yang dibagikan dengan `extension.share.getInput`. Setiap item memiliki `type` (`"text"`, `"url"`, `"image"`, atau `"file"`). Gambar dan file disalin ke `~/Cove SDK/Shared`:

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

## Contoh siap pakai

Cove menyertakan contoh lengkap di **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: menata ulang gaya artikel Wikipedia dan menambahkan tombol Simpan.
- `Safari Scripts/word_count.user.js`: menghitung kata sesuai permintaan dari menu ekstensi Safari.
- `Safari Scripts/page_to_markdown.py`: menyimpan halaman Safari saat ini dan teks yang dipilih sebagai Markdown lalu menampilkan toast kembali di Safari.
- `Share Scripts/share_inbox.py`: menambahkan teks, tautan, foto, dan file yang dibagikan ke dalam `Share Inbox/Share Inbox.md`.

Salin kedua folder tersebut ke bagian atas folder Cove dan keluar dari Cove satu kali untuk mencobanya. Detail lengkap: [extension.safari](../reference/extension.md#extension.safari.getInput) dan [extension.share](../reference/extension.md#extension.share.getInput).

# Simpan halaman web sebagai Markdown

`web.evaluate` memuat halaman di latar belakang dan menjalankan JavaScript Anda di dalamnya; skrip kecil di sana mengubah artikel menjadi Markdown, lalu skrip Python atau Node Anda menyimpannya sebagai file.

## Yang Anda buat

`save_page.py https://example.com/post` menulis `Clippings/<page title>.md` di folder Cove: judul, alamat, serta tajuk, paragraf, daftar, tautan, dan kode artikel.

Untuk menjalankan skrip langsung dari menu ekstensi Safari atau lembar berbagi iOS tanpa pintasan, lihat [Jalankan skrip dari Safari dan Lembar Berbagi](safari-and-share.md). Di bawah ini adalah cara pintasan jika Anda ingin `web.evaluate` mengambil tautan di latar belakang.

## Yang Anda perlukan

- Cove di iPhone atau iPad, dan jaringan.
- Tidak perlu izin.

## Skrip halaman

`web.evaluate` menjalankan JavaScript sebagai isi fungsi asinkron di dalam halaman yang dimuat, dan mengembalikan apa yang di-`return`. Simpan ini sebagai `Scripts/page-to-markdown.js`; skrip Python dan Node sama-sama menggunakannya.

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

Skrip ini sengaja dibuat singkat. Halaman yang dibangun dengan JavaScript mungkin memerlukan `wait_for` (Python) atau `waitFor` (Node): pemilih CSS yang ditunggu sebelum skrip dijalankan.

<a id="in-python"></a>

## Skrip di Python

Simpan sebagai `Scripts/save_page.py`.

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

Halaman berasal dari, secara berurutan: argumen pertama, input pintasan, atau pertanyaan di layar. `ui.prompt` mengembalikan `None` saat Anda mengetuk Batal.

Jika Anda lebih suka alat bawaan Python, `cove.web.get_html(url=...)` mengembalikan HTML halaman setelah JavaScript-nya dijalankan, dan Beautiful Soup (sudah terpasang) dapat menguraikannya.

<a id="in-node"></a>

## Skrip di Node

Simpan sebagai `Scripts/save-page.mjs`.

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

## Jalankan

Di terminal Cove, dari folder Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Atau buka skrip dan ketuk Jalankan: skrip akan meminta alamatnya.

## Dari menu berbagi Safari

Pintasan dapat berada di menu berbagi dan meneruskan halaman ke skrip Anda:

1. Di Pintasan, buat pintasan baru. Di detailnya, nyalakan **Tampilkan di Lembar Berbagi** dan izinkan menerima URL.
2. Tambahkan tindakan **Run Shell Command** dari Cove. Perintah: `python3 Scripts/save_page.py`. Input: Input Pintasan.
3. Secara opsional, tambahkan Tampilkan Hasil, untuk melihat jalur file yang disimpan.

Di Safari, ketuk Bagikan lalu pilih pintasan tersebut. Perintah berjalan di folder Cove tanpa membuka Cove. Skrip membaca alamat dengan `shortcuts.getInput()` dan mengembalikan jalur dengan `shortcuts.set_output()`. Selengkapnya di [Jalankan skrip dari Pintasan](shortcuts.md).

Dari menu berbagi, skrip tidak memiliki jendela, sehingga `ui.prompt` akan gagal dengan `needs-foreground`. Bagian itu hanya tercapai jika tidak ada alamat yang masuk.

## Simpan salinan di tempat lain

Saat menjalankannya di Cove, Anda juga dapat menawarkan file tersebut:

- `cove.data.file_export.save(path=str(path))` memungkinkan Anda menyimpan salinan di mana saja di app File.
- `cove.device.share_sheet.share(paths=[str(path)])` membuka lembar berbagi (Catatan, Mail, AirDrop).

Keduanya memerlukan Cove terbuka di layar dan mengembalikan `None` saat Anda menutupnya.

## Yang bisa bermasalah

- `timeout`: halaman tidak selesai dimuat tepat waktu. Naikkan `timeout` (hingga 290 detik) atau periksa jaringan.
- `busy`: lebih dari empat halaman `web.*` dimuat secara bersamaan. Tunggu dan coba lagi.
- `invalid-input`: alamat bukan tautan http atau https.
- Markdown kosong atau berisi menu: halaman menyimpan teksnya di luar `article` dan `main`. Ubah baris pertama skrip halaman ke pemilih CSS yang tepat.

## Langkah berikutnya

- Contoh yang lebih singkat: `web_summary.mjs` di folder `cove-sdk` pada Contoh Cove mengambil judul dan teks halaman dengan `web.evaluate` lalu meringkasnya di perangkat.
- Ambil gambar halaman sebagai gantinya: [web.screenshot](../reference/web.md#web.screenshot).
- Ringkas teks yang disimpan di perangkat: [Ringkas papan klip](summarize-clipboard.md).

# Simpan halaman web sebagai Markdown

`web.evaluate` memuatkan halaman secara tersembunyi dan menjalankan JavaScript anda di dalamnya; satu skrip kecil di sana menukar artikel kepada Markdown, dan skrip Python atau Node anda menyimpannya sebagai fail.

## Apa yang anda bina

`save_page.py https://example.com/post` menulis `Clippings/<page title>.md` dalam folder Cove: tajuk, alamat serta tajuk kecil, perenggan, senarai, pautan dan kod artikel tersebut.

Untuk menjalankan skrip terus dari menu sambungan Safari atau helaian kongsi iOS tanpa pintasan, lihat [Jalankan skrip dari Safari dan Helaian Kongsi](safari-and-share.md). Di bawah ialah cara pintasan apabila anda mahu `web.evaluate` mengambil pautan di latar belakang.

## Apa yang anda perlukan

- Cove pada iPhone atau iPad, dan rangkaian.
- Tiada kebenaran diperlukan.

## Skrip halaman

`web.evaluate` menjalankan JavaScript sebagai isi fungsi async di dalam halaman yang dimuatkan, dan mengembalikan apa yang di-`return`-kannya. Simpan ini sebagai `Scripts/page-to-markdown.js`; kedua-dua skrip Python dan Node menggunakannya.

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

Ia memang sengaja dibuat pendek. Halaman yang dibina sendiri dengan JavaScript mungkin memerlukan `wait_for` (Python) atau `waitFor` (Node): pemilih CSS untuk ditunggu sebelum skrip dijalankan.

<a id="in-python"></a>

## Skrip dalam Python

Simpannya sebagai `Scripts/save_page.py`.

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

Halaman tersebut diambil daripada, mengikut urutan: argumen pertama, input pintasan, atau soalan pada skrin. `ui.prompt` mengembalikan `None` apabila anda mengetik Batal.

Jika anda lebih suka alatan Python sendiri, `cove.web.get_html(url=...)` mengembalikan HTML halaman selepas JavaScript-nya dijalankan, dan Beautiful Soup (prapasang) boleh menguraikannya.

<a id="in-node"></a>

## Skrip dalam Node

Simpannya sebagai `Scripts/save-page.mjs`.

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

## Jalankannya

Dalam terminal Cove, dari folder Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Atau buka skrip dan ketik Jalankan: ia akan meminta alamat.

## Dari menu kongsi Safari

Satu pintasan boleh diletakkan dalam menu kongsi dan menyerahkan halaman kepada skrip anda:

1. Dalam Pintasan, buat pintasan baharu. Dalam butirannya, hidupkan **Tunjukkan dalam Helaian Kongsi** dan benarkannya menerima URL.
2. Tambah tindakan **Run Shell Command** Cove. Perintah: `python3 Scripts/save_page.py`. Input: Input Pintasan.
3. Secara pilihan, tambah Tunjukkan Hasil untuk melihat laluan fail yang disimpan.

Dalam Safari, ketik Kongsi dan pilih pintasan tersebut. Perintah dijalankan dalam folder Cove tanpa membuka Cove. Skrip membaca alamat dengan `shortcuts.getInput()` dan mengembalikan laluan dengan `shortcuts.set_output()`. Ketahui lebih lanjut dalam [Jalankan skrip dari Pintasan](shortcuts.md).

Dari menu kongsi, skrip tiada tetingkap, jadi `ui.prompt` akan gagal dengan `needs-foreground`. Ia hanya dicapai apabila tiada alamat yang masuk.

## Simpan salinan di tempat lain

Apabila anda menjalankannya dalam Cove, anda juga boleh menawarkan fail tersebut:

- `cove.data.file_export.save(path=str(path))` membolehkan anda menyimpan salinan di mana-mana sahaja dalam aplikasi Fail.
- `cove.device.share_sheet.share(paths=[str(path)])` membuka helaian kongsi (Nota, Mail, AirDrop).

Kedua-duanya memerlukan Cove dibuka pada skrin dan mengembalikan `None` apabila anda menutupnya.

## Apa yang boleh silap

- `timeout`: halaman tidak dimuatkan tepat pada masanya. Naikkan `timeout` (sehingga 290 saat) atau semak rangkaian.
- `busy`: lebih daripada empat halaman `web.*` dimuatkan serentak. Tunggu dan cuba lagi.
- `invalid-input`: alamat bukan pautan http atau https.
- Markdown kosong atau mengandungi menu: halaman menyimpan teksnya di luar `article` dan `main`. Tukar baris pertama skrip halaman kepada pemilih CSS yang betul.

## Langkah seterusnya

- Contoh yang lebih pendek: `web_summary.mjs` dalam folder `cove-sdk` di Contoh Cove mendapatkan tajuk dan teks halaman dengan `web.evaluate` dan meringkaskannya pada peranti.
- Ambil gambar halaman sebaliknya: [web.screenshot](../reference/web.md#web.screenshot).
- Ringkaskan teks yang disimpan pada peranti: [Ringkaskan papan keratan](summarize-clipboard.md).

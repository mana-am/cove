# Jalankan skrip dari Pintasan dan tautan

Tindakan Cove di Pintasan menjalankan skrip Python, Node, atau shell tanpa membuka Cove. `shortcuts.getInput` menerima teks dan `shortcuts.setOutput` mengembalikannya. `shortcuts.run` memanggil pintasan dari skrip, dan tautan `cove://run` menjalankan skrip dari mana saja.

## Tindakan Cove di Pintasan

| Tindakan | Fungsinya |
| --- | --- |
| **Jalankan Kode Python** | Menjalankan kode yang Anda ketik di Cove Python tanpa membuka Cove. Argumen diteruskan ke `sys.argv[1:]`. Tindakan ini mengembalikan hasil cetak kode. |
| **Jalankan Skrip Python** | Menjalankan file `.py` dari folder Cove, seperti `Scripts/report.py`, tanpa membuka Cove. Argumen diteruskan ke `sys.argv[1:]`. |
| **Jalankan Perintah Shell** | Menjalankan perintah di Linux dalam folder Cove tanpa membuka Cove. Input diteruskan sebagai masukan standar. Gunakan untuk Node (`node Scripts/tool.mjs`), Bash, dan bahasa lain. |
| **Jalankan Perintah di Cove** | Membuka Cove dan menjalankan perintah di terminal baru yang menampilkan hasilnya. |

Semua tindakan dapat digunakan dalam otomasi pribadi dan dengan Siri. Untuk tiga tindakan pertama, aktifkan Hentikan Jika Gagal agar pintasan berhenti saat skrip berakhir dengan kesalahan.

## Input dan output

`shortcuts.getInput()` mengembalikan teks dari kolom Input pada tindakan **Jalankan Perintah Shell**. Jika skrip tidak dijalankan dari Pintasan, hasilnya `None` (di Node, `null`). Untuk tindakan Python, teruskan teks lewat Argumen dan baca `sys.argv`.

`shortcuts.setOutput` menentukan hasil yang dikembalikan tindakan sebagai pengganti seluruh hasil cetak skrip. Teks dikembalikan apa adanya, sedangkan daftar dan objek dikembalikan sebagai teks JSON. Metode ini mengembalikan false jika skrip dijalankan dari luar Pintasan.

Contoh berikut memakai **Jalankan Perintah Shell** dengan perintah `python3 Scripts/words.py` dan teks di kolom Input.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Pintasan menerima `{"words": 12, "characters": 64}`. Gunakan Dapatkan Kamus dari Input untuk membaca nilainya.

Berikut versi Node dengan perintah `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Berikut versi Bash yang menggunakan perintah terminal.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Fitur yang berfungsi tanpa jendela

Tindakan di atas, tombol widget, dan tautan dengan x-callback-url menjalankan skrip tanpa membuka Cove. Dalam kondisi ini, berlaku hal berikut.

- Metode yang berjalan tanpa jendela tetap berfungsi, termasuk notifikasi, kalender, pengingat, kontak, file, Rantai Kunci, iCloud, `web.evaluate`, model di perangkat, dan widget.
- Metode yang menampilkan sesuatu atau memerlukan Cove terbuka akan gagal dengan `needs-foreground`. Ini mencakup `ui.*`, pemilih, kamera, lembar berbagi, pembacaan papan klip, lokasi saat ini, haptik, dan `shortcuts.run`.
- Izin hanya diminta saat Cove terbuka. Jalankan skrip sekali di Cove dan jawab permintaan izin sebelum mengotomasikannya.
- App di latar belakang mendapat lebih sedikit memori. Sistem bisa menghentikan skrip yang berat, misalnya skrip dengan array NumPy atau tabel Pandas berukuran besar. Gunakan **Jalankan Perintah di Cove** untuk skrip seperti itu.

Untuk memeriksa ketersediaan, `cove.app.capabilities.get()["methods"]["ui.alert"]` memberikan `{"available": false, "reason": "needs-foreground"}` ketika tidak ada jendela.

## Jalankan pintasan dari skrip

`shortcuts.run` membuka app Pintasan, menjalankan pintasan dengan nama persis seperti yang Anda berikan, kembali ke Cove, dan mengembalikan hasil pintasan sebagai teks. Cove harus terbuka di layar.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Metode ini mengembalikan `None` (`null`) jika pintasan tidak menghasilkan output atau Anda menghentikannya. Jika Pintasan tidak kembali ke Cove setelah `timeout` detik (bawaannya 300), metode gagal dengan `timeout`. `shortcuts.open(name="Log Water")` hanya menampilkan pintasan.

## Jalankan skrip dengan tautan

App, halaman web, atau pintasan apa pun (lewat Buka URL) bisa menjalankan skrip di folder Cove.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` berisi jalur relatif terhadap folder Cove atau jalur absolut. Skrip Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby, dan shell didukung.
- Setiap `arg` menjadi satu argumen (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` menambahkan teks yang bisa dibaca skrip di `cove.context["input"]`.
- Cove membuka aplikasi dan menjalankan skrip di terminal baru. Saat pertama kali, Cove menawarkan pilihan Jalankan, Selalu Izinkan, atau Batal. Halaman web mana pun bisa membuka tautan seperti ini, jadi izinkan hanya skrip yang Anda percayai.

Untuk menjalankan skrip tanpa membuka terminal sekaligus mendapatkan hasilnya, gunakan format x-callback-url.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Jika skrip berakhir dengan status 0, Cove membuka `x-success` dengan `result=<what it printed>`. Jika gagal, Cove membuka `x-error` dengan `errorMessage` dan `errorCode`.

## Cara skrip dijalankan

`cove.context` (Python) dan `context` (Node) memberi tahu skrip bagaimana skrip itu dijalankan. Nilainya `{}` jika Anda menjalankannya sendiri atau melalui tindakan di Pintasan (gunakan `shortcuts.getInput()` untuk tindakan tersebut).

| `source` | Dijalankan oleh | Data lain dalam konteks |
| --- | --- | --- |
| `link` | tautan `cove://run` | `url`, `input` |
| `x-callback-url` | tautan `cove://x-callback-url/run` | `url`, `input` |
| `notification` | ketukan pada notifikasi yang dikirim dengan `run` | `notification` berisi `{id, action}` (`open` atau ID tombol) |
| `widget` | tombol atau skrip pembaruan widget | `widget` (ID widget), `action` (`button` atau `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

Konteks disimpan sebagai JSON dalam variabel lingkungan `COVE_CONTEXT`, sehingga bisa dibaca oleh skrip shell dan bahasa lain.

## Jika terjadi masalah

- Jika tindakan tidak mengembalikan hasil, skrip tidak mencetak apa pun atau memanggil `setOutput`. Lihat Riwayat Eksekusi di Cove (juga tersedia sebagai widget) untuk mengetahui apa yang terjadi.
- `needs-foreground` berarti skrip memakai metode yang memerlukan Cove terbuka di layar. Lihat daftar di atas.
- `permission-denied` berarti izin ditolak. Aktifkan di Pengaturan › App › Cove.
- Jika tautan tidak bereaksi, jalur `script` tidak ada di folder Cove atau Anda mengetuk Batal.

## Langkah berikutnya

- Coba contoh siap pakai di folder `cove-sdk` dalam Contoh Cove. `shortcuts_io.sh` menunjukkan input dan output dengan Jalankan Perintah Shell. `run_from_link.py` menunjukkan cara menjalankan skrip lewat tautan `cove://run` dan item Spotlight, serta isi `cove.context`.
- [Agenda harian dalam satu notifikasi pagi](morning-agenda.md) berjalan setiap pagi lewat otomasi.
- [Simpan halaman web sebagai Markdown](save-web-page.md) berjalan dari menu berbagi Safari lewat pintasan.
- Pelajari izin, eksekusi di latar belakang, dan kesalahan di [Konsep](../concepts.md).

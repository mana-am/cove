# Memulai

Skrip Cove SDK pertama Anda hanya butuh beberapa menit: mengirim notifikasi dan mengucapkan halo dengan suara keras. Anda hanya memerlukan Cove dan tidak perlu yang lain: modul `cove` (bagian dari Cove yang diajak berkomunikasi oleh skrip Anda) sudah terpasang di dalamnya, jadi tidak ada yang perlu diinstal.

## Python

Buat file bernama `hello.py` di folder mana pun yang sedang Anda buka di Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Tekan ▶ (Run) di kanan atas editor, atau ketik `python3 hello.py` di terminal Cove. Untuk pertama kalinya, iOS akan menanyakan apakah Cove boleh mengirim notifikasi: ketuk Izinkan. Lalu notifikasi akan muncul, dan perangkat Anda akan mengucapkan "Hello from Cove".

Di Python, setiap pemanggilan akan menunggu hingga selesai lalu mengembalikan hasilnya. Nama menggunakan garis bawah, dan setiap parameter (nilai yang Anda berikan ke pemanggilan) diberi nama: `title="..."`.

### Cove Python dan Linux Python

Cove menyertakan dua lingkungan Python, dan modul `cove` berfungsi di keduanya:

- **Cove Python (`python3`, `pip`, tombol ▶ Run, notebook, dan Pintasan)**: Python 3.14 yang berjalan secara native di dalam aplikasi. Mulai berjalan dalam hitungan milidetik, berfungsi offline dengan NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame`, dan `apple_fm_sdk` yang sudah terpasang, serta memungkinkan Anda menginstal paket pure-Python dengan `pip install`.
- **Linux Python (`python3-linux`, `pip-linux`, atau `COVE_PYTHON_DISABLE=1`)**: Linux Python lengkap di dalam lingkungan terminal Cove. Gunakan saat paket memerlukan kompilasi C/Rust native atau pustaka sistem Linux, atau saat bekerja dengan file di luar folder Cove.

## JavaScript dan TypeScript

Buat file bernama `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Tekan ▶ (Run), atau ketik `node hello.mjs` di terminal. Di Node, setiap pemanggilan mengembalikan Promise: cara JavaScript untuk mengatakan "jawabannya akan datang sebentar lagi". Tulis `await` di depan pemanggilan untuk menunggunya. Parameternya berupa satu objek, `{ title: '...' }`. Akhiran `.mjs` memungkinkan Anda menggunakan `await` di bagian atas file. Di file `.js`, gunakan `const { notify } = require('cove')` di dalam fungsi `async`. Lebih suka TypeScript? Beri nama file `hello.ts`: Cove menjalankannya apa adanya, dan editor mengetahui tipe setiap metode.

## Terminal

Program apa pun di terminal Cove dapat menggunakan SDK dengan `cove call`, sehingga berfungsi juga dari program Bash, PHP, Ruby, dan Linux:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` mengambil nama lengkap metode dan parameternya sebagai JSON (data yang ditulis sebagai teks, seperti `{"text":"Hi"}`), lalu mencetak hasilnya sebagai JSON. Jika tidak ada hasil (`null`, misalnya setelah Batal), tidak ada yang dicetak. `cove methods` mencantumkan setiap metode dan apakah metode tersebut dapat digunakan saat ini.

## Mengajukan pertanyaan

Dialog bekerja dengan cara yang sama. Skrip ini menanyakan nama Anda lalu menyapa Anda:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

Saat Anda mengetuk Batal, pemanggilan mengembalikan `None` di Python dan `null` di Node. Itu bukan error.

## Saat terjadi masalah

Pemanggilan yang tidak berhasil akan memunculkan error dengan kode yang menjelaskan alasannya:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

Kode yang paling umum: `permission-denied` (Anda menolak izin; ubah di Pengaturan › Aplikasi › Cove) dan `needs-foreground` (metode ini menampilkan sesuatu di layar, jadi Cove harus terbuka). Setiap kode, dalam bahasa yang sederhana dan langkah penanganannya: [Saat terjadi masalah](troubleshooting.md).

## Contoh siap pakai

Cove dilengkapi skrip contoh singkat untuk setiap bagian SDK. Pilih **File › Open Examples** di Cove (atau sentuh dan tahan ikon Cove lalu pilih **Examples & Courses**), buka folder `cove-sdk`, buka file, dan tekan ▶. [Contoh](examples.md) mencantumkan semuanya, beserta fungsi masing-masing dan izin yang mungkin dimintanya.

- `hello_device.py`: skrip di atas dalam satu file: informasi perangkat, ketukan yang bisa Anda rasakan, kalimat yang diucapkan dengan suara keras.
- `dialogs.py`: kolom teks, daftar, tanggal, peringatan, dan spanduk.
- `notifications.py`: notifikasi dengan tombol yang menjalankan skrip lagi saat Anda mengetuknya.
- `device_status.sh`: hal yang sama dari bash, dengan `cove call` dan `jq`.

Setiap contoh menangani fitur yang tidak dimiliki perangkat (simulator tidak memiliki kamera) dengan pesan singkat, sehingga Anda dapat menjalankan semuanya.

## Langkah selanjutnya

- Buat widget layar utama: [Widget air](guides/water-widget.md).
- Dapatkan acara hari ini setiap pagi: [Agenda pagi](guides/morning-agenda.md).
- Jalankan skrip dari Pintasan atau Siri: [Pintasan](guides/shortcuts.md).
- Berkomunikasi dengan model di perangkat Apple menggunakan paket Python milik Apple sendiri, kode yang sama seperti di Mac: [Paket Python Apple (apple_fm_sdk)](apple-foundation-models.md).
- Biarkan asisten AI menulis skrip untuk Anda: jalankan **Cove SDK: Add Instructions for AI to This Project** dari Palet Perintah, atau lihat [Gunakan dengan asisten AI](ai-assistants.md).
- Buka dokumentasi ini dari Cove: jalankan **Cove SDK: Open Documentation** dari Palet Perintah atau menu Bantuan. Ini akan membukanya di situs web dalam bahasa Anda, atau salinan bahasa Inggris yang terpasang di Cove saat Anda offline.
- Lihat setiap metode: [Referensi](reference/index.md).

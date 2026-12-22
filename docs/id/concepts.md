# Konsep

Halaman ini menjelaskan cara kerja Cove SDK: bagaimana panggilan dikirim, apa saja yang bisa bermasalah, izin apa yang dibutuhkan, apa yang berjalan di latar belakang, dan ke mana file disimpan. Baca sekali; panduan dan referensi dibangun di atas konsep ini.

## Cara kerja panggilan

Setiap metode memiliki satu nama lengkap, seperti `pim.calendar.getEvents`. Cove menyimpan satu tabel untuk metode-metode ini. Python, Node, dan terminal semuanya mengakses tabel yang sama, sehingga metode yang sama berperilaku sama di mana saja.

- **Python** (Cove Python: `python3` di terminal Cove, tombol Run, notebook, dan tindakan Pintasan): `import cove`. Panggilan akan menunggu hingga selesai dan mengembalikan hasilnya. Nama menggunakan garis bawah (`cove.pim.calendar.get_events`) dan setiap parameter diberi nama (`start_date="2026-12-15"`). Saat panggilan menunggu, thread Python lainnya tetap berjalan.
- **Node** (Cove Node: `node` di terminal Cove dan tombol Run): `import { pim } from 'cove'` atau `const { pim } = require('cove')`. Panggilan mengembalikan Promise. Nama menggunakan camelCase dan parameternya berupa satu objek (`{ startDate: '2026-12-15' }`).
- **Terminal**: `cove call <method> '<json>'` mencetak hasil sebagai JSON, siap untuk `jq`; saat hasilnya null (Batal, tidak ada yang ditemukan) perintah ini tidak mencetak apa pun, jadi `[ -z "$answer" ]` dapat memberi tahu Anda. Ini berfungsi dari bahasa pemrograman apa pun dan program Linux apa pun. Perintah keluar dengan 0 jika panggilan berhasil, 1 jika gagal, 2 jika nama metode atau parameternya salah, dan 130 setelah Ctrl+C. Dua perintah singkat: `cove notify "Title" "Text"` dan `cove methods`.

Parameter dan hasil berupa JSON, cara sederhana untuk menulis data sebagai teks: teks, angka, true dan false, daftar, dan objek. Tanggal berupa teks ISO 8601, seperti `2026-12-15` atau `2026-12-15T09:30` (waktu lokal tanpa zona waktu).

Metode yang paling sering digunakan memiliki nama singkat di Python dan Node: `cove.notify`, `cove.speak`, `cove.copy`, dan `cove.paste`.

Modul `cove` sudah disertakan dalam Cove dan selalu cocok dengan aplikasinya. Jangan menjalankan `pip install` atau `npm install` untuk paket bernama `cove`; modul bawaan Cove tetap akan ditemukan lebih dulu. Jika Cove Anda lebih baru daripada metode yang Anda butuhkan di modul, panggil berdasarkan namanya: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` di Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` di Node.

Modul ini hanya berfungsi di dalam Cove pada iPhone dan iPad (`python3`, `python3-linux`, dan Cove `node`). Di komputer, atau di `node-linux` pada Linux, modul ini akan memunculkan galat `needs-app`. Program Linux lainnya dapat menggunakan `cove call`.

<a id="errors"></a>

## Galat

Panggilan yang gagal akan memunculkan `cove.CoveError` di Python dan `CoveError` di Node. Di terminal, `cove call` mencetak `cove: <code>: <message>`. Galat memiliki `code`, pesan, dan `retryable`, yang menunjukkan apakah mencoba lagi nanti mungkin berhasil.

| Kode | Apa yang terjadi | Dapat dicoba lagi |
| --- | --- | --- |
| `permission-denied` | Pengguna tidak mengizinkannya (izin sistem, atau akses terminal). | tidak |
| `needs-foreground` | Membutuhkan Cove terbuka di layar, dan Cove sedang tidak terbuka (tombol widget, Pintasan yang berjalan di latar belakang). | ya |
| `capability-unavailable` | Perangkat atau sistem ini tidak dapat melakukannya: tidak ada kamera, iOS versi lama, Apple Intelligence mati, tidak ada jaringan. | tidak |
| `invalid-input` | Parameter hilang, tipenya salah, atau nilainya tidak dapat diterima. | tidak |
| `busy` | Ada hal lain yang sedang menggunakannya saat ini. | ya |
| `timeout` | Memakan waktu lebih lama dari batas yang diizinkan metode. Cove menghentikannya. | ya |
| `cancelled` | Program menghentikannya: Ctrl+C, atau program berakhir lebih dulu. | tidak |
| `unknown-method` | Tidak ada metode seperti itu di Cove ini. Perbarui Cove, atau periksa namanya. | tidak |
| `native-error` | iOS melaporkan galat. Pesannya menjelaskan apa yang terjadi. | tidak |
| `needs-app` | Modul dijalankan di luar Cove. | tidak |

Apa yang harus dilakukan untuk masing-masing galat, dengan bahasa yang sederhana: [Saat terjadi masalah](troubleshooting.md).

Pengguna yang membatalkan bukanlah galat. Saat seseorang mengetuk Batal di dialog, menutup pemilih, atau lembar berbagi, panggilan mengembalikan `None` di Python dan `null` di Node. Selalu periksa hal ini.

```python
import cove

try:
    photo = cove.media.photo_picker.pick_single()
    if photo is None:
        print("No photo chosen.")
except cove.CoveError as error:
    if error.code == "needs-foreground":
        print("Open Cove and run this again.")
    else:
        raise
```

## Membatalkan dengan Ctrl+C

Tekan Ctrl+C di terminal saat panggilan sedang menunggu, maka panggilan juga akan dibatalkan: dialog yang terbuka akan tertutup, ucapan berhenti, halaman web berhenti dimuat. Di Python Anda mendapatkan `KeyboardInterrupt` seperti biasa. `cove call` keluar dengan 130. Saat program Node berakhir, panggilan yang belum selesai akan dibatalkan.

Setiap metode juga memiliki batas waktu. Saat habis, Cove membatalkan panggilan dan panggilan gagal dengan `timeout`. Dialog dan pemilih menunggu hingga sepuluh menit; sebagian besar panggilan lainnya 30 detik. Referensi mencantumkan batas waktu setiap metode.

## Izin

Metode yang membaca data pribadi atau menggunakan perangkat keras memerlukan izin sistem untuk pertama kalinya: Kalender, Pengingat, Kontak, Lokasi, Foto, Kamera, Mikrofon, Pengenalan Suara, Pemberitahuan, Gerakan & Kebugaran, Bluetooth, Kesehatan, dan Alarm. Referensi menyebutkan izin apa yang dibutuhkan setiap metode.

- Panggilan pertama menampilkan permintaan izin sistem. Lakukan panggilan pertama tersebut saat Cove terbuka di layar, misalnya dengan menjalankan skrip sekali dari editor.
- Jika pengguna menolak, panggilan gagal dengan `permission-denied`. Pengguna dapat mengubahnya di Pengaturan › App › Cove.
- Beberapa area memiliki metode yang hanya meminta izin, seperti `pim.calendar.requestAccess`. Anda tidak memerlukannya: panggilan apa pun akan meminta izin saat dibutuhkan.

Skrip di Cove adalah milik Anda, jadi Cove tidak bertanya lagi untuk setiap skrip. iOS memutuskan sekali untuk seluruh Cove.

### Persetujuan satu kali untuk terminal

Program Linux apa pun dapat berjalan di terminal Cove, termasuk paket yang Anda pasang. Jadi saat pertama kali program terminal (`cove call` atau program yang menjalankannya) membaca satu jenis data pribadi, seperti kalender atau lokasi Anda, Cove akan bertanya: "Izinkan program terminal menggunakan kalender?". Jawaban Anda disimpan untuk jenis data tersebut.

- Program di Cove Python dan Cove Node (`python3`, `node`, tombol Run) tidak memerlukan ini; hanya program terminal lain yang memerlukannya.
- Lihat jawaban Anda dengan `cove call app.terminalAccess.list`. Hapus dengan `cove call app.terminalAccess.reset`, agar Anda ditanya lagi.
- Jika Anda menjawab tidak, panggilan gagal dengan `permission-denied`. Pertanyaan tersebut memerlukan Cove di layar; tanpanya panggilan gagal dengan `needs-foreground`.

<a id="foreground-and-background"></a>

## Latar depan dan latar belakang

Beberapa metode menampilkan sesuatu di layar: dialog, daftar, pemilih, lembar berbagi, kamera, pratinjau file. Beberapa memerlukan Cove di layar karena alasan lain, seperti lokasi saat ini. Metode-metode ini hanya berfungsi saat Cove terbuka di layar.

Skrip juga dapat berjalan tanpa jendela: dari tindakan Pintasan yang tidak membuka Cove, dari tombol di widget layar utama, atau dari skrip penyegaran widget. Di sana, metode-metode tersebut gagal dengan `needs-foreground`. Sisanya tetap berfungsi: pemberitahuan, kalender (setelah diizinkan), penulisan papan klip, Rantai Kunci, file, halaman web di balik layar, widget.

Periksa sebelum memanggil. `app.capabilities.get` mengembalikan, untuk setiap metode, apakah metode tersebut dapat digunakan di sini dan saat ini, serta alasannya jika tidak:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Alasannya adalah `device` (perangkat ini tidak memilikinya), `os` (membutuhkan iOS yang lebih baru), `needs-foreground` (Cove tidak ada di layar), atau `entry` (cara menjalankan seperti ini tidak dapat menggunakannya). Dari terminal, `cove methods` menampilkan daftar yang sama.

<a id="files-and-paths"></a>

## File dan jalur

File yang dibuat oleh SDK untuk Anda masuk ke `~/Cove SDK/<kind>`: folder Cove SDK di folder beranda terminal (`~`), yang selalu dimiliki Linux, apa pun folder yang sedang dibuka editor. Folder ini berada di dalam aplikasi, sehingga aplikasi File tidak menampilkannya: untuk menyimpan file, pindahkan ke folder Cove atau ke proyek, atau biarkan pengguna menyimpannya dengan `data.fileExport.save`. Contohnya:

- `Photos`: foto yang Anda pilih, atau yang terbaru dari perpustakaan Anda.
- `Camera`: foto dan video yang Anda ambil.
- `Scans`: halaman dokumen yang dipindai.
- `Imports`: file yang Anda pilih dengan pemilih file sistem.
- `Clipboard`: gambar dari papan klip.
- `Recordings`: suara yang Anda rekam.

Tangkapan layar halaman web (`web.screenshot`) juga mendapatkan folder di sana. Metode mengembalikan jalur lengkap dari setiap file. Jalur yang sama berfungsi di Cove Python, Cove Node, dan terminal, apa pun folder yang sedang Anda buka. Pindahkan atau hapus file-file ini jika Anda tidak membutuhkannya lagi.

Saat Anda memberikan jalur file ke suatu metode:

- Jalur lengkap adalah yang paling aman: `os.path.abspath("notes.txt")` di Python, `path.resolve('notes.txt')` di Node.
- Parameter yang bertipe `path` di referensi menganggap jalur relatif sebagai relatif terhadap folder program saat ini (folder terminal saat ini untuk `cove call`).
- Parameter file lainnya membaca jalur relatif sebagai relatif terhadap folder Cove (Documents), seperti `Scripts/water.py`. Skrip yang dipanggil oleh tombol widget, pemberitahuan, atau tautan `cove://run` bekerja dengan cara yang sama.
- Dari terminal, file harus berada di dalam folder yang dibuka Cove (seperti folder Cove sendiri atau proyek yang Anda buka), bukan hanya di dalam Linux (seperti `/tmp`). Folder beranda `~` juga berfungsi, yang merupakan lokasi file-file di atas.

## Dari mana proses berasal

Skrip Anda dapat dimulai dari luar editor: tautan, tombol widget layar utama, pemberitahuan yang diketuk, atau Pintasan. Skrip mengetahui cara ia dimulai di `cove.context` (Python) atau `context` (Node). Ini dibaca dari variabel lingkungan `COVE_CONTEXT`, sehingga program dalam bahasa lain juga dapat membacanya. Saat Anda menjalankan skrip secara manual, nilainya kosong.

| `source` | Dimulai oleh | Bidang lainnya |
| --- | --- | --- |
| `link` | tautan `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | tautan `cove://x-callback-url/run?script=...` dari aplikasi lain | `url`, `input` |
| `notification` | mengetuk pemberitahuan yang dikirim dengan `run` | `notification`: `{ id, action }` |
| `widget` | tombol widget, atau skrip penyegarannya | `widget`, `action` (`button` atau `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Tautan:

- `cove://run?script=Scripts/report.py&arg=today` menjalankan skrip di terminal baru, sehingga Anda melihat keluarannya. Ulangi `arg` untuk argumen tambahan; argumen tersebut diterima sebagai `sys.argv[1:]` atau `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` menjalankannya tanpa jendela dan membuka `x-success` dengan `result=<output>` (`x-error` dengan `errorMessage=` jika gagal). Aplikasi yang mendukung x-callback-url dapat menggunakannya.
- Pertama kali tautan menyebut sebuah skrip, Cove akan bertanya apakah akan menjalankannya. "Selalu Izinkan" akan mengingat skrip tersebut.

Dari Pintasan, tindakan Cove Run Shell Command, Run Python Code, dan Run Python Script memulai skrip Anda tanpa membuka Cove. Skrip membaca masukan pintasan dengan `shortcuts.getInput` dan menetapkan hasil tindakan dengan `shortcuts.setOutput`. Lihat [panduan Pintasan](guides/shortcuts.md).

## Memeriksa apa yang berfungsi

- `cove methods` di terminal mencantumkan setiap metode dan apakah metode tersebut dapat digunakan sekarang.
- `app.capabilities.get` memberikan hal yang sama di dalam skrip, beserta versi SDK dan versi sistem.
- Setiap entri referensi metode menyebutkan di mana ia berfungsi, izin apa yang dibutuhkannya, batas waktunya, dan versi Cove yang menambahkannya.

Bagi yang mengerjakan Cove itu sendiri: SDK memiliki pengujian mandiri di `sdk/tests` pada kode sumber Cove. Pengujian ini menjalankan setiap metode yang bisa dijalankan di Python, Node, dan terminal, di dalam simulator, serta mencantumkan pemeriksaan yang hanya dapat dilakukan oleh manusia.

# Cove SDK

Buat iPhone atau iPad Anda melakukan berbagai hal hanya dengan beberapa baris kode: pengingat setiap pagi, widget dengan tombol, atau teks di dalam foto. Cove SDK sudah terpasang di dalam Cove. Tidak ada yang perlu diinstal, bekerja secara offline, dan caranya sama di Python, Node, maupun terminal.

## Apa yang bisa Anda buat

Setiap contoh berikut adalah panduan singkat lengkap dengan skripnya, siap untuk disalin.

- **[Widget dengan tombol](guides/water-widget.md)**: Hitung gelas air dari Layar Utama Anda, tanpa membuka Cove.
- **[Hari Anda dalam satu notifikasi](guides/morning-agenda.md)**: Acara hari ini dari kalender Anda, setiap pagi.
- **[Teks dari foto](guides/photo-ocr.md)**: Pilih foto dan salin teks yang ada di dalamnya.
- **[Ringkas apa yang Anda salin](guides/summarize-clipboard.md)**: AI di perangkat dari Apple, gratis dan privat.
- **[Simpan halaman web](guides/save-web-page.md)**: Simpan artikel apa pun sebagai Markdown yang rapi.
- **[Safari dan Lembar Berbagi](guides/safari-and-share.md)**: Jalankan skrip pengguna di Safari dan kirim halaman, teks, atau foto ke Cove.
- **[Jalankan dari Pintasan atau Siri](guides/shortcuts.md)**: Masukkan input dan dapatkan hasilnya kembali.
- **[Di mana saya, dan bagaimana cuacanya](guides/location-weather.md)**: Alamat Anda, prakiraan cuaca, dan kedai kopi terdekat.
- **[Contoh siap pakai](examples.md)**: Sudah tersedia di perangkat Anda. Buka salah satu dan tekan Jalankan.

## Skrip pertama Anda

Ini hanya butuh kurang dari satu menit. Buka Cove, buat file baru bernama `hello.py` (atau `hello.mjs` untuk Node), lalu tempelkan kode ini:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
```

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
```

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
```

Tekan ▶ (Jalankan) di kanan atas editor. Pertama kali dijalankan, iOS akan menanyakan apakah Cove boleh mengirim notifikasi: ketuk Izinkan. Notifikasi akan muncul, dan perangkat Anda akan menyapa.

Hanya seperti itu bentuk panggilan SDK: sebuah nama, seperti `notify`, dan beberapa nilai, seperti judulnya. [Memulai](getting-started.md) membahas satu langkah lebih jauh, dengan pertanyaan dan jawaban.

## Apa yang bisa dilakukannya

- Notifikasi, widget Layar Utama, Aktivitas Langsung, dan pencarian Spotlight.
- Kalender, pengingat, dan kontak Anda, lokasi, peta, alarm dan timer, cuaca, serta Kesehatan.
- Foto dan kamera, membaca teks dan kode QR, berbicara dan mendengarkan, memutar dan merekam suara.
- Papan klip, Rantai Kunci untuk kata sandi dan kunci, pemilih file, dan iCloud Drive.
- Peringatan, daftar, pemilih tanggal, pratinjau file, dan halaman web di layar.
- Pintasan dan Siri, tautan yang menjalankan skrip Anda, serta AI dan terjemahan di perangkat dari Apple.

Semuanya berjalan di perangkat Anda. Cove tidak memiliki server perantara: kalender, foto, dan lokasi Anda tidak pernah keluar dari iPhone atau iPad kecuali skrip Anda sendiri yang mengirimkannya ke suatu tempat.

## Istilah yang akan Anda temui

- **Metode**: satu hal yang bisa dilakukan SDK, seperti `pim.calendar.getEvents` (membaca acara kalender). Bagian sebelum titik terakhir adalah grupnya: `pim` untuk data pribadi, `media` untuk foto dan suara, dan seterusnya.
- **Parameter**: nilai yang Anda berikan ke metode, seperti `title` pada notifikasi.
- **Izin**: iOS meminta izin Anda satu kali sebelum Cove dapat menggunakan kalender, foto, lokasi, dan hal pribadi lainnya. Anda dapat mengubah jawaban Anda nanti di Pengaturan › Aplikasi › Cove.
- **JSON**: cara sederhana untuk menulis data sebagai teks, seperti `{"title": "Hi"}`. Terminal menggunakannya untuk parameter dan hasil.
- **Promise dan await**: di Node, sebuah panggilan mengembalikan Promise, yang berarti "jawabannya akan datang sesaat lagi". Tulis `await` di depan panggilan untuk menunggunya.

## Langkah selanjutnya

- [Memulai](getting-started.md): skrip pertama Anda di Python, Node, dan terminal, langkah demi langkah.
- [Contoh](examples.md): skrip siap pakai, fungsi masing-masing, dan cara membukanya.
- [Jika terjadi masalah](troubleshooting.md): setiap pesan error dalam bahasa yang sederhana, dan cara mengatasinya.
- [Gunakan dengan asisten AI](ai-assistants.md): biarkan ChatGPT, Claude, Codex, atau Cursor menulis skrip Cove untuk Anda.
- [Konsep](concepts.md): cara kerja panggilan, izin, latar belakang, dan file.
- [Beralih dari Scriptable](from-scriptable.md): setiap API Scriptable dan padanannya di Cove.
- [Beralih dari Pythonista](from-pythonista.md): modul Pythonista di Cove, apa yang berfungsi dan apa yang tidak.
- [Paket Python Apple (apple_fm_sdk)](apple-foundation-models.md): paket resmi Apple untuk model di perangkatnya, sudah terpasang di Cove: percakapan, streaming, dan alat, dengan kode yang sama seperti di Mac.
- [Referensi](reference/index.md): setiap metode, lengkap dengan penggunaan di Python, Node, dan terminal beserta contohnya.

Untuk membuka dokumentasi ini dari Cove, jalankan **Cove SDK: Open Documentation** dari menu Bantuan, atau dari Palet Perintah (daftar semua perintah Cove yang bisa dicari; ⇧⌘P di keyboard). Perintah ini akan membukanya di situs web ini dalam bahasa Anda. Salinan berbahasa Inggris sudah terpasang di dalam Cove untuk saat Anda sedang offline.

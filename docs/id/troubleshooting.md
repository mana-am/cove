# Saat terjadi masalah

Cari pesan yang Anda lihat di bawah ini. Setiap bagian menjelaskan artinya dengan bahasa sederhana serta langkah yang perlu dilakukan.

## Sekilas tentang error

Saat suatu panggilan gagal, skrip Anda berhenti dengan error yang memiliki kode singkat. Python dan Node menampilkan `CoveError`, dan terminal mencetak `cove: <code>: <message>`.

| Kode | Artinya | Yang harus dilakukan |
| --- | --- | --- |
| `permission-denied` | Anda (atau pengguna skrip) menolak izin. | Aktifkan di Pengaturan › App › Cove. [Selengkapnya](#permission-denied) |
| `needs-foreground` | Metode menampilkan sesuatu di layar, tetapi Cove tidak terbuka. | Buka Cove dan jalankan di sana. [Selengkapnya](#needs-foreground) |
| `capability-unavailable` | Perangkat atau versi iOS ini tidak mendukungnya. | Periksa dengan `cove methods`. [Selengkapnya](#capability-unavailable) |
| `timeout` | Proses terlalu lama, sehingga Cove menghentikannya. | Coba lagi, atau berikan waktu lebih lama. [Selengkapnya](#timeout) |
| `invalid-input` | Nilai yang Anda berikan tidak ada, salah ketik, atau salah jenis. | Bandingkan dengan halaman metode di referensi. [Selengkapnya](#invalid-input) |
| `busy` | Ada proses lain yang sedang menggunakannya saat ini. | Tunggu sebentar dan coba lagi. |
| `cancelled` | Program menghentikan panggilan: Ctrl+C, atau program berakhir lebih dulu. | Di Node, gunakan `await` di setiap panggilan. |
| `unknown-method` | Versi Cove ini tidak memiliki metode tersebut. | Periksa ejaan, atau perbarui Cove. |
| `native-error` | iOS melaporkan adanya masalah. | Baca pesannya: di sana tertulis apa yang dilaporkan iOS. |
| `needs-app` | Skrip berjalan di luar Cove. | Jalankan di dalam Cove. [Selengkapnya](#needs-app) |

Mengetuk Batalkan di dialog atau pemilih bukanlah error. Panggilan tersebut mengembalikan `None` di Python dan `null` di Node, jadi pastikan Anda memeriksanya.

<a id="permission-denied"></a>

## `permission-denied`: Anda menolak izin

iOS bertanya satu kali sebelum Cove dapat menggunakan data pribadi: kalender, pengingat, kontak, foto, lokasi, kamera, mikrofon, dan sebagainya. Jika Anda mengetuk Jangan Izinkan, setiap panggilan berikutnya akan gagal dengan `permission-denied`, dan iOS tidak akan bertanya lagi.

Untuk memperbaikinya, buka app Pengaturan, masuk ke **App › Cove**, lalu aktifkan izinnya. Setelah itu, jalankan skrip lagi.

> Izin hanya diminta saat Cove terbuka di layar. Jalankan skrip baru satu kali di Cove dan jawab pertanyaan izin sebelum Anda menjalankannya dari widget atau pintasan.

<a id="terminal-approval"></a>

## Terminal bertanya "Allow terminal programs to use …?"

Program Linux apa pun dapat berjalan di terminal Cove, termasuk program yang Anda pasang sendiri. Jadi, saat pertama kali sebuah program terminal membaca satu jenis data pribadi dengan `cove call`, seperti kalender Anda, Cove akan bertanya satu kali. Jawaban Anda disimpan untuk jenis data tersebut.

- Skrip Python dan Node di Cove (`python3`, `node`, tombol Run) tidak akan bertanya. Hanya program terminal lain yang bertanya.
- Lihat jawaban Anda: `cove call app.terminalAccess.list`.
- Ubah pikiran Anda: `cove call app.terminalAccess.reset` menghapus semua jawaban, sehingga Anda akan ditanya lagi lain kali. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` hanya menghapus satu jenis data.

Jika Anda menolak, panggilan akan gagal dengan `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove tidak di layar

Beberapa metode menampilkan sesuatu: peringatan, daftar, pemilih, kamera, lembar berbagi. Sebagian lainnya membutuhkan Cove di layar karena alasan lain, seperti lokasi Anda saat ini atau membaca papan klip. Metode ini hanya berfungsi saat Cove terbuka.

Skrip yang dimulai dari tombol widget, skrip pembaruan widget, atau tindakan Pintasan yang tidak membuka Cove berjalan tanpa jendela. Di sana, metode-metode ini gagal dengan `needs-foreground`.

- Jalankan skrip di Cove saja, dengan ▶ atau di terminal.
- Di Pintasan, gunakan **Run Command in Cove**: tindakan ini membuka Cove terlebih dahulu.
- Atau periksa lebih dulu dan lakukan hal yang lebih senyap, seperti mengirim notifikasi. `app.capabilities.get` memberi tahu Anda apa yang berfungsi saat ini. Lihat [Latar depan dan latar belakang](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: perangkat ini tidak dapat melakukannya

Metode tersebut ada, tetapi perangkat atau versi iOS ini tidak dapat melakukannya. Penyebab umum:

- Perangkat tidak memiliki perangkat kerasnya: iPad tidak dapat membaca tag NFC atau memutar pola haptik, dan simulator tidak memiliki kamera.
- Versi iOS terlalu lama: AI di perangkat (`ai.local`), terjemahan (`ai.translate`), dan alarm (`pim.alarm`) memerlukan iOS 26 atau lebih baru.
- Pengaturan mati: AI di perangkat memerlukan Apple Intelligence yang diaktifkan di Pengaturan.
- Tidak ada internet: cuaca dan peta memerlukannya.

Ketik `cove methods` di terminal untuk melihat setiap metode dan apakah metode itu berfungsi di perangkat ini sekarang. Di dalam skrip, `app.capabilities.get` memberikan daftar yang sama beserta alasannya. Halaman [contoh](examples.md) melewati fitur yang tidak tersedia dengan pesan singkat, sehingga Anda dapat meniru caranya.

<a id="timeout"></a>

## `timeout`: proses terlalu lama

Setiap metode memiliki batas waktu, agar skrip tidak menunggu selamanya. Peringatan dan pemilih menunggu hingga sepuluh menit; sebagian besar panggilan lainnya 30 detik. Halaman setiap metode di referensi mencantumkan batas waktunya.

- Coba lagi: jaringan yang lambat atau perangkat yang sibuk sering kali menjadi penyebabnya.
- Halaman web (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run`, dan unduhan iCloud menerima parameter `timeout`: berikan detik lebih banyak.

<a id="invalid-input"></a>

## `invalid-input`: ada nilai yang salah

Ada parameter yang hilang, salah ketik, atau salah jenis (teks di tempat yang seharusnya angka). Periksa hal-hal ini terlebih dahulu:

- Penamaan: Python menggunakan garis bawah (`start_date`), Node menggunakan camelCase dalam satu objek (`{ startDate }`), dan terminal menggunakan nama yang sama seperti Node, dalam format JSON.
- Tanggal berupa teks seperti `2026-12-15` atau `2026-12-15T09:30`.
- Di terminal, apit JSON dengan tanda kutip tunggal: `cove call ui.toast '{"text":"Hi"}'`.

Pesan error menyebutkan nama parameternya. Halaman setiap metode di [referensi](reference/index.md) mencantumkan semua parameternya.

## Notifikasi tidak muncul

- Notifikasi mungkin mati untuk Cove. Periksa Pengaturan › App › Cove › Notifikasi, atau jalankan `cove call extension.notification.getStatus`.
- Fokus, seperti Jangan Ganggu atau Tidur, mungkin menyembunyikannya.
- Notifikasi dengan `delay` atau `date` akan datang nanti. `extension.notification.getPending` mencantumkan notifikasi yang masih menunggu.
- Mengirim lagi dengan `id` yang sama akan menggantikan notifikasi sebelumnya, bukan menambah yang baru.

<a id="files"></a>

## Di mana file saya?

File yang dibuat oleh SDK untuk Anda, seperti foto yang Anda pilih, hasil pindai, rekaman, dan tangkapan layar halaman web, masuk ke folder bernama `Cove SDK` di folder home terminal: `~/Cove SDK/Photos`, `~/Cove SDK/Scans`, dan seterusnya. Metode mengembalikan jalur lengkap setiap file, dan jalur tersebut berfungsi di Python, Node, serta terminal.

App File tidak menampilkan folder ini. Untuk menyimpan file, pindahkan ke folder Cove atau ke suatu proyek, atau biarkan pengguna menyimpannya dengan `data.fileExport.save`. Hapus file yang tidak lagi Anda perlukan.

Saat Anda memberikan jalur file ke suatu metode, jalur lengkap adalah yang paling aman. Jalur relatif dijelaskan di [File dan jalur](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, atau "No module named cove"

Modul `cove` hanya berfungsi di dalam Cove pada iPhone dan iPad.

- Di komputer, modul ini tidak dapat berfungsi: tidak ada perangkat yang bisa diajak berkomunikasi. Tulis skripnya di komputer, lalu jalankan di Cove.
- Jangan jalankan `pip install cove` atau `npm install cove`. Itu adalah paket milik orang lain dengan nama yang sama. Modul milik Cove sendiri sudah tersedia di dalam aplikasi.
- Di terminal Cove, `node-linux` bawaan Linux tidak memilikinya (`python3-linux` memilikinya). Gunakan `python3` atau `node` milik Cove, atau `cove call` dari program Linux lainnya.

## Masih bingung?

- Jalankan `cove methods` dan `cove call app.capabilities.get`, lalu lihat apa yang dilaporkan tentang metode tersebut.
- Coba [contoh](examples.md) yang sesuai. Jika berhasil, bandingkan dengan skrip Anda.
- Tanya kami: [Dukungan](https://coveide.app/support/).

# Apabila sesuatu tidak kena

Cari mesej yang anda lihat di bawah. Setiap bahagian menerangkan maksudnya dalam bahasa mudah dan perkara yang perlu dilakukan.

## Ralat sepintas lalu

Apabila panggilan tidak berjaya, skrip anda berhenti dengan ralat yang mempunyai kod ringkas. Python dan Node memaparkan `CoveError`, manakala terminal mencetak `cove: <code>: <message>`.

| Kod | Maksudnya | Perkara yang perlu dilakukan |
| --- | --- | --- |
| `permission-denied` | Anda (atau orang yang menggunakan skrip) menolak kebenaran. | Hidupkannya dalam Seting › App › Cove. [Lagi](#permission-denied) |
| `needs-foreground` | Kaedah memaparkan sesuatu pada skrin, tetapi Cove tidak dibuka. | Buka Cove dan jalankannya di sana. [Lagi](#needs-foreground) |
| `capability-unavailable` | Peranti atau versi iOS ini tidak dapat melakukannya. | Semak dengan `cove methods`. [Lagi](#capability-unavailable) |
| `timeout` | Ia mengambil masa terlalu lama, jadi Cove menghentikannya. | Cuba lagi, atau berikan lebih banyak masa. [Lagi](#timeout) |
| `invalid-input` | Nilai yang anda berikan tiada, tersalah eja atau salah jenis. | Bandingkan dengan halaman kaedah dalam rujukan. [Lagi](#invalid-input) |
| `busy` | Sesuatu yang lain sedang menggunakannya sekarang. | Tunggu sebentar dan cuba lagi. |
| `cancelled` | Program menghentikan panggilan: Ctrl+C, atau ia tamat dahulu. | Dalam Node, `await` setiap panggilan. |
| `unknown-method` | Cove ini tidak mempunyai kaedah tersebut. | Semak ejaan, atau kemas kini Cove. |
| `native-error` | iOS melaporkan masalah. | Baca mesej: ia menyatakan apa yang dikatakan oleh iOS. |
| `needs-app` | Skrip berjalan di luar Cove. | Jalankannya dalam Cove. [Lagi](#needs-app) |

Mengetik Batal dalam dialog atau pemilih bukanlah satu ralat. Panggilan mengembalikan `None` dalam Python dan `null` dalam Node, jadi semak nilai tersebut.

<a id="permission-denied"></a>

## `permission-denied`: anda menolak kebenaran

iOS bertanya sekali sebelum Cove boleh menggunakan perkara peribadi: kalendar, peringatan, kenalan, foto, lokasi, kamera, mikrofon anda dan sebagainya. Jika anda mengetik Jangan Benarkan, setiap panggilan selepas itu gagal dengan `permission-denied`, dan iOS tidak akan bertanya lagi.

Untuk membetulkannya, buka app Seting, pergi ke **App › Cove**, dan hidupkan kebenaran tersebut. Kemudian jalankan skrip sekali lagi.

> Kebenaran hanya ditanya semasa Cove dibuka pada skrin. Jalankan skrip baharu sekali dalam Cove dan jawab soalan tersebut sebelum anda memulakannya daripada widget atau pintasan.

<a id="terminal-approval"></a>

## Terminal bertanya "Benarkan program terminal menggunakan …?"

Sebarang program Linux boleh berjalan dalam terminal Cove, termasuk program yang anda pasang. Jadi kali pertama program terminal membaca satu jenis data peribadi dengan `cove call`, seperti kalendar anda, Cove bertanya kepada anda sekali. Jawapan anda disimpan untuk jenis data tersebut.

- Skrip Python dan Node dalam Cove (`python3`, `node`, butang Jalankan) tidak bertanya. Hanya program terminal lain yang berbuat demikian.
- Lihat jawapan anda: `cove call app.terminalAccess.list`.
- Tukar fikiran: `cove call app.terminalAccess.reset` melupakan setiap jawapan, jadi anda akan ditanya lagi lain kali. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` melupakan satu sahaja.

Jika anda menjawab tidak, panggilan gagal dengan `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove tiada pada skrin

Sesetengah kaedah memaparkan sesuatu: isyarat, senarai, pemilih, kamera, helaian kongsi. Sesetengahnya memerlukan Cove pada skrin atas sebab lain, seperti lokasi semasa anda atau membaca papan klip. Ia hanya berfungsi semasa Cove dibuka.

Skrip yang dimulakan daripada butang widget, skrip muat semula widget atau tindakan Pintasan yang tidak membuka Cove berjalan tanpa tetingkap. Di situ kaedah ini gagal dengan `needs-foreground`.

- Jalankan skrip dalam Cove sebaliknya, dengan ▶ atau dalam terminal.
- Dalam Pintasan, gunakan **Jalankan Perintah dalam Cove**: ia membuka Cove dahulu.
- Atau semak dahulu dan lakukan sesuatu yang lebih senyap, seperti pemberitahuan. `app.capabilities.get` memberitahu anda perkara yang berfungsi sekarang. Lihat [Latar depan dan latar belakang](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: peranti ini tidak dapat melakukannya

Kaedah itu wujud, tetapi peranti ini atau versi iOS ini tidak dapat melakukannya. Sebab biasa:

- Peranti tiada perkakasan: iPad tidak boleh membaca tag NFC atau memainkan corak haptik, dan simulator tiada kamera.
- iOS terlalu lama: AI pada peranti (`ai.local`), terjemahan (`ai.translate`) dan penggera (`pim.alarm`) memerlukan iOS 26 atau lebih baharu.
- Seting dimatikan: AI pada peranti memerlukan Apple Intelligence dihidupkan dalam Seting.
- Tiada internet: cuaca dan peta memerlukannya.

Taip `cove methods` dalam terminal untuk melihat setiap kaedah dan sama ada ia berfungsi pada peranti ini sekarang. Dalam skrip, `app.capabilities.get` memberikan senarai yang sama, bersama sebabnya. [Contoh](examples.md) melangkau ciri yang tiada dengan mesej ringkas, jadi anda boleh meniru cara ia melakukannya.

<a id="timeout"></a>

## `timeout`: ia mengambil masa terlalu lama

Setiap kaedah mempunyai had masa, jadi skrip tidak akan menunggu selama-lamanya. Isyarat dan pemilih menunggu sehingga sepuluh minit untuk anda; kebanyakan panggilan lain 30 saat. Halaman setiap kaedah dalam rujukan menyatakan hadnya.

- Cuba lagi: rangkaian yang perlahan atau peranti yang sibuk sering menjadi puncanya.
- Halaman web (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` dan muat turun iCloud menerima parameter `timeout`: berikan lebih banyak saat.

<a id="invalid-input"></a>

## `invalid-input`: nilai salah

Parameter tiada, tersalah eja atau salah jenis (teks di tempat yang sepatutnya nombor). Semak perkara ini dahulu:

- Nama: Python menggunakan garis bawah (`start_date`), Node menggunakan camelCase dalam satu objek (`{ startDate }`), dan terminal menggunakan nama yang sama seperti Node, dalam JSON.
- Tarikh ialah teks seperti `2026-12-15` atau `2026-12-15T09:30`.
- Dalam terminal, letakkan JSON dalam petikan tunggal: `cove call ui.toast '{"text":"Hi"}'`.

Mesej ralat menamakan parameter tersebut. Halaman setiap kaedah dalam [rujukan](reference/index.md) menyenaraikan parameternya.

## Pemberitahuan tidak dipaparkan

- Pemberitahuan mungkin dimatikan untuk Cove. Semak Seting › App › Cove › Pemberitahuan, atau jalankan `cove call extension.notification.getStatus`.
- Fokus, seperti Jangan Ganggu atau Tidur, mungkin menyembunyikannya.
- Pemberitahuan dengan `delay` atau `date` tiba kemudian. `extension.notification.getPending` menyenaraikan yang masih menunggu.
- Menghantar semula dengan `id` yang sama menggantikan yang terdahulu dan bukannya menambah yang lain.

<a id="files"></a>

## Di manakah fail saya?

Fail yang dibuat oleh SDK untuk anda, seperti foto yang anda pilih, imbasan, rakaman dan syot layar halaman web, pergi ke folder bernama `Cove SDK` dalam folder utama terminal: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` dan sebagainya. Kaedah mengembalikan laluan penuh setiap fail, dan laluan itu berfungsi dalam Python, Node dan terminal.

App Fail tidak memaparkan folder ini. Untuk menyimpan fail, alihkannya ke dalam folder Cove atau projek, atau biarkan pengguna menyimpannya dengan `data.fileExport.save`. Padamkan fail yang tidak lagi anda perlukan.

Apabila anda memberikan laluan fail kepada kaedah, laluan penuh adalah paling selamat. Laluan relatif diterangkan dalam [Fail dan laluan](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, atau "No module named cove"

Modul `cove` hanya berfungsi di dalam Cove pada iPhone dan iPad.

- Pada komputer, ia tidak boleh berfungsi: tiada peranti untuk berhubung. Tulis skrip pada komputer, kemudian jalankannya dalam Cove.
- Jangan `pip install cove` atau `npm install cove`. Itu adalah pakej orang lain dengan nama yang sama. Modul Cove sendiri sudah sedia ada.
- Dalam terminal Cove, `node-linux` bagi Linux tidak mempunyainya (`python3-linux` ada). Gunakan `python3` atau `node` milik Cove, atau `cove call` daripada mana-mana program Linux lain.

## Masih tersekat?

- Jalankan `cove methods` dan `cove call app.capabilities.get` dan lihat apa yang dikatakannya tentang kaedah tersebut.
- Cuba [contoh](examples.md) yang sepadan. Jika ia berfungsi, bandingkannya dengan skrip anda.
- Tanya kami: [Sokongan](https://coveide.app/support/).

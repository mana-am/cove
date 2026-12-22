# Konsep

Halaman ini menerangkan cara Cove SDK berfungsi: bagaimana panggilan bergerak, apa yang boleh berlaku jika ada masalah, keizinan yang diperlukan, apa yang berfungsi di latar belakang, dan ke mana fail pergi. Baca sekali; panduan dan rujukan dibina berdasarkan konsep ini.

## Cara panggilan berfungsi

Setiap kaedah mempunyai satu nama penuh, seperti `pim.calendar.getEvents`. Cove menyimpan satu jadual bagi kaedah-kaedah ini. Python, Node dan terminal semuanya mencapai jadual yang sama, jadi kaedah yang sama berkelakuan sama di mana-mana sahaja.

- **Python** (Cove Python: `python3` dalam terminal Cove, butang Run, buku nota, tindakan Pintasan): `import cove`. Panggilan menunggu sehingga ia selesai dan mengembalikan hasilnya. Nama menggunakan garis bawah (`cove.pim.calendar.get_events`) dan setiap parameter dinamakan (`start_date="2026-12-15"`). Semasa panggilan menunggu, benang Python lain terus berjalan.
- **Node** (Cove Node: `node` dalam terminal Cove dan butang Run): `import { pim } from 'cove'` atau `const { pim } = require('cove')`. Panggilan mengembalikan Promise. Nama menggunakan camelCase dan parameter ialah satu objek (`{ startDate: '2026-12-15' }`).
- **Terminal**: `cove call <method> '<json>'` mencetak hasil sebagai JSON, sedia untuk `jq`; apabila hasilnya null (Batal, tiada apa-apa dijumpai) ia tidak mencetak apa-apa, jadi `[ -z "$answer" ]` memberitahu anda. Ia berfungsi daripada mana-mana bahasa dan mana-mana program Linux. Ia keluar dengan 0 apabila panggilan berjaya, 1 apabila gagal, 2 apabila nama kaedah atau parameter salah, dan 130 selepas Ctrl+C. Dua arahan ringkas: `cove notify "Title" "Text"` dan `cove methods`.

Parameter dan hasil ialah JSON, cara mudah untuk menulis data sebagai teks: teks, nombor, benar dan palsu, senarai dan objek. Tarikh ialah teks ISO 8601, seperti `2026-12-15` atau `2026-12-15T09:30` (waktu tempatan tanpa zon).

Kaedah yang paling kerap digunakan mempunyai nama pendek dalam Python dan Node: `cove.notify`, `cove.speak`, `cove.copy` dan `cove.paste`.

Modul `cove` disertakan dengan Cove dan sentiasa sepadan dengan aplikasi. Jangan `pip install` atau `npm install` pakej bernama `cove`; modul milik Cove sendiri akan ditemui dahulu. Jika Cove anda lebih baharu daripada kaedah yang anda perlukan dalam modul, panggilnya mengikut nama: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` dalam Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` dalam Node.

Modul ini hanya berfungsi di dalam Cove pada iPhone dan iPad (`python3`, `python3-linux` dan Cove `node`). Pada komputer, atau dalam `node-linux` Linux, ia menimbulkan ralat `needs-app`. Program Linux lain boleh menggunakan `cove call`.

<a id="errors"></a>

## Ralat

Panggilan yang tidak berjaya menimbulkan `cove.CoveError` dalam Python dan `CoveError` dalam Node. Dalam terminal, `cove call` mencetak `cove: <code>: <message>`. Ralat mempunyai `code`, mesej, dan `retryable`, yang menyatakan sama ada mencuba lagi kemudian mungkin berjaya.

| Kod | Apa yang berlaku | Boleh cuba semula |
| --- | --- | --- |
| `permission-denied` | Pengguna tidak membenarkannya (keizinan sistem, atau akses terminal). | tidak |
| `needs-foreground` | Ia memerlukan Cove terbuka pada skrin, dan Cove tidak terbuka (butang widget, larian Pintasan di latar belakang). | ya |
| `capability-unavailable` | Peranti atau sistem ini tidak boleh melakukannya: tiada kamera, iOS lebih lama, Apple Intelligence dimatikan, tiada rangkaian. | tidak |
| `invalid-input` | Parameter tiada, mempunyai jenis yang salah, atau nilai yang tidak boleh diterimanya. | tidak |
| `busy` | Sesuatu yang lain sedang menggunakannya sekarang. | ya |
| `timeout` | Ia mengambil masa lebih lama daripada yang dibenarkan oleh kaedah. Cove menghentikannya. | ya |
| `cancelled` | Program menghentikannya: Ctrl+C, atau program tamat dahulu. | tidak |
| `unknown-method` | Tiada kaedah sedemikian dalam Cove ini. Kemas kini Cove, atau semak namanya. | tidak |
| `native-error` | iOS melaporkan ralat. Mesej menyatakan apakah ralat tersebut. | tidak |
| `needs-app` | Modul berjalan di luar Cove. | tidak |

Apa yang perlu dilakukan untuk setiap satu, dalam bahasa mudah: [Apabila sesuatu tidak kena](troubleshooting.md).

Pengguna yang membatalkan bukan satu ralat. Apabila seseorang mengetik Batal dalam dialog, menutup pemilih atau helaian kongsi, panggilan mengembalikan `None` dalam Python dan `null` dalam Node. Sentiasa semak nilai tersebut.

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

Tekan Ctrl+C dalam terminal semasa panggilan menunggu, dan panggilan itu juga dibatalkan: dialog terbuka ditutup, pertuturan berhenti, halaman web berhenti memuatkan. Dalam Python anda mendapat `KeyboardInterrupt` seperti biasa. `cove call` keluar dengan 130. Apabila program Node tamat, panggilan yang belum selesai dibatalkan.

Setiap kaedah juga mempunyai had masa. Apabila masa tamat, Cove membatalkan panggilan dan ia gagal dengan `timeout`. Dialog dan pemilih menunggu sehingga sepuluh minit; kebanyakan panggilan lain 30 saat. Rujukan menyenaraikan had setiap kaedah.

## Keizinan

Kaedah yang membaca data peribadi atau menggunakan perkakasan memerlukan keizinan sistem pada kali pertama: Kalendar, Peringatan, Kenalan, Lokasi, Foto, Kamera, Mikrofon, Pengecaman Pertuturan, Pemberitahuan, Gerakan & Kecergasan, Bluetooth, Kesihatan dan Penggera. Rujukan menyatakan keizinan yang diperlukan oleh setiap kaedah.

- Panggilan pertama menunjukkan gesaan sistem. Lakukan panggilan pertama itu dengan Cove terbuka pada skrin, contohnya dengan menjalankan skrip sekali daripada editor.
- Jika pengguna berkata tidak, panggilan gagal dengan `permission-denied`. Pengguna menukarnya dalam Seting › Aplikasi › Cove.
- Sesetengah bahagian mempunyai kaedah yang hanya meminta, seperti `pim.calendar.requestAccess`. Anda tidak memerlukannya: mana-mana panggilan akan meminta apabila diperlukan.

Skrip dalam Cove adalah milik anda, jadi Cove tidak bertanya lagi untuk setiap skrip. iOS memutuskan sekali untuk semua bahagian Cove.

### Kelulusan sekali sahaja terminal

Mana-mana program Linux boleh berjalan dalam terminal Cove, termasuk pakej yang anda pasang. Jadi pada kali pertama program terminal (`cove call` atau program yang menjalankannya) membaca satu jenis data peribadi, seperti kalendar atau lokasi anda, Cove bertanya kepada anda: "Benarkan program terminal menggunakan kalendar?". Jawapan anda disimpan untuk jenis data tersebut.

- Program dalam Cove Python dan Cove Node (`python3`, `node`, butang Run) tidak memerlukan ini; hanya program terminal lain yang memerlukannya.
- Lihat jawapan anda dengan `cove call app.terminalAccess.list`. Lupakannya dengan `cove call app.terminalAccess.reset`, supaya anda ditanya semula.
- Jika anda berkata tidak, panggilan gagal dengan `permission-denied`. Soalan memerlukan Cove pada skrin; tanpanya panggilan gagal dengan `needs-foreground`.

<a id="foreground-and-background"></a>

## Latar depan dan latar belakang

Sesetengah kaedah menunjukkan sesuatu pada skrin: dialog, senarai, pemilih, helaian kongsi, kamera, pratonton fail. Sesetengahnya memerlukan Cove pada skrin atas sebab lain, seperti lokasi semasa. Ia hanya berfungsi semasa Cove terbuka pada skrin.

Skrip juga boleh berjalan tanpa tetingkap: daripada tindakan Pintasan yang tidak membuka Cove, daripada butang pada widget skrin utama, daripada skrip segar semula widget. Di sana, kaedah tersebut gagal dengan `needs-foreground`. Semua yang lain berfungsi: pemberitahuan, kalendar (setelah dibenarkan), penulisan papan klip, Rantai Kunci, fail, halaman web di luar pandangan, widget.

Semak sebelum anda memanggil. `app.capabilities.get` mengembalikan, untuk setiap kaedah, sama ada ia boleh digunakan di sini dan sekarang serta sebabnya jika tidak:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Sebabnya ialah `device` (peranti ini tidak memilikinya), `os` (ia memerlukan iOS yang lebih baharu), `needs-foreground` (Cove tiada pada skrin) atau `entry` (cara larian ini tidak boleh menggunakannya). Dari terminal, `cove methods` menunjukkan senarai yang sama.

<a id="files-and-paths"></a>

## Fail dan laluan

Fail yang dibuat oleh SDK untuk anda pergi ke `~/Cove SDK/<kind>`: folder Cove SDK dalam folder rumah terminal (`~`), yang sentiasa ada pada Linux, walau apa pun folder yang dibuka oleh editor. Ia berada di dalam aplikasi, jadi aplikasi Fail tidak menunjukkannya: untuk menyimpan fail, alihkannya ke folder Cove atau projek, atau biarkan pengguna menyimpannya dengan `data.fileExport.save`. Sebagai contoh:

- `Photos`: foto yang anda pilih, atau yang terbaharu daripada pustaka anda.
- `Camera`: foto dan video yang anda ambil.
- `Scans`: halaman dokumen yang diimbas.
- `Imports`: fail yang anda pilih dengan pemilih fail sistem.
- `Clipboard`: imej daripada papan klip.
- `Recordings`: bunyi yang anda rakam.

Tangkapan skrin halaman web (`web.screenshot`) juga mendapat folder di sana. Kaedah mengembalikan laluan penuh setiap fail. Laluan yang sama berfungsi dalam Cove Python, Cove Node dan terminal, walau apa pun folder yang anda buka. Alihkan atau padamkan fail ini apabila anda tidak lagi memerlukannya.

Apabila anda memberikan laluan fail kepada kaedah:

- Laluan penuh adalah paling selamat: `os.path.abspath("notes.txt")` dalam Python, `path.resolve('notes.txt')` dalam Node.
- Parameter yang jenisnya `path` dalam rujukan mengambil laluan relatif sebagai relatif kepada folder semasa program (folder semasa terminal untuk `cove call`).
- Parameter fail lain membaca laluan relatif sebagai relatif kepada folder Cove (Dokumen), seperti `Scripts/water.py`. Skrip yang dinamakan oleh butang widget, pemberitahuan atau pautan `cove://run` berfungsi dengan cara yang sama.
- Dari terminal, fail mesti berada dalam folder yang dibuka oleh Cove (seperti folder Cove sendiri atau projek yang anda buka), bukan hanya di dalam Linux (seperti `/tmp`). Folder rumah `~` juga berfungsi, iaitu tempat fail di atas berada.

## Dari mana datangnya larian

Skrip anda boleh bermula dari luar editor: pautan, butang widget skrin utama, pemberitahuan yang diketik, atau Pintasan. Skrip mengetahui cara ia bermula dalam `cove.context` (Python) atau `context` (Node). Ia dibaca daripada pemboleh ubah persekitaran `COVE_CONTEXT`, jadi program dalam bahasa lain juga boleh membacanya. Apabila anda menjalankan skrip secara manual, ia kosong.

| `source` | Dimulakan oleh | Medan lain |
| --- | --- | --- |
| `link` | pautan `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | pautan `cove://x-callback-url/run?script=...` daripada aplikasi lain | `url`, `input` |
| `notification` | mengetik pemberitahuan yang dihantar dengan `run` | `notification`: `{ id, action }` |
| `widget` | butang widget, atau skrip segar semulanya | `widget`, `action` (`button` atau `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Pautan:

- `cove://run?script=Scripts/report.py&arg=today` menjalankan skrip dalam terminal baharu, supaya anda melihat outputnya. Ulang `arg` untuk lebih banyak argumen; ia tiba sebagai `sys.argv[1:]` atau `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` menjalankannya tanpa tetingkap dan membuka `x-success` dengan `result=<output>` (`x-error` dengan `errorMessage=` apabila ia gagal). Aplikasi yang menyokong x-callback-url boleh menggunakannya.
- Kali pertama pautan menamakan skrip, Cove bertanya sama ada mahu menjalankannya. "Sentiasa Benarkan" mengingati skrip tersebut.

Daripada Pintasan, tindakan Cove Run Shell Command, Run Python Code dan Run Python Script memulakan skrip anda tanpa membuka Cove. Skrip membaca input pintasan dengan `shortcuts.getInput` dan menetapkan hasil tindakan dengan `shortcuts.setOutput`. Lihat [panduan Pintasan](guides/shortcuts.md).

## Menyemak apa yang berfungsi

- `cove methods` dalam terminal menyenaraikan setiap kaedah dan sama ada ia boleh digunakan sekarang.
- `app.capabilities.get` memberikan perkara yang sama dalam skrip, dengan versi SDK dan versi sistem.
- Setiap entri rujukan kaedah menyatakan di mana ia berfungsi, keizinan yang diperlukan, had masanya, dan versi Cove yang menambahkannya.

Untuk mereka yang bekerja pada Cove sendiri: SDK mempunyai ujian kendiri dalam `sdk/tests` kod sumber Cove. Ia menjalankan setiap kaedah yang boleh dalam Python, Node dan terminal, dalam simulator, dan menyenaraikan semakan yang hanya boleh dilakukan oleh manusia.

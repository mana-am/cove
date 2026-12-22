# Jalankan skrip daripada Pintasan dan pautan

Tindakan Cove dalam Pintasan menjalankan skrip Python, Node atau shell tanpa membuka Cove. `shortcuts.getInput` dan `shortcuts.setOutput` menerima dan menghantar teks, `shortcuts.run` memanggil pintasan daripada skrip, dan pautan `cove://run` memulakan skrip dari mana-mana.

## Tindakan Cove dalam Pintasan

| Tindakan | Fungsinya |
| --- | --- |
| **Jalankan Kod Python** | Menjalankan kod yang anda taip dalam Cove Python tanpa membuka Cove. Argumen dimasukkan ke dalam `sys.argv[1:]`. Tindakan mengembalikan apa yang dicetak oleh kod. |
| **Jalankan Skrip Python** | Menjalankan fail `.py` daripada folder Cove, seperti `Scripts/report.py`, tanpa membuka Cove. Argumen dimasukkan ke dalam `sys.argv[1:]`. |
| **Jalankan Perintah Shell** | Menjalankan perintah dalam Linux Cove, dari folder Cove, tanpa membuka app. Input menjadi input piawai. Gunakannya untuk Node (`node Scripts/tool.mjs`), Bash dan bahasa lain. |
| **Jalankan Perintah dalam Cove** | Membuka Cove dan menjalankan perintah dalam terminal baharu yang memaparkan outputnya. |

Semua tindakan berfungsi dalam automasi peribadi dan dengan Siri. Untuk tiga tindakan pertama, hidupkan Berhenti Jika Gagal supaya pintasan berhenti apabila skrip tamat dengan ralat.

## Input dan output

`shortcuts.getInput()` mengembalikan teks yang diberikan oleh pintasan untuk pelaksanaan ini melalui medan Input pada **Jalankan Perintah Shell**. Kaedah ini mengembalikan `None` (Node: `null`) jika skrip dimulakan di luar Pintasan. Untuk tindakan Python, berikan teks melalui Argumen dan baca `sys.argv`.

`shortcuts.setOutput` menetapkan nilai yang dikembalikan oleh tindakan, menggantikan semua yang dicetak oleh skrip. Teks dikembalikan seperti asal, manakala senarai dan objek dikembalikan sebagai teks JSON. Kaedah ini mengembalikan nilai palsu jika Pintasan tidak memulakan skrip.

Skrip Python berikut menggunakan tindakan **Jalankan Perintah Shell** dengan perintah `python3 Scripts/words.py` dan teks dalam medan Input.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Pintasan menerima `{"words": 12, "characters": 64}`. Gunakan Dapatkan Kamus daripada Input untuk membaca nilainya.

Berikut versi Node dengan perintah `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Dalam Bash, gunakan perintah terminal berikut.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Ciri yang berfungsi tanpa tetingkap

Tindakan di atas, butang widget dan pautan x-callback-url menjalankan skrip semasa Cove ditutup. Dalam keadaan ini, perkara berikut terpakai.

- Kaedah yang boleh berjalan tanpa paparan termasuk pemberitahuan, kalendar, peringatan, kenalan, fail, Rantai Kunci, iCloud, `web.evaluate`, model pada peranti dan widget.
- Kaedah yang memaparkan sesuatu atau memerlukan Cove pada skrin gagal dengan `needs-foreground`. Ini termasuk `ui.*`, pemilih, kamera, helaian kongsi, bacaan papan klip, lokasi semasa, haptik dan `shortcuts.run`.
- Permintaan kebenaran hanya muncul apabila Cove terbuka. Jalankan skrip sekali dalam Cove, jawab permintaan dan kemudian automasikannya.
- App di latar belakang menerima kurang memori. Sistem mungkin menghentikan skrip yang menggunakan banyak memori, seperti tatasusunan NumPy atau jadual Pandas yang besar. Gunakan **Jalankan Perintah dalam Cove** untuk skrip tersebut.

Untuk menyemak sebelum mencuba, `cove.app.capabilities.get()["methods"]["ui.alert"]` memberikan `{"available": false, "reason": "needs-foreground"}` apabila tiada tetingkap.

## Jalankan pintasan daripada skrip

`shortcuts.run` membuka app Pintasan, menjalankan pintasan yang ditetapkan mengikut nama tepatnya, kemudian kembali ke Cove dan mengembalikan output pintasan sebagai teks. Cove mesti terbuka pada skrin.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Kaedah ini mengembalikan `None` (`null`) jika pintasan tiada output atau anda menghentikannya. Jika Pintasan tidak kembali ke Cove, panggilan gagal dengan `timeout` selepas bilangan saat yang ditetapkan dalam `timeout` (300 secara lalai). `shortcuts.open(name="Log Water")` hanya memaparkan pintasan.

## Mulakan skrip dengan pautan

Mana-mana app, halaman web atau pintasan (Buka URL) boleh memulakan skrip dalam folder Cove.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` ialah laluan relatif kepada folder Cove atau laluan mutlak. Skrip Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby dan shell disokong.
- Setiap `arg` menjadi satu argumen (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` memberikan teks yang boleh dibaca oleh skrip melalui `cove.context["input"]`.
- Cove dibuka dan menjalankan skrip dalam terminal baharu. Pada kali pertama, Cove menawarkan pilihan Jalankan, Sentiasa Benarkan atau Batal. Mana-mana halaman web boleh membuka pautan seperti ini, jadi benarkan cara ini hanya untuk skrip yang anda percayai.

Untuk menjalankan skrip tanpa membuka terminal dan mendapatkan semula outputnya, gunakan format x-callback-url.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Apabila skrip tamat dengan status 0, Cove membuka `x-success` dengan `result=<what it printed>`. Jika skrip gagal, Cove membuka `x-error` dengan `errorMessage` dan `errorCode`.

## Cara skrip dimulakan

`cove.context` (Python) dan `context` (Node) memberitahu skrip cara ia dimulakan. Kedua-duanya bernilai `{}` apabila anda menjalankan skrip sendiri atau apabila tindakan Pintasan memulakannya. Untuk tindakan Pintasan, gunakan `shortcuts.getInput()`.

| `source` | Dimulakan oleh | Kandungan konteks lain |
| --- | --- | --- |
| `link` | Pautan `cove://run` | `url`, `input` |
| `x-callback-url` | Pautan `cove://x-callback-url/run` | `url`, `input` |
| `notification` | Ketikan pada pemberitahuan yang dihantar dengan `run` | `notification` mengandungi `{id, action}` (`open` atau ID butang) |
| `widget` | Butang widget atau skrip segar semula | `widget` (ID widget), `action` (`button` atau `refresh`) |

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

Konteks disimpan sebagai JSON dalam pemboleh ubah persekitaran `COVE_CONTEXT`, jadi skrip shell dan bahasa lain juga boleh membacanya.

## Masalah yang mungkin berlaku

- Jika tindakan tidak mengembalikan apa-apa, skrip tidak mencetak output dan tidak memanggil `setOutput`. Semak Pelaksanaan Terbaharu dalam Cove, yang juga tersedia sebagai widget.
- `needs-foreground` bermakna skrip menggunakan kaedah yang memerlukan Cove pada skrin. Lihat senarai di atas.
- `permission-denied` bermakna kebenaran ditolak. Hidupkannya dalam Seting › App › Cove.
- Jika tiada apa-apa berlaku apabila pautan dibuka, laluan `script` tiada dalam folder Cove atau anda telah mengetik Batal.

## Langkah seterusnya

- Dalam folder `cove-sdk` dalam Contoh Cove, anda boleh terus menjalankan `shortcuts_io.sh` (input dan output dengan Jalankan Perintah Shell) dan `run_from_link.py` (pautan `cove://run` dan item Spotlight yang memulakan skrip, serta kandungan `cove.context`).
- Jalankan automasi setiap pagi. [Jadual hari ini dalam satu pemberitahuan pagi](morning-agenda.md).
- Jalankan skrip daripada menu kongsi Safari melalui pintasan. [Simpan halaman web sebagai Markdown](save-web-page.md).
- Ketahui lebih lanjut tentang kebenaran, pelaksanaan latar belakang dan ralat. [Konsep](../concepts.md).

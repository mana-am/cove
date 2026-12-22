# Bermula

Skrip Cove SDK pertama anda hanya mengambil masa beberapa minit: ia menghantar pemberitahuan dan menyebut hai dengan kuat. Anda hanya perlukan Cove dan tiada yang lain: modul `cove` (bahagian Cove yang berinteraksi dengan skrip anda) sudah terbina dalam, jadi tiada apa yang perlu dipasang.

## Python

Cipta fail bernama `hello.py` dalam mana-mana folder yang anda buka di Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Tekan ▶ (Run) di bahagian kanan atas editor, atau taip `python3 hello.py` dalam terminal Cove. Buat kali pertama, iOS akan bertanya sama ada Cove boleh menghantar pemberitahuan: ketik Benarkan. Kemudian pemberitahuan akan muncul, dan peranti anda menyebut "Hello from Cove".

Dalam Python, setiap panggilan akan menunggu sehingga selesai dan memulangkan hasilnya. Nama menggunakan garis bawah, dan setiap parameter (nilai yang anda berikan kepada panggilan) dinamakan: `title="..."`.

### Cove Python dan Linux Python

Cove menyertakan dua persekitaran Python, dan modul `cove` berfungsi dalam kedua-duanya:

- **Cove Python (`python3`, `pip`, butang ▶ Run, buku nota dan Pintasan)**: Python 3.14 yang berjalan secara natif di dalam aplikasi. Ia bermula dalam beberapa milisaat, berfungsi secara luar talian dengan NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` dan `apple_fm_sdk` yang sudah terbina dalam, dan membolehkan anda memasang pakej Python tulen dengan `pip install`.
- **Linux Python (`python3-linux`, `pip-linux`, atau `COVE_PYTHON_DISABLE=1`)**: Python Linux penuh di dalam persekitaran terminal Cove. Gunakannya apabila pakej memerlukan kompilasi C/Rust natif atau pustaka sistem Linux, atau apabila bekerja dengan fail di luar folder Cove.

## JavaScript dan TypeScript

Cipta fail bernama `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Tekan ▶ (Run), atau taip `node hello.mjs` dalam terminal. Dalam Node, setiap panggilan memulangkan Promise: cara JavaScript mengatakan "jawapannya akan tiba sebentar lagi". Tulis `await` di hadapan panggilan untuk menunggunya. Parameternya ialah satu objek, `{ title: '...' }`. Akhiran `.mjs` membolehkan anda menggunakan `await` di bahagian atas fail. Dalam fail `.js`, gunakan `const { notify } = require('cove')` di dalam fungsi `async`. Lebih suka TypeScript? Namakan fail `hello.ts`: Cove menjalankannya begitu sahaja, dan editor mengetahui jenis setiap kaedah.

## Terminal

Mana-mana atur cara dalam terminal Cove boleh menggunakan SDK dengan `cove call`, jadi ia juga berfungsi daripada Bash, PHP, Ruby dan atur cara Linux:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` mengambil nama penuh kaedah dan parameternya sebagai JSON (data yang ditulis sebagai teks, seperti `{"text":"Hi"}`), dan mencetak hasilnya sebagai JSON. Apabila tiada hasil (`null`, contohnya selepas Batal), ia tidak mencetak apa-apa. `cove methods` menyenaraikan setiap kaedah dan sama ada ia boleh digunakan sekarang.

## Tanya soalan

Dialog berfungsi dengan cara yang sama. Skrip ini meminta nama anda dan menyapa anda:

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

Apabila anda mengetik Batal, panggilan memulangkan `None` dalam Python dan `null` dalam Node. Itu bukan ralat.

## Apabila sesuatu tidak kena

Panggilan yang tidak berfungsi akan menimbulkan ralat dengan kod yang menerangkan sebabnya:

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

Kod yang paling biasa: `permission-denied` (anda menolak kebenaran; tukarkannya dalam Seting › Aplikasi › Cove) dan `needs-foreground` (kaedah ini memaparkan sesuatu pada skrin, jadi Cove mesti dibuka). Setiap kod, dalam bahasa yang mudah dan dengan tindakan yang perlu diambil: [Apabila sesuatu tidak kena](troubleshooting.md).

## Contoh sedia untuk dijalankan

Cove disertakan dengan skrip contoh ringkas untuk setiap bahagian SDK. Pilih **File › Open Examples** dalam Cove (atau sentuh dan tahan ikon Cove dan pilih **Examples & Courses**), buka folder `cove-sdk`, buka fail dan tekan ▶. [Contoh](examples.md) menyenaraikan kesemuanya, berserta fungsi setiap satunya dan kebenaran yang mungkin diminta.

- `hello_device.py`: skrip di atas dalam satu fail: maklumat peranti, ketikan yang boleh anda rasai, ayat yang disebut dengan kuat.
- `dialogs.py`: medan teks, senarai, tarikh, makluman dan sepanduk.
- `notifications.py`: pemberitahuan dengan butang yang menjalankan skrip sekali lagi apabila anda mengetiknya.
- `device_status.sh`: perkara yang sama daripada bash, dengan `cove call` dan `jq`.

Setiap contoh mengendalikan ciri yang tidak dimiliki oleh peranti (simulator tiada kamera) dengan mesej ringkas, jadi anda boleh menjalankan kesemuanya.

## Langkah seterusnya

- Cipta widget skrin utama: [Widget air](guides/water-widget.md).
- Dapatkan acara hari ini setiap pagi: [Agenda pagi](guides/morning-agenda.md).
- Jalankan skrip daripada Pintasan atau Siri: [Pintasan](guides/shortcuts.md).
- Berinteraksi dengan model pada peranti Apple menggunakan pakej Python Apple sendiri, kod yang sama seperti pada Mac: [Pakej Python Apple (apple_fm_sdk)](apple-foundation-models.md).
- Biarkan pembantu AI menulis skrip untuk anda: jalankan **Cove SDK: Add Instructions for AI to This Project** daripada Command Palette, atau lihat [Gunakan dengan pembantu AI](ai-assistants.md).
- Buka dokumentasi ini daripada Cove: jalankan **Cove SDK: Open Documentation** daripada Command Palette atau menu Help. Ia membukanya di laman web dalam bahasa anda, atau salinan bahasa Inggeris yang terbina dalam Cove apabila anda berada di luar talian.
- Lihat setiap kaedah: [Rujukan](reference/index.md).

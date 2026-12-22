# Ringkas isi papan klip dengan model di perangkat

`ai.local.generate` menjawab prompt dengan model Apple di perangkat. Skrip dapat membaca teks yang Anda salin, meringkasnya, lalu menaruh ringkasan kembali di papan klip. Semua ini berjalan di perangkat tanpa koneksi internet.

## Yang akan Anda buat

Salin artikel atau pesan panjang, lalu jalankan skrip. Dialog akan menampilkan ringkasan tiga kalimat. Ketuk Salin untuk mengganti isi papan klip dengan ringkasan.

## Yang Anda perlukan

- iOS atau iPadOS 26 atau lebih baru, perangkat yang mendukung Apple Intelligence, dan Apple Intelligence yang sudah diaktifkan di Pengaturan.
- Cove terbuka di layar agar skrip bisa membaca papan klip dan menampilkan dialog.
- Skrip berjalan tanpa koneksi internet atau kunci API. Seluruh data tetap di perangkat.

Model ini berukuran kecil dan cocok untuk meringkas, menulis ulang, dan mengambil detail dari teks. Kemampuannya terbatas untuk menjawab pertanyaan yang mengandalkan pengetahuan di luar teks.

## Periksa ketersediaan model

```python
import cove

print(cove.ai.local.get_status())
```

Nilai `available` adalah true jika model bisa digunakan. Jika tidak tersedia, `reason` menjelaskan penyebabnya, misalnya `os` (versi sistem di bawah 26) atau `device`. `detail` memberi informasi tambahan, seperti `appleIntelligenceNotEnabled` atau `modelNotReady` (model masih diunduh). `message` berisi kalimat yang bisa ditampilkan.

<a id="in-python"></a>

## Skrip Python

Simpan sebagai `Scripts/summarize.py`.

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()` dan `cove.copy()` adalah nama singkat untuk `cove.data.clipboard.read()` dan `cove.data.clipboard.write()`.
- `ui.alert` mengembalikan indeks tombol yang diketuk. Nilai 0 berarti Salin. Jika dialog ditutup tanpa memilih tombol, hasilnya `None`.
- Teks dibatasi hingga 12.000 karakter. Model hanya dapat membaca teks dalam jumlah terbatas sekaligus, jadi teks yang terlalu panjang akan gagal diproses.

<a id="in-node"></a>

## Skrip Node

Simpan sebagai `Scripts/summarize.mjs`.

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## Jalankan skrip

Salin teks, beralih ke Cove, lalu ketuk Run atau ketik perintah berikut di terminal.

```sh
python3 Scripts/summarize.py
```

Sistem mungkin meminta izin agar Cove dapat menempel dari app lain. Ketuk Izinkan Tempel.

## Jawaban terstruktur

`ai.local.generate_object` (di Node, `ai.local.generateObject`) mengembalikan data terstruktur sesuai JSON Schema. Misalnya, Anda bisa mengambil daftar tugas dari sebuah pesan.

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

Jawaban selalu mengikuti struktur itu. `description` pada setiap properti memberi petunjuk kepada model.

## Jika terjadi masalah

- `capability-unavailable` berarti model tidak dapat digunakan di sini. Lihat penyebabnya di `ai.local.getStatus()`.
- `needs-foreground` berarti papan klip dan dialog memerlukan Cove terbuka di layar, sehingga skrip ini tidak bisa dijalankan dari tombol widget atau pintasan di latar belakang. Teruskan teks sebagai input pintasan dan kirim ringkasannya sebagai notifikasi.
- `invalid-input` berarti prompt dan jawaban terlalu panjang untuk model, atau bahasa teks tidak didukung. Lihat daftar bahasa yang didukung di `status["languages"]`.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Langkah berikutnya

- Coba contoh siap pakai di folder `cove-sdk` dalam Contoh Cove. `web_summary.mjs` meringkas halaman web atau menjelaskan mengapa model tidak tersedia. `clipboard.mjs` merapikan teks yang disalin.
- Terjemahkan ringkasan secara offline dengan [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Bacakan ringkasan dengan `cove.speak(text=summary)`.
- Ringkas halaman web dengan [Simpan halaman web sebagai Markdown](save-web-page.md).

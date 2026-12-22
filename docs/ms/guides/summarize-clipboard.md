# Ringkaskan kandungan papan klip dengan model pada peranti

`ai.local.generate` menjawab gesaan menggunakan model Apple pada peranti. Skrip boleh membaca teks yang anda salin, meringkaskannya dan meletakkan ringkasan semula pada papan klip. Semuanya berlaku pada peranti dan di luar talian.

## Apa yang akan anda bina

Salin artikel atau mesej panjang, kemudian jalankan skrip. Isyarat akan memaparkan ringkasan dalam tiga ayat. Ketik Salin untuk menggantikan kandungan papan klip dengan ringkasan itu.

## Apa yang anda perlukan

- iOS atau iPadOS 26 atau lebih baharu, peranti yang menyokong Apple Intelligence dan Apple Intelligence yang telah diaktifkan dalam Seting.
- Cove terbuka pada skrin untuk membaca papan klip dan memaparkan isyarat.
- Semuanya kekal pada peranti. Sambungan rangkaian dan kunci API tidak diperlukan.

Model ini kecil. Ia sesuai untuk meringkaskan, menulis semula dan mencari butiran dalam teks. Keupayaannya menjawab soalan berdasarkan pengetahuan umum adalah terhad.

## Semak ketersediaan model

```python
import cove

print(cove.ai.local.get_status())
```

`available` bernilai benar apabila model boleh digunakan. Jika sebaliknya, `reason` memberikan sebabnya, sama ada `os` (versi sistem lebih awal daripada 26) atau `device`. `detail` memberikan butiran seperti `appleIntelligenceNotEnabled` atau `modelNotReady` (muat turun masih berjalan). `message` ialah ayat yang boleh anda paparkan.

<a id="in-python"></a>

## Skrip dalam Python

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

- `cove.paste()` dan `cove.copy()` ialah nama ringkas bagi `cove.data.clipboard.read()` dan `cove.data.clipboard.write()`.
- `ui.alert` mengembalikan indeks butang yang diketik. Indeks 0 ialah Salin. Jika isyarat ditutup tanpa membuat pilihan, kaedah ini mengembalikan `None`.
- Teks dihadkan kepada 12,000 aksara. Model hanya dapat membaca sejumlah teks pada satu masa dan akan gagal jika teks terlalu panjang.

<a id="in-node"></a>

## Skrip dalam Node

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

Salin teks, beralih ke Cove dan ketik Jalankan, atau taip dalam terminal seperti berikut.

```sh
python3 Scripts/summarize.py
```

Sistem mungkin bertanya sama ada Cove boleh menampal daripada app lain. Ketik Benarkan Tampal.

## Jawapan berstruktur

`ai.local.generate_object` (Node: `ai.local.generateObject`) mengembalikan data berstruktur mengikut JSON Schema. Contohnya, anda boleh mendapatkan senarai tindakan daripada mesej.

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

Jawapan sentiasa mengikut struktur itu. Nilai `description` bagi setiap sifat menjadi panduan kepada model.

## Masalah yang mungkin berlaku

- `capability-unavailable` bermakna model tidak boleh digunakan di sini. Semak sebabnya dengan `ai.local.getStatus()`.
- `needs-foreground` bermakna papan klip dan isyarat memerlukan Cove terbuka pada skrin. Jika menggunakan pintasan latar belakang, hantarkan teks sebagai input pintasan dan hantar ringkasan sebagai pemberitahuan. Skrip ini juga tidak boleh dijalankan melalui butang widget.
- `invalid-input` bermakna gesaan dan jawapan terlalu panjang untuk model, atau bahasa teks tidak disokong. `status["languages"]` menyenaraikan bahasa yang disokong.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Langkah seterusnya

- Dalam folder `cove-sdk` dalam Contoh Cove, anda boleh terus menjalankan `web_summary.mjs` untuk meringkaskan halaman web atau mengetahui sebab model tidak tersedia, dan `clipboard.mjs` untuk mengemaskan teks yang disalin.
- Terjemahkan ringkasan di luar talian dengan [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Bacakan ringkasan dengan `cove.speak(text=summary)`.
- Ringkaskan halaman web. [Simpan halaman web sebagai Markdown](save-web-page.md).

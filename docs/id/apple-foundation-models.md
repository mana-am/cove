# Paket Python Apple (apple_fm_sdk)

`apple_fm_sdk` adalah paket Python resmi Apple untuk model di perangkatnya, model di balik Apple Intelligence. Di Mac, Anda menginstalnya dengan `pip install apple-fm-sdk`. Cove adalah satu-satunya tempat paket ini berjalan di iPhone dan iPad. Paket ini sudah terpasang bawaan, jadi `import apple_fm_sdk` langsung berfungsi tanpa perlu instalasi apa pun, dan skrip yang Anda tulis di Mac dapat berjalan di Cove tanpa diubah.

Paket ini menggunakan model yang sama dengan [`cove.ai.local`](reference/ai.md#ai.local.generate). Untuk satu pertanyaan singkat, `cove.ai.local.generate` lebih ringkas, dan berfungsi di Python, Node, serta terminal. Gunakan `apple_fm_sdk` untuk percakapan, jawaban yang muncul saat sedang ditulis, alat yang dapat dipanggil model, jawaban bertipe, serta kode yang Anda bagikan dengan Mac.

## Yang Anda perlukan

- iOS 26 atau lebih baru, pada iPhone atau iPad yang mendukung Apple Intelligence.
- Apple Intelligence dinyalakan di Pengaturan › Apple Intelligence & Siri, dan model sudah diunduh. Pengunduhan dimulai saat Anda menyalakannya.
- Perangkat asli. Simulator tidak memiliki model ini.
- `token_count` memerlukan iOS 26.4 atau lebih baru.

Tidak ada izin yang diminta. Semuanya berjalan di perangkat, secara offline dan gratis.

Cove memiliki dua Python, dan keduanya memiliki paket ini. Kode Anda sama di keduanya:

- `python3` di terminal, dan tombol Run di editor, menggunakan Cove Python (CPython 3.14 di dalam aplikasi). Di dalamnya terdapat paket milik Apple sendiri, tanpa diubah.
- `python3-linux` adalah Python milik Debian di Linux Cove. Di dalamnya terdapat salinan paket milik Cove, dengan nama, argumen, hasil, dan galat yang sama. Beberapa hal berbeda: lihat [Perbedaan dengan Mac](#differences-from-the-mac).

## Pertanyaan dan jawaban

```python
import asyncio
import apple_fm_sdk as fm


async def main():
    model = fm.SystemLanguageModel()
    available, reason = model.is_available()
    if not available:
        print("The on-device model is not available here:", reason)
        return

    session = fm.LanguageModelSession(instructions="Answer in one or two short sentences.")
    print(await session.respond("What is a haiku?"))


asyncio.run(main())
```

`respond`, `stream_response`, dan `call` milik alat bersifat `async`, seperti di paket Apple. Jalankan dengan `asyncio.run`.

Untuk mengubah cara model menulis, teruskan opsi:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` memilih kasus penggunaan (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) atau pembatas yang lebih longgar (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Berikan model ke sesi dengan `fm.LanguageModelSession(model=model)`.

## Menampilkan jawaban saat ditulis

`stream_response` memberikan jawaban selagi model menulisnya. Setiap nilai adalah keseluruhan jawaban sejauh ini, bukan hanya bagian barunya:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Streaming hanya memberikan teks. Tekan Ctrl+C untuk berhenti: model di dalam aplikasi juga akan berhenti.

## Jawaban bertipe dengan @generable

Jelaskan jawaban sebagai sebuah kelas, dan model akan mengisinya. `fm.guide` menjelaskan isi setiap bidang dan membatasi nilainya:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` juga menerima `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum`, dan `regex`. Tanpa kelas, teruskan `schema=` (sebuah `fm.GenerationSchema`) atau `json_schema=` (sebuah dict). Anda kemudian akan mendapatkan `fm.GeneratedContent`; baca bidang dengan `content.value(str, for_property="name")`.

## Alat yang dapat dipanggil model

Alat adalah fungsi di skrip Anda yang dipanggil model saat menjawab, untuk hal-hal yang tidak dapat diketahuinya:

```python
@fm.generable("Which city")
class CityArguments:
    city: str = fm.guide("The city's name")


class LocalTime(fm.Tool):
    name = "local_time"
    description = "The current time in a city"

    @property
    def arguments_schema(self) -> fm.GenerationSchema:
        return CityArguments.generation_schema()

    async def call(self, args: fm.GeneratedContent) -> str:
        city = args.value(str, for_property="city")
        times = {"tokyo": "21:30", "paris": "13:30"}
        return f"It is {times.get(city.lower(), '12:00')} in {city}."


session = fm.LanguageModelSession(tools=[LocalTime()])
print(await session.respond("What time is it in Tokyo right now?"))
```

Jika `call` memunculkan pengecualian, model menerima "Tool error: " beserta pesannya, lalu melanjutkan.

## Percakapan

Sesi mengingat apa yang telah dikatakan, sehingga pertanyaan berikutnya dapat melanjutkan pertanyaan sebelumnya:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Sesi menjawab satu permintaan dalam satu waktu. Permintaan kedua menunggu hingga permintaan pertama selesai. Gunakan satu sesi per percakapan.

## Menyimpan percakapan dan melanjutkannya nanti

`session.transcript` menyimpan seluruh percakapan. Simpan sebagai JSON, dan mulai sesi baru darinya nanti:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Transkrip yang disimpan di Mac juga berfungsi, begitu pula sebaliknya.

## Contoh lengkap

Cove menyertakan ini sebagai skrip yang dapat Anda jalankan: pilih **File › Open Examples**, buka folder `cove-sdk`, lalu `apple_foundation_models.py`. Skrip ini mengajukan pertanyaan, melakukan streaming jawaban, membuat jawaban bertipe, memanggil alat, dan menyimpan percakapan. Lihat [Contoh](examples.md).

## Perbedaan dengan Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Instalasi | Bawaan | Bawaan. `pip install apple-fm-sdk` menyatakan sudah terinstal | `pip install apple-fm-sdk`, yang membangun pustaka Swift Apple |
| Gambar (`fm.ImageAttachment`) | Berfungsi di iOS 27 | Memunculkan `fm.ImagePromptError` (juga `NotImplementedError`) yang meminta menggunakan `python3` | Berfungsi di macOS 27 |
| `model.variant` | Di iOS 27 | Selalu `None` | Sesuai dokumentasi Apple |
| `token_count` | iOS 26.4 atau lebih baru | iOS 26.4 atau lebih baru | Sesuai dokumentasi Apple |
| Lainnya | Berfungsi | Berfungsi | Berfungsi |

"Lainnya" berarti: `SystemLanguageModel` dengan `is_available`, `context_size`, dan `token_count`; `LanguageModelSession` dengan `respond` (teks, `generating=`, `schema=`, `json_schema=`, `options=`) dan `stream_response`; transkrip; alat; `@fm.generable` dan `fm.guide`; serta setiap kelas galat. Hal yang tidak dapat dilakukan Cove akan memunculkan galat yang menyatakannya. Tidak pernah berpura-pura berfungsi.

Di `python3-linux`, aplikasi menutup sesi yang tidak digunakan selama 10 menit, dan paling banyak 16 sesi terbuka secara bersamaan. Mengimpor salinan Cove di luar Cove memunculkan `ImportError` dan meminta untuk menjalankan `pip install apple-fm-sdk` di Mac.

## Galat

Galatnya adalah milik Apple, di kedua Python. Semuanya adalah `fm.FoundationModelsError`; galat saat model menjawab juga merupakan `fm.GenerationError`:

```python
try:
    print(await session.respond("Summarize this chapter: ..."))
except fm.ExceededContextWindowSizeError:
    print("The conversation is too long. Start a new session.")
except fm.GuardrailViolationError:
    print("The model will not answer this.")
except fm.FoundationModelsError as error:
    print("The model failed:", error)
```

Lainnya: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError`, dan `fm.InvalidGenerationSchemaError`.

Sebuah sesi menampung `model.context_size` token. `await model.token_count(prompt)` menunjukkan berapa banyak yang dibutuhkan sebuah prompt. Ini juga menghitung `instructions=`, skema, daftar alat, atau transkrip.

## Dari Node dan terminal

`apple_fm_sdk` hanya untuk Python. Node dan `cove call` mendapatkan fitur yang sama dari metode sesi yang menjadi dasar salinan Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript), dan [close](reference/ai.md#ai.local.session.close), dengan [ai.local.countTokens](reference/ai.md#ai.local.countTokens) untuk token. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) juga memberikan `contextSize`.

```js
import { ai } from 'cove';

const { id } = await ai.local.session.create({ instructions: 'Answer in one sentence.' });
const { requestId } = await ai.local.session.respond({ id, prompt: 'What is a haiku?' });
let event;
do {
  event = await ai.local.session.next({ id, requestId });
} while (event?.type !== 'done');
console.log(event.content);
await ai.local.session.close({ id });
```

Untuk satu pertanyaan, [ai.local.generate](reference/ai.md#ai.local.generate) lebih sederhana.

## Jika terjadi masalah

- **`is_available()` mengembalikan `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: nyalakan Apple Intelligence di Pengaturan › Apple Intelligence & Siri. `MODEL_NOT_READY`: model masih diunduh; biarkan perangkat terhubung ke Wi-Fi dan daya, lalu coba lagi nanti. `DEVICE_NOT_ELIGIBLE`: perangkat ini tidak dapat menjalankan model, atau iOS lebih lama dari 26.
- **Di simulator.** Simulator tidak memiliki model ini. Gunakan iPhone atau iPad asli.
- **`token_count` gagal.** Memerlukan iOS 26.4 atau lebih baru. Perbarui iOS.
- **`ImagePromptError` di `python3-linux`.** Jalankan skrip dengan `python3`, yang menerima gambar di iOS 27.
- **`ImportError` di Mac.** Salinan Cove hanya berfungsi di Cove. Di Mac, jalankan `pip install apple-fm-sdk` untuk mendapatkan paket Apple.

Galat lainnya dalam bahasa yang sederhana: [Jika terjadi masalah](troubleshooting.md).

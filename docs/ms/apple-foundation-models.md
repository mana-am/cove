# Pakej Python Apple (apple_fm_sdk)

`apple_fm_sdk` ialah pakej Python rasmi Apple untuk model pada peranti, iaitu model di sebalik Apple Intelligence. Di Mac anda memasangnya dengan `pip install apple-fm-sdk`. Cove ialah satu-satunya tempat ia berjalan pada iPhone dan iPad. Ia terbina dalam, jadi `import apple_fm_sdk` berfungsi tanpa perlu pasang apa-apa, dan skrip yang anda tulis di Mac berjalan di Cove tanpa sebarang perubahan.

Ia menggunakan model yang sama seperti [`cove.ai.local`](reference/ai.md#ai.local.generate). Untuk satu soalan ringkas, `cove.ai.local.generate` lebih pendek, dan ia berfungsi dalam Python, Node dan terminal. Gunakan `apple_fm_sdk` untuk perbualan, jawapan yang muncul semasa ia ditulis, alat yang boleh dipanggil oleh model, jawapan berjenis, dan kod yang anda kongsi dengan Mac.

## Apa yang anda perlukan

- iOS 26 atau lebih baharu, pada iPhone atau iPad yang menyokong Apple Intelligence.
- Apple Intelligence dihidupkan dalam Tetapan › Apple Intelligence & Siri, dan model telah dimuat turun. Muat turun bermula apabila anda menghidupkannya.
- Peranti sebenar. Simulator tidak mempunyai model ini.
- `token_count` memerlukan iOS 26.4 atau lebih baharu.

Tiada keizinan diminta. Semuanya berjalan pada peranti, di luar talian dan percuma.

Cove mempunyai dua Python, dan kedua-duanya mempunyai pakej ini. Kod anda sama dalam kedua-duanya:

- `python3` dalam terminal, dan butang Run penyunting, menggunakan Cove Python (CPython 3.14 di dalam app). Ia mempunyai pakej Apple sendiri, tanpa perubahan.
- `python3-linux` ialah Python Debian dalam Linux Cove. Ia mempunyai salinan pakej Cove, dengan nama, argumen, hasil dan ralat yang sama. Beberapa perkara berbeza: lihat [Perbezaan daripada Mac](#differences-from-the-mac).

## Satu soalan dan satu jawapan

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

`respond`, `stream_response` dan `call` sesuatu alat ialah `async`, seperti dalam pakej Apple. Jalankannya dengan `asyncio.run`.

Untuk menukar cara model menulis, hantarkan pilihan:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` memilih kes penggunaan (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) atau pengadang yang lebih longgar (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Berikan model kepada sesi dengan `fm.LanguageModelSession(model=model)`.

## Paparkan jawapan semasa ia ditulis

`stream_response` memberikan jawapan semasa model menulisnya. Setiap nilai ialah keseluruhan jawapan setakat ini, bukan hanya bahagian baharu:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Penstriman memberikan teks sahaja. Tekan Ctrl+C untuk berhenti: model juga berhenti dalam app.

## Jawapan berjenis dengan @generable

Terangkan jawapan sebagai kelas, dan model akan mengisinya. `fm.guide` menyatakan maksud setiap medan dan mengehadkan nilainya:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` juga menerima `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` dan `regex`. Tanpa kelas, hantarkan `schema=` (satu `fm.GenerationSchema`) atau `json_schema=` (satu dict). Anda kemudiannya akan mendapat `fm.GeneratedContent`; baca medan dengan `content.value(str, for_property="name")`.

## Alat yang boleh dipanggil oleh model

Alat ialah fungsi dalam skrip anda yang dipanggil oleh model semasa ia menjawab, untuk perkara yang tidak dapat diketahuinya:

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

Jika `call` menimbulkan pengecualian, model akan mendapat "Tool error: " dan mesej tersebut, lalu meneruskan.

## Perbualan

Sesi mengingati apa yang telah diperkatakan, jadi soalan seterusnya boleh dibina berdasarkan soalan terakhir:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Sesi menjawab satu permintaan pada satu masa. Permintaan kedua menunggu sehingga yang pertama selesai. Gunakan satu sesi bagi setiap perbualan.

## Simpan perbualan dan sambungnya kemudian

`session.transcript` menyimpan keseluruhan perbualan. Simpannya sebagai JSON, dan mulakan sesi baharu daripadanya kemudian:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Transkrip yang disimpan di Mac juga berfungsi, dan begitu juga sebaliknya.

## Contoh keseluruhan

Cove disertakan dengan skrip ini yang boleh anda jalankan: pilih **File › Open Examples**, buka folder `cove-sdk` dan kemudian `apple_foundation_models.py`. Ia bertanya soalan, menstrim jawapan, membuat jawapan berjenis, memanggil alat dan menyimpan perbualan. Lihat [Contoh](examples.md).

## Perbezaan daripada Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Pemasangan | Terbina dalam | Terbina dalam. `pip install apple-fm-sdk` menyatakan ia sudah dipasang | `pip install apple-fm-sdk`, yang membina pustaka Swift Apple |
| Imej (`fm.ImageAttachment`) | Berfungsi pada iOS 27 | Menimbulkan `fm.ImagePromptError` (juga `NotImplementedError`) yang menyatakan supaya menggunakan `python3` | Berfungsi pada macOS 27 |
| `model.variant` | Pada iOS 27 | Sentiasa `None` | Seperti dalam dokumen Apple |
| `token_count` | iOS 26.4 atau lebih baharu | iOS 26.4 atau lebih baharu | Seperti dalam dokumen Apple |
| Lain-lain | Berfungsi | Berfungsi | Berfungsi |

"Lain-lain" bermaksud: `SystemLanguageModel` dengan `is_available`, `context_size` dan `token_count`; `LanguageModelSession` dengan `respond` (teks, `generating=`, `schema=`, `json_schema=`, `options=`) dan `stream_response`; transkrip; alat; `@fm.generable` dan `fm.guide`; serta setiap kelas ralat. Sesuatu yang tidak dapat dilakukan oleh Cove akan menimbulkan ralat yang menyatakannya. Ia tidak pernah berpura-pura berfungsi.

Dalam `python3-linux`, app menutup sesi yang tidak digunakan oleh sesiapa selama 10 minit, dan paling banyak 16 sesi dibuka pada satu masa. Mengimport salinan Cove di luar Cove akan menimbulkan `ImportError` dan menyatakan supaya menjalankan `pip install apple-fm-sdk` di Mac.

## Ralat

Ralat adalah milik Apple, dalam kedua-dua Python. Semuanya ialah `fm.FoundationModelsError`; ralat semasa model menjawab juga ialah `fm.GenerationError`:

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

Yang lain: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` dan `fm.InvalidGenerationSchemaError`.

Satu sesi menyimpan `model.context_size` token. `await model.token_count(prompt)` menyatakan berapa banyak yang diambil oleh sesuatu prom. Ia juga mengira `instructions=`, skema, senarai alat atau transkrip.

## Dari Node dan terminal

`apple_fm_sdk` adalah untuk Python sahaja. Node dan `cove call` mendapat ciri yang sama daripada kaedah sesi yang menjadi asas salinan Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) dan [close](reference/ai.md#ai.local.session.close), dengan [ai.local.countTokens](reference/ai.md#ai.local.countTokens) untuk token. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) juga memberikan `contextSize`.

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

Untuk satu soalan, [ai.local.generate](reference/ai.md#ai.local.generate) lebih mudah.

## Apabila sesuatu tidak kena

- **`is_available()` mengembalikan `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: hidupkan Apple Intelligence dalam Tetapan › Apple Intelligence & Siri. `MODEL_NOT_READY`: model masih dimuat turun; pastikan peranti disambungkan ke Wi-Fi dan kuasa, dan cuba lagi kemudian. `DEVICE_NOT_ELIGIBLE`: peranti ini tidak dapat menjalankan model, atau iOS lebih lama daripada 26.
- **Dalam simulator.** Simulator tidak mempunyai model ini. Gunakan iPhone atau iPad sebenar.
- **`token_count` gagal.** Ia memerlukan iOS 26.4 atau lebih baharu. Kemas kini iOS.
- **`ImagePromptError` dalam `python3-linux`.** Jalankan skrip dengan `python3`, yang menerima imej pada iOS 27.
- **`ImportError` di Mac.** Salinan Cove hanya berfungsi di Cove. Di Mac, jalankan `pip install apple-fm-sdk` untuk mendapatkan pakej Apple.

Lebih banyak ralat dalam bahasa mudah: [Apabila sesuatu tidak kena](troubleshooting.md).

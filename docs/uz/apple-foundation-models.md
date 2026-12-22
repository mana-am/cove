# Apple'ning Python paketi (apple_fm_sdk)

`apple_fm_sdk` — Apple'ning qurilmadagi modeli, ya'ni Apple Intelligence ortidagi model uchun rasmiy Python paketidir. Mac'da uni `pip install apple-fm-sdk` orqali o'rnatasiz. Cove — bu paket iPhone va iPad'da ishlaydigan yagona joy. U ichiga o'rnatilgan, shuning uchun `import apple_fm_sdk` hech narsa o'rnatmasdan ishlaydi va Mac'da yozgan skriptingiz Cove'da o'zgarishsiz ishlaydi.

U [`cove.ai.local`](reference/ai.md#ai.local.generate) bilan bir xil modeldan foydalanadi. Bitta tezkor savol uchun `cove.ai.local.generate` qisqaroq va u Python, Node hamda terminalda ishlaydi. Suhbatlar, yozilishiga qarab chiqadigan javoblar, model chaqira oladigan vositalar, tiplashtirilgan javoblar va Mac bilan ulashadigan kodingiz uchun `apple_fm_sdk` dan foydalaning.

## Sizga nima kerak

- Apple Intelligence'ni qo'llab-quvvatlaydigan iPhone yoki iPad'da iOS 26 yoki undan keyingi versiya.
- Sozlamalar › Apple Intelligence va Siri bo'limida Apple Intelligence yoqilgan va model yuklab olingan bo'lishi kerak. Yuklab olish uni yoqqaningizda boshlanadi.
- Haqiqiy qurilma. Simulyatorda model yo'q.
- `token_count` uchun iOS 26.4 yoki undan keyingi versiya kerak.

Hech qanday ruxsat so'ralmaydi. Hammasi qurilmada, oflayn va bepul ishlaydi.

Cove'da ikkita Python bor va ikkalasida ham ushbu paket mavjud. Kodingiz ikkalasida ham bir xil:

- Terminaldagi `python3` va muharrirning Run tugmasi Cove Python'dan (ilova ichidagi CPython 3.14) foydalanadi. Unda Apple'ning o'z paketi o'zgarishsiz turadi.
- `python3-linux` — Cove'ning Linux tizimidagi Debian Python'i. Unda paketning Cove nusxasi bor — nomlari, argumentlari, natijalari va xatolari bir xil. Bir nechta narsa farq qiladi: [Mac'dan farqlari](#differences-from-the-mac) bo'limiga qarang.

## Savol va javob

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

Apple paketidagi kabi `respond`, `stream_response` va vositaning `call` metodi `async` hisoblanadi. Ularni `asyncio.run` bilan ishga tushiring.

Model qanday yozishini o'zgartirish uchun parametrlarni uzating:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` foydalanish holatini (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) yoki yumshoqroq cheklovlarni (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) tanlaydi. Modelni sessiyaga `fm.LanguageModelSession(model=model)` orqali bering.

## Javobni yozilishi bilan ko'rsatish

`stream_response` model javobni yozayotgan vaqtda uni qaytaradi. Har bir qiymat faqat yangi qism emas, balki hozirgacha yozilgan butun javobdir:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Striming faqat matn beradi. To'xtatish uchun Ctrl+C bosing: model ilovada ham to'xtaydi.

## @generable bilan tiplashtirilgan javoblar

Javobni klass sifatida tasvirlang va model uni to'ldiradi. `fm.guide` har bir maydon nima ekanligini aytadi va uning qiymatlarini cheklaydi:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` shuningdek `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` va `regex` parametrlarini ham qabul qiladi. Klasssiz `schema=` (`fm.GenerationSchema`) yoki `json_schema=` (lug'at) uzating. Shunda `fm.GeneratedContent` olasiz; maydonni `content.value(str, for_property="name")` bilan o'qing.

## Model chaqira oladigan vositalar

Vosita — bu skriptingizdagi funksiya bo'lib, model javob berayotganda o'zi bilmaydigan narsalar uchun uni chaqiradi:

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

Agar `call` istisno (exception) chiqarsa, model "Tool error: " va xabarni oladi hamda davom etadi.

## Suhbat

Sessiya aytilgan gaplarni eslab qoladi, shuning uchun keyingi savol avvalgisiga tayanishi mumkin:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Sessiya bir vaqtda bitta so'rovga javob beradi. Ikkinchi so'rov birinchisi tugaguncha kutadi. Har bir suhbat uchun alohida sessiyadan foydalaning.

## Suhbatni saqlash va keyinroq davom ettirish

`session.transcript` butun suhbatni saqlaydi. Uni JSON sifatida saqlang va keyinroq undan yangi sessiya boshlang:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac'da saqlangan transkript ham ishlaydi va aksincha.

## To'liq misol

Cove ushbu misolni ishga tushirish mumkin bo'lgan skript sifatida taqdim etadi: **File › Open Examples** ni tanlang, `cove-sdk` jildini va undan keyin `apple_foundation_models.py` faylini oching. U savol beradi, javobni strim qiladi, tiplashtirilgan javob yaratadi, vositani chaqiradi va suhbatni saqlaydi. [Misollar](examples.md) bo'limiga qarang.

## Mac'dan farqlari

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| O'rnatish | Ichiga o'rnatilgan | Ichiga o'rnatilgan. `pip install apple-fm-sdk` allaqachon o'rnatilganligini aytadi | `pip install apple-fm-sdk`, bu Apple'ning Swift kutubxonasini yig'adi |
| Rasmlar (`fm.ImageAttachment`) | iOS 27 da ishlaydi | `python3` dan foydalanishni aytadigan `fm.ImagePromptError` (shuningdek `NotImplementedError`) chiqaradi | macOS 27 da ishlaydi |
| `model.variant` | iOS 27 da | Doim `None` | Apple hujjatlaridagi kabi |
| `token_count` | iOS 26.4 yoki undan keyingi | iOS 26.4 yoki undan keyingi | Apple hujjatlaridagi kabi |
| Qolgan hamma narsa | Ishlaydi | Ishlaydi | Ishlaydi |

"Qolgan hamma narsa" quyidagilarni anglatadi: `is_available`, `context_size` va `token_count` bilan `SystemLanguageModel`; `respond` (matn, `generating=`, `schema=`, `json_schema=`, `options=`) va `stream_response` bilan `LanguageModelSession`; transkriptlar; vositalar; `@fm.generable` va `fm.guide`; hamda barcha xato klasslari. Cove bajara olmaydigan narsa buni bildiruvchi xato chiqaradi. U hech qachon ishlayotgandek ko'rinish qilmaydi.

`python3-linux` da ilova 10 daqiqa davomida hech kim foydalanmagan sessiyani yopadi va bir vaqtda ko'pi bilan 16 ta sessiya ochiq bo'lishi mumkin. Cove'ning nusxasini Cove'dan tashqarida import qilish `ImportError` chiqaradi va Mac'da `pip install apple-fm-sdk` qilishni aytadi.

## Xatolar

Xatolar ikkala Python'da ham Apple'niki bilan bir xil. Ularning barchasi `fm.FoundationModelsError`; model javob berayotgandagi xatolar esa `fm.GenerationError` ham hisoblanadi:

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

Boshqalari: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` va `fm.InvalidGenerationSchemaError`.

Sessiya `model.context_size` ta tokenni saqlaydi. `await model.token_count(prompt)` so'rov qancha token olishini aytadi. U shuningdek `instructions=`, sxema, vositalar ro'yxati yoki transkriptni ham hisoblaydi.

## Node va terminaldan

`apple_fm_sdk` faqat Python uchun. Node va `cove call` Cove nusxasi asoslangan sessiya metodlaridan xuddi shu imkoniyatlarni oladi: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) va [close](reference/ai.md#ai.local.session.close), tokenlar uchun esa [ai.local.countTokens](reference/ai.md#ai.local.countTokens). [ai.local.getStatus](reference/ai.md#ai.local.getStatus) shuningdek `contextSize` ni ham beradi.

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

Bitta savol uchun [ai.local.generate](reference/ai.md#ai.local.generate) oddiyroq.

## Biror narsa noto'g'ri ketganda

- **`is_available()` `(False, reason)` qaytaradi.** `APPLE_INTELLIGENCE_NOT_ENABLED`: Sozlamalar › Apple Intelligence va Siri bo'limida Apple Intelligence'ni yoqing. `MODEL_NOT_READY`: model hali yuklab olinmoqda; qurilmani Wi-Fi va quvvatga ulangan holda qoldiring va keyinroq qayta urinib ko'ring. `DEVICE_NOT_ELIGIBLE`: bu qurilma modelni ishlata olmaydi yoki iOS 26 dan eski.
- **Simulyatorda.** Simulyatorda model yo'q. Haqiqiy iPhone yoki iPad dan foydalaning.
- **`token_count` ishlamayapti.** Unga iOS 26.4 yoki undan keyingi versiya kerak. iOS'ni yangilang.
- **`python3-linux` da `ImagePromptError`.** Skriptni iOS 27 da rasmlarni qabul qiladigan `python3` bilan ishga tushiring.
- **Mac'da `ImportError`.** Cove'ning nusxasi faqat Cove'da ishlaydi. Mac'da Apple paketini olish uchun `pip install apple-fm-sdk` ni ishga tushiring.

Oddiy so'zlar bilan ko'proq xatolar: [Biror narsa noto'g'ri ketganda](troubleshooting.md).

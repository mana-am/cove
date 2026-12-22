# Apple-ın Python paketi (apple_fm_sdk)

`apple_fm_sdk` Apple-ın cihazdaxili modeli, yəni Apple Intelligence-in arxasındakı model üçün rəsmi Python paketidir. Mac-da onu `pip install apple-fm-sdk` ilə quraşdırırsınız. Cove onun iPhone və iPad-də işlədiyi yeganə yerdir. O, daxili olaraq quraşdırılıb, buna görə `import apple_fm_sdk` heç nə quraşdırmadan işləyir və Mac-da yazdığınız skript Cove-da dəyişdirilmədən işləyir.

O, [`cove.ai.local`](reference/ai.md#ai.local.generate) ilə eyni modeldən istifadə edir. Bir qısa sual üçün `cove.ai.local.generate` daha qısadır və Python, Node və terminalda işləyir. `apple_fm_sdk`-dan söhbətlər, yazıldıqca görünən cavablar, modelin çağıra biləcəyi alətlər, tipləşdirilmiş cavablar və Mac ilə paylaşdığınız kod üçün istifadə edin.

## Sizə nə lazımdır

- Apple Intelligence-i dəstəkləyən iPhone və ya iPad-də iOS 26 və ya daha yeni versiya.
- Settings › Apple Intelligence & Siri bölməsində Apple Intelligence-in aktiv olması və modelin endirilməsi. Onu aktiv etdiyiniz zaman endirmə başlayır.
- Real cihaz. Simulyatorda model yoxdur.
- `token_count` üçün iOS 26.4 və ya daha yeni versiya lazımdır.

Heç bir icazə tələb olunmur. Hər şey cihazda, oflayn və pulsuz işləyir.

Cove-da iki Python var və hər ikisində bu paket mövcuddur. Kodunuz hər ikisində eynidir:

- Terminaldakı `python3` və redaktorun Run düyməsi Cove Python-dan (tətbiqin daxilindəki CPython 3.14) istifadə edir. Onda Apple-ın öz paketi dəyişdirilməmiş şəkildə var.
- `python3-linux` Cove-un Linux mühitindəki Debian Python-dur. Onda paketin Cove nüsxəsi eyni adlar, arqumentlər, nəticələr və xətalarla mövcuddur. Bir neçə şey fərqlənir: baxın [Mac-dan fərqlər](#differences-from-the-mac).

## Bir sual və bir cavab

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

Apple-ın paketində olduğu kimi, `respond`, `stream_response` və alətin `call` metodu `async`-dir. Onları `asyncio.run` ilə işə salın.

Modelin necə yazacağını dəyişmək üçün seçimlər ötürün:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` istifadə ssenarisini (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) və ya daha yumşaq məhdudiyyətləri (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) seçir. Modeli sessiyaya `fm.LanguageModelSession(model=model)` ilə verin.

## Cavabı yazıldıqca göstərin

`stream_response` cavabı model onu yazdıqca verir. Hər dəyər yalnız yeni hissə deyil, indiyə qədərki bütün cavabdır:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Axın yalnız mətn verir. Dayandırmaq üçün Ctrl+C basın: model tətbiqdə də dayanır.

## @generable ilə tipləşdirilmiş cavablar

Cavabı sinif kimi təsvir edin və model onu doldursun. `fm.guide` hər sahənin nə olduğunu bildirir və dəyərlərini məhdudlaşdırır:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` həmçinin `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` və `regex` qəbul edir. Sinif olmadan `schema=` (`fm.GenerationSchema`) və ya `json_schema=` (dict) ötürün. Bu halda `fm.GeneratedContent` alırsınız; sahəni `content.value(str, for_property="name")` ilə oxuyun.

## Modelin çağıra biləcəyi alətlər

Alət skriptinizdə modelin cavab verərkən bilmədiyi şeylər üçün çağırdığı funksiyadır:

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

Əgər `call` istisna atarsa, model "Tool error: " və mesajı alır və davam edir.

## Söhbət

Sessiya deyilənləri yadda saxlayır, beləliklə növbəti sual əvvəlkinə əsaslana bilər:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Sessiya eyni anda bir sorğuya cavab verir. İkinci sorğu birincinin bitməsini gözləyir. Hər söhbət üçün bir sessiya istifadə edin.

## Söhbəti yadda saxlayın və daha sonra davam edin

`session.transcript` bütün söhbəti saxlayır. Onu JSON kimi yadda saxlayın və daha sonra ondan yeni sessiya başladın:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac-da yadda saxlanılan transkript də işləyir, əksi də doğrudur.

## Tam nümunə

Cove bununla işə sala biləcəyiniz skript kimi gəlir: **File › Open Examples** seçin, `cove-sdk` qovluğunu və sonra `apple_foundation_models.py` faylını açın. O, sual verir, cavabı axınla göstərir, tipləşdirilmiş cavab yaradır, alət çağırır və söhbəti yadda saxlayır. Baxın [Nümunələr](examples.md).

## Mac-dan fərqlər

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Quraşdırma | Daxili | Daxili. `pip install apple-fm-sdk` artıq quraşdırıldığını bildirir | Apple-ın Swift kitabxanasını quran `pip install apple-fm-sdk` |
| Şəkillər (`fm.ImageAttachment`) | iOS 27-də işləyir | `python3` istifadə etməyi bildirən `fm.ImagePromptError` (həmçinin `NotImplementedError`) xətası verir | macOS 27-də işləyir |
| `model.variant` | iOS 27-də | Həmişə `None` | Apple-ın sənədlərindəki kimi |
| `token_count` | iOS 26.4 və ya daha yeni | iOS 26.4 və ya daha yeni | Apple-ın sənədlərindəki kimi |
| Qalan hər şey | İşləyir | İşləyir | İşləyir |

"Qalan hər şey" bunları əhatə edir: `is_available`, `context_size` və `token_count` ilə `SystemLanguageModel`; `respond` (mətn, `generating=`, `schema=`, `json_schema=`, `options=`) və `stream_response` ilə `LanguageModelSession`; transkriptlər; alətlər; `@fm.generable` və `fm.guide`; və bütün xəta sinifləri. Cove-un edə bilmədiyi bir şey bunu bildirən xəta verir. O, heç vaxt işləyirmiş kimi davranmır.

`python3-linux`-da tətbiq 10 dəqiqə istifadə olunmayan sessiyanı bağlayır və eyni anda ən çoxu 16 sessiya açıq ola bilər. Cove-un nüsxəsini Cove-dan kənarda import etmək `ImportError` verir və Mac-da `pip install apple-fm-sdk` işlətməyi bildirir.

## Xətalar

Xətalar hər iki Python-da Apple-ın xətalarıdır. Onların hamısı `fm.FoundationModelsError`-dur; model cavab verərkən yaranan xətalar həmçinin `fm.GenerationError`-dur:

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

Digərləri: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` və `fm.InvalidGenerationSchemaError`.

Sessiya `model.context_size` token saxlayır. `await model.token_count(prompt)` sorğunun neçə token tutduğunu bildirir. O, həmçinin `instructions=`, sxem, alətlər siyahısı və ya transkripti də sayır.

## Node və terminaldan

`apple_fm_sdk` yalnız Python üçündür. Node və `cove call` eyni funksiyaları Cove-un nüsxəsinin əsaslandığı sessiya metodlarından alır: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) və [close](reference/ai.md#ai.local.session.close), tokenlər üçün isə [ai.local.countTokens](reference/ai.md#ai.local.countTokens). [ai.local.getStatus](reference/ai.md#ai.local.getStatus) həmçinin `contextSize` verir.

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

Bir sual üçün [ai.local.generate](reference/ai.md#ai.local.generate) daha sadədir.

## Nəsə düz getməyəndə

- **`is_available()` `(False, reason)` qaytarır.** `APPLE_INTELLIGENCE_NOT_ENABLED`: Settings › Apple Intelligence & Siri bölməsində Apple Intelligence-i aktiv edin. `MODEL_NOT_READY`: model hələ endirilir; cihazı Wi-Fi və enerji mənbəyində saxlayın və daha sonra yenidən cəhd edin. `DEVICE_NOT_ELIGIBLE`: bu cihaz modeli işlədə bilmir və ya iOS 26-dan köhnədir.
- **Simulyatorda.** Simulyatorda model yoxdur. Real iPhone və ya iPad istifadə edin.
- **`token_count` uğursuz olur.** Bunun üçün iOS 26.4 və ya daha yeni versiya lazımdır. iOS-u yeniləyin.
- **`python3-linux`-da `ImagePromptError`.** Skripti iOS 27-də şəkilləri qəbul edən `python3` ilə işə salın.
- **Mac-da `ImportError`.** Cove-un nüsxəsi yalnız Cove-da işləyir. Mac-da Apple-ın paketini əldə etmək üçün `pip install apple-fm-sdk` işlədin.

Sadə dildə daha çox xətalar: [Nəsə düz getməyəndə](troubleshooting.md).

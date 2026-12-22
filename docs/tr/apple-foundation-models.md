# Apple'ın Python paketi (apple_fm_sdk)

`apple_fm_sdk`, Apple'ın cihaz içi modeli olan ve Apple Intelligence'ın arkasında yer alan model için sunduğu resmi Python paketidir. Mac'te `pip install apple-fm-sdk` ile kurulur. iPhone ve iPad'de ise yalnızca Cove içinde çalışır. Yerleşik olarak geldiği için hiçbir şey kurmadan `import apple_fm_sdk` çalışır ve Mac'te yazdığınız bir betik Cove'da değişiklik yapılmadan çalışır.

[`cove.ai.local`](reference/ai.md#ai.local.generate) ile aynı modeli kullanır. Tek bir hızlı soru için `cove.ai.local.generate` daha kısadır ve Python, Node ile terminalde çalışır. Sohbetler, yazıldıkça görünen yanıtlar, modelin çağırabileceği araçlar, tipli yanıtlar ve Mac ile paylaştığınız kodlar için `apple_fm_sdk` kullanın.

## Gerekenler

- Apple Intelligence'ı destekleyen bir iPhone veya iPad'de iOS 26 veya üzeri.
- Ayarlar › Apple Intelligence ve Siri bölümünde Apple Intelligence'ın açık olması ve modelin indirilmiş olması. İndirme, özelliği açtığınızda başlar.
- Gerçek bir aygıt. Simülatörde model bulunmaz.
- `token_count` için iOS 26.4 veya üzeri gerekir.

Hiçbir izin istenmez. Her şey aygıt üzerinde, çevrimdışı ve ücretsiz olarak çalışır.

Cove'da iki Python vardır ve ikisinde de bu paket bulunur. Kodunuz ikisinde de aynıdır:

- Terminaldaki `python3` ve düzenleyicinin Çalıştır düğmesi Cove Python'ı (uygulama içindeki CPython 3.14) kullanır. Apple'ın kendi paketini değişiklik olmadan içerir.
- `python3-linux`, Cove'un Linux'undaki Debian'ın Python'ıdır. Aynı adlar, argümanlar, sonuçlar ve hatalarla paketin Cove kopyasını içerir. Birkaç nokta farklıdır: bkz. [Mac'ten farkları](#differences-from-the-mac).

## Bir soru ve bir yanıt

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

Apple'ın paketinde olduğu gibi `respond`, `stream_response` ve bir aracın `call` yöntemi `async` olarak tanımlıdır. Bunları `asyncio.run` ile çalıştırın.

Modelin nasıl yazacağını değiştirmek için seçenekler geçin:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` bir kullanım durumu (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) veya daha esnek güvenlik sınırları (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) seçer. Modeli oturuma `fm.LanguageModelSession(model=model)` ile verin.

## Yanıtı yazıldıkça gösterme

`stream_response`, model yanıtı yazarken sonucu parça parça verir. Her değer yalnızca yeni kısmı değil, o ana kadarki tüm yanıtı içerir:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Akış yalnızca metin verir. Durdurmak için Ctrl+C tuşlarına basın: model uygulamada da durur.

## @generable ile tipli yanıtlar

Yanıtı bir sınıf olarak tanımlayın, model alanları doldursun. `fm.guide`, her alanın ne olduğunu belirtir ve değerlerini sınırlar:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` ayrıca `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` ve `regex` parametrelerini de alır. Sınıf kullanmadan `schema=` (bir `fm.GenerationSchema`) veya `json_schema=` (bir dict) geçebilirsiniz. Bu durumda bir `fm.GeneratedContent` alırsınız; bir alanı `content.value(str, for_property="name")` ile okuyun.

## Modelin çağırabileceği araçlar

Araç, betiğinizde bulunan ve modelin bilemeyeceği şeyler için yanıt verirken çağırdığı bir işlevdir:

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

`call` bir istisna fırlatırsa model "Tool error: " ve mesajı alır, ardından devam eder.

## Bir sohbet

Bir oturum söylenenleri hatırlar; böylece bir sonraki soru bir öncekinin üzerine kurulabilir:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Bir oturum aynı anda yalnızca bir isteği yanıtlar. İkinci bir istek, ilki tamamlanana kadar bekler. Her sohbet için ayrı bir oturum kullanın.

## Sohbeti kaydetme ve daha sonra devam etme

`session.transcript` tüm sohbeti tutar. Bunu JSON olarak kaydedin ve daha sonra yeni bir oturumu buradan başlatın:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac'te kaydedilen bir döküm burada da çalışır, tersi de geçerlidir.

## Tüm örnek

Cove bunu çalıştırabileceğiniz bir betik olarak içerir: **Dosya › Örnekleri Aç** yolunu seçin, `cove-sdk` klasörünü ve ardından `apple_foundation_models.py` dosyasını açın. Bir soru sorar, yanıtı akışla gösterir, tipli bir yanıt oluşturur, bir araç çağırır ve sohbeti kaydeder. Bkz. [Örnekler](examples.md).

## Mac'ten farkları

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Kurulum | Yerleşik | Yerleşik. `pip install apple-fm-sdk` zaten kurulu olduğunu söyler | `pip install apple-fm-sdk`, Apple'ın Swift kütüphanesini derler |
| Görseller (`fm.ImageAttachment`) | iOS 27'de çalışır | `python3` kullanılmasını söyleyen `fm.ImagePromptError` (aynı zamanda `NotImplementedError`) fırlatır | macOS 27'de çalışır |
| `model.variant` | iOS 27'de | Her zaman `None` | Apple'ın belgelerindeki gibi |
| `token_count` | iOS 26.4 veya üzeri | iOS 26.4 veya üzeri | Apple'ın belgelerindeki gibi |
| Diğer her şey | Çalışır | Çalışır | Çalışır |

"Diğer her şey" şunları kapsar: `is_available`, `context_size` ve `token_count` ile `SystemLanguageModel`; `respond` (metin, `generating=`, `schema=`, `json_schema=`, `options=`) ve `stream_response` ile `LanguageModelSession`; dökümler; araçlar; `@fm.generable` ve `fm.guide`; ve tüm hata sınıfları. Cove'un yapamadığı bir şey bunu belirten bir hata fırlatır. Asla çalışıyormuş gibi davranmaz.

`python3-linux` içinde uygulama, 10 dakika boyunca kimsenin kullanmadığı bir oturumu kapatır ve aynı anda en fazla 16 oturum açık olabilir. Cove'un kopyasını Cove dışında içe aktarmak `ImportError` fırlatır ve Mac'te `pip install apple-fm-sdk` çalıştırılmasını söyler.

## Hatalar

Her iki Python'da da hatalar Apple'ın hatalarıdır. Tümü `fm.FoundationModelsError` türündendir; model yanıt verirken oluşan hatalar aynı zamanda `fm.GenerationError` türündendir:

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

Diğerleri: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` ve `fm.InvalidGenerationSchemaError`.

Bir oturum `model.context_size` adet token tutar. `await model.token_count(prompt)`, bir istemin kaç token harcadığını söyler. Ayrıca `instructions=`, bir şema, bir araç listesi veya bir döküm için de sayım yapar.

## Node ve terminalden kullanım

`apple_fm_sdk` yalnızca Python içindir. Node ve `cove call`, aynı özellikleri Cove kopyasının üzerine kurulu olduğu oturum yöntemlerinden alır: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) ve [close](reference/ai.md#ai.local.session.close); tokenlar için ise [ai.local.countTokens](reference/ai.md#ai.local.countTokens). [ai.local.getStatus](reference/ai.md#ai.local.getStatus) ayrıca `contextSize` değerini verir.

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

Tek bir soru için [ai.local.generate](reference/ai.md#ai.local.generate) daha basittir.

## Bir sorun çıktığında

- **`is_available()` `(False, reason)` döndürür.** `APPLE_INTELLIGENCE_NOT_ENABLED`: Ayarlar › Apple Intelligence ve Siri bölümünden Apple Intelligence'ı açın. `MODEL_NOT_READY`: model hâlâ indiriliyor; aygıtı Wi-Fi ve güce bağlı tutun ve daha sonra tekrar deneyin. `DEVICE_NOT_ELIGIBLE`: bu aygıt modeli çalıştıramıyor veya iOS sürümü 26'dan eski.
- **Simülatörde.** Simülatörde model yoktur. Gerçek bir iPhone veya iPad kullanın.
- **`token_count` başarısız olur.** iOS 26.4 veya üzeri gerekir. iOS'u güncelleyin.
- **`python3-linux` içinde `ImagePromptError`.** Betiği iOS 27'de görselleri kabul eden `python3` ile çalıştırın.
- **Mac'te `ImportError`.** Cove'un kopyası yalnızca Cove'da çalışır. Mac'te Apple'ın paketini almak için `pip install apple-fm-sdk` çalıştırın.

Sade bir dille daha fazla hata açıklaması: [Bir sorun çıktığında](troubleshooting.md).

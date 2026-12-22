# Ang Python package ng Apple (apple_fm_sdk)

Ang `apple_fm_sdk` ay ang opisyal na Python package ng Apple para sa on-device model nito, ang modelong nasa likod ng Apple Intelligence. Sa Mac, ini-install ito gamit ang `pip install apple-fm-sdk`. Ang Cove lang ang lugar kung saan ito gumagana sa iPhone at iPad. Built-in ito, kaya gumagana ang `import apple_fm_sdk` nang walang kailangang i-install, at ang script na isinulat mo sa Mac ay gagana sa Cove nang walang binabago.

Gumagamit ito ng parehong modelo gaya ng [`cove.ai.local`](reference/ai.md#ai.local.generate). Para sa isang mabilisang tanong, mas maikli ang `cove.ai.local.generate`, at gumagana ito sa Python, Node at sa terminal. Gamitin ang `apple_fm_sdk` para sa mga pag-uusap, mga sagot na lumalabas habang isinusulat, mga tool na matatawag ng modelo, mga typed na sagot, at code na ibinabahagi mo sa Mac.

## Ang mga kailangan mo

- iOS 26 o mas bago, sa iPhone o iPad na sumusuporta sa Apple Intelligence.
- Naka-on ang Apple Intelligence sa Mga Setting › Apple Intelligence & Siri, at na-download na ang modelo. Magsisimula ang pag-download kapag binuksan mo ito.
- Isang totoong device. Walang modelo sa simulator.
- Kailangan ng `token_count` ang iOS 26.4 o mas bago.

Walang hinihinging pahintulot. Lahat ay gumagana sa device, offline at libre.

May dalawang Python ang Cove, at parehong mayroon ng package na ito. Pareho lang ang code mo sa dalawa:

- Ang `python3` sa terminal, at ang Run button ng editor, ay gumagamit ng Cove Python (CPython 3.14 sa loob ng app). Mayroon itong sariling package ng Apple, nang walang binago.
- Ang `python3-linux` ay ang Python ng Debian sa Linux ng Cove. Mayroon itong kopya ng Cove ng package, na may parehong mga pangalan, argumento, resulta at error. May ilang bagay na naiiba: tingnan ang [Mga pagkakaiba mula sa Mac](#differences-from-the-mac).

## Isang tanong at isang sagot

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

Ang `respond`, `stream_response` at `call` ng isang tool ay `async`, gaya ng sa package ng Apple. Patakbuhin ang mga ito gamit ang `asyncio.run`.

Para baguhin kung paano sumulat ang modelo, magpasa ng mga opsyon:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

Pinipili ng `fm.SystemLanguageModel(use_case=..., guardrails=...)` ang isang use case (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) o mas maluwag na guardrails (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Ibigay ang modelo sa session gamit ang `fm.LanguageModelSession(model=model)`.

## Ipakita ang sagot habang isinusulat

Ibinibigay ng `stream_response` ang sagot habang isinusulat ito ng modelo. Ang bawat value ay ang buong sagot sa ngayon, hindi lang ang bagong bahagi:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Text lang ang ibinibigay ng streaming. Pindutin ang Ctrl+C para huminto: hihinto rin ang modelo sa app.

## Mga typed na sagot gamit ang @generable

Ilarawan ang sagot bilang isang class, at pupunan ito ng modelo. Sinasabi ng `fm.guide` kung ano ang bawat field at nililimitahan ang mga value nito:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

Tumatanggap din ang `fm.guide` ng `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` at `regex`. Kung walang class, magpasa ng `schema=` (isang `fm.GenerationSchema`) o `json_schema=` (isang dict). Makakakuha ka ng `fm.GeneratedContent`; basahin ang isang field gamit ang `content.value(str, for_property="name")`.

## Mga tool na matatawag ng modelo

Ang tool ay isang function sa script mo na tinatawag ng modelo habang sumasagot ito, para sa mga bagay na hindi nito alam:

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

Kung mag-raise ng exception ang `call`, makakakuha ang modelo ng "Tool error: " at ng mensahe, at magpapatuloy ito.

## Isang pag-uusap

Naaalala ng isang session ang mga sinabi, kaya maaaring dugtungan ng susunod na tanong ang huling tanong:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Isang request lang ang sinasagot ng session sa bawat pagkakataon. Maghihintay ang pangalawang request hanggang matapos ang una. Gumamit ng isang session para sa bawat pag-uusap.

## I-save ang pag-uusap at ituloy ito mamaya

Hawak ng `session.transcript` ang buong pag-uusap. I-save ito bilang JSON, at magsimula ng bagong session mula rito mamaya:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Gumagana rin ang transcript na na-save sa Mac, at ganoon din pabalik.

## Ang buong halimbawa

May kasamang script ang Cove na maaari mong patakbuhin: piliin ang **File › Open Examples**, buksan ang folder na `cove-sdk` at pagkatapos ay ang `apple_foundation_models.py`. Nagtatanong ito, nag-i-stream ng sagot, gumagawa ng typed na sagot, tumatawag ng tool at nagse-save ng pag-uusap. Tingnan ang [Mga Halimbawa](examples.md).

## Mga pagkakaiba mula sa Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Pag-install | Built-in | Built-in. Sasabihin ng `pip install apple-fm-sdk` na naka-install na ito | `pip install apple-fm-sdk`, na nagbi-build ng Swift library ng Apple |
| Mga Larawan (`fm.ImageAttachment`) | Gumagana sa iOS 27 | Nag-ra-raise ng `fm.ImagePromptError` (isa ring `NotImplementedError`) na nagsasabing gamitin ang `python3` | Gumagana sa macOS 27 |
| `model.variant` | Sa iOS 27 | Palaging `None` | Gaya ng nasa docs ng Apple |
| `token_count` | iOS 26.4 o mas bago | iOS 26.4 o mas bago | Gaya ng nasa docs ng Apple |
| Lahat ng iba pa | Gumagana | Gumagana | Gumagana |

Ang ibig sabihin ng "Lahat ng iba pa" ay: `SystemLanguageModel` na may `is_available`, `context_size` at `token_count`; `LanguageModelSession` na may `respond` (text, `generating=`, `schema=`, `json_schema=`, `options=`) at `stream_response`; mga transcript; mga tool; `@fm.generable` at `fm.guide`; at bawat error class. Ang isang bagay na hindi magawa ng Cove ay nag-ra-raise ng error na nagsasabi nito. Hindi ito kailanman nagpapanggap na gumagana.

Sa `python3-linux`, isinasara ng app ang isang session na hindi ginamit sa loob ng 10 minuto, at hanggang 16 na session lang ang maaaring bukas nang sabay-sabay. Ang pag-import ng kopya ng Cove sa labas ng Cove ay nag-ra-raise ng `ImportError` at nagsasabing mag-`pip install apple-fm-sdk` sa Mac.

## Mga Error

Ang mga error ay sa Apple, sa parehong Python. Lahat ng mga ito ay `fm.FoundationModelsError`; ang mga error habang sumasagot ang modelo ay `fm.GenerationError` din:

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

Ang iba pa: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` at `fm.InvalidGenerationSchemaError`.

Ang isang session ay naglalaman ng `model.context_size` na mga token. Sinasabi ng `await model.token_count(prompt)` kung ilan ang nagagamit ng isang prompt. Binibilang din nito ang `instructions=`, isang schema, isang listahan ng mga tool o isang transcript.

## Mula sa Node at sa terminal

Para sa Python lang ang `apple_fm_sdk`. Nakukuha ng Node at `cove call` ang parehong mga feature mula sa mga session method kung saan nakabatay ang kopya ng Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) at [close](reference/ai.md#ai.local.session.close), kasama ang [ai.local.countTokens](reference/ai.md#ai.local.countTokens) para sa mga token. Ibinibigay din ng [ai.local.getStatus](reference/ai.md#ai.local.getStatus) ang `contextSize`.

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

Para sa isang tanong, mas simple ang [ai.local.generate](reference/ai.md#ai.local.generate).

## Kapag may nagkamali

- **Nagbabalik ang `is_available()` ng `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: i-on ang Apple Intelligence sa Mga Setting › Apple Intelligence & Siri. `MODEL_NOT_READY`: dina-download pa ang modelo; panatilihing nakakonekta ang device sa Wi-Fi at kuryente, at subukan ulit mamaya. `DEVICE_NOT_ELIGIBLE`: hindi kaya ng device na ito na patakbuhin ang modelo, o mas luma sa 26 ang iOS.
- **Sa simulator.** Walang modelo sa simulator. Gumamit ng totoong iPhone o iPad.
- **Nabibigo ang `token_count`.** Kailangan nito ng iOS 26.4 o mas bago. I-update ang iOS.
- **`ImagePromptError` sa `python3-linux`.** Patakbuhin ang script gamit ang `python3`, na tumatanggap ng mga larawan sa iOS 27.
- **`ImportError` sa Mac.** Sa Cove lang gumagana ang kopya ng Cove. Sa Mac, patakbuhin ang `pip install apple-fm-sdk` para makuha ang package ng Apple.

Higit pang mga error sa simpleng salita: [Kapag may nagkamali](troubleshooting.md).

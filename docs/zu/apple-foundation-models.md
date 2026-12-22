# Iphakheji ye-Python ye-Apple (apple_fm_sdk)

`apple_fm_sdk` yiphakheji esemthethweni ye-Python ye-Apple yemodeli yayo esebenza kudivayisi, imodeli esemuva kwe-Apple Intelligence. Ku-Mac uyifaka nge-`pip install apple-fm-sdk`. I-Cove iyona ndawo kuphela lapho isebenza khona ku-iPhone naku-iPad. Yakhelwe ngaphakathi, ngakho i-`import apple_fm_sdk` isebenza ngaphandle kokufaka lutho, futhi iskripthi osibhale ku-Mac sisebenza ku-Cove ngaphandle kokushintshwa.

Isebenzisa imodeli efanayo ne-[`cove.ai.local`](reference/ai.md#ai.local.generate). Ngombuzo owodwa osheshayo, i-`cove.ai.local.generate` imfushane, futhi isebenza ku-Python, ku-Node nakutheminali. Sebenzisa i-`apple_fm_sdk` ezingxoxweni, ezimpendulweni ezivela njengoba zibhalwa, emathuluzini imodeli engawabiza, ezimpendulweni ezinezinhlobo, nakukhodi oyabelana ngayo ne-Mac.

## Okudingayo

- I-iOS 26 noma eyakamuva, ku-iPhone noma i-iPad esekela i-Apple Intelligence.
- I-Apple Intelligence ivuliwe kokuthi Izilungiselelo › Apple Intelligence ne-Siri, futhi imodeli ilandiwe. Ukulanda kuqala uma uyivula.
- Idivayisi yangempela. Isifanisi asinayo imodeli.
- I-`token_count` idinga i-iOS 26.4 noma eyakamuva.

Akukho mvume ecelwayo. Konke kusebenza kudivayisi, ngaphandle kwe-inthanethi futhi mahhala.

I-Cove inama-Python amabili, futhi womabili anayo le phakheji. Ikhodi yakho iyafana kuwomabili:

- I-`python3` kutheminali, kanye nenkinobho ethi Run yomhleli, zisebenzisa i-Cove Python (CPython 3.14 ngaphakathi kohlelo lokusebenza). Inephakeji ye-Apple uqobo, engashintshiwe.
- I-`python3-linux` iyi-Python ye-Debian ku-Linux ye-Cove. Inekhophi ye-Cove yephakeji, enamagama afanayo, ama-argument, imiphumela namaphutha. Izinto ezimbalwa ziyahluka: bheka [Umehluko ku-Mac](#differences-from-the-mac).

## Umbuzo nempendulo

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

I-`respond`, i-`stream_response` kanye ne-`call` yethuluzi ziyi-`async`, njengasephakejini ye-Apple. Ziqhube nge-`asyncio.run`.

Ukuze ushintshe indlela imodeli ebhalwa ngayo, dlulisa izinketho:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

I-`fm.SystemLanguageModel(use_case=..., guardrails=...)` ikhetha indlela yokusebenzisa (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) noma imikhawulo evulekile (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Nikeza imodeli kuseshini nge-`fm.LanguageModelSession(model=model)`.

## Bonisa impendulo njengoba ibhalwa

I-`stream_response` inikeza impendulo ngenkathi imodeli iyibhala. Inani ngalinye liyimpendulo yonke kuze kube manje, hhayi ingxenye entsha kuphela:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Ukusakaza kunikeza umbhalo kuphela. Cindezela u-Ctrl+C ukuze ume: imodeli iyama nakuhlelo lokusebenza.

## Izimpendulo ezinezinhlobo nge-@generable

Chaza impendulo njengekilasi, bese imodeli iyayigcwalisa. I-`fm.guide` isho ukuthi insimu ngayinye iyini futhi ikhawulela amanani ayo:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

I-`fm.guide` iphinde ithathe i-`anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` kanye ne-`regex`. Ngaphandle kwekilasi, dlulisa i-`schema=` (i-`fm.GenerationSchema`) noma i-`json_schema=` (i-dict). Bese uthola i-`fm.GeneratedContent`; funda insimu nge-`content.value(str, for_property="name")`.

## Amathuluzi imodeli engawabiza

Ithuluzi liwumsebenzi oskripthini lakho imodeli ewubizayo ngenkathi iphendula, ngezinto engeke izazi:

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

Uma i-`call` iphakamisa iphutha, imodeli ithola okuthi "Tool error: " nomlayezo, bese iyaqhubeka.

## Ingxoxo

Iseshini iyakhumbula okushiwo, ngakho umbuzo olandelayo ungakhela phezu kowokugcina:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Iseshini iphendula isicelo esisodwa ngesikhathi. Isicelo sesibili silinda kuze kube yilapho esokuqala sesiqediwe. Sebenzisa iseshini eyodwa ngengxoxo ngayinye.

## Gcina ingxoxo bese uqhubeka nayo kamuva

I-`session.transcript` igcina ingxoxo yonke. Yigcine njenge-JSON, bese uqala iseshini entsha kuyo kamuva:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Umbhalo wengxoxo ogcinwe ku-Mac uyasebenza nawo, kanye nangokuhlanekezela.

## Isibonelo sonke

I-Cove iza nalokhu njengeskripthi ongasisebenzisa: khetha **File › Open Examples**, vula ifolda ye-`cove-sdk` bese uvula i-`apple_foundation_models.py`. Ibuza umbuzo, isakaza impendulo, yenza impendulo enohlobo, ibiza ithuluzi futhi igcina ingxoxo. Bheka [Izibonelo](examples.md).

## Umehluko ku-Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Ukufaka | Yakhelwe ngaphakathi | Yakhelwe ngaphakathi. I-`pip install apple-fm-sdk` ithi isivele ifakiwe | `pip install apple-fm-sdk`, eyakha umtapo we-Swift we-Apple |
| Izithombe (`fm.ImageAttachment`) | Zisebenza ku-iOS 27 | Ziphakamisa i-`fm.ImagePromptError` (futhi eyi-`NotImplementedError`) ethi sebenzisa i-`python3` | Zisebenza ku-macOS 27 |
| `model.variant` | Ku-iOS 27 | Ihlala iyi-`None` | Njengasemibhalweni ye-Apple |
| `token_count` | I-iOS 26.4 noma eyakamuva | I-iOS 26.4 noma eyakamuva | Njengasemibhalweni ye-Apple |
| Konke okunye | Kuyasebenza | Kuyasebenza | Kuyasebenza |

Okuthi "Konke okunye" kusho: `SystemLanguageModel` nge-`is_available`, `context_size` kanye ne-`token_count`; `LanguageModelSession` nge-`respond` (umbhalo, `generating=`, `schema=`, `json_schema=`, `options=`) kanye ne-`stream_response`; imibhalo yengxoxo; amathuluzi; `@fm.generable` kanye ne-`fm.guide`; kanye nayo yonke ikilasi yamaphutha. Into i-Cove engeke ikwazi ukuyenza iphakamisa iphutha elisho njalo. Ayikaze yenze sengathi iyasebenza.

Ku-`python3-linux`, uhlelo lokusebenza luvala iseshini okungekho muntu oyisebenzisile imizuzu eyi-10, futhi okungenani amaseshini ayi-16 avuliwe ngesikhathi esisodwa. Ukungenisa ikhophi ye-Cove ngaphandle kwe-Cove kuphakamisa i-`ImportError` bese kuthi `pip install apple-fm-sdk` ku-Mac.

## Amaphutha

Amaphutha ngawakwa-Apple, kuwomabili ama-Python. Wonke ayi-`fm.FoundationModelsError`; amaphutha ngenkathi imodeli iphendula nawo ayi-`fm.GenerationError`:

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

Amanye: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` kanye ne-`fm.InvalidGenerationSchemaError`.

Iseshini igcina amathokheni angu-`model.context_size`. I-`await model.token_count(prompt)` isho ukuthi i-prompt ithatha amangaki. Iphinde ibale i-`instructions=`, i-schema, uhlu lwamathuluzi noma umbhalo wengxoxo.

## Kusuka ku-Node nakutheminali

I-`apple_fm_sdk` eyase-Python kuphela. I-Node kanye ne-`cove call` zithola izici ezifanayo ezindleleni zeseshini lapho ikhophi ye-Cove yakhelwe phezu kwazo: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) kanye ne-[close](reference/ai.md#ai.local.session.close), nge-[ai.local.countTokens](reference/ai.md#ai.local.countTokens) yamathokheni. I-[ai.local.getStatus](reference/ai.md#ai.local.getStatus) iphinde inikeze i-`contextSize`.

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

Ngombuzo owodwa, i-[ai.local.generate](reference/ai.md#ai.local.generate) ilula kakhulu.

## Uma kukhona okungahambi kahle

- **`is_available()` ibuyisela `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: vula i-Apple Intelligence kokuthi Izilungiselelo › Apple Intelligence ne-Siri. `MODEL_NOT_READY`: imodeli isalanda; gcina idivayisi iku-Wi-Fi nasemandleni, bese uzama futhi kamuva. `DEVICE_NOT_ELIGIBLE`: le divayisi ayikwazi ukuqhuba imodeli, noma i-iOS indala kune-26.
- **Kusifanisi.** Isifanisi asinayo imodeli. Sebenzisa i-iPhone noma i-iPad yangempela.
- **`token_count` iyahluleka.** Idinga i-iOS 26.4 noma eyakamuva. Buyekeza i-iOS.
- **`ImagePromptError` ku-`python3-linux`.** Qalisa iskripthi nge-`python3`, ethatha izithombe ku-iOS 27.
- **`ImportError` ku-Mac.** Ikhophi ye-Cove isebenza ku-Cove kuphela. Ku-Mac, qalisa i-`pip install apple-fm-sdk` ukuze uthole iphakheji ye-Apple.

Amanye amaphutha ngamagama alula: [Uma kukhona okungahambi kahle](troubleshooting.md).

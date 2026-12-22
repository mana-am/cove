# Pacáiste Python Apple (apple_fm_sdk)

Is é `apple_fm_sdk` pacáiste oifigiúil Python Apple dá mhúnla ar ghléas, an múnla taobh thiar de Apple Intelligence. Ar Mac suiteálann tú é le `pip install apple-fm-sdk`. Is é Cove an t-aon áit a ritheann sé ar iPhone agus iPad. Tá sé ionsuite, mar sin oibríonn `import apple_fm_sdk` gan aon ní le suiteáil, agus ritheann script a scríobh tú ar Mac i Cove gan athrú.

Úsáideann sé an múnla céanna le [`cove.ai.local`](reference/ai.md#ai.local.generate). Le haghaidh ceist thapa amháin, tá `cove.ai.local.generate` níos giorra, agus oibríonn sé i Python, Node agus sa teirminéal. Úsáid `apple_fm_sdk` le haghaidh comhráite, freagraí a thaispeántar de réir mar a scríobhtar iad, uirlisí is féidir leis an múnla a ghlaoch, freagraí clóscríofa, agus cód a roinneann tú le Mac.

## Cad a bheidh uait

- iOS 26 nó níos déanaí, ar iPhone nó iPad a thacaíonn le Apple Intelligence.
- Apple Intelligence casta air i Socruithe › Apple Intelligence & Siri, agus an múnla íoslódáilte. Tosaíonn an íoslódáil nuair a chasann tú air é.
- Gléas fíor. Níl an múnla san insamhlóir.
- Teastaíonn iOS 26.4 nó níos déanaí le `token_count`.

Ní iarrtar aon chead. Ritheann gach rud ar an ngléas, as líne agus saor in aisce.

Tá dhá Python ag Cove, agus tá an pacáiste ag an dá cheann. Tá do chód mar an gcéanna sa dá cheann:

- Úsáideann `python3` sa teirminéal, agus cnaipe Rith an eagarthóra, Cove Python (CPython 3.14 taobh istigh den aip). Tá pacáiste Apple féin aige, gan athrú.
- Is é `python3-linux` Python Debian i Linux Cove. Tá cóip Cove den phacáiste aige, leis na hainmneacha, na hargóintí, na torthaí agus na hearráidí céanna. Tá cúpla rud difriúil: féach [Difríochtaí ón Mac](#differences-from-the-mac).

## Ceist agus freagra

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

Tá `respond`, `stream_response` agus `call` uirlise `async`, mar atá i bpacáiste Apple. Rith iad le `asyncio.run`.

Chun an chaoi a scríobhann an múnla a athrú, seol roghanna:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

Roghnaíonn `fm.SystemLanguageModel(use_case=..., guardrails=...)` cás úsáide (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) nó ráillí cosanta níos scaoilte (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Tabhair an múnla don seisiún le `fm.LanguageModelSession(model=model)`.

## Taispeáin an freagra de réir mar a scríobhtar é

Tugann `stream_response` an freagra fad a bhíonn an múnla á scríobh. Is é gach luach an freagra iomlán go dtí seo, ní hamháin an chuid nua:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Tugann sruthú téacs amháin. Brúigh Ctrl+C chun stopadh: stopann an múnla san aip freisin.

## Freagraí clóscríofa le @generable

Déan cur síos ar an bhfreagra mar aicme, agus líonann an múnla isteach é. Deir `fm.guide` cad é gach réimse agus cuireann sé teorainn lena luachanna:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

Glacann `fm.guide` le `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` agus `regex` freisin. Gan aicme, seol `schema=` (`fm.GenerationSchema`) nó `json_schema=` (dict). Faigheann tú `fm.GeneratedContent` ansin; léigh réimse le `content.value(str, for_property="name")`.

## Uirlisí is féidir leis an múnla a ghlaoch

Is feidhm i do script í uirlis a ghlaonn an múnla fad a bhíonn sé ag freagairt, le haghaidh rudaí nach féidir leis a fhiosrú:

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

Má ardaíonn `call` eisceacht, faigheann an múnla "Tool error: " agus an teachtaireacht, agus leanann sé ar aghaidh.

## Comhrá

Cuimhníonn seisiún ar a dúradh, ionas gur féidir leis an gcéad cheist eile tógáil ar an gceann deireanach:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Freagraíonn seisiún iarratas amháin ag an am. Fanann an dara hiarratas go dtí go mbeidh an chéad cheann críochnaithe. Úsáid seisiún in aghaidh an chomhrá.

## Sábháil comhrá agus lean ar aghaidh leis níos déanaí

Coinníonn `session.transcript` an comhrá iomlán. Sábháil mar JSON é, agus tosaigh seisiún nua uaidh níos déanaí:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Oibríonn tras-scríbhinn a sábháladh ar Mac freisin, agus a mhalairt.

## An sampla iomlán

Tagann Cove leis seo mar script is féidir leat a rith: roghnaigh **Comhad › Oscail Samplaí**, oscail an fillteán `cove-sdk` agus ansin `apple_foundation_models.py`. Cuireann sé ceist, sruthaíonn sé freagra, déanann sé freagra clóscríofa, glaonn sé uirlis agus sábhálann sé an comhrá. Féach [Samplaí](examples.md).

## Difríochtaí ón Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Suiteáil | Ionsuite | Ionsuite. Deir `pip install apple-fm-sdk` go bhfuil sé suiteáilte cheana | `pip install apple-fm-sdk`, a thógann leabharlann Swift Apple |
| Íomhánna (`fm.ImageAttachment`) | Oibríonn ar iOS 27 | Ardaíonn `fm.ImagePromptError` (freisin `NotImplementedError`) a deir `python3` a úsáid | Oibríonn ar macOS 27 |
| `model.variant` | Ar iOS 27 | `None` i gcónaí | Mar atá i ndoiciméid Apple |
| `token_count` | iOS 26.4 nó níos déanaí | iOS 26.4 nó níos déanaí | Mar atá i ndoiciméid Apple |
| Gach rud eile | Oibríonn | Oibríonn | Oibríonn |

Ciallaíonn "Gach rud eile": `SystemLanguageModel` le `is_available`, `context_size` agus `token_count`; `LanguageModelSession` le `respond` (téacs, `generating=`, `schema=`, `json_schema=`, `options=`) agus `stream_response`; tras-scríbhinní; uirlisí; `@fm.generable` agus `fm.guide`; agus gach aicme earráide. Ardaíonn rud éigin nach féidir le Cove a dhéanamh earráid a deir amhlaidh. Ní ligeann sé air go n-oibríonn sé riamh.

I `python3-linux`, dúnann an aip seisiún nár úsáid éinne ar feadh 10 nóiméad, agus bíonn ar a mhéad 16 sheisiún oscailte ag an am céanna. Ardaíonn iompórtáil cóip Cove lasmuigh de Cove `ImportError` agus deir sé `pip install apple-fm-sdk` a rith ar Mac.

## Earráidí

Is iad earráidí Apple iad, sa dá Python. Is `fm.FoundationModelsError` iad go léir; is `fm.GenerationError` iad earráidí fad a bhíonn an múnla ag freagairt freisin:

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

Na cinn eile: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` agus `fm.InvalidGenerationSchemaError`.

Coinníonn seisiún `model.context_size` comhartha. Deir `await model.token_count(prompt)` cé mhéad a thógann leid. Comhaireann sé `instructions=`, scéimre, liosta uirlisí nó tras-scríbhinn freisin.

## Ó Node agus ón teirminéal

Níl `apple_fm_sdk` ach i Python. Faigheann Node agus `cove call` na gnéithe céanna ó mhodhanna an tseisiúin ar a bhfuil cóip Cove tógtha: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) agus [close](reference/ai.md#ai.local.session.close), le [ai.local.countTokens](reference/ai.md#ai.local.countTokens) le haghaidh comharthaí. Tugann [ai.local.getStatus](reference/ai.md#ai.local.getStatus) `contextSize` freisin.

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

Le haghaidh ceist amháin, tá [ai.local.generate](reference/ai.md#ai.local.generate) níos simplí.

## Nuair a théann rud éigin mícheart

- **Filleann `is_available()` `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: cas air Apple Intelligence i Socruithe › Apple Intelligence & Siri. `MODEL_NOT_READY`: tá an múnla fós á íoslódáil; coinnigh an gléas ar Wi-Fi agus ar chumhacht, agus bain triail eile as níos déanaí. `DEVICE_NOT_ELIGIBLE`: ní féidir leis an ngléas seo an múnla a rith, nó tá iOS níos sine ná 26.
- **San insamhlóir.** Níl an múnla san insamhlóir. Úsáid iPhone nó iPad fíor.
- **Teipeann ar `token_count`.** Teastaíonn iOS 26.4 nó níos déanaí leis. Nuashonraigh iOS.
- **`ImagePromptError` i `python3-linux`.** Rith an script le `python3`, a ghlacann le híomhánna ar iOS 27.
- **`ImportError` ar Mac.** Ní oibríonn cóip Cove ach i Cove. Ar Mac, rith `pip install apple-fm-sdk` chun pacáiste Apple a fháil.

Tuilleadh earráidí i bhfocail shimplí: [Nuair a théann rud éigin mícheart](troubleshooting.md).

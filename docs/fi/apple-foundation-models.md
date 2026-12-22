# Applen Python-paketti (apple_fm_sdk)

`apple_fm_sdk` on Applen virallinen Python-paketti laitteen omalle mallille, joka toimii Apple Intelligencen taustalla. Macilla se asennetaan komennolla `pip install apple-fm-sdk`. Cove on ainoa paikka, jossa se toimii iPhonessa ja iPadissa. Se on valmiiksi sisäänrakennettuna, joten `import apple_fm_sdk` toimii ilman asennuksia, ja Macilla kirjoitettu skripti toimii Covessa sellaisenaan.

Se käyttää samaa mallia kuin [`cove.ai.local`](reference/ai.md#ai.local.generate). Yksittäiseen nopeaan kysymykseen `cove.ai.local.generate` on lyhyempi, ja se toimii Pythonissa, Nodessa ja päätteessä. Käytä `apple_fm_sdk`-pakettia keskusteluihin, kirjoittamisen aikana näkyviin vastauksiin, mallin kutsuttaviin työkaluihin, tyypitettyihin vastauksiin sekä Macin kanssa jaettavaan koodiin.

## Mitä tarvitset

- iOS 26 tai uudempi iPhonessa tai iPadissa, joka tukee Apple Intelligenceä.
- Apple Intelligence päällä kohdassa Asetukset › Apple Intelligence ja Siri, ja malli ladattuna. Lataus alkaa, kun laitat sen päälle.
- Oikea laite. Simulaattorissa ei ole mallia.
- `token_count` vaatii iOS 26.4:n tai uudemman.

Lupaa ei kysytä. Kaikki toimii laitteessa, ilman verkkoyhteyttä ja ilmaiseksi.

Covessa on kaksi Pythonia, ja molemmissa on tämä paketti. Koodisi on sama molemmissa:

- `python3` päätteessä ja editorin Suorita-painike käyttävät Cove Pythonia (CPython 3.14 sovelluksen sisällä). Siinä on Applen oma paketti muuttumattomana.
- `python3-linux` on Debianin Python Coven Linuxissa. Siinä on Coven kopio paketista samoilla nimillä, argumenteilla, tuloksilla ja virheillä. Muutama asia eroaa: katso [Erot Maciin verrattuna](#differences-from-the-mac).

## Kysymys ja vastaus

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

`respond`, `stream_response` ja työkalun `call` ovat `async`-funktioita, kuten Applen paketissakin. Suorita ne komennolla `asyncio.run`.

Voit muuttaa mallin kirjoitustapaa välittämällä asetuksia:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` valitsee käyttötapauksen (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) tai väljemmät suojakaiteet (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Anna malli istunnolle komennolla `fm.LanguageModelSession(model=model)`.

## Näytä vastaus kirjoittamisen aikana

`stream_response` antaa vastauksen samalla kun malli kirjoittaa sitä. Jokainen arvo on koko tähänastinen vastaus, ei pelkästään uusi osa:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Suoratoisto antaa vain tekstiä. Lopeta painamalla Ctrl+C: malli pysähtyy myös sovelluksessa.

## Tyypitetyt vastaukset @generable-koristeella

Kuvaa vastaus luokkana, ja malli täyttää sen. `fm.guide` kertoo, mitä kukin kenttä on, ja rajaa sen arvoja:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` hyväksyy myös parametrit `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` ja `regex`. Ilman luokkaa voit välittää parametrin `schema=` (`fm.GenerationSchema`) tai `json_schema=` (dict). Saat silloin `fm.GeneratedContent`-olion; lue kenttä komennolla `content.value(str, for_property="name")`.

## Mallin kutsuttavat työkalut

Työkalu on skriptissäsi oleva funktio, jota malli kutsuu vastatessaan asioissa, joita se ei voi tietää:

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

Jos `call` nostaa poikkeuksen, malli saa viestin "Tool error: " ja virheilmoituksen, ja jatkaa eteenpäin.

## Keskustelu

Istunto muistaa aiemmin sanotun, joten seuraava kysymys voi rakentua edellisen päälle:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Istunto vastaa yhteen pyyntöön kerrallaan. Toinen pyyntö odottaa, kunnes ensimmäinen on valmis. Käytä yhtä istuntoa kutakin keskustelua kohden.

## Tallenna keskustelu ja jatka sitä myöhemmin

`session.transcript` sisältää koko keskustelun. Tallenna se JSON-muodossa ja aloita siitä uusi istunto myöhemmin:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Myös Macilla tallennettu keskustelu toimii, ja päinvastoin.

## Koko esimerkki

Coven mukana tulee tämä esimerkki suoritettavana skriptinä: valitse **File › Open Examples**, avaa kansio `cove-sdk` ja sen jälkeen `apple_foundation_models.py`. Se kysyy kysymyksen, suoratoistaa vastauksen, luo tyypitetyn vastauksen, kutsuu työkalua ja tallentaa keskustelun. Katso [Esimerkit](examples.md).

## Erot Maciin verrattuna

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Asennus | Sisäänrakennettu | Sisäänrakennettu. `pip install apple-fm-sdk` ilmoittaa, että se on jo asennettu | `pip install apple-fm-sdk`, joka kääntää Applen Swift-kirjaston |
| Kuvat (`fm.ImageAttachment`) | Toimivat iOS 27:ssä | Nostavat `fm.ImagePromptError`-virheen (myös `NotImplementedError`), joka kehottaa käyttämään komentoa `python3` | Toimivat macOS 27:ssä |
| `model.variant` | iOS 27:ssä | Aina `None` | Applen dokumentaation mukaan |
| `token_count` | iOS 26.4 tai uudempi | iOS 26.4 tai uudempi | Applen dokumentaation mukaan |
| Kaikki muu | Toimii | Toimii | Toimii |

"Kaikki muu" tarkoittaa: `SystemLanguageModel` (`is_available`, `context_size` ja `token_count`); `LanguageModelSession` (`respond` parametreilla teksti, `generating=`, `schema=`, `json_schema=`, `options=` ja `stream_response`); keskusteluhistoria; työkalut; `@fm.generable` ja `fm.guide`; sekä kaikki virheluokat. Asia, jota Cove ei voi tehdä, nostaa siitä kertovan virheen. Se ei koskaan teeskentele toimivansa.

`python3-linux`-ympäristössä sovellus sulkee istunnon, jota kukaan ei ole käyttänyt 10 minuuttiin, ja enintään 16 istuntoa voi olla auki samanaikaisesti. Coven kopion tuominen Coven ulkopuolella nostaa `ImportError`-virheen ja kehottaa ajamaan komennon `pip install apple-fm-sdk` Macilla.

## Virheet

Virheet ovat Applen omia molemmissa Python-ympäristöissä. Kaikki niistä ovat `fm.FoundationModelsError`-virheitä; mallin vastatessa tapahtuvat virheet ovat myös `fm.GenerationError`-virheitä:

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

Muut virheet: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` ja `fm.InvalidGenerationSchemaError`.

Istuntoon mahtuu `model.context_size` tokenia. `await model.token_count(prompt)` kertoo, kuinka monta tokenia kehote vie. Se laskee myös parametrin `instructions=`, skeeman, työkalulistan tai keskusteluhistorian.

## Nodesta ja päätteestä

`apple_fm_sdk` on vain Pythonille. Node ja `cove call` saavat samat ominaisuudet istuntometodeista, joiden päälle Coven kopio on rakennettu: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) ja [close](reference/ai.md#ai.local.session.close) sekä [ai.local.countTokens](reference/ai.md#ai.local.countTokens) tokeneille. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) antaa myös arvon `contextSize`.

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

Yksittäiseen kysymykseen [ai.local.generate](reference/ai.md#ai.local.generate) on yksinkertaisempi.

## Kun jokin menee pieleen

- **`is_available()` palauttaa `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: laita Apple Intelligence päälle kohdassa Asetukset › Apple Intelligence ja Siri. `MODEL_NOT_READY`: malli latautuu edelleen; pidä laite Wi-Fi-verkossa ja laturissa ja yritä myöhemmin uudelleen. `DEVICE_NOT_ELIGIBLE`: tämä laite ei pysty ajamaan mallia tai iOS on vanhempi kuin 26.
- **Simulaattorissa.** Simulaattorissa ei ole mallia. Käytä oikeaa iPhonea tai iPadia.
- **`token_count` epäonnistuu.** Se vaatii iOS 26.4:n tai uudemman. Päivitä iOS.
- **`ImagePromptError` ympäristössä `python3-linux`.** Suorita skripti komennolla `python3`, joka tukee kuvia iOS 27:ssä.
- **`ImportError` Macilla.** Coven kopio toimii vain Covessa. Suorita Macilla `pip install apple-fm-sdk` saadaksesi Applen paketin.

Lisää virheitä selkokielellä: [Kun jokin menee pieleen](troubleshooting.md).

# Tiivistä leikepöydän teksti laitteessa toimivalla mallilla

`ai.local.generate` vastaa kehotteeseen Applen laitteessa toimivalla mallilla. Skripti voi lukea kopioimasi tekstin, tiivistää sen ja kopioida tiivistelmän leikepöydälle. Kaikki tapahtuu laitteessa ilman verkkoyhteyttä.

## Mitä teet

Kopioi artikkeli tai pitkä viesti ja aja skripti. Valintaikkuna näyttää kolmen virkkeen tiivistelmän. Kun napautat Kopioi, tiivistelmä korvaa leikepöydän sisällön.

## Mitä tarvitset

- iOS tai iPadOS 26 tai uudempi, Apple Intelligencea tukeva laite ja Apple Intelligence käytössä Asetuksissa.
- Cove auki näytöllä, jotta skripti voi lukea leikepöydän ja näyttää valintaikkunan.
- Verkkoyhteyttä tai API-avainta ei tarvita. Tiedot pysyvät laitteessa.

Pieni malli soveltuu tiivistämiseen, tekstin muokkaamiseen ja yksityiskohtien poimimiseen. Tietokysymyksissä sen kyvyt ovat rajalliset.

## Tarkista mallin saatavuus

```python
import cove

print(cove.ai.local.get_status())
```

`available` on tosi, kun mallia voi käyttää. Muussa tapauksessa `reason` kertoo syyn, `os` (järjestelmäversio on vanhempi kuin 26) tai `device`. Kentässä `detail` voi olla tarkempi tieto, kuten `appleIntelligenceNotEnabled` tai `modelNotReady` (lataus on kesken). `message` on käyttäjälle näytettävä virke.

<a id="in-python"></a>

## Skripti Pythonilla

Tallenna skripti nimellä `Scripts/summarize.py`.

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

- `cove.paste()` ja `cove.copy()` ovat lyhyet nimet metodeille `cove.data.clipboard.read()` ja `cove.data.clipboard.write()`.
- `ui.alert` palauttaa napautetun painikkeen indeksin. Kopioi-painikkeen indeksi on 0. Jos ikkuna suljetaan tekemättä valintaa, metodi palauttaa arvon `None`.
- Teksti katkaistaan 12 000 merkkiin. Malli käsittelee kerrallaan rajallisen määrän tekstiä, ja liian pitkä teksti aiheuttaa virheen.

<a id="in-node"></a>

## Skripti Nodella

Tallenna skripti nimellä `Scripts/summarize.mjs`.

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

## Aja skripti

Kopioi tekstiä, siirry Coveen ja napauta Suorita tai kirjoita päätteeseen seuraava komento.

```sh
python3 Scripts/summarize.py
```

Järjestelmä saattaa kysyä, saako Cove liittää sisältöä toisesta apista. Napauta Salli liittäminen.

## Rakenteiset vastaukset

`ai.local.generate_object` (Nodessa `ai.local.generateObject`) palauttaa JSON-skeeman mukaista dataa. Voit esimerkiksi poimia viestistä tehtävät.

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

Vastaus noudattaa aina skeemaa. Kunkin kentän `description` ohjaa mallia.

## Mahdolliset ongelmat

- `capability-unavailable` – mallia ei voi käyttää tässä. `ai.local.getStatus()` kertoo syyn.
- `needs-foreground` – leikepöytä ja valintaikkunat vaativat Coven näkyviin näytölle, joten skriptiä ei voi ajaa widgetin painikkeesta tai taustalla ajettavasta pikakomennosta. Anna teksti pikakomennon syötteenä ja lähetä tiivistelmä ilmoituksena.
- `invalid-input` – kehote ja vastaus ovat mallille liian pitkiä tai tekstin kieli ei ole tuettu. `status["languages"]` luettelee tuetut kielet.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Seuraavaksi

- Coven esimerkkien `cove-sdk`-kansiossa on valmiita skriptejä. `web_summary.mjs` tiivistää verkkosivun tai kertoo, miksi mallia ei voi käyttää. `clipboard.mjs` siistii kopioidun tekstin.
- Käännä tiivistelmä ilman verkkoyhteyttä metodilla [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Lue tiivistelmä ääneen metodilla `cove.speak(text=summary)`.
- Tiivistä verkkosivuja. Katso [Tallenna verkkosivu Markdownina](save-web-page.md).

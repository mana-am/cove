# Aja skriptejä Pikakomennoista ja linkeistä

Coven Pikakomennot-toiminnot ajavat Python-, Node- ja komentotulkkiskriptejä avaamatta Covea. `shortcuts.getInput` lukee syötteen ja `shortcuts.setOutput` palauttaa tuloksen. `shortcuts.run` käynnistää pikakomennon skriptistä, ja `cove://run`-linkeillä voit käynnistää skriptin mistä tahansa.

## Coven toiminnot Pikakomennoissa

| Toiminto | Mitä se tekee |
| --- | --- |
| **Suorita Python-koodi** | Ajaa kirjoittamasi koodin Cove Pythonissa avaamatta Covea. Argumentit välitetään muodossa `sys.argv[1:]`. Palauttaa koodin tulosteen. |
| **Suorita Python-skripti** | Ajaa Coven kansiossa olevan `.py`-tiedoston, kuten `Scripts/report.py`, avaamatta Covea. Argumentit välitetään muodossa `sys.argv[1:]`. |
| **Suorita komentotulkin komento** | Ajaa komennon Coven Linuxissa Coven kansiosta avaamatta Covea. Syöte välitetään vakiosyötteeseen. Sopii Nodelle (`node Scripts/tool.mjs`), Bashille ja muille kielille. |
| **Suorita komento Covessa** | Avaa Coven ja ajaa komennon uudessa päätteessä, jossa näet tulosteen. |

Kaikki toimivat henkilökohtaisissa automaatioissa ja Sirillä. Kolmessa ensimmäisessä voit ottaa käyttöön asetuksen Pysäytä virheen sattuessa, jolloin pikakomento pysähtyy, jos skripti päättyy virheeseen.

## Syöte ja tulos

`shortcuts.getInput()` palauttaa pikakomennon tälle ajolle antaman tekstin **Suorita komentotulkin komento** -toiminnon Syöte-kentästä. Jos ajoa ei käynnistetty Pikakomennoista, paluuarvo on `None` (Nodessa `null`). Anna Python-toiminnoille teksti Argumentit-kentässä ja lue se kohdasta `sys.argv`.

`shortcuts.setOutput` asettaa toiminnon palautusarvon skriptin koko tulosteen tilalle. Teksti palautetaan sellaisenaan ja listat sekä objektit JSON-tekstinä. Metodi palauttaa arvon false, jos ajoa ei käynnistetty Pikakomennoista.

Seuraava Python-skripti ajetaan toiminnolla **Suorita komentotulkin komento**. Anna komennoksi `python3 Scripts/words.py` ja syötteeksi tekstiä.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Pikakomento saa tuloksen `{"words": 12, "characters": 64}`. Lue arvot toiminnolla Hae sanakirja syötteestä.

Sama Nodella komennolla `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Sama Bashilla päätekomennon kautta.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Mikä toimii ilman ikkunaa

Yllä olevat toiminnot, widgetien painikkeet ja x-callback-url-linkit ajavat skriptin avaamatta Covea.

- Ilman ikkunaa toimivat ilmoitukset, kalenteri, muistutukset, yhteystiedot, tiedostot, avainnippu, iCloud, `web.evaluate`, laitteessa toimiva malli ja widgetit.
- Näyttöä käyttävät tai muuten näkyvissä olevaa Covea vaativat toiminnot antavat virheen `needs-foreground`. Näitä ovat `ui.*`, valitsimet, kamera, jakoarkki, leikepöydän lukeminen, nykyinen sijainti, tuntopalaute ja `shortcuts.run`.
- Käyttöoikeuksia pyydetään vain Coven ollessa auki. Aja skripti kerran Covessa ja vastaa lupapyyntöihin ennen automatisointia.
- Taustalla toimivilla apeilla on vähemmän muistia. Järjestelmä saattaa keskeyttää raskaan skriptin (esimerkiksi jos se käsittelee suuria NumPy-taulukoita tai Pandas-tauluja). Käytä silloin toimintoa **Suorita komento Covessa**.

Voit tarkistaa tilanteen etukäteen. `cove.app.capabilities.get()["methods"]["ui.alert"]` antaa ikkunattomassa ajossa tuloksen `{"available": false, "reason": "needs-foreground"}`.

## Aja pikakomento skriptistä

`shortcuts.run` avaa Pikakomennot-apin, ajaa pikakomennon sen tarkan nimen perusteella, palaa Coveen ja palauttaa tuloksen tekstinä. Coven on oltava auki näytöllä.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Metodi palauttaa arvon `None` (`null`), jos pikakomento ei antanut tulosta tai jos pysäytit sen. Jos Pikakomennot ei palaa Coveen, saat virheen `timeout`, kun `timeout`-parametrin määräämä aika on kulunut (oletuksena 300 sekuntia). `shortcuts.open(name="Log Water")` vain näyttää pikakomennon.

## Käynnistä skripti linkillä

Mikä tahansa appi, verkkosivu tai pikakomento (Avaa URL-osoitteet) voi käynnistää Coven kansiossa olevan skriptin.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` on absoluuttinen tai Coven kansioon suhteutettu polku. Tuettuja ovat Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby ja komentotulkkiskriptit.
- Jokainen `arg` välitetään omana argumenttinaan (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` lisää tekstiä, jonka skripti löytää kohdasta `cove.context["input"]`.
- Cove avautuu ja ajaa skriptin uudessa päätteessä. Ensimmäisellä kerralla Cove tarjoaa vaihtoehdot Suorita, Salli aina ja Peruuta. Mikä tahansa verkkosivu voi avata tällaisen linkin, joten salli tällä tavalla vain luotettavien skriptien ajo.

Jos haluat ajaa skriptin avaamatta päätettä ja saada sen tuloksen, käytä x-callback-url-muotoa.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Kun skripti päättyy tilakoodiin 0, Cove avaa osoitteen `x-success` ja välittää tulosteen parametrissa `result=<what it printed>`. Muussa tapauksessa se avaa osoitteen `x-error` ja välittää parametrit `errorMessage` ja `errorCode`.

## Mistä ajo käynnistyi

`cove.context` (Python) ja `context` (Node) kertovat skriptille, miten se käynnistettiin. Arvo on `{}`, kun ajat sen itse tai Pikakomennot-toiminnolla (käytä silloin metodia `shortcuts.getInput()`).

| `source` | Käynnistäjä | Muut kontekstin tiedot |
| --- | --- | --- |
| `link` | `cove://run`-linkki | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run`-linkki | `url`, `input` |
| `notification` | `run`-parametrilla lähetetyn ilmoituksen napautus | `notification` antaa arvon `{id, action}` (`open` tai painikkeen tunniste) |
| `widget` | widgetin painike tai päivitysskripti | `widget` (widgetin tunniste), `action` (`button` tai `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

Konteksti on JSON-muodossa ympäristömuuttujassa `COVE_CONTEXT`, joten myös komentotulkkiskriptit ja muilla kielillä kirjoitetut ohjelmat voivat lukea sen.

## Mahdolliset ongelmat

- Jos toiminto ei palauta mitään, skripti ei tulostanut mitään eikä kutsunut metodia `setOutput`. Katso Coven viimeisimmistä ajoista, mitä tapahtui. Ajot näkyvät myös widgetissä.
- `needs-foreground` – skripti käytti metodia, joka vaatii Coven näkyviin näytölle. Katso yllä oleva luettelo.
- `permission-denied` – lupaa ei myönnetty. Ota se käyttöön kohdassa Asetukset › Apit › Cove.
- Jos linkki ei tee mitään, `script`-polkua ei löydy Coven kansiosta tai napautit Peruuta.

## Seuraavaksi

- Coven esimerkkien `cove-sdk`-kansiossa on valmiita skriptejä. `shortcuts_io.sh` näyttää komentotulkin komennon syötteen ja tuloksen. `run_from_link.py` näyttää, miten `cove://run`-linkki ja Spotlight-kohde käynnistävät skriptin ja mitä `cove.context` kertoo.
- [Päivän tapahtumat yhdessä aamuilmoituksessa](morning-agenda.md) ajetaan automaatiolla joka aamu.
- [Tallenna verkkosivu Markdownina](save-web-page.md) toimii pikakomennolla Safarin jakovalikosta.
- [Käsitteet](../concepts.md) käsittelee tarkemmin käyttöoikeuksia, tausta-ajoa ja virheitä.

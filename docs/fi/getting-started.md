# Aloitus

Ensimmäinen Cove SDK -skriptisi valmistuu muutamassa minuutissa: se lähettää ilmoituksen ja tervehtii ääneen. Tarvitset vain Coven, et mitään muuta: `cove`-moduuli (se osa Covea, jonka kanssa skriptisi keskustelevat) on valmiiksi sisäänrakennettuna, joten mitään ei tarvitse asentaa.

## Python

Luo tiedosto nimeltä `hello.py` mihin tahansa kansioon, joka sinulla on auki Covessa:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Paina ▶ (Suorita) editorin oikeassa yläkulmassa tai kirjoita `python3 hello.py` Coven päätteeseen. Ensimmäisellä kerralla iOS kysyy, saako Cove lähettää ilmoituksia: napauta Salli. Sen jälkeen ilmoitus tulee näkyviin, ja laitteesi sanoo "Hello from Cove".

Pythonissa jokainen kutsu odottaa valmistumistaan ja palauttaa tuloksen. Nimissä käytetään alaviivoja, ja jokainen parametri (kutsulle annettava arvo) on nimetty: `title="..."`.

### Cove Python ja Linux Python

Cove sisältää kaksi Python-ympäristöä, ja `cove`-moduuli toimii molemmissa:

- **Cove Python (`python3`, `pip`, ▶ Run -painike, muistikirjat ja Pikakomennot)**: Python 3.14, joka toimii natiivisti sovelluksen sisällä. Se käynnistyy millisekunneissa, toimii offline-tilassa valmiiksi asennetuilla kirjastoilla NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` ja `apple_fm_sdk`, ja antaa sinun asentaa puhtaita Python-paketteja komennolla `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` tai `COVE_PYTHON_DISABLE=1`)**: täysi Linux Python Coven pääteympäristössä. Käytä sitä, kun paketti vaatii natiivia C/Rust-kääntämistä tai Linuxin järjestelmäkirjastoja, tai kun käsittelet tiedostoja Coven kansioiden ulkopuolella.

## JavaScript ja TypeScript

Luo tiedosto nimeltä `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Paina ▶ (Suorita) tai kirjoita `node hello.mjs` päätteeseen. Nodessa jokainen kutsu palauttaa Promise-olion: JavaScriptin tavan sanoa "vastaus tulee hetken kuluttua". Kirjoita `await` kutsun eteen odottaaksesi sitä. Parametrit annetaan yhtenä oliona, `{ title: '...' }`. Tiedostopääte `.mjs` antaa sinun käyttää `await`-avainsanaa tiedoston ylätasolla. Käytä `.js`-tiedostossa muotoa `const { notify } = require('cove')` `async`-funktion sisällä. Haluatko käyttää TypeScriptiä? Anna tiedostolle nimeksi `hello.ts`: Cove suorittaa sen sellaisenaan, ja editori tuntee jokaisen metodin tyypit.

## Pääte

Mikä tahansa ohjelma Coven päätteessä voi käyttää SDK:ta komennolla `cove call`, joten se toimii myös Bashista, PHP:stä, Rubysta ja Linux-ohjelmista:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` ottaa metodin koko nimen ja sen parametrit JSON-muodossa (tekstinä kirjoitettua dataa, kuten `{"text":"Hi"}`) ja tulostaa tuloksen JSON-muodossa. Kun tulosta ei ole (`null`, esimerkiksi Kumoamisen jälkeen), se ei tulosta mitään. `cove methods` listaa kaikki metodit ja tiedon siitä, voiko niitä käyttää juuri nyt.

## Kysymyksen esittäminen

Valintaikkunat toimivat samalla tavalla. Tämä skripti kysyy nimeäsi ja tervehtii sinua:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

Kun napautat Kumoa, kutsu palauttaa `None` Pythonissa ja `null` Nodessa. Se ei ole virhe.

## Kun jokin menee pieleen

Epäonnistunut kutsu nostaa virheen, jossa on syyn kertova koodi:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

Yleisimmät koodit: `permission-denied` (kielsit luvan; muuta se kohdassa Asetukset › Apit › Cove) ja `needs-foreground` (metodi näyttää jotain näytöllä, joten Coven on oltava auki). Kaikki koodit selkokielellä ja toimintaohjeineen: [Kun jokin menee pieleen](troubleshooting.md).

## Valmiit esimerkit

Coven mukana tulee lyhyitä esimerkkiskriptejä SDK:n jokaiselle osa-alueelle. Valitse Covessa **File › Open Examples** (tai pidä Coven kuvaketta painettuna ja valitse **Examples & Courses**), avaa `cove-sdk`-kansio, avaa tiedosto ja paina ▶. [Esimerkit](examples.md) listaa ne kaikki sekä kertoo, mitä kukin niistä tekee ja mitä lupia se saattaa kysyä.

- `hello_device.py`: yllä olevat skriptit yhdessä tiedostossa: laitetiedot, tunnettava napautus, lause ääneen.
- `dialogs.py`: tekstikentät, listat, päivämäärät, hälytykset ja bannerit.
- `notifications.py`: ilmoitus painikkeilla, joka suorittaa skriptin uudelleen napautettaessa.
- `device_status.sh`: sama bashilla, käyttäen komentoja `cove call` ja `jq`.

Jokainen esimerkki käsittelee ominaisuuden, jota laitteessa ei ole (esimerkiksi simulaattorissa ei ole kameraa), lyhyellä viestillä, joten voit suorittaa ne kaikki.

## Seuraavat askeleet

- Tee kotinäytön widgetti: [Vesi-widgetti](guides/water-widget.md).
- Hae päivän tapahtumat joka aamu: [Aamun ohjelma](guides/morning-agenda.md).
- Suorita skripti Pikakomennoista tai Siristä: [Pikakomennot](guides/shortcuts.md).
- Keskustele Applen laitteessa toimivan mallin kanssa Applen omalla Python-paketilla, samalla koodilla kuin Macilla: [Applen Python-paketti (apple_fm_sdk)](apple-foundation-models.md).
- Anna tekoälyavustajan kirjoittaa skriptit puolestasi: suorita **Cove SDK: Add Instructions for AI to This Project** komentovalikosta tai katso [Käyttö tekoälyavustajien kanssa](ai-assistants.md).
- Avaa nämä dokumentit Covesta: suorita **Cove SDK: Open Documentation** komentovalikosta tai Help-valikosta. Se avaa ne verkkosivustolla omalla kielelläsi tai Coveen sisäänrakennetun englanninkielisen kopion, kun olet offline-tilassa.
- Katso kaikki metodit: [Viite](reference/index.md).

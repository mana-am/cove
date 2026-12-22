# Käsitteet

Tällä sivulla kerrotaan, miten Cove SDK toimii: miten kutsu kulkee, mikä voi mennä pieleen, mitä lupia tarvitaan, mikä toimii taustalla ja minne tiedostot menevät. Lue tämä kerran; oppaat ja viiteopas rakentuvat tämän päälle.

## Miten kutsu toimii

Jokaisella metodilla on yksi koko nimi, kuten `pim.calendar.getEvents`. Cove pitää yllä yhtä taulukkoa näistä metodeista. Python, Node ja pääte käyttävät kaikki samaa taulukkoa, joten sama metodi käyttäytyy samalla tavalla kaikkialla.

- **Python** (Cove Python: `python3` Coven päätteessä, Suorita-painike, muistikirjat, Pikakomennot-toiminnot): `import cove`. Kutsu odottaa valmistumistaan ja palauttaa tuloksen. Nimissä käytetään alaviivoja (`cove.pim.calendar.get_events`) ja jokainen parametri nimetään (`start_date="2026-12-15"`). Kun kutsu odottaa, muut Python-säikeet jatkavat suoritustaan.
- **Node** (Cove Node: `node` Coven päätteessä ja Suorita-painikkeessa): `import { pim } from 'cove'` tai `const { pim } = require('cove')`. Kutsu palauttaa Promisen. Nimissä käytetään camelCase-muotoa ja parametrit annetaan yhtenä objektina (`{ startDate: '2026-12-15' }`).
- **Pääte**: `cove call <method> '<json>'` tulostaa tuloksen JSON-muodossa valmiina `jq`:lle; kun tulos on null (Peruuta, mitään ei löytynyt), se ei tulosta mitään, joten `[ -z "$answer" ]` kertoo tilanteen. Se toimii mistä tahansa kielestä ja mistä tahansa Linux-ohjelmasta. Paluukoodi on 0 kun kutsu onnistui, 1 kun se epäonnistui, 2 kun metodin nimi tai parametrit ovat väärin, ja 130 Ctrl+C:n jälkeen. Kaksi lyhyttä komentoa: `cove notify "Title" "Text"` ja `cove methods`.

Parametrit ja tulokset ovat JSON-muodossa, joka on yksinkertainen tapa esittää dataa tekstinä: tekstiä, lukuja, true ja false, listoja ja objekteja. Päivämäärät ovat ISO 8601 -tekstiä, kuten `2026-12-15` tai `2026-12-15T09:30` (paikallinen aika ilman aikavyöhykettä).

Käytetyimmillä metodeilla on lyhyet nimet Pythonissa ja Nodessa: `cove.notify`, `cove.speak`, `cove.copy` ja `cove.paste`.

`cove`-moduuli tulee Coven mukana ja vastaa aina sovelluksen versiota. Älä asenna `cove`-nimistä pakettia `pip install`- tai `npm install`-komennolla; Coven oma moduuli löytyy joka tapauksessa ensin. Jos Covesi on uudempi kuin moduulissa oleva metodi, kutsu sitä nimellä: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` Pythonissa, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` Nodessa.

Moduuli toimii vain Coven sisällä iPhonessa ja iPadissa (`python3`, `python3-linux` ja Coven `node`). Tietokoneella tai Linuxin `node-linux`-ympäristössä se nostaa virheen `needs-app`. Muut Linux-ohjelmat voivat käyttää `cove call` -komentoa.

<a id="errors"></a>

## Virheet

Epäonnistunut kutsu nostaa `cove.CoveError`-virheen Pythonissa ja `CoveError`-virheen Nodessa. Päätteessä `cove call` tulostaa `cove: <code>: <message>`. Virheessä on `code`, viesti ja `retryable`, joka kertoo, voiko myöhemmin uudelleen yrittäminen onnistua.

| Koodi | Mitä tapahtui | Uudelleen yritettävissä |
| --- | --- | --- |
| `permission-denied` | Käyttäjä ei sallinut sitä (järjestelmälupa tai päätteen käyttöoikeus). | ei |
| `needs-foreground` | Se vaatii Coven olevan auki näytöllä, eikä Cove ole (widget-painike, taustalla ajettu Pikakomennot-toiminto). | kyllä |
| `capability-unavailable` | Tämä laite tai järjestelmä ei pysty siihen: ei kameraa, vanhempi iOS, Apple Intelligence pois päältä, ei verkkoa. | ei |
| `invalid-input` | Parametri puuttuu, sen tyyppi on väärä tai arvo ei ole sallittu. | ei |
| `busy` | Jokin muu käyttää sitä juuri nyt. | kyllä |
| `timeout` | Se kesti kauemmin kuin metodi sallii. Cove pysäytti sen. | kyllä |
| `cancelled` | Ohjelma pysäytti sen: Ctrl+C tai ohjelma päättyi ensin. | ei |
| `unknown-method` | Tällaista metodia ei ole tässä Covessa. Päivitä Cove tai tarkista nimi. | ei |
| `native-error` | iOS ilmoitti virheestä. Viesti kertoo, mikä se oli. | ei |
| `needs-app` | Moduulia ajetaan Coven ulkopuolella. | ei |

Mitä kullekin virheelle voi tehdä, selkokielellä: [Kun jokin menee pieleen](troubleshooting.md).

Käyttäjän tekemä peruutus ei ole virhe. Kun joku napauttaa Peruuta valintaikkunassa tai sulkee valitsimen tai jakonäkymän, kutsu palauttaa Pythonissa `None` ja Nodessa `null`. Tarkista tämä aina.

```python
import cove

try:
    photo = cove.media.photo_picker.pick_single()
    if photo is None:
        print("No photo chosen.")
except cove.CoveError as error:
    if error.code == "needs-foreground":
        print("Open Cove and run this again.")
    else:
        raise
```

## Peruuttaminen Ctrl+C:llä

Paina Ctrl+C päätteessä kutsun odottaessa, niin myös kutsu peruuntuu: avoin valintaikkuna sulkeutuu, puhe pysähtyy ja verkkosivun lataus keskeytyy. Pythonissa saat tavallisen `KeyboardInterrupt`-poikkeuksen. `cove call` päättyy koodiin 130. Kun Node-ohjelma päättyy, sen keskeneräiset kutsut peruutetaan.

Jokaisella metodilla on myös aikaraja. Kun se täyttyy, Cove peruuttaa kutsun ja se epäonnistuu koodilla `timeout`. Valintaikkunat ja valitsimet odottavat enintään kymmenen minuuttia; useimmat muut kutsut 30 sekuntia. Viiteoppaassa on lueteltu kunkin metodin aikaraja.

## Luvat

Henkilökohtaisia tietoja lukevat tai laitteistoa käyttävät metodit tarvitsevat järjestelmäluvan ensimmäisellä kerralla: Kalenterit, Muistutukset, Yhteystiedot, Sijainti, Kuvat, Kamera, Mikrofoni, Puheentunnistus, Ilmoitukset, Liike ja kuntoilu, Bluetooth, Terveys ja Hälytykset. Viiteoppaassa kerrotaan, minkä luvan kukin metodi tarvitsee.

- Ensimmäinen kutsu näyttää järjestelmän lupapyynnön. Tee ensimmäinen kutsu Coven ollessa auki näytöllä, esimerkiksi ajamalla skripti kerran editorista.
- Jos käyttäjä kieltää luvan, kutsut epäonnistuvat koodilla `permission-denied`. Käyttäjä voi muuttaa tätä kohdassa Asetukset › Apit › Cove.
- Joillakin osa-alueilla on pelkästään lupaa kysyvä metodi, kuten `pim.calendar.requestAccess`. Et tarvitse sitä: mikä tahansa kutsu kysyy lupaa tarvittaessa.

Covessa olevat skriptit ovat omiasi, joten Cove ei kysy lupaa uudelleen jokaista skriptiä varten. iOS päättää luvan kerralla koko Covelle.

### Päätteen kertaluonteinen hyväksyntä

Mikä tahansa Linux-ohjelma voi pyöriä Coven päätteessä, mukaan lukien itse asentamasi paketit. Siksi ensimmäisellä kerralla, kun pääteohjelma (`cove call` tai sitä kutsuva ohjelma) lukee tietynlaista henkilökohtaista tietoa, kuten kalenteriasi tai sijaintiasi, Cove kysyy: ”Sallitaanko pääteohjelmien käyttää kalenteria?”. Vastauksesi tallennetaan kyseiselle tietotyypille.

- Coven Python- ja Node-ohjelmat (`python3`, `node`, Suorita-painike) eivät tarvitse tätä; vain muut pääteohjelmat tarvitsevat.
- Näet vastauksesi komennolla `cove call app.terminalAccess.list`. Voit unohtaa ne komennolla `cove call app.terminalAccess.reset`, jolloin sinulta kysytään uudelleen.
- Jos vastasit ei, kutsu epäonnistuu koodilla `permission-denied`. Kysymys vaatii Coven näytölle; ilman sitä kutsu epäonnistuu koodilla `needs-foreground`.

<a id="foreground-and-background"></a>

## Etu- ja tausta-ajo

Jotkin metodit näyttävät jotain näytöllä: valintaikkunoita, listoja, valitsimia, jakonäkymän, kameran, tiedostojen esikatseluja. Jotkin tarvitsevat Coven näytölle muista syistä, kuten nykyisen sijainnin hakemiseen. Ne toimivat vain silloin, kun Cove on auki näytöllä.

Skriptejä voidaan ajaa myös ilman ikkunaa: Pikakomennot-toiminnosta, joka ei avaa Covea, Koti-valikon widgetin painikkeesta tai widgetin päivitysskriptistä. Näissä tapauksissa kyseiset metodit epäonnistuvat koodilla `needs-foreground`. Kaikki muu toimii: ilmoitukset, kalenteri (kun lupa on annettu), leikepöydälle kirjoittaminen, Avainnippu, tiedostot, näkymättömissä olevat verkkosivut ja widgetit.

Tarkista ennen kutsua. `app.capabilities.get` palauttaa jokaiselle metodille tiedon siitä, voiko sitä käyttää tässä ja nyt, ja jos ei, niin miksi:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Syy on `device` (tässä laitteessa ei ole sitä), `os` (vaatii uudemman iOS:n), `needs-foreground` (Cove ei ole näytöllä) tai `entry` (tämä ajotapa ei voi käyttää sitä). Päätteessä `cove methods` näyttää saman listan.

<a id="files-and-paths"></a>

## Tiedostot ja polut

SDK:n sinulle luomat tiedostot menevät kansioon `~/Cove SDK/<kind>`: Coven SDK-kansioon päätteen kotikansiossa (`~`), joka Linuxissa on aina olemassa riippumatta siitä, mikä kansio editorissa on auki. Se on sovelluksen sisällä, joten Tiedostot-appi ei näytä sitä: säilyttääksesi tiedoston siirrä se Coven kansioon tai projektiin, tai anna käyttäjän tallentaa se metodilla `data.fileExport.save`. Esimerkiksi:

- `Photos`: valitsemasi kuvat tai uusimmat kuvat kirjastostasi.
- `Camera`: ottamasi kuvat ja videot.
- `Scans`: skannatut asiakirjasivut.
- `Imports`: järjestelmän tiedostovalitsimella valitsemasi tiedostot.
- `Clipboard`: leikepöydältä tuodut kuvat.
- `Recordings`: äänittämäsi ääni.

Myös verkkosivujen kuvakaappaukset (`web.screenshot`) saavat sinne oman kansionsa. Metodit palauttavat kunkin tiedoston koko polun. Sama polku toimii Cove Pythonissa, Cove Nodessa ja päätteessä riippumatta siitä, mikä kansio sinulla on auki. Siirrä tai poista nämä tiedostot, kun et enää tarvitse niitä.

Kun annat metodille tiedostopolun:

- Täydet polut ovat turvallisimpia: `os.path.abspath("notes.txt")` Pythonissa, `path.resolve('notes.txt')` Nodessa.
- Parametrit, joiden tyyppi on viiteoppaassa `path`, tulkitsevat suhteellisen polun suhteessa ohjelman nykyiseen kansioon (`cove call` -komennolla päätteen nykyiseen kansioon).
- Muut tiedostoparametrit lukevat suhteellisen polun suhteessa Coven kansioon (Documents), kuten `Scripts/water.py`. Widget-painikkeen, ilmoituksen tai `cove://run`-linkin nimeämät skriptit toimivat samalla tavalla.
- Päätteestä käsin tiedoston on oltava kansiossa, jonka Cove on avannut (kuten Coven omassa kansiossa tai avaamassasi projektissa), eikä pelkästään Linuxin sisällä (kuten `/tmp`). Myös kotikansio `~` toimii, ja siellä edellä mainitut tiedostot sijaitsevat.

## Mistä ajo käynnistyi

Skriptisi voivat käynnistyä editorin ulkopuolelta: linkistä, Koti-valikon widgetin painikkeesta, napautetusta ilmoituksesta tai Pikakomennoista. Skripti saa selville, miten se käynnistyi, kohteesta `cove.context` (Python) tai `context` (Node). Se luetaan ympäristömuuttujasta `COVE_CONTEXT`, joten myös muilla kielillä kirjoitetut ohjelmat voivat lukea sen. Kun ajat skriptin käsin, se on tyhjä.

| `source` | Käynnistäjä | Muut kentät |
| --- | --- | --- |
| `link` | `cove://run?script=...`-linkki | `url`, `input` |
| `x-callback-url` | toisen sovelluksen `cove://x-callback-url/run?script=...`-linkki | `url`, `input` |
| `notification` | `run`-toiminnolla lähetetyn ilmoituksen napauttaminen | `notification`: `{ id, action }` |
| `widget` | widgetin painike tai sen päivitysskripti | `widget`, `action` (`button` tai `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Linkit:

- `cove://run?script=Scripts/report.py&arg=today` ajaa skriptin uudessa päätteessä, jotta näet sen tulosteen. Toista `arg`-parametria saadaksesi lisää argumentteja; ne saapuvat muodossa `sys.argv[1:]` tai `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` ajaa sen ilman ikkunaa ja avaa `x-success`-osoitteen parametrilla `result=<output>` (`x-error` parametrilla `errorMessage=`, kun se epäonnistuu). x-callback-url-protokollaa tukevat sovellukset voivat käyttää sitä.
- Ensimmäisellä kerralla, kun linkki nimeää skriptin, Cove kysyy, ajetaanko se. ”Salli aina” muistaa kyseisen skriptin.

Pikakomennoissa Coven toiminnot Suorita komentotulkkikomento, Suorita Python-koodi ja Suorita Python-skripti käynnistävät skriptisi avaamatta Covea. Skripti lukee pikakomennon syötteen metodilla `shortcuts.getInput` ja asettaa toiminnon tuloksen metodilla `shortcuts.setOutput`. Katso [Pikakomennot-opas](guides/shortcuts.md).

## Toimivuuden tarkistaminen

- `cove methods` päätteessä listaa jokaisen metodin ja kertoo, voiko sitä käyttää nyt.
- `app.capabilities.get` antaa saman tiedon skriptissä sekä SDK-version ja järjestelmäversion.
- Jokaisen metodin viiteopaskohdassa kerrotaan, missä se toimii, minkä luvan se tarvitsee, sen aikaraja sekä Cove-versio, jossa se lisättiin.

Coven parissa työskenteleville: SDK:lla on itsetesti Coven lähdekoodin kansiossa `sdk/tests`. Se ajaa simulaattorissa jokaisen mahdollisen metodin Pythonissa, Nodessa ja päätteessä ja listaa tarkistukset, jotka vain ihminen voi tehdä.

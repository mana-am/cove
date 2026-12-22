# Cove SDK

Laita iPhone tai iPad töihin muutamalla koodirivillä: muistutus joka aamu, painikkeellinen widget tai teksti valokuvasta. Cove SDK on sisäänrakennettuna Covessa. Mitään ei tarvitse asentaa, se toimii ilman verkkoyhteyttä ja on samanlainen Pythonissa, Nodessa ja päätteessä.

## Mitä voit tehdä

Jokainen näistä on lyhyt resepti, jossa on valmis kopioitava skripti.

- **[Painikkeellinen widget](guides/water-widget.md)**: Laske vesilasit suoraan Koti-valikosta avaamatta Covea.
- **[Päiväsi yhdessä ilmoituksessa](guides/morning-agenda.md)**: Päivän kalenteritapahtumat joka aamu.
- **[Teksti valokuvasta](guides/photo-ocr.md)**: Valitse kuva ja kopioi siinä oleva teksti.
- **[Tiivistä kopioimasi teksti](guides/summarize-clipboard.md)**: Applen laitteessa toimiva tekoäly, ilmainen ja yksityinen.
- **[Tallenna verkkosivu](guides/save-web-page.md)**: Tallenna mikä tahansa artikkeli siistinä Markdownina.
- **[Safari ja Jako-valikko](guides/safari-and-share.md)**: Suorita käyttäjäskriptejä Safarissa ja lähetä sivuja, tekstiä tai kuvia Coveen.
- **[Suorita Pikakomennoista tai Sirillä](guides/shortcuts.md)**: Välitä syöte ja ota tulos vastaan.
- **[Missä olen ja millainen sää on](guides/location-weather.md)**: Osoitteesi, sääennuste ja lähimmät kahvilat.
- **[Valmiit esimerkit](examples.md)**: Jo valmiina laitteellasi. Avaa yksi ja paina Suorita.

## Ensimmäinen skriptisi

Tämä vie alle minuutin. Avaa Cove, luo uusi tiedosto nimeltä `hello.py` (tai `hello.mjs` Nodelle) ja liitä tämä:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
```

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
```

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
```

Paina ▶ (Suorita) editorin oikeassa yläkulmassa. Ensimmäisellä kerralla iOS kysyy, saako Cove lähettää ilmoituksia: napauta Salli. Näyttöön tulee ilmoitus, ja laitteesi sanoo hei.

Siinä kaikki, mitä SDK-kutsu on: nimi, kuten `notify`, ja muutama arvo, kuten otsikko. [Aloitusopas](getting-started.md) vie askeleen pidemmälle kysymyksen ja vastauksen avulla.

## Mitä sillä voi tehdä

- Ilmoitukset, Koti-valikon widgetit, Live-toiminnot ja Spotlight-haku.
- Kalenterit, muistutukset ja yhteystiedot, sijaintisi, kartat, herätykset ja ajastimet, sää ja Terveys.
- Kuvat ja kamera, tekstin ja QR-koodien lukeminen, puhe ja kuuntelu, äänen toisto ja tallennus.
- Leikepöytä, Avainnippu salasanoille ja avaimille, tiedostovalitsin ja iCloud Drive.
- Hälytykset, listat, päivämäärävalitsimet, tiedostojen esikatselut ja verkkosivut näytöllä.
- Pikakomennot ja Siri, linkit jotka suorittavat skriptejäsi, sekä Applen laitteessa toimiva tekoäly ja kääntäminen.

Kaikki toimii laitteellasi. Covella ei ole välissä palvelinta: kalenterisi, kuvasi ja sijaintisi eivät koskaan poistu iPhonestasi tai iPadistasi, ellei oma skriptisi lähetä niitä jonnekin.

## Keskeiset käsitteet

- **Metodi**: yksi asia, jonka SDK osaa tehdä, kuten `pim.calendar.getEvents` (lue kalenteritapahtumat). Viimeistä pistettä edeltävä osa on sen ryhmä: `pim` henkilökohtaisille tiedoille, `media` kuville ja äänelle ja niin edelleen.
- **Parametri**: arvo, jonka annat metodille, kuten ilmoituksen `title`.
- **Lupa**: iOS kysyy sinulta kerran, ennen kuin Cove voi käyttää kalenteriasi, kuviasi, sijaintiasi ja muita yksityisiä tietoja. Voit muuttaa vastaustasi myöhemmin kohdassa Asetukset › Apit › Cove.
- **JSON**: yksinkertainen tapa kirjoittaa dataa tekstinä, kuten `{"title": "Hi"}`. Pääte käyttää sitä parametreihin ja tuloksiin.
- **Promise ja await**: Nodessa kutsu palauttaa Promisen, mikä tarkoittaa, että "vastaus tulee hieman myöhemmin". Kirjoita `await` kutsun eteen odottaaksesi sitä.

## Minne seuraavaksi

- [Aloitusopas](getting-started.md): ensimmäiset skriptisi Pythonilla, Nodella ja päätteessä vaihe vaiheelta.
- [Esimerkit](examples.md): valmiit skriptit, mitä kukin tekee ja miten ne avataan.
- [Kun jokin menee pieleen](troubleshooting.md): jokainen virhe selkokielellä ja mitä tehdä.
- [Käyttö tekoälyavustajien kanssa](ai-assistants.md): anna ChatGPT:n, Clauden, Codexin tai Cursorin kirjoittaa Cove-skriptejä puolestasi.
- [Peruskäsitteet](concepts.md): miten kutsut, luvat, tausta-ajo ja tiedostot toimivat.
- [Siirtyminen Scriptablesta](from-scriptable.md): jokainen Scriptable-rajapinta ja mitä käyttää Covessa sen sijaan.
- [Siirtyminen Pythonistasta](from-pythonista.md): Pythonistan moduulit Covessa, mikä toimii ja mikä ei.
- [Applen Python-paketti (apple_fm_sdk)](apple-foundation-models.md): Applen virallinen paketti sen laitteessa toimivalle mallille, sisäänrakennettuna Covessa: keskustelut, suoratoisto ja työkalut samalla koodilla kuin Macissa.
- [Viiteopas](reference/index.md): jokainen metodi Python-, Node- ja päätekäyttöineen sekä esimerkkeineen.

Voit avata nämä ohjeet Covesta suorittamalla **Cove SDK: Open Documentation** Ohje-valikosta tai komentovalikosta (hakukelpoinen lista kaikista Coven komennoista; ⇧⌘P näppäimistöllä). Se avaa ne tällä verkkosivustolla omalla kielelläsi. Englanninkielinen versio on sisäänrakennettuna Covessa offline-käyttöä varten.

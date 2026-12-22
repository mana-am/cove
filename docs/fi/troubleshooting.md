# Kun jokin menee pieleen

Etsi näkemäsi ilmoitus alta. Jokaisessa kohdassa kerrotaan selkokielellä, mitä se tarkoittaa ja mitä asialle voi tehdä.

## Virheet yhdellä silmäyksellä

Kun kutsu ei onnistu, skriptisi pysähtyy virheeseen, jolla on lyhyt koodi. Python ja Node näyttävät virheen `CoveError`, ja pääte tulostaa `cove: <code>: <message>`.

| Koodi | Mitä se tarkoittaa | Mitä tehdä |
| --- | --- | --- |
| `permission-denied` | Sinä (tai skriptin käyttäjä) kielsit käyttöoikeuden. | Ota se käyttöön kohdassa Asetukset › Apit › Cove. [Lisätietoja](#permission-denied) |
| `needs-foreground` | Metodi näyttää jotakin näytöllä, mutta Cove ei ole auki. | Avaa Cove ja suorita se siellä. [Lisätietoja](#needs-foreground) |
| `capability-unavailable` | Tämä laite tai iOS-versio ei pysty tekemään sitä. | Tarkista komennolla `cove methods`. [Lisätietoja](#capability-unavailable) |
| `timeout` | Toiminto kesti liian kauan, joten Cove pysäytti sen. | Yritä uudelleen tai anna sille enemmän aikaa. [Lisätietoja](#timeout) |
| `invalid-input` | Antamasi arvo puuttuu, on kirjoitettu väärin tai on väärää tyyppiä. | Vertaa metodin sivuun viiteoppaassa. [Lisätietoja](#invalid-input) |
| `busy` | Jokin muu käyttää sitä juuri nyt. | Odota hetki ja yritä uudelleen. |
| `cancelled` | Ohjelma pysäytti kutsun: Ctrl+C tai ohjelma päättyi ensin. | Käytä Nodessa `await`-avainsanaa joka kutsussa. |
| `unknown-method` | Tässä Covessa ei ole kyseistä metodia. | Tarkista kirjoitusasu tai päivitä Cove. |
| `native-error` | iOS ilmoitti ongelmasta. | Lue viesti: se kertoo, mitä iOS sanoi. |
| `needs-app` | Skripti suoritetaan Coven ulkopuolella. | Suorita se Covessa. [Lisätietoja](#needs-app) |

Kumoa-painikkeen napauttaminen valintaikkunassa tai valitsimessa ei ole virhe. Kutsu palauttaa Pythonissa arvon `None` ja Nodessa arvon `null`, joten tarkista se koodissasi.

<a id="permission-denied"></a>

## `permission-denied`: kielsit käyttöoikeuden

iOS kysyy luvan kerran, ennen kuin Cove saa käyttää yksityisiä tietoja: kalentereita, muistutuksia, yhteystietoja, kuvia, sijaintia, kameraa, mikrofonia ja niin edelleen. Jos napautit Älä salli, jokainen myöhempi kutsu epäonnistuu virheellä `permission-denied`, eikä iOS kysy uudelleen.

Korjaa tämä avaamalla Asetukset-appi, siirtymällä kohtaan **Apit › Cove** ja ottamalla käyttöoikeus käyttöön. Suorita sitten skripti uudelleen.

> Käyttöoikeutta kysytään vain, kun Cove on auki näytöllä. Suorita uusi skripti kerran Covessa ja vastaa kysymyksiin, ennen kuin käynnistät sen widgetistä tai pikakomennosta.

<a id="terminal-approval"></a>

## Pääte kysyy "Allow terminal programs to use …?"

Coven päätteessä voi suorittaa mitä tahansa Linux-ohjelmaa, myös itse asentamiasi ohjelmia. Siksi ensimmäisellä kerralla, kun pääteohjelma lukee tietynlaisia yksityisiä tietoja `cove call` -komennolla, kuten kalenteriasi, Cove kysyy sinulta luvan kerran. Vastauksesi tallennetaan kyseiselle tietotyypille.

- Coven Python- ja Node-skriptit (`python3`, `node`, Suorita-painike) eivät kysy lupaa. Vain muut pääteohjelmat kysyvät.
- Näet vastauksesi komennolla `cove call app.terminalAccess.list`.
- Jos muutat mielesi: `cove call app.terminalAccess.reset` unohtaa kaikki vastaukset, jolloin sinulta kysytään seuraavalla kerralla uudelleen. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` unohtaa vain yhden.

Jos vastasit ei, kutsu epäonnistuu virheellä `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove ei ole näytöllä

Jotkin metodit näyttävät jotakin: ilmoituksia, listoja, valitsimia, kameran tai jakonäkymän. Jotkin tarvitsevat Coven näytölle muista syistä, kuten nykyisen sijaintisi hakemiseen tai leikepöydän lukemiseen. Ne toimivat vain, kun Cove on auki.

Widgetin painikkeesta, widgetin päivitysskriptistä tai sellaisesta Pikakomennot-toiminnosta käynnistetyt skriptit, jotka eivät avaa Covea, suoritetaan ilman ikkunaa. Niissä nämä metodit epäonnistuvat virheellä `needs-foreground`.

- Suorita skripti sen sijaan Covessa ▶-painikkeella tai päätteessä.
- Käytä Pikakomennoissa toimintoa **Run Command in Cove**: se avaa Coven ensin.
- Tai tarkista tilanne ensin ja tee jotakin huomaamattomampaa, kuten lähetä ilmoitus. `app.capabilities.get` kertoo, mikä toimii juuri nyt. Katso [Etuala ja tausta](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: tämä laite ei pysty siihen

Metodi on olemassa, mutta tämä laite tai iOS-versio ei pysty suorittamaan sitä. Yleisiä syitä:

- Laitteesta puuttuu laitteisto: iPad ei pysty lukemaan NFC-tunnisteita tai toistamaan haptisia kuvioita, eikä simulaattorissa ole kameraa.
- iOS on liian vanha: laitteen oma tekoäly (`ai.local`), kääntäminen (`ai.translate`) ja hälytykset (`pim.alarm`) vaativat iOS 26:n tai uudemman.
- Asetus on pois päältä: laitteen oma tekoäly vaatii, että Apple Intelligence on otettu käyttöön Asetuksissa.
- Internet-yhteyttä ei ole: sää ja kartat tarvitsevat sen.

Kirjoita päätteeseen `cove methods` nähdäksesi kaikki metodit ja sen, toimivatko ne tällä laitteella juuri nyt. Skriptissä `app.capabilities.get` antaa saman listan syineen. [Esimerkit](examples.md) ohittavat puuttuvan ominaisuuden lyhyellä viestillä, joten voit kopioida tavan niistä.

<a id="timeout"></a>

## `timeout`: toiminto kesti liian kauan

Jokaisella metodilla on aikaraja, jotta skripti ei jää odottamaan ikuisesti. Valintaikkunat ja valitsimet odottavat sinua enintään kymmenen minuuttia; useimmat muut kutsut 30 sekuntia. Jokaisen metodin sivu viiteoppaassa kertoo sen aikarajan.

- Yritä uudelleen: hidas verkko tai kiireinen laite on usein syynä.
- Verkkosivut (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` ja iCloud-lataukset hyväksyvät `timeout`-parametrin: anna niille lisää sekunteja.

<a id="invalid-input"></a>

## `invalid-input`: arvo on väärä

Parametri puuttuu, on kirjoitettu väärin tai on väärää tyyppiä (tekstiä siellä, missä pitäisi olla numero). Tarkista nämä ensin:

- Nimet: Python käyttää alaviivoja (`start_date`), Node käyttää camelCase-muotoa yhdessä objektissa (`{ startDate }`), ja pääte käyttää samoja nimiä kuin Node JSON-muodossa.
- Päivämäärät ovat tekstiä, kuten `2026-12-15` tai `2026-12-15T09:30`.
- Laita päätteessä JSON yksinkertaisiin lainausmerkkeihin: `cove call ui.toast '{"text":"Hi"}'`.

Virheilmoitus nimeää parametrin. Jokaisen metodin sivu [viiteoppaassa](reference/index.md) luettelee sen parametrit.

## Ilmoitukset eivät näy

- Ilmoitukset saattavat olla pois päältä Covelta. Tarkista Asetukset › Apit › Cove › Ilmoitukset tai suorita `cove call extension.notification.getStatus`.
- Keskity-tila, kuten Älä häiritse tai Uni, voi piilottaa ne.
- Ilmoitus, jossa on `delay` tai `date`, tulee myöhemmin. `extension.notification.getPending` listaa vielä odottavat ilmoitukset.
- Uudelleen lähettäminen samalla `id`-arvolla korvaa aiemman ilmoituksen uuden lisäämisen sijaan.

<a id="files"></a>

## Missä tiedostoni ovat?

SDK:n sinulle luomat tiedostot, kuten valitsemasi kuvat, skannaukset, äänitykset ja verkkosivujen kuvakaappaukset, tallennetaan kansioon nimeltä `Cove SDK` päätteen kotikansiossa: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` ja niin edelleen. Metodit palauttavat kunkin tiedoston koko polun, ja kyseinen polku toimii Pythonissa, Nodessa ja päätteessä.

Tiedostot-appi ei näytä tätä kansiota. Jos haluat säilyttää tiedoston, siirrä se Coven kansioon tai projektiin, tai anna käyttäjän tallentaa se metodilla `data.fileExport.save`. Poista tiedostot, joita et enää tarvitse.

Kun annat metodille tiedostopolun, koko polku on turvallisin. Suhteelliset polut selitetään kohdassa [Tiedostot ja polut](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, tai "No module named cove"

`cove`-moduuli toimii vain Coven sisällä iPhonessa ja iPadissa.

- Tietokoneella se ei voi toimia: laitetta, jolle puhua, ei ole. Kirjoita skripti tietokoneella ja suorita se sitten Covessa.
- Älä suorita komentoa `pip install cove` tai `npm install cove`. Ne ovat muiden tekemiä samannimisiä paketteja. Coven oma moduuli on jo valmiina.
- Coven päätteessä Linuxin `node-linux` ei sisällä sitä (`python3-linux` sisältää). Käytä Coven omaa komentoa `python3` tai `node`, tai `cove call` -komentoa mistä tahansa muusta Linux-ohjelmasta.

## Vieläkö jumissa?

- Suorita `cove methods` ja `cove call app.capabilities.get` ja katso, mitä ne sanovat metodista.
- Kokeile vastaavaa [esimerkkiä](examples.md). Jos se toimii, vertaa sitä omaan skriptiisi.
- Kysy meiltä: [Tuki](https://coveide.app/support/).

# Siirtyminen Pythonistasta

Covessa on moduulit, joilla on samat nimet ja funktiot kuin Pythonistassa: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` ja `keychain`. Monet Pythonista-skriptit toimivat Covessa sellaisenaan.

Nämä moduulit on rakennettu Cove SDK:n (`import cove`) päälle, joten ne toimivat kaikkialla, missä `import cove` toimii. Kun Pythonista pystyy johonkin, mihin Cove ei pysty, funktio nostaa `NotImplementedError`-poikkeuksen ja kertoo, mitä käyttää sen sijaan. Se ei koskaan teeskentele toimivansa.

## Ota käyttöön

Aja tämä kerran Coven päätteessä:

```sh
python3 -m cove.pythonista
```

Siitä lähtien jokainen Python-skripti voi käyttää komentoja `import console`, `import dialogs` ja niin edelleen. Kopioi Pythonista-skripti Coven kansioon ja aja se.

Komento lisää pienen `cove_pythonista.pth`-tiedoston Pythonin pakettikansioon. Virtuaaliympäristössä aja se ympäristön sisällä. Voit poistaa moduulit käytöstä ajamalla `python3 -m cove.pythonista --remove`.

Yksittäisessä skriptissä kaksi riviä tiedoston alussa tekee saman:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Tärkeimmät erot

- **Oikea Python.** Coven Python on CPython, jossa on pip ja pääte. Skriptisi voi käyttää mitä tahansa pakettia Pythonistan moduulien rinnalla.
- **Ei `ui`- eikä Pythonistan `scene`-moduulia.** Pythonistan `ui`-moduulia ja sen `scene`-rajapintaa ei ole Covessa. Käytä valintaikkunoihin moduuleja `dialogs` ja `console` tai näytä oma verkkosivu funktiolla [ui.showWebPage](reference/ui.md#ui.showWebPage). Moduulien `ui` tai `scene` tuominen nostaa `ImportError`-poikkeuksen lyhyen vinkin kera.
- **Kumoa toimii kuten Pythonistassa.** Hälytyksen Kumoa-painike (`console.alert`, `input_alert` ...) nostaa `KeyboardInterrupt`-poikkeuksen. Peruttu valintaikkuna (`list_dialog`, `form_dialog`, `date_dialog` ...) palauttaa arvon `None`.
- **Kuvat ovat PIL-kuvia.** Kuvan palauttavat funktiot antavat PIL-kuvan, kuten Pythonistassa, aina kun Pillow on saatavilla (Cove Python sisältää Pillow'n valmiiksi; ympäristössä ilman Pillow'ta ne antavat tiedoston tavut).
- **Yksi ääni kerrallaan.** Covessa on yksi soitin. Uusi ääni korvaa parhaillaan soivan.
- **Omat moduulisi tulevat ensin.** Python etsii Pythonistan nimiä viimeisenä, kaiken muun jälkeen. Jos asennat pipillä samannimisen paketin (esimerkiksi `keyboard` tai `sound`) tai pidät skriptisi vieressä tiedostoa kuten `sound.py`, Python käyttää omaasi.

## Kaikki moduulit

| Pythonista | Toimii Covessa | Ei toimi |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` indeksillä, joka on suurempi kuin 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` eivät tee mitään | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` sekä `console`-moduulin hälytykset | lomakekenttien `tint_color` ja `icon` (ohitetaan) |
| `notification` | `schedule` viiveellä, päivämäärätriggerillä, toistoilla (tunneittain, päivittäin, viikoittain, kuukausittain), linkillä, painikkeilla ja yhdellä kuvalla; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | sijaintitriggerit, tekstikentälliset painikkeet, eri linkki per painike, omat äänet (oletusääni soi) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | muut albumit, kuvien muokkaus, kätkeminen, suosikiksi merkitseminen tai poistaminen, `get_ui_image`, metatiedot. `get_assets` ja albumit sisältävät 100 uusinta kuvaa |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` ja `stop_updates` hyväksytään | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` ja `stop_updates` hyväksytään | jokainen lukema kestää noin kymmenesosasekunnin |
| `sound` | `play_effect` äänitiedostolla, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` kestolla | Pythonistan sisäänrakennetut äänet (`'arcade:Coin_1'`), `pitch` ja `pan` (ohitetaan), äänityksen pysäyttäminen kesken, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; nimet, organisaatio, työ, puhelinnumerot, sähköpostit, verkko-osoitteet ja syntymäpäivät | muistiinpanot, kuvat, osoitteiden muuttaminen (niitä voi lukea), foneettiset nimet, etu- ja jälkiliitteet, liittyvät nimet, sosiaalisen median profiilit, ryhmien luominen tai muuttaminen |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` ja `save()`, `delete_reminder`, yksi `Alarm` päivämäärällä | listojen luominen, nimeäminen uudelleen tai poistaminen, sijaintihälytykset, useampi kuin yksi hälytys |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` avaa Safarin | Pythonistan sisäänrakennettu selain |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | niiden tuominen kertoo, mitä käyttää sen sijaan |

## Hälytykset ja valintaikkunat

Tämä Pythonista-skripti toimii Covessa sellaisenaan:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Kumoa-painikkeen napauttaminen `input_alert`-ikkunassa nostaa `KeyboardInterrupt`-poikkeuksen ja pysäyttää skriptin. `list_dialog`-ikkunan sulkeminen palauttaa arvon `None`.

Sama Cove SDK:lla, jossa Kumoa ei koskaan pysäytä skriptiä:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` ja `edit_list_dialog` näyttävät pienen verkkosivun arkissa. Sen Valmis-painike palauttaa arvot, ja arkin sulkeminen palauttaa arvon `None`.

## Kuvat ja kamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` ja `photos.pick_image()` käyttävät järjestelmän kuvavalitsinta, joka ei vaadi lupaa. `get_assets()` ja `get_screenshots_album()` pyytävät ensimmäisellä kerralla pääsyä kuvakirjastoon. Niiden kohteet ovat kopioita kansiossa `~/Cove SDK/Photos`, joten voit lukea niitä, mutta et muokata tai poistaa niitä kirjastosta.

Kirjaston uusimmat kuvat ovat usein HEIC-muodossa, eikä Pillow pysty avaamaan HEIC-tiedostoja. `Asset.get_image()` kertoo tämän tällöin. Funktioilla `pick_image()`, `pick_asset()` ja `capture_image()` saadut kuvat ovat JPEG-muodossa.

## Ääni ja puhe

```python
import sound
import speech
import time

speech.say("Recording for five seconds", "en-US")
while speech.is_speaking():
    time.sleep(0.1)
recorder = sound.Recorder("memo.m4a")
recorder.record(5)
recorder.wait()
print(speech.recognize("memo.m4a")[0][0])
sound.Player("memo.m4a").play()
```

`Recorder.record()` vaatii Covessa keston sekunteina, ja äänitys kestää sen verran: `stop()` ennen loppua nostaa `NotImplementedError`-poikkeuksen. `recorder.wait()` on Coven lisäys: se odottaa, kunnes tiedosto on tallennettu.

`play_effect()` soittaa äänitiedoston, kuten skriptisi viereen laittamasi `.wav`-, `.mp3`- tai `.m4a`-tiedoston. Pythonistan sisäänrakennettuja ääniä ei ole Covessa.

## Ilmoitukset

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Linkistä kuten `pythonista3://Scripts/log.py?action=run&args=morning` tulee ilmoitus, joka ajaa tiedoston `Scripts/log.py` Covessa, kun sitä napautetaan. Polku katsotaan Coven kansiosta. Mikä tahansa muu linkki avautuu sellaisenaan.

## Avainnippu, yhteystiedot ja muistutukset

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

`keychain`-moduuli säilyttää salasanansa samassa paikassa kuin ne, jotka skriptisi tallentavat funktiolla [data.keychain.set](reference/data.md#data.keychain.set). `contacts` ja `reminders` pyytävät pääsyä ensimmäisellä kerralla, kuten Pythonistassa. Covessa yhteystietojen tunnisteet ovat tekstiä, eivät numeroita.

## Henkilökohtaiset tiedot päätteestä

Ensimmäisellä kerralla, kun päätteessä oleva ohjelma lukee leikepöytää, avainnippua tai muita henkilökohtaisia tietoja, Cove kysyy kerran, saavatko pääteohjelmat tehdä niin (katso [Käsitteet](concepts.md)).

## Siirtyminen Cove SDK:hon

Pythonistan moduulit ovat nopea tapa tuoda vanhoja skriptejä. Uusille skripteille `cove`-moduuli pystyy enempään: kalenterit, widgetit, Live-toiminnot, Pikakomennot, laitteella toimiva malli, sää, kartat, Terveys, NFC ja paljon muuta. Aloita oppaasta [Aloitus](getting-started.md) tai etsi mikä tahansa metodi [referenssistä](reference/index.md).

# Oorskakel vanaf Pythonista

Cove het modules met die name en funksies van Pythonista s'n: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` en `keychain`. Baie Pythonista-skripte loop onveranderd in Cove.

Hierdie modules is op die Cove SDK (`import cove`) gebou, so hulle werk oral waar `import cove` werk. Wanneer Pythonista iets kan doen wat Cove nie kan nie, gooi die funksie `NotImplementedError` en sê wat om eerder te gebruik. Dit maak nooit of dit werk nie.

## Skakel hulle aan

Voer dit een keer in Cove se terminaal uit:

```sh
python3 -m cove.pythonista
```

Van toe af kan elke Python-skrip `import console`, `import dialogs` en die res gebruik. Kopieer 'n Pythonista-skrip na Cove se vouer en voer dit uit.

Die opdrag voeg 'n klein lêer, `cove_pythonista.pth`, by jou Python se pakkette-vouer. In 'n virtuele omgewing, voer dit binne die omgewing uit. Om die modules weer af te skakel, voer `python3 -m cove.pythonista --remove` uit.

Vir 'n enkele skrip doen twee reëls heel bo dieselfde:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Die belangrikste verskille

- **Regte Python.** Cove se Python is CPython met pip en 'n terminaal. Jou skrip kan enige pakket langs Pythonista se modules gebruik.
- **Geen `ui` en geen Pythonista `scene` nie.** Pythonista se `ui`-module en sy `scene`-API is nie in Cove nie. Gebruik `dialogs` en `console` vir dialoë, of wys jou eie webblad met [ui.showWebPage](reference/ui.md#ui.showWebPage). Die invoer van `ui` of `scene` gooi `ImportError` met 'n kort wenk.
- **Kanselleer werk soos in Pythonista.** 'n Waarskuwing se Kanselleer-knoppie (`console.alert`, `input_alert` ...) gooi `KeyboardInterrupt`. 'n Gekanselleerde dialoog (`list_dialog`, `form_dialog`, `date_dialog` ...) gee `None` terug.
- **Beelde is PIL-beelde.** Funksies wat 'n prent teruggee, gee 'n PIL-beeld, soos in Pythonista, wanneer Pillow beskikbaar is (Cove Python sluit Pillow uit die boks in; in 'n omgewing sonder Pillow gee hulle die lêer se grepe).
- **Een klank op 'n slag.** Cove het een speler. 'n Nuwe klank vervang die een wat speel.
- **Jou eie modules kom eerste.** Python soek laaste na Pythonista se name, ná alles anders. As jy 'n pakket met pip installeer wat dieselfde naam het (byvoorbeeld `keyboard` of `sound`), of 'n lêer soos `sound.py` langs jou skrip hou, gebruik Python joune.

## Elke module

| Pythonista | Werk in Cove | Werk nie |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` met 'n indeks bo 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` doen niks | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, en die waarskuwings van `console` | die `tint_color` en `icon` van vormvelde (geïgnoreer) |
| `notification` | `schedule` met 'n vertraging, 'n datumsneller, herhalings (uurliks, daagliks, weekliks, maandeliks), 'n skakel, knoppies en een prent; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | liggingsnellers, knoppies met 'n teksveld, 'n ander skakel per knoppie, pasgemaakte klanke (die verstekklank speel) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | ander albums, redigering, versteek, gunsteling maak of skrap van foto's, `get_ui_image`, metadata. `get_assets` en die albums hou die nuutste 100 foto's |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` en `stop_updates` word aanvaar | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` en `stop_updates` word aanvaar | elke lesing neem omtrent 'n tiende van 'n sekonde |
| `sound` | `play_effect` met 'n klanklêer, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` met 'n lengte | Pythonista se ingeboude klanke (`'arcade:Coin_1'`), `pitch` en `pan` (geïgnoreer), vroeë stop van 'n opname, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; name, organisasie, werk, fone, e-posse, webadresse en verjaarsdae | notas, prente, verandering van adresse (hulle kan gelees word), fonetiese name, voorvoegsels en agtervoegsels, verwante name, sosiale profiele, maak of verander van groepe |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` met `save()`, `delete_reminder`, een `Alarm` met 'n datum | maak, hernoem of skrap van lyste, liggingsalarms, meer as een alarm |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` maak Safari oop | Pythonista se ingeboude blaaier |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | om hulle in te voer sê wat om eerder te gebruik |

## Waarskuwings en dialoë

Hierdie Pythonista-skrip loop onveranderd in Cove:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Deur op Kanselleer in `input_alert` te tik, word `KeyboardInterrupt` gegooi en die skrip gestop. Deur `list_dialog` toe te maak, word `None` teruggegee.

Dieselfde met die Cove SDK, waar Kanselleer nooit die skrip stop nie:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` en `edit_list_dialog` wys 'n klein webblad in 'n vel. Sy Klaar-knoppie gee die waardes terug, en om die vel toe te maak gee `None` terug.

## Foto's en die kamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` en `photos.pick_image()` gebruik die stelsel se fotokieser, wat geen toestemming nodig het nie. `get_assets()` en `get_screenshots_album()` vra die eerste keer vir toegang tot die fotobiblioteek. Hul bates is kopieë in `~/Cove SDK/Photos`, so jy kan hulle lees, maar nie in die biblioteek redigeer of skrap nie.

Die nuutste foto's in die biblioteek is dikwels HEIC, en Pillow kan nie HEIC oopmaak nie. `Asset.get_image()` sê dan so. Prente van `pick_image()`, `pick_asset()` en `capture_image()` is JPEG.

## Klank en spraak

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

`Recorder.record()` benodig 'n lengte in sekondes in Cove, en die opname loop so lank: `stop()` voor die einde gooi `NotImplementedError`. `recorder.wait()` is 'n Cove-byvoeging: dit wag totdat die lêer gestoor is.

`play_effect()` speel 'n klanklêer, soos 'n `.wav`, `.mp3` of `.m4a` wat jy langs jou skrip sit. Pythonista se ingeboude klanke is nie in Cove nie.

## Kennisgewings

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

'n Skakel soos `pythonista3://Scripts/log.py?action=run&args=morning` word 'n kennisgewing wat `Scripts/log.py` in Cove laat loop wanneer daarop getik word. Die pad word geneem vanaf Cove se vouer. Enige ander skakel maak oop soos dit is.

## Sleutelketting, kontakte en herinneringe

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Die keychain-module hou sy wagwoorde langs dié wat jou skripte met [data.keychain.set](reference/data.md#data.keychain.set) stoor. `contacts` en `reminders` vra die eerste keer vir toegang, soos in Pythonista. In Cove is kontak-ID's teks, nie syfers nie.

## Persoonlike data vanaf die terminaal

Die eerste keer wat 'n program in die terminaal die knipbord, die Sleutelketting of ander persoonlike data lees, vra Cove jou een keer of terminaalprogramme dit mag doen (sien [Konsepte](concepts.md)).

## Beweeg aan na die Cove SDK

Pythonista se modules is 'n vinnige manier om ou skripte oor te bring. Vir nuwe skripte kan die `cove`-module meer doen: kalenders, legstukke, Regstreekse Aktiwiteite, Kortpaaie, die op-toestel-model, weer, kaarte, Gesondheid, NFC en meer. Begin met [Aan die gang](getting-started.md), of vind enige metode in die [verwysing](reference/index.md).

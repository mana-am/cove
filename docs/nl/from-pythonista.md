# Overstappen vanaf Pythonista

Cove heeft modules met dezelfde namen en functies als Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` en `keychain`. Veel Pythonista-scripts werken zonder aanpassingen in Cove.

Deze modules zijn gebouwd op de Cove SDK (`import cove`), dus ze werken overal waar `import cove` werkt. Als Pythonista iets kan wat Cove niet ondersteunt, geeft de functie een `NotImplementedError` met een tip voor wat je wel kunt gebruiken. Hij doet nooit alsof iets werkt.

## Inschakelen

Voer dit eenmalig uit in de terminal van Cove:

```sh
python3 -m cove.pythonista
```

Vanaf dat moment kan elk Python-script `import console`, `import dialogs` en de rest gebruiken. Kopieer een Pythonista-script naar de map van Cove en voer het uit.

Dit commando voegt een klein bestand, `cove_pythonista.pth`, toe aan de packages-map van je Python-installatie. Gebruik je een virtuele omgeving, voer het commando dan daarbinnen uit. Wil je de modules weer uitschakelen? Voer dan `python3 -m cove.pythonista --remove` uit.

Voor één los script doen deze twee regels bovenaan hetzelfde:

```python
import cove.pythonista
cove.pythonista.activate()
```

## De belangrijkste verschillen

- **Echte Python.** De Python in Cove is CPython met pip en een terminal. Je script kan elk package gebruiken naast de modules van Pythonista.
- **Geen `ui` en geen Pythonista `scene`.** De `ui`-module en `scene`-API van Pythonista zitten niet in Cove. Gebruik `dialogs` en `console` voor dialoogvensters, of toon je eigen webpagina met [ui.showWebPage](reference/ui.md#ui.showWebPage). Het importeren van `ui` of `scene` geeft een `ImportError` met een korte tip.
- **Annuleren werkt zoals in Pythonista.** De knop Cancel in een melding (`console.alert`, `input_alert` ...) geeft een `KeyboardInterrupt`. Een geannuleerd dialoogvenster (`list_dialog`, `form_dialog`, `date_dialog` ...) geeft `None` terug.
- **Afbeeldingen zijn PIL-afbeeldingen.** Functies die een afbeelding teruggeven leveren een PIL-afbeelding, net als in Pythonista, zolang Pillow beschikbaar is (Cove Python bevat standaard Pillow; in een omgeving zonder Pillow geven ze de bytes van het bestand).
- **Eén geluid tegelijk.** Cove heeft één speler. Een nieuw geluid vervangt het geluid dat op dat moment speelt.
- **Je eigen modules gaan voor.** Python zoekt als laatste naar de namen van Pythonista, na al het andere. Als je met pip een package installeert met dezelfde naam (bijvoorbeeld `keyboard` of `sound`), of een bestand zoals `sound.py` naast je script zet, gebruikt Python die van jou.

## Alle modules

| Pythonista | Werkt in Cove | Werkt niet |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` met een index hoger dan 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` doen niets | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, en de meldingen uit `console` | `tint_color` en `icon` van formuliervelden (worden genegeerd) |
| `notification` | `schedule` met een vertraging, datumtrigger, herhalingen (elk uur, dagelijks, wekelijks, maandelijks), een link, knoppen en één afbeelding; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | locatietriggers, knoppen met een tekstveld, een aparte link per knop, aangepaste geluiden (het standaardgeluid wordt afgespeeld) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | andere albums, foto's bewerken, verbergen, favoriet maken of verwijderen, `get_ui_image`, metadata. `get_assets` en de albums bevatten de nieuwste 100 foto's |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` en `stop_updates` worden geaccepteerd | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` en `stop_updates` worden geaccepteerd | elke meting duurt ongeveer een tiende van een seconde |
| `sound` | `play_effect` met een geluidsbestand, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` met een duur | ingebouwde geluiden van Pythonista (`'arcade:Coin_1'`), `pitch` en `pan` (worden genegeerd), een opname voortijdig stoppen, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; namen, organisatie, functie, telefoonnummers, e-mailadressen, webadressen en verjaardagen | notities, foto's, adressen wijzigen (ze kunnen wel gelezen worden), fonetische namen, voor- en achtervoegsels, gerelateerde namen, sociale profielen, groepen aanmaken of wijzigen |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` met `save()`, `delete_reminder`, één `Alarm` met een datum | lijsten aanmaken, hernoemen of verwijderen, locatie-alarmen, meer dan één alarm |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` opent Safari | de ingebouwde browser van Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | bij importeren wordt gemeld wat je in plaats daarvan kunt gebruiken |

## Meldingen en dialoogvensters

Dit Pythonista-script werkt ongewijzigd in Cove:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Tikken op Cancel in `input_alert` geeft een `KeyboardInterrupt` en stopt het script. Het sluiten van `list_dialog` geeft `None` terug.

Hetzelfde met de Cove SDK, waarbij annuleren nooit het script stopt:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` en `edit_list_dialog` tonen een kleine webpagina in een paneel. De knop Gereed geeft de waarden terug, en het sluiten van het paneel geeft `None` terug.

## Foto's en de camera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` en `photos.pick_image()` gebruiken de systeemfotokiezer, waarvoor geen toestemming nodig is. `get_assets()` en `get_screenshots_album()` vragen de eerste keer om toegang tot de fotobibliotheek. De assets zijn kopieën in `~/Cove SDK/Photos`, dus je kunt ze lezen, maar niet bewerken of verwijderen in de bibliotheek.

De nieuwste foto's in de bibliotheek zijn vaak HEIC, en Pillow kan geen HEIC openen. `Asset.get_image()` meldt dit dan. Foto's van `pick_image()`, `pick_asset()` en `capture_image()` zijn JPEG.

## Geluid en spraak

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

`Recorder.record()` heeft in Cove een duur in seconden nodig, en de opname loopt zo lang door: `stop()` aanroepen voor het einde geeft een `NotImplementedError`. `recorder.wait()` is een toevoeging van Cove: het wacht tot het bestand is opgeslagen.

`play_effect()` speelt een geluidsbestand af, zoals een `.wav`, `.mp3` of `.m4a` die je naast je script zet. De ingebouwde geluiden van Pythonista zitten niet in Cove.

## Meldingen

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Een link zoals `pythonista3://Scripts/log.py?action=run&args=morning` wordt een melding die `Scripts/log.py` in Cove uitvoert als je erop tikt. Het pad wordt genomen vanaf de map van Cove. Elke andere link opent zoals hij is.

## Sleutelhanger, contacten en herinneringen

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

De module `keychain` bewaart zijn wachtwoorden naast de wachtwoorden die je scripts opslaan met [data.keychain.set](reference/data.md#data.keychain.set). `contacts` en `reminders` vragen de eerste keer om toegang, net als in Pythonista. In Cove zijn contact-ID's tekst, geen getallen.

## Persoonlijke gegevens vanuit de terminal

De eerste keer dat een programma in de terminal het klembord, de sleutelhanger of andere persoonlijke gegevens leest, vraagt Cove je eenmalig of terminalprogramma's dat mogen doen (zie [Concepten](concepts.md)).

## Verder met de Cove SDK

De modules van Pythonista zijn een snelle manier om oude scripts over te zetten. Voor nieuwe scripts kan de `cove`-module meer: agenda's, widgets, Live activiteiten, Opdrachten, het on-device model, weer, kaarten, Gezondheid, NFC en meer. Begin bij [Aan de slag](getting-started.md), of zoek elke methode op in de [referentie](reference/index.md).

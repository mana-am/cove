# Dod o Pythonista

Mae gan Cove fodiwlau sydd ag enwau a swyddogaethau rhai Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` a `keychain`. Mae llawer o sgriptiau Pythonista yn rhedeg yn Cove heb eu newid.

Mae'r modiwlau hyn wedi'u hadeiladu ar y Cove SDK (`import cove`), felly maen nhw'n gweithio lle bynnag mae `import cove` yn gweithio. Pan all Pythonista wneud rhywbeth na all Cove ei wneud, mae'r swyddogaeth yn codi `NotImplementedError` ac yn dweud beth i'w ddefnyddio yn ei lle. Dydy hi byth yn esgus gweithio.

## Eu troi ymlaen

Rhedwch hyn unwaith yn nherfynell Cove:

```sh
python3 -m cove.pythonista
```

O hynny ymlaen, gall pob sgript Python wneud `import console`, `import dialogs` a'r gweddill. Copïwch sgript Pythonista i ffolder Cove a'i rhedeg.

Mae'r gorchymyn yn ychwanegu ffeil fach, `cove_pythonista.pth`, at ffolder pecynnau eich Python. Mewn amgylchedd rhithwir, rhedwch ef y tu mewn i'r amgylchedd. I droi'r modiwlau i ffwrdd eto, rhedwch `python3 -m cove.pythonista --remove`.

Ar gyfer un sgript, mae dwy linell ar y brig yn gwneud yr un peth:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Y prif wahaniaethau

- **Python go iawn.** CPython gyda pip a therfynell yw Python Cove. Gall eich sgript ddefnyddio unrhyw becyn ochr yn ochr â modiwlau Pythonista.
- **Dim `ui` a dim `scene` Pythonista.** Nid yw modiwl `ui` Pythonista na'i API `scene` yn Cove. Defnyddiwch `dialogs` a `console` ar gyfer deialogau, neu dangoswch eich tudalen we eich hun gyda [ui.showWebPage](reference/ui.md#ui.showWebPage). Mae mewnforio `ui` neu `scene` yn codi `ImportError` gydag awgrym byr.
- **Mae Canslo yn gweithio fel yn Pythonista.** Mae botwm Canslo rhybudd (`console.alert`, `input_alert` ...) yn codi `KeyboardInterrupt`. Mae deialog wedi'i chanslo (`list_dialog`, `form_dialog`, `date_dialog` ...) yn dychwelyd `None`.
- **Delweddau PIL yw delweddau.** Mae swyddogaethau sy'n dychwelyd llun yn rhoi delwedd PIL, fel yn Pythonista, pryd bynnag y bo Pillow ar gael (mae Cove Python yn cynnwys Pillow yn barod; mewn amgylchedd heb Pillow maen nhw'n rhoi beitiau'r ffeil).
- **Un sain ar y tro.** Mae gan Cove un chwaraewr. Mae sain newydd yn disodli'r un sy'n chwarae.
- **Eich modiwlau eich hun sy'n dod gyntaf.** Mae Python yn chwilio am enwau Pythonista yn olaf, ar ôl popeth arall. Os gosodwch becyn gyda pip sydd â'r un enw (er enghraifft `keyboard` neu `sound`), neu os cadwch ffeil fel `sound.py` wrth ymyl eich sgript, mae Python yn defnyddio'ch un chi.

## Pob modiwl

| Pythonista | Yn gweithio yn Cove | Ddim yn gweithio |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` gyda mynegai uwchben 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; nid yw `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` yn gwneud dim | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, a'r rhybuddion o `console` | `tint_color` ac `icon` meysydd ffurflen (yn cael eu hanwybyddu) |
| `notification` | `schedule` gydag oedi, sbardun dyddiad, ailadroddiadau (bob awr, dyddiol, wythnosol, misol), dolen, botymau ac un llun; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | sbardunau lleoliad, botymau gyda maes testun, dolen wahanol fesul botwm, synau personol (mae'r sain ddiofyn yn chwarae) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | albymau eraill, golygu, cuddio, ffefrynnu neu ddileu lluniau, `get_ui_image`, metadata. Mae `get_assets` a'r albymau yn dal y 100 llun diweddaraf |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; mae `start_updates` a `stop_updates` yn cael eu derbyn | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; mae `start_updates` a `stop_updates` yn cael eu derbyn | mae pob darlleniad yn cymryd tua degfed rhan o eiliad |
| `sound` | `play_effect` gyda ffeil sain, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` gyda hyd | synau adeiledig Pythonista (`'arcade:Coin_1'`), `pitch` a `pan` (yn cael eu hanwybyddu), atal recordiad yn gynnar, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; enwau, sefydliad, swydd, ffonau, e-byst, cyfeiriadau gwe a phen-blwyddi | nodiadau, lluniau, newid cyfeiriadau (gellir eu darllen), enwau ffonetig, rhagddodiaid ac ôl-ddodiaid, enwau cysylltiedig, proffiliau cymdeithasol, creu neu newid grwpiau |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` gyda `save()`, `delete_reminder`, un `Alarm` gyda dyddiad | creu, ailenwi neu ddileu rhestrau, larymau lleoliad, mwy nag un larwm |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | mae `webbrowser.open(url)` yn agor Safari | porwr adeiledig Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | mae eu mewnforio yn dweud beth i'w ddefnyddio yn eu lle |

## Rhybuddion a deialogau

Mae'r sgript Pythonista hwn yn rhedeg yn Cove heb ei newid:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Mae tapio Canslo yn `input_alert` yn codi `KeyboardInterrupt` ac yn atal y sgript. Mae cau `list_dialog` yn dychwelyd `None`.

Yr un peth gyda'r Cove SDK, lle nad yw Canslo byth yn atal y sgript:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

Mae `form_dialog`, `text_dialog` ac `edit_list_dialog` yn dangos tudalen we fach mewn dalen. Mae ei botwm Gorffen yn dychwelyd y gwerthoedd, ac mae cau'r ddalen yn dychwelyd `None`.

## Lluniau a'r camera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

Mae `photos.pick_asset()` a `photos.pick_image()` yn defnyddio dewiswr lluniau'r system, nad oes angen caniatâd arno. Mae `get_assets()` a `get_screenshots_album()` yn gofyn am fynediad i'r llyfrgell luniau y tro cyntaf. Copïau yn `~/Cove SDK/Photos` yw eu hasedau, felly gallwch eu darllen, ond nid eu golygu na'u dileu yn y llyfrgell.

Mae'r lluniau diweddaraf yn y llyfrgell yn aml yn HEIC, ac ni all Pillow agor HEIC. Mae `Asset.get_image()` yn dweud hynny wedyn. JPEG yw lluniau o `pick_image()`, `pick_asset()` a `capture_image()`.

## Sain a lleferydd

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

Mae angen hyd mewn eiliadau ar `Recorder.record()` yn Cove, ac mae'r recordiad yn rhedeg am yr amser hwnnw: mae `stop()` cyn y diwedd yn codi `NotImplementedError`. Mae `recorder.wait()` yn ychwanegiad gan Cove: mae'n aros nes bod y ffeil wedi'i chadw.

Mae `play_effect()` yn chwarae ffeil sain, fel `.wav`, `.mp3` neu `.m4a` rydych chi'n ei rhoi wrth ymyl eich sgript. Nid yw synau adeiledig Pythonista yn Cove.

## Hysbysiadau

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Mae dolen fel `pythonista3://Scripts/log.py?action=run&args=morning` yn troi'n hysbysiad sy'n rhedeg `Scripts/log.py` yn Cove pan gaiff ei dapio. Cymerir y llwybr o ffolder Cove. Mae unrhyw ddolen arall yn agor fel y mae.

## Keychain, cysylltiadau ac atgofion

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Mae'r modiwl keychain yn cadw ei gyfrineiriau wrth ymyl y rhai mae eich sgriptiau yn eu cadw gyda [data.keychain.set](reference/data.md#data.keychain.set). Mae `contacts` a `reminders` yn gofyn am fynediad y tro cyntaf, fel yn Pythonista. Yn Cove, testun yw IDau cysylltiadau, nid rhifau.

## Data personol o'r derfynell

Y tro cyntaf i raglen yn y derfynell ddarllen y clipfwrdd, y keychain neu ddata personol arall, mae Cove yn gofyn i chi unwaith a gaiff rhaglenni'r derfynell wneud hynny (gweler [Cysyniadau](concepts.md)).

## Symud ymlaen i'r Cove SDK

Mae modiwlau Pythonista yn ffordd gyflym o ddod â hen sgriptiau drosodd. Ar gyfer sgriptiau newydd, gall y modiwl `cove` wneud mwy: calendrau, teclynnau, Gweithgareddau Byw, Llwybrau Byr, y model ar y ddyfais, tywydd, mapiau, Iechyd, NFC a mwy. Dechreuwch gyda [Dechrau arni](getting-started.md), neu dewch o hyd i unrhyw ddull yn y [cyfeirnod](reference/index.md).

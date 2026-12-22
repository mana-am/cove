# Pythonistast tulek

Cove'is on moodulid Pythonista nimede ja funktsioonidega: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` ja `keychain`. Paljud Pythonista skriptid töötavad Cove'is muutmata kujul.

Need moodulid on ehitatud Cove SDK-le (`import cove`), nii et need töötavad kõikjal, kus töötab `import cove`. Kui Pythonista oskab midagi, mida Cove ei oska, tõstab funktsioon erindi `NotImplementedError` ja ütleb, mida selle asemel kasutada. See ei teeskle kunagi, et töötab.

## Lülita need sisse

Käivita see üks kord Cove'i terminalis:

```sh
python3 -m cove.pythonista
```

Edaspidi saab iga Pythoni skript teha `import console`, `import dialogs` ja nii edasi. Kopeeri Pythonista skript Cove'i kausta ja käivita see.

Käsk lisab sinu Pythoni pakettide kausta väikese faili `cove_pythonista.pth`. Virtuaalkeskkonnas käivita see keskkonna sees. Moodulite uuesti väljalülitamiseks käivita `python3 -m cove.pythonista --remove`.

Ühe skripti jaoks teevad sama töö kaks rida faili alguses:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Peamised erinevused

- **Päris Python.** Cove'i Python on CPython koos pipi ja terminaliga. Sinu skript saab Pythonista moodulite kõrval kasutada mis tahes paketti.
- **Pole `ui` ega Pythonista `scene` moodulit.** Pythonista `ui` moodulit ja selle `scene` API-t Cove'is ei ole. Kasuta dialoogide jaoks mooduleid `dialogs` ja `console` või kuva oma veebileht funktsiooniga [ui.showWebPage](reference/ui.md#ui.showWebPage). Mooduli `ui` või `scene` importimine tõstab erindi `ImportError` koos lühikese vihjega.
- **Tühistamine töötab nagu Pythonistas.** Teateakna nupp Tühista (`console.alert`, `input_alert` ...) tõstab erindi `KeyboardInterrupt`. Tühistatud dialoog (`list_dialog`, `form_dialog`, `date_dialog` ...) tagastab `None`.
- **Pildid on PIL-pildid.** Pilti tagastavad funktsioonid annavad PIL-pildi nagu Pythonistas alati, kui Pillow on saadaval (Cove Python sisaldab Pillow'd vaikimisi; keskkonnas ilma Pillow'ta annavad need faili baidid).
- **Üks heli korraga.** Cove'il on üks mängija. Uus heli asendab parajasti mängiva heli.
- **Sinu enda moodulid on eespool.** Python otsib Pythonista nimesid viimasena, pärast kõike muud. Kui paigaldad pipiga sama nimega paketi (näiteks `keyboard` või `sound`) või hoiad oma skripti kõrval faili nagu `sound.py`, kasutab Python sinu oma.

## Iga moodul

| Pythonista | Töötab Cove'is | Ei tööta |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` indeksiga üle 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` ei tee midagi | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` ja `console` teateaknad | vormiväljade `tint_color` ja `icon` (eiratakse) |
| `notification` | `schedule` viivitusega, kuupäevapäästikuga, kordustega (iga tund, iga päev, iga nädal, iga kuu), lingiga, nuppudega ja ühe pildiga; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | asukohapäästikud, tekstiväljaga nupud, erinev link nupu kohta, kohandatud helid (mängib vaikeheli) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | muud albumid, fotode muutmine, peitmine, lemmikuks märkimine või kustutamine, `get_ui_image`, metaandmed. `get_assets` ja albumid sisaldavad 100 uusimat fotot |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` ja `stop_updates` on lubatud | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` ja `stop_updates` on lubatud | iga lugemine võtab umbes kümnendiksekundi |
| `sound` | `play_effect` helifailiga, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` pikkusega | Pythonista sisseehitatud helid (`'arcade:Coin_1'`), `pitch` ja `pan` (eiratakse), salvestuse varajane peatamine, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; nimed, organisatsioon, amet, telefonid, e-postid, veebiaadressid ja sünnipäevad | märkmed, pildid, aadresside muutmine (neid saab lugeda), foneetilised nimed, eesliited ja järelliited, seotud nimed, sotsiaalprofiilid, gruppide loomine või muutmine |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` koos `save()`, `delete_reminder`, üks `Alarm` kuupäevaga | loendite loomine, ümbernimetamine või kustutamine, asukohapõhised alarmid, rohkem kui üks alarm |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` avab Safari | Pythonista sisseehitatud brauser |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | nende importimine ütleb, mida selle asemel kasutada |

## Teateaknad ja dialoogid

See Pythonista skript töötab Cove'is muutmata kujul:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Tühistamise puudutamine aknas `input_alert` tõstab erindi `KeyboardInterrupt` ja peatab skripti. Dialoogi `list_dialog` sulgemine tagastab `None`.

Sama asi Cove SDK-ga, kus tühistamine ei peata kunagi skripti:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` ja `edit_list_dialog` kuvavad lehel väikese veebilehe. Selle nupp Valmis tagastab väärtused ja lehe sulgemine tagastab `None`.

## Fotod ja kaamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` ja `photos.pick_image()` kasutavad süsteemi fotovalijat, mis ei vaja luba. `get_assets()` ja `get_screenshots_album()` küsivad esimesel korral juurdepääsu fotokogule. Nende varad on koopiad kaustas `~/Cove SDK/Photos`, nii et saad neid lugeda, kuid mitte kogus muuta ega kustutada.

Fotokogu uusimad fotod on sageli HEIC-vormingus ja Pillow ei oska HEIC-faile avada. `Asset.get_image()` annab sellest siis teada. Funktsioonidest `pick_image()`, `pick_asset()` ja `capture_image()` saadud pildid on JPEG-vormingus.

## Heli ja kõne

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

`Recorder.record()` vajab Cove'is pikkust sekundites ja salvestamine kestab nii kaua: `stop()` enne lõppu tõstab erindi `NotImplementedError`. `recorder.wait()` on Cove'i lisandus: see ootab, kuni fail on salvestatud.

`play_effect()` mängib helifaili, näiteks `.wav`, `.mp3` või `.m4a`, mille paned oma skripti kõrvale. Pythonista sisseehitatud helisid Cove'is ei ole.

## Teavitused

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Link nagu `pythonista3://Scripts/log.py?action=run&args=morning` muutub teavituseks, mis käivitab puudutamisel Cove'is skripti `Scripts/log.py`. Tee võetakse Cove'i kaustast. Mis tahes muu link avaneb sellisena, nagu see on.

## Võtmehoidja, kontaktid ja meeldetuletused

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Moodul `keychain` hoiab oma paroole nende kõrval, mille sinu skriptid salvestavad funktsiooniga [data.keychain.set](reference/data.md#data.keychain.set). `contacts` ja `reminders` küsivad esimesel korral juurdepääsu nagu Pythonistas. Cove'is on kontaktide ID-d tekst, mitte numbrid.

## Isikuandmed terminalist

Esimesel korral, kui terminalis olev programm loeb lõikelauda, võtmehoidjat või muid isikuandmeid, küsib Cove sinult üks kord, kas terminaliprogrammid tohivad seda teha (vt [Põhimõisted](concepts.md)).

## Edasiliikumine Cove SDK juurde

Pythonista moodulid on kiire viis vanade skriptide ületoomiseks. Uute skriptide jaoks suudab moodul `cove` rohkem: kalendrid, vidinad, Reaalajas tegevused, Otseteed, seadmesisene mudel, ilm, kaardid, Tervis, NFC ja palju muud. Alusta juhendist [Alustamine](getting-started.md) või leia mis tahes meetod [teatmikust](reference/index.md).

# Kalimi nga Pythonista

Cove ka module me emrat dhe funksionet e Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` dhe `keychain`. Shumë skripte të Pythonista funksionojnë në Cove pa asnjë ndryshim.

Këto module janë ndërtuar mbi Cove SDK (`import cove`), ndaj funksionojnë kudo ku funksionon `import cove`. Kur Pythonista mund të bëjë diçka që Cove nuk e bën dot, funksioni ngre `NotImplementedError` dhe tregon se çfarë të përdorni në vend të tij. Nuk shtiret kurrë sikur funksionon.

## Aktivizimi i tyre

Ekzekutoni këtë një herë në terminalin e Cove:

```sh
python3 -m cove.pythonista
```

Prej atij çasti, çdo skript Python mund të përdorë `import console`, `import dialogs` dhe të tjerët. Kopjoni një skript të Pythonista në dosjen e Cove dhe ekzekutojeni.

Komanda shton një skedar të vogël, `cove_pythonista.pth`, në dosjen e paketave të Python. Në një mjedis virtual, ekzekutojeni brenda tij. Për t'i çaktivizuar sërish modulet, ekzekutoni `python3 -m cove.pythonista --remove`.

Për një skript të vetëm, dy rreshta në krye bëjnë të njëjtën gjë:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Dallimet kryesore

- **Python i vërtetë.** Python i Cove është CPython me pip dhe terminal. Skripti juaj mund të përdorë çdo paketë krahas moduleve të Pythonista.
- **Pa `ui` dhe pa `scene` të Pythonista.** Moduli `ui` i Pythonista dhe API-ja e tij `scene` nuk janë në Cove. Përdorni `dialogs` dhe `console` për dialogët, ose shfaqni faqen tuaj të internetit me [ui.showWebPage](reference/ui.md#ui.showWebPage). Importimi i `ui` ose `scene` ngre `ImportError` me një sugjerim të shkurtër.
- **Anulimi funksionon si në Pythonista.** Butoni Cancel i një sinjalizimi (`console.alert`, `input_alert` ...) ngre `KeyboardInterrupt`. Një dialog i anuluar (`list_dialog`, `form_dialog`, `date_dialog` ...) kthen `None`.
- **Imazhet janë imazhe PIL.** Funksionet që kthejnë një figurë japin një imazh PIL, si në Pythonista, sa herë që Pillow është i disponueshëm (Cove Python e përfshin Pillow që në fillim; në një mjedis pa Pillow ato japin bajtet e skedarit).
- **Një tingull në të njëjtën kohë.** Cove ka një luajtës të vetëm. Një tingull i ri zëvendëson atë që po luhet.
- **Modulet tuaja kanë përparësi.** Python i kërkon emrat e Pythonista të fundit, pas gjithçkaje tjetër. Nëse instaloni me pip një paketë me të njëjtin emër (për shembull `keyboard` ose `sound`), ose mbani një skedar si `sound.py` pranë skriptit tuaj, Python përdor tuajin.

## Çdo modul

| Pythonista | Funksionon në Cove | Nuk funksionon |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` me indeks mbi 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` nuk bëjnë asgjë | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, dhe sinjalizimet nga `console` | `tint_color` dhe `icon` të fushave të formularit (shpërfillen) |
| `notification` | `schedule` me vonesë, shkaktar date, përsëritje (çdo orë, ditë, javë, muaj), lidhje, butona dhe një figurë; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | shkaktarë vendndodhjeje, butona me fushë teksti, lidhje të ndryshme për buton, tinguj të personalizuar (luhet tingulli i parazgjedhur) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | albume të tjera, redaktim, fshehje, shtim te të preferuarat ose fshirje fotosh, `get_ui_image`, metadata. `get_assets` dhe albumet mbajnë 100 fotot më të reja |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` dhe `stop_updates` pranohen | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` dhe `stop_updates` pranohen | çdo lexim zgjat rreth një të dhjetën e sekondës |
| `sound` | `play_effect` me skedar tingulli, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` me kohëzgjatje | tingujt e integruar të Pythonista (`'arcade:Coin_1'`), `pitch` dhe `pan` (shpërfillen), ndalimi i hershëm i regjistrimit, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; emra, organizata, puna, telefona, email-e, adresa uebi dhe ditëlindje | shënime, foto, ndryshim adresash (mund të lexohen), emra fonetikë, parashtesa dhe prapashtesa, emra të lidhur, profile sociale, krijim ose ndryshim grupesh |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` me `save()`, `delete_reminder`, një `Alarm` me datë | krijimi, riemërtimi ose fshirja e listave, alarme vendndodhjeje, më shumë se një alarm |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` hap Safari | shfletuesi i integruar i Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | importimi i tyre tregon se çfarë të përdorni në vend |

## Sinjalizimet dhe dialogët

Ky skript i Pythonista funksionon në Cove pa ndryshime:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Prekja e Cancel në `input_alert` ngre `KeyboardInterrupt` dhe ndalon skriptin. Mbyllja e `list_dialog` kthen `None`.

E njëjta gjë me Cove SDK, ku Cancel nuk e ndalon kurrë skriptin:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` dhe `edit_list_dialog` shfaqin një faqe të vogël uebi në një fletë. Butoni i saj Done kthen vlerat, dhe mbyllja e fletës kthen `None`.

## Fotot dhe kamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` dhe `photos.pick_image()` përdorin zgjedhësin e fotove të sistemit, i cili nuk kërkon leje. `get_assets()` dhe `get_screenshots_album()` kërkojnë qasje në bibliotekën e fotove herën e parë. Asetet e tyre janë kopje në `~/Cove SDK/Photos`, kështu që mund t'i lexoni, por jo t'i redaktoni ose fshini në bibliotekë.

Fotot më të reja në bibliotekë janë shpesh HEIC, dhe Pillow nuk mund të hapë HEIC. `Asset.get_image()` e thotë këtë. Figurat nga `pick_image()`, `pick_asset()` dhe `capture_image()` janë JPEG.

## Tingulli dhe të folurit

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

`Recorder.record()` kërkon një kohëzgjatje në sekonda në Cove, dhe regjistrimi zgjat aq kohë: `stop()` para fundit ngre `NotImplementedError`. `recorder.wait()` është një shtesë e Cove: pret derisa skedari të ruhet.

`play_effect()` luan një skedar tingulli, si `.wav`, `.mp3` ose `.m4a` që vendosni pranë skriptit tuaj. Tingujt e integruar të Pythonista nuk janë në Cove.

## Njoftimet

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Një lidhje si `pythonista3://Scripts/log.py?action=run&args=morning` bëhet një njoftim që ekzekuton `Scripts/log.py` në Cove kur preket. Shtegu merret nga dosja e Cove. Çdo lidhje tjetër hapet ashtu siç është.

## Keychain, kontaktet dhe rikujtuesit

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Moduli keychain i ruan fjalëkalimet pranë atyre që skriptet tuaja ruajnë me [data.keychain.set](reference/data.md#data.keychain.set). `contacts` dhe `reminders` kërkojnë qasje herën e parë, si në Pythonista. Në Cove, ID-të e kontakteve janë tekst, jo numra.

## Të dhënat personale nga terminali

Herën e parë që një program në terminal lexon clipboard-in, keychain-in ose të dhëna të tjera personale, Cove ju pyet një herë nëse programet e terminalit lejohen ta bëjnë këtë (shihni [Konceptet](concepts.md)).

## Kalimi te Cove SDK

Modulet e Pythonista janë një mënyrë e shpejtë për të sjellë skriptet e vjetra. Për skripte të reja, moduli `cove` mund të bëjë më shumë: kalendarë, vegla, Aktivitetet e drejtpërdrejta, Shkurtoret, modeli në pajisje, moti, hartat, Health, NFC dhe më tepër. Filloni me [Hapat e parë](getting-started.md), ose gjeni çdo metodë në [referencë](reference/index.md).

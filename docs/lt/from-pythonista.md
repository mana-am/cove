# Perėjimas iš Pythonista

Cove turi modulius su tokiais pačiais pavadinimais ir funkcijomis kaip Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` ir `keychain`. Daugelis Pythonista scenarijų programoje Cove veikia nepakeisti.

Šie moduliai sukurti ant Cove SDK pagrindo (`import cove`), todėl jie veikia visur, kur veikia `import cove`. Kai Pythonista gali padaryti ką nors, ko Cove negali, funkcija iškelia `NotImplementedError` ir nurodo, ką naudoti vietoj to. Ji niekada neapsimeta, kad veikia.

## Kaip įjungti

Vieną kartą paleiskite tai Cove terminale:

```sh
python3 -m cove.pythonista
```

Nuo tada kiekvienas Python scenarijus galės naudoti `import console`, `import dialogs` ir kitus modulius. Nukopijuokite Pythonista scenarijų į Cove aplanką ir paleiskite jį.

Ši komanda prideda nedidelį failą `cove_pythonista.pth` į jūsų Python paketų aplanką. Virtualioje aplinkoje paleiskite ją tos aplinkos viduje. Norėdami vėl išjungti modulius, paleiskite `python3 -m cove.pythonista --remove`.

Vienam scenarijui tą patį padaro dvi eilutės jo pradžioje:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Pagrindiniai skirtumai

- **Tikras Python.** Cove naudoja CPython su pip ir terminalu. Jūsų scenarijus gali naudoti bet kurį paketą greta Pythonista modulių.
- **Nėra `ui` ir Pythonista `scene`.** Pythonista `ui` modulis ir jos `scene` API nėra programoje Cove. Dialogams naudokite `dialogs` ir `console` arba parodykite savo tinklalapį su [ui.showWebPage](reference/ui.md#ui.showWebPage). Bandant importuoti `ui` arba `scene`, iškeliamas `ImportError` su trumpu patarimu.
- **Atšaukimas veikia kaip Pythonista.** Įspėjimo mygtukas Atšaukti (`console.alert`, `input_alert` ...) iškelia `KeyboardInterrupt`. Atšauktas dialogas (`list_dialog`, `form_dialog`, `date_dialog` ...) grąžina `None`.
- **Vaizdai yra PIL vaizdai.** Funkcijos, grąžinančios paveikslėlį, pateikia PIL vaizdą, kaip ir Pythonista, kai tik yra pasiekiamas Pillow (Cove Python turi Pillow iš karto; aplinkoje be Pillow jos grąžina failo baitus).
- **Vienas garsas vienu metu.** Cove turi vieną grotuvą. Naujas garsas pakeičia tuo metu grojantį.
- **Jūsų pačių moduliai yra pirmenybė.** Python ieško Pythonista pavadinimų pačioje pabaigoje, po visko kito. Jei su pip įdiegiate paketą tokiu pačiu pavadinimu (pavyzdžiui, `keyboard` arba `sound`) arba šalia savo scenarijaus laikote failą, tokį kaip `sound.py`, Python naudos jūsų modulį.

## Kiekvienas modulis

| Pythonista | Veikia programoje Cove | Neveikia |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` su indeksu, didesniu nei 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` nieko nedaro | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` ir įspėjimai iš `console` | formos laukų `tint_color` ir `icon` (ignoruojami) |
| `notification` | `schedule` su delsa, datos trigeriu, kartojimu (kas valandą, kasdien, kas savaitę, kas mėnesį), nuoroda, mygtukais ir vienu paveikslėliu; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | vietos trigeriai, mygtukai su teksto lauku, skirtinga nuoroda kiekvienam mygtukui, pasirinktiniai garsai (groja numatytasis garsas) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | kiti albumai, redagavimas, slėpimas, žymėjimas mėgstamiausiu ar nuotraukų trynimas, `get_ui_image`, metaduomenys. `get_assets` ir albumai talpina 100 naujausių nuotraukų |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` ir `stop_updates` yra priimami | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` ir `stop_updates` yra priimami | kiekvienas nuskaitymas užtrunka apie dešimtadalį sekundės |
| `sound` | `play_effect` su garso failu, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` su trukme | integruoti Pythonista garsai (`'arcade:Coin_1'`), `pitch` ir `pan` (ignoruojami), įrašymo sustabdymas anksčiau laiko, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; vardai, organizacija, pareigos, telefonai, el. paštai, svetainių adresai ir gimtadieniai | pastabos, nuotraukos, adresų keitimas (juos galima nuskaityti), fonetiniai vardai, priešdėliai ir priesagos, susiję vardai, socialiniai profiliai, grupių kūrimas ar keitimas |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` su `save()`, `delete_reminder`, vienas `Alarm` su data | sąrašų kūrimas, pervadinimas ar trynimas, vietos priminimai, daugiau nei vienas priminimas |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` atidaro Safari | integruota Pythonista naršyklė |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | juos importuojant pasakoma, ką naudoti vietoj to |

## Įspėjimai ir dialogai

Šis Pythonista scenarijus programoje Cove veikia nepakeistas:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Bakstelėjus Atšaukti `input_alert` lange, iškeliamas `KeyboardInterrupt` ir scenarijus sustabdomas. Uždarius `list_dialog`, grąžinama `None`.

Tas pats su Cove SDK, kur atšaukimas niekada nesustabdo scenarijaus:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` ir `edit_list_dialog` parodo nedidelį tinklalapį išskleidžiamajame lange. Jo mygtukas Atlikta grąžina reikšmes, o uždarius langą grąžinama `None`.

## Nuotraukos ir kamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` ir `photos.pick_image()` naudoja sistemos nuotraukų parinkiklį, kuriam nereikia leidimo. `get_assets()` ir `get_screenshots_album()` pirmą kartą paprašo prieigos prie nuotraukų bibliotekos. Jų ištekliai yra kopijos aplanke `~/Cove SDK/Photos`, todėl galite juos skaityti, bet negalite redaguoti ar ištrinti bibliotekoje.

Naujausios nuotraukos bibliotekoje dažnai būna HEIC formato, o Pillow negali atidaryti HEIC. Tuomet `Asset.get_image()` apie tai praneša. Paveikslėliai iš `pick_image()`, `pick_asset()` ir `capture_image()` yra JPEG formato.

## Garsas ir kalba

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

Programoje Cove `Recorder.record()` reikia nurodyti trukmę sekundėmis, ir įrašymas vyksta tiek laiko: iškvietus `stop()` anksčiau laiko, iškeliamas `NotImplementedError`. `recorder.wait()` yra Cove papildymas: jis laukia, kol failas bus išsaugotas.

`play_effect()` groja garso failą, pvz., `.wav`, `.mp3` arba `.m4a`, kurį padedate šalia savo scenarijaus. Integruotų Pythonista garsų programoje Cove nėra.

## Pranešimai

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Tokia nuoroda kaip `pythonista3://Scripts/log.py?action=run&args=morning` tampa pranešimu, kurį bakstelėjus programoje Cove paleidžiamas `Scripts/log.py`. Kelias imamas iš Cove aplanko. Bet kuri kita nuoroda atidaroma tokia, kokia yra.

## Raktinė, kontaktai ir priminimai

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Raktinės modulis laiko savo slaptažodžius šalia tų, kuriuos jūsų scenarijai išsaugo su [data.keychain.set](reference/data.md#data.keychain.set). `contacts` ir `reminders` pirmą kartą paprašo prieigos, kaip ir Pythonista. Programoje Cove kontaktų ID yra tekstas, o ne skaičiai.

## Asmeniniai duomenys iš terminalo

Pirmą kartą programai terminale skaitant iškarpinę, Raktinę ar kitus asmeninius duomenis, Cove vieną kartą jūsų paklausia, ar terminalo programoms leidžiama tai daryti (žr. [Sąvokos](concepts.md)).

## Perėjimas prie Cove SDK

Pythonista moduliai yra greitas būdas perkelti senus scenarijus. Naujiems scenarijams `cove` modulis gali daugiau: kalendoriai, valdikliai, Tiesioginė veikla, Sparčiosios komandos, įrenginio modelis, orai, žemėlapiai, Sveikata, NFC ir dar daugiau. Pradėkite nuo [Darbo pradžia](getting-started.md) arba raskite bet kurį metodą [žinyne](reference/index.md).

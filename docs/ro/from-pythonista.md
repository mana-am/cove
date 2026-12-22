# Trecerea de la Pythonista

Cove are module cu aceleași nume și funcții ca în Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` și `keychain`. Multe scripturi Pythonista rulează în Cove fără modificări.

Aceste module sunt construite pe Cove SDK (`import cove`), așa că funcționează oriunde funcționează `import cove`. Când Pythonista poate face ceva ce Cove nu poate, funcția ridică `NotImplementedError` și îți spune ce să folosești în schimb. Nu pretinde niciodată că funcționează.

## Activare

Rulează o singură dată în terminalul Cove:

```sh
python3 -m cove.pythonista
```

De acum înainte, orice script Python poate folosi `import console`, `import dialogs` și celelalte module. Copiază un script Pythonista în dosarul Cove și rulează-l.

Comanda adaugă un mic fișier, `cove_pythonista.pth`, în dosarul de pachete Python. Într-un mediu virtual, ruleaz-o din interiorul mediului. Pentru a dezactiva modulele, rulează `python3 -m cove.pythonista --remove`.

Pentru un singur script, două linii la început fac același lucru:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Principalele diferențe

- **Python real.** Python din Cove este CPython cu pip și un terminal. Scriptul tău poate folosi orice pachet alături de modulele Pythonista.
- **Fără `ui` și fără `scene` din Pythonista.** Modulul `ui` și API-ul `scene` din Pythonista nu există în Cove. Folosește `dialogs` și `console` pentru dialoguri sau afișează propria pagină web cu [ui.showWebPage](reference/ui.md#ui.showWebPage). Importarea `ui` sau `scene` ridică `ImportError` cu un scurt indiciu.
- **Anularea funcționează ca în Pythonista.** Butonul Cancel al unei alerte (`console.alert`, `input_alert` ...) ridică `KeyboardInterrupt`. Un dialog anulat (`list_dialog`, `form_dialog`, `date_dialog` ...) returnează `None`.
- **Imaginile sunt imagini PIL.** Funcțiile care returnează o imagine oferă o imagine PIL, ca în Pythonista, ori de câte ori Pillow este disponibil (Cove Python include Pillow implicit; într-un mediu fără Pillow returnează octeții fișierului).
- **Un singur sunet pe rând.** Cove are un singur player. Un sunet nou îl înlocuiește pe cel care se redă.
- **Modulele tale au prioritate.** Python caută numele din Pythonista la final, după toate celelalte. Dacă instalezi cu pip un pachet cu același nume (de exemplu `keyboard` sau `sound`) sau păstrezi un fișier precum `sound.py` lângă scriptul tău, Python îl folosește pe al tău.

## Fiecare modul

| Pythonista | Funcționează în Cove | Nu funcționează |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` cu un index mai mare de 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` nu fac nimic | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` și alertele din `console` | `tint_color` și `icon` ale câmpurilor de formular (ignorate) |
| `notification` | `schedule` cu întârziere, declanșator de dată, repetări (orare, zilnice, săptămânale, lunare), link, butoane și o imagine; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | declanșatoare de locație, butoane cu câmp de text, un link diferit per buton, sunete personalizate (se redă sunetul implicit) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | alte albume, editarea, ascunderea, marcarea ca favorit sau ștergerea pozelor, `get_ui_image`, metadate. `get_assets` și albumele conțin cele mai noi 100 de poze |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` și `stop_updates` sunt acceptate | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` și `stop_updates` sunt acceptate | fiecare citire durează aproximativ o zecime de secundă |
| `sound` | `play_effect` cu un fișier audio, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` cu o durată | sunetele integrate din Pythonista (`'arcade:Coin_1'`), `pitch` și `pan` (ignorate), oprirea timpurie a unei înregistrări, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; nume, organizație, funcție, telefoane, e-mailuri, adrese web și zile de naștere | notițe, poze, modificarea adreselor (pot fi citite), nume fonetice, prefixe și sufixe, nume asociate, profiluri sociale, crearea sau modificarea grupurilor |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` cu `save()`, `delete_reminder`, o `Alarm` cu o dată | crearea, redenumirea sau ștergerea listelor, alarme de locație, mai mult de o alarmă |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` deschide Safari | browserul integrat din Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | importarea lor îți spune ce să folosești în schimb |

## Alerte și dialoguri

Acest script Pythonista rulează în Cove fără modificări:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Apăsarea pe Cancel în `input_alert` ridică `KeyboardInterrupt` și oprește scriptul. Închiderea `list_dialog` returnează `None`.

Același lucru cu Cove SDK, unde Cancel nu oprește niciodată scriptul:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` și `edit_list_dialog` afișează o mică pagină web într-o foaie. Butonul Done returnează valorile, iar închiderea foii returnează `None`.

## Poze și camera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` și `photos.pick_image()` folosesc selectorul de poze al sistemului, care nu necesită permisiune. `get_assets()` și `get_screenshots_album()` cer prima dată acces la biblioteca foto. Elementele lor sunt copii în `~/Cove SDK/Photos`, deci le poți citi, dar nu le poți edita sau șterge din bibliotecă.

Cele mai noi poze din bibliotecă sunt adesea HEIC, iar Pillow nu poate deschide HEIC. `Asset.get_image()` te anunță acest lucru. Imaginile din `pick_image()`, `pick_asset()` și `capture_image()` sunt JPEG.

## Sunet și vorbire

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

`Recorder.record()` are nevoie de o durată în secunde în Cove, iar înregistrarea rulează atât timp: `stop()` înainte de final ridică `NotImplementedError`. `recorder.wait()` este o adăugire Cove: așteaptă până când fișierul este salvat.

`play_effect()` redă un fișier audio, cum ar fi `.wav`, `.mp3` sau `.m4a` pus lângă scriptul tău. Sunetele integrate din Pythonista nu sunt în Cove.

## Notificări

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Un link precum `pythonista3://Scripts/log.py?action=run&args=morning` devine o notificare care rulează `Scripts/log.py` în Cove atunci când este apăsată. Calea este luată din dosarul Cove. Orice alt link se deschide așa cum este.

## Portchei, contacte și mementouri

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Modulul keychain își păstrează parolele lângă cele pe care scripturile tale le salvează cu [data.keychain.set](reference/data.md#data.keychain.set). `contacts` și `reminders` cer acces prima dată, ca în Pythonista. În Cove, ID-urile de contact sunt text, nu numere.

## Date personale din terminal

Prima dată când un program din terminal citește clipboardul, portcheiul sau alte date personale, Cove te întreabă o singură dată dacă programele din terminal au voie să facă asta (vezi [Concepte](concepts.md)).

## Trecerea la Cove SDK

Modulele Pythonista sunt o modalitate rapidă de a aduce scripturi vechi. Pentru scripturi noi, modulul `cove` poate face mai multe: calendare, widgeturi, Activități live, Scurtături, modelul de pe dispozitiv, meteo, hărți, Sănătate, NFC și altele. Începe cu [Primii pași](getting-started.md) sau găsește orice metodă în [referință](reference/index.md).

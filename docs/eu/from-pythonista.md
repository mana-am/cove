# Pythonista-tik etorrita

Cove-k Pythonista-ren izen eta funtzio berberak dituzten moduluak ditu: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` eta `keychain`. Pythonista-ko script asko aldaketarik gabe exekutatzen dira Cove-n.

Modulu hauek Cove SDK-an (`import cove`) daude oinarrituta, beraz `import cove` dabilen edozein lekutan dabiltza. Pythonista-k Cove-k ezin duen zerbait egin badezake, funtzioak `NotImplementedError` jaurtitzen du eta horren ordez zer erabili esaten du. Ez du inoiz funtzionatzen duenaren itxurarik egiten.

## Aktibatu

Exekutatu hau behin Cove-ren terminalean:

```sh
python3 -m cove.pythonista
```

Hortik aurrera, Python script orok `import console`, `import dialogs` eta gainerakoak erabil ditzake. Kopiatu Pythonista script bat Cove-ren karpetan eta exekutatu.

Komandoak fitxategi txiki bat gehitzen du, `cove_pythonista.pth`, zure Python-en paketeen karpetan. Ingurune birtual batean, exekutatu ingurunearen barruan. Moduluak berriro desaktibatzeko, exekutatu `python3 -m cove.pythonista --remove`.

Script bakar baterako, goiko bi lerroek gauza bera egiten dute:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Desberdintasun nagusiak

- **Benetako Python.** Cove-ren Python CPython da, pip eta terminalarekin. Zure scriptak edozein pakete erabil dezake Pythonista-ren moduluen ondoan.
- **`ui` eta Pythonista-ren `scene` gabe.** Pythonista-ren `ui` modulua eta bere `scene` APIa ez daude Cove-n. Erabili `dialogs` eta `console` elkarrizketetarako, edo erakutsi zure web-orria [ui.showWebPage](reference/ui.md#ui.showWebPage) erabiliz. `ui` edo `scene` inportatzeak `ImportError` jaurtitzen du argibide labur batekin.
- **Utzi aukerak Pythonista-n bezala funtzionatzen du.** Alerta baten Utzi botoiak (`console.alert`, `input_alert` ...) `KeyboardInterrupt` jaurtitzen du. Utzitako elkarrizketa batek (`list_dialog`, `form_dialog`, `date_dialog` ...) `None` itzultzen du.
- **Irudiak PIL irudiak dira.** Irudi bat itzultzen duten funtzioek PIL irudi bat ematen dute, Pythonista-n bezala, Pillow erabilgarri dagoenean (Cove Python-ek Pillow dakar berez; Pillow gabeko ingurune batean fitxategiaren byteak ematen dituzte).
- **Soinu bat aldi berean.** Cove-k erreproduzigailu bakarra du. Soinu berri batek erreproduzitzen ari dena ordezkatzen du.
- **Zure moduluak doaz lehenengo.** Python-ek Pythonista-ren izenak azkenik bilatzen ditu, beste guztiaren ondoren. pip-ekin izen bera duen pakete bat instalatzen baduzu (adibidez `keyboard` edo `sound`), edo zure scriptaren ondoan `sound.py` bezalako fitxategi bat gordetzen baduzu, Python-ek zurea erabiltzen du.

## Modulu bakoitza

| Pythonista | Cove-n dabil | Ez dabil |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` 0tik gorako indizearekin |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` ez dute ezer egiten | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, eta `console`-ko alertak | formulario-eremuen `tint_color` eta `icon` (ezikusi egiten dira) |
| `notification` | `schedule` atzerapenarekin, data-abiarazlearekin, errepikapenekin (orduro, egunero, astero, hilero), estekarekin, botoiekin eta irudi batekin; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | kokapen-abiarazleak, testu-eremua duten botoiak, botoi bakoitzeko esteka desberdina, soinu pertsonalizatuak (soinu lehenetsia erreproduzitzen da) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | beste album batzuk, argazkiak editatzea, ezkutatzea, gogokoetan jartzea edo ezabatzea, `get_ui_image`, metadatuak. `get_assets`-ek eta albumek 100 argazki berrienak gordetzen dituzte |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` eta `stop_updates` onartzen dira | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` eta `stop_updates` onartzen dira | irakurketa bakoitzak segundo baten hamarren bat inguru behar du |
| `sound` | `play_effect` soinu-fitxategi batekin, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` iraupen batekin | Pythonista-ren barneko soinuak (`'arcade:Coin_1'`), `pitch` eta `pan` (ezikusi egiten dira), grabazio bat lehenago gelditzea, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; izenak, erakundea, lana, telefonoak, helbide elektronikoak, web-helbideak eta urtebetetzeak | oharrak, irudiak, helbideak aldatzea (irakur daitezke), izen fonetikoak, aurrizkiak eta atzizkiak, erlazionatutako izenak, profil sozialak, taldeak sortzea edo aldatzea |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` `save()`-rekin, `delete_reminder`, `Alarm` bat datarekin | zerrendak sortzea, berrizendatzea edo ezabatzea, kokapen-alarmak, alarma bat baino gehiago |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)`-k Safari irekitzen du | Pythonista-ren barneko nabigatzailea |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | inportatzean horren ordez zer erabili esaten du |

## Alertak eta elkarrizketak

Pythonista script hau aldaketarik gabe exekutatzen da Cove-n:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert`-en Utzi sakatzeak `KeyboardInterrupt` jaurtitzen du eta scripta gelditzen du. `list_dialog` ixteak `None` itzultzen du.

Gauza bera Cove SDK-arekin, non Utzi aukerak ez duen inoiz scripta gelditzen:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` eta `edit_list_dialog`-ek web-orri txiki bat erakusten dute orri batean. Bere Eginda botoiak balioak itzultzen ditu, eta orria ixteak `None` itzultzen du.

## Argazkiak eta kamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` eta `photos.pick_image()`-k sistemaren argazki-hautatzailea erabiltzen dute, eta horrek ez du baimenik behar. `get_assets()` eta `get_screenshots_album()`-ek argazki-liburutegira sartzeko baimena eskatzen dute lehenengo aldian. Haien aktiboak `~/Cove SDK/Photos`-eko kopiak dira, beraz irakur ditzakezu, baina ezin dituzu liburutegian editatu edo ezabatu.

Liburutegiko argazki berrienak askotan HEIC izaten dira, eta Pillow-ek ezin du HEIC ireki. `Asset.get_image()`-k hori esaten du orduan. `pick_image()`, `pick_asset()` eta `capture_image()`-tik datozen irudiak JPEG dira.

## Soinua eta ahotsa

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

`Recorder.record()`-ek iraupen bat behar du segundotan Cove-n, eta grabazioak denbora hori irauten du: amaiera baino lehen `stop()` deitzeak `NotImplementedError` jaurtitzen du. `recorder.wait()` Cove-ren gehigarri bat da: fitxategia gorde arte itxaroten du.

`play_effect()`-ek soinu-fitxategi bat erreproduzitzen du, hala nola zure scriptaren ondoan jartzen duzun `.wav`, `.mp3` edo `.m4a` bat. Pythonista-ren barneko soinuak ez daude Cove-n.

## Jakinarazpenak

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning` bezalako esteka bat ukitzean Cove-n `Scripts/log.py` exekutatzen duen jakinarazpen bihurtzen da. Bidea Cove-ren karpetatik hartzen da. Beste edozein esteka dagoen bezala irekitzen da.

## Giltzatakoa, kontaktuak eta abisuak

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

keychain moduluak bere pasahitzak zure scriptek [data.keychain.set](reference/data.md#data.keychain.set)-ekin gordetzen dituztenen ondoan gordetzen ditu. `contacts` eta `reminders`-ek lehenengo aldian eskatzen dute sarbidea, Pythonista-n bezala. Cove-n, kontaktuen IDak testua dira, ez zenbakiak.

## Datu pertsonalak terminaletik

Terminaleko programa batek arbeletik, giltzatakotik edo beste datu pertsonal batzuetatik irakurtzen duen lehenengo aldian, Cove-k behin galdetzen dizu ea terminaleko programek hori egin dezaketen (ikusi [Kontzeptuak](concepts.md)).

## Cove SDK-ra pasatzen

Pythonista-ren moduluak script zaharrak ekartzeko modu azkar bat dira. Script berrietarako, `cove` moduluak gehiago egin dezake: egutegiak, widget-ak, Zuzeneko jarduerak, Lasterbideak, gailuko eredua, eguraldia, mapak, Osasuna, NFC eta gehiago. Hasi [Hasierako urratsak](getting-started.md) atalarekin, edo aurkitu edozein metodo [erreferentzian](reference/index.md).

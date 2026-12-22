# Ukusuka ku-Pythonista

I-Cove inamamojuli anamagama nemisebenzi efana neka-Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` kanye ne-`keychain`. Imibhalo eminingi ye-Pythonista isebenza e-Cove ngaphandle kokushintshwa.

Lawa mamojuli akhelwe phezu kwe-Cove SDK (`import cove`), ngakho asebenza noma kuphi lapho `import cove` isebenza khona. Uma i-Pythonista ikwazi ukwenza into i-Cove engeke ikwazi ukuyenza, umsebenzi uphakamisa i-`NotImplementedError` bese usho ukuthi yini ongayisebenzisa esikhundleni sayo. Awusoze wazenza sengathi uyasebenza.

## Wavule

Sebenzisa lokhu kanye kutheminali ye-Cove:

```sh
python3 -m cove.pythonista
```

Kusukela lapho, yonke imibhalo ye-Python ingakwazi ukusebenzisa `import console`, `import dialogs` nokunye. Kopisha umbhalo we-Pythonista uwufake kufolda ye-Cove bese uyawusebenzisa.

Lo myalo ungeza ifayela elincane, `cove_pythonista.pth`, kufolda yamaphakheji yakho ye-Python. Esimeni se-virtual environment, yisebenzise ngaphakathi kuleso simo. Ukuze uvale amamojuli futhi, sebenzisa `python3 -m cove.pythonista --remove`.

Kumbhalo owodwa nje, imigqa emibili phezulu yenza okufanayo:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Umehluko omkhulu

- **I-Python yangempela.** I-Python ye-Cove yi-CPython ene-pip kanye netheminali. Umbhalo wakho ungasebenzisa noma yiliphi iphakheji eceleni kwamamojuli e-Pythonista.
- **Ayikho i-`ui` futhi ayikho i-`scene` ye-Pythonista.** Imojuli ye-`ui` ye-Pythonista kanye ne-API yayo ye-`scene` azikho e-Cove. Sebenzisa `dialogs` kanye ne-`console` kumabhokisi ezingxoxo, noma bonisa ikhasi lakho lewebhu nge-[ui.showWebPage](reference/ui.md#ui.showWebPage). Ukungenisa i-`ui` noma i-`scene` kuphakamisa i-`ImportError` eneseluleko esifushane.
- **Ukukhansela kusebenza njengaku-Pythonista.** Inkinobho yokukhansela yesexwayiso (`console.alert`, `input_alert` ...) iphakamisa i-`KeyboardInterrupt`. Ibhokisi lengxoxo elikhanseliwe (`list_dialog`, `form_dialog`, `date_dialog` ...) libuyisela i-`None`.
- **Izithombe ziyizithombe ze-PIL.** Imisebenzi ebuyisela isithombe inikeza isithombe se-PIL, njengaku-Pythonista, noma nini lapho i-Pillow ikhona (i-Cove Python ihlanganisa i-Pillow ngokuzenzakalelayo; esimeni esingenayo i-Pillow inikeza ama-byte efayela).
- **Umsindo owodwa ngesikhathi.** I-Cove inesidlali esisodwa. Umsindo omusha ungena esikhundleni salowo odlala njengamanje.
- **Amamojuli akho eza kuqala.** I-Python ibheka amagama e-Pythonista ekugcineni, ngemva kwakho konke okunye. Uma ufaka iphakheji nge-pip enegama elifanayo (isibonelo `keyboard` noma `sound`), noma ugcina ifayela elinjenge-`sound.py` eceleni kombhalo wakho, i-Python isebenzisa elakho.

## Wonke amamojuli

| Pythonista | Kusebenza e-Cove | Akusebenzi |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` enenkomba engaphezu kuka-0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` akwenzi lutho | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, kanye nezexwayiso ezivela ku-`console` | i-`tint_color` ne-`icon` yezinkambu zefomu (kuyazitshwa) |
| `notification` | `schedule` enokulibaziseka, isiqalisi sedethi, ukuphindaphinda (njalo ngehora, nsuku zonke, masonto onke, nyanga zonke), isixhumanisi, izinkinobho nesithombe esisodwa; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | iziqalisi zendawo, izinkinobho ezinenkambu yombhalo, isixhumanisi esihlukile ngenkinobho ngayinye, imisindo yangokwezifiso (kudlala umsindo ozenzakalelayo) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | amanye ama-albhamu, ukuhlela, ukufihla, ukuthanda noma ukususa izithombe, `get_ui_image`, i-metadata. `get_assets` nama-albhamu agcina izithombe ezintsha eziyi-100 |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` kanye ne-`stop_updates` kuyamukelwa | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` kanye ne-`stop_updates` kuyamukelwa | ukufunda ngakunye kuthatha cishe ingxenye yeshumi yesekhondi |
| `sound` | `play_effect` enefayela lomsindo, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` enobude | imisindo eyakhelwe ngaphakathi ye-Pythonista (`'arcade:Coin_1'`), `pitch` ne-`pan` (kuyazitshwa), ukumisa ukurekhoda ngaphambi kwesikhathi, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; amagama, inhlangano, umsebenzi, izingcingo, ama-imeyili, amakheli ewebhu kanye nezinsuku zokuzalwa | amanothi, izithombe, ukushintsha amakheli (angafundwa), amagama efonethiki, iziqalo neziphetho, amagama ahlobene, amaphrofayili omphakathi, ukwenza noma ukushintsha amaqembu |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` ene-`save()`, `delete_reminder`, i-`Alarm` eyodwa enedethi | ukwenza, ukuqamba kabusha noma ukususa uhlu, ama-alamu endawo, ama-alamu angaphezu kwelilodwa |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` ivula i-Safari | isiphequluli esakhelwe ngaphakathi se-Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | ukuzingenisa kusho ukuthi yini okumele isetshenziswe esikhundleni sazo |

## Izexwayiso namabhokisi ezingxoxo

Lo mbhalo we-Pythonista usebenza e-Cove ngaphandle kokushintshwa:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Ukuthepha u-Cancel ku-`input_alert` kuphakamisa i-`KeyboardInterrupt` bese kumisa umbhalo. Ukuvala i-`list_dialog` kubuyisela i-`None`.

Okufanayo nge-Cove SDK, lapho u-Cancel engalokothi amise umbhalo:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` kanye ne-`edit_list_dialog` zibonisa ikhasi lewebhu elincane eshidini. Inkinobho yalo ethi Done ibuyisela amanani, futhi ukuvala ishidi kubuyisela i-`None`.

## Izithombe nekhamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` kanye ne-`photos.pick_image()` zisebenzisa isikhethi sezithombe sesistimu, esingadingi mvume. `get_assets()` kanye ne-`get_screenshots_album()` zicela ukufinyelela kulabhulali yezithombe ngokokuqala ngqa. Izimpahla zazo zingamakhophi aku-`~/Cove SDK/Photos`, ngakho ungazifunda, kodwa ngeke uzihlele noma uzisuse kulabhulali.

Izithombe ezintsha kakhulu kulabhulali zivame ukuba yi-HEIC, futhi i-Pillow ayikwazi ukuvula i-HEIC. `Asset.get_image()` ibe isisho njalo. Izithombe ezivela ku-`pick_image()`, `pick_asset()` kanye ne-`capture_image()` ziyi-JPEG.

## Umsindo nokukhuluma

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

`Recorder.record()` idinga ubude ngamasekhondi e-Cove, futhi ukurekhoda kuqhubeka isikhathi esingako: i-`stop()` ngaphambi kokuphela iphakamisa i-`NotImplementedError`. `recorder.wait()` iyisengezo se-Cove: ilinda kuze kulondolozwe ifayela.

`play_effect()` idlala ifayela lomsindo, elifana ne-`.wav`, `.mp3` noma `.m4a` olifaka eceleni kombhalo wakho. Imisindo eyakhelwe ngaphakathi ye-Pythonista ayikho e-Cove.

## Izaziso

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Isixhumanisi esinjenge-`pythonista3://Scripts/log.py?action=run&args=morning` siba yisaziso esisebenzisa i-`Scripts/log.py` e-Cove uma sithephwa. Indlela ithathwa kufolda ye-Cove. Noma yisiphi esinye isixhumanisi sivuleka njengoba sinjalo.

## I-Keychain, oxhumana nabo nezikhumbuzi

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Imojuli ye-keychain igcina amaphasiwedi ayo eceleni kwalawa imibhalo yakho ewalondoloza nge-[data.keychain.set](reference/data.md#data.keychain.set). `contacts` kanye ne-`reminders` zicela ukufinyelela ngokokuqala ngqa, njengaku-Pythonista. E-Cove, ama-id oxhumana nabo angumbhalo, hhayi izinombolo.

## Idatha yomuntu siqu evela kutheminali

Ngokokuqala ngqa lapho uhlelo olukutheminali lufunda i-clipboard, i-keychain noma enye idatha yomuntu siqu, i-Cove ikubuza kanye ukuthi izinhlelo zetheminali zingakwenza yini lokho (bheka [Imiqondo](concepts.md)).

## Ukudlulela ku-Cove SDK

Amamojuli e-Pythonista ayindlela esheshayo yokuletha imibhalo emidala. Emibhalweni emisha, imojuli ye-`cove` ingenza okuningi: amakhalenda, amawijethi, i-Live Activities, i-Shortcuts, imodeli esedivayisini, isimo sezulu, amamephu, i-Health, i-NFC nokunye. Qala nge-[Ukuqalisa](getting-started.md), noma thola noma yimuphi umsebenzi ku-[ireferensi](reference/index.md).

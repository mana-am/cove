# Prehod iz aplikacije Pythonista

Cove ima module z imeni in funkcijami iz aplikacije Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` in `keychain`. Številni skripti Pythonista v aplikaciji Cove delujejo brez sprememb.

Ti moduli temeljijo na paketu Cove SDK (`import cove`), zato delujejo povsod, kjer deluje `import cove`. Kadar Pythonista zmore nekaj, česar Cove ne zmore, funkcija sproži `NotImplementedError` in pove, kaj uporabiti namesto tega. Nikoli se ne pretvarja, da deluje.

## Vklop modulov

V terminalu aplikacije Cove enkrat zaženite to:

```sh
python3 -m cove.pythonista
```

Od takrat naprej lahko vsak skript Python uporabi `import console`, `import dialogs` in ostale. Kopirajte skript Pythonista v mapo aplikacije Cove in ga zaženite.

Ukaz doda majhno datoteko `cove_pythonista.pth` v mapo s paketi Python. V navideznem okolju ga zaženite znotraj okolja. Če želite module znova izklopiti, zaženite `python3 -m cove.pythonista --remove`.

Za posamezen skript enako storita dve vrstici na vrhu:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Glavne razlike

- **Pravi Python.** Python v aplikaciji Cove je CPython s paketom pip in terminalom. Vaš skript lahko poleg modulov Pythonista uporablja kateri koli paket.
- **Brez `ui` in brez modula `scene` iz aplikacije Pythonista.** Modul `ui` iz aplikacije Pythonista in njegov API `scene` nista na voljo v aplikaciji Cove. Za pogovorna okna uporabite `dialogs` in `console` ali prikažite svojo spletno stran z [ui.showWebPage](reference/ui.md#ui.showWebPage). Uvoz `ui` ali `scene` sproži `ImportError` s kratkim namigom.
- **Preklic deluje kot v aplikaciji Pythonista.** Gumb za preklic v opozorilu (`console.alert`, `input_alert` ...) sproži `KeyboardInterrupt`. Preklicano pogovorno okno (`list_dialog`, `form_dialog`, `date_dialog` ...) vrne `None`.
- **Slike so slike PIL.** Funkcije, ki vrnejo sliko, vrnejo sliko PIL, kot v aplikaciji Pythonista, kadar je na voljo Pillow (Cove Python vključuje Pillow že privzeto; v okolju brez paketa Pillow vrnejo bajte datoteke).
- **En zvok naenkrat.** Cove ima en predvajalnik. Nov zvok zamenja tistega, ki se predvaja.
- **Vaši lastni moduli imajo prednost.** Python išče imena iz aplikacije Pythonista nazadnje, za vsem drugim. Če s paketom pip namestite paket z istim imenom (na primer `keyboard` ali `sound`) ali poleg skripta shranite datoteko, kot je `sound.py`, Python uporabi vašo.

## Vsi moduli

| Pythonista | Deluje v Cove | Ne deluje |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` z indeksom nad 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` ne naredijo ničesar | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` in opozorila iz `console` | `tint_color` in `icon` polj obrazca (prezrti) |
| `notification` | `schedule` z zakasnitvijo, datumskim sprožilcem, ponovitvami (urno, dnevno, tedensko, mesečno), povezavo, gumbi in eno sliko; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | lokacijski sprožilci, gumbi z besedilnim poljem, različna povezava na gumb, zvoki po meri (predvaja se privzeti zvok) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | drugi albumi, urejanje, skrivanje, dodajanje med priljubljene ali brisanje fotografij, `get_ui_image`, metapodatki. `get_assets` in albumi hranijo najnovejših 100 fotografij |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` in `stop_updates` sta sprejeta | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` in `stop_updates` sta sprejeta | vsako branje traja približno desetinko sekunde |
| `sound` | `play_effect` z zvočno datoteko, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` z dolžino | vgrajeni zvoki aplikacije Pythonista (`'arcade:Coin_1'`), `pitch` in `pan` (prezrti), predčasna ustavitev snemanja, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; imena, organizacija, delovno mesto, telefoni, e-poštni naslovi, spletni naslovi in rojstni dnevi | opombe, slike, spreminjanje naslovov (možno jih je brati), fonetična imena, predpone in pripone, povezana imena, družabni profili, ustvarjanje ali spreminjanje skupin |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` z `save()`, `delete_reminder`, en `Alarm` z datumom | ustvarjanje, preimenovanje ali brisanje seznamov, lokacijski alarmi, več kot en alarm |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` odpre Safari | vgrajeni brskalnik aplikacije Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | uvoz pove, kaj uporabiti namesto tega |

## Opozorila in pogovorna okna

Ta skript Pythonista v aplikaciji Cove deluje brez sprememb:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Dotik gumba za preklic v `input_alert` sproži `KeyboardInterrupt` in ustavi skript. Zaprtje `list_dialog` vrne `None`.

Enako z uporabo paketa Cove SDK, kjer preklic nikoli ne ustavi skripta:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` in `edit_list_dialog` prikažejo majhno spletno stran v listu. Njen gumb za potrditev vrne vrednosti, zaprtje lista pa vrne `None`.

## Fotografije in kamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` in `photos.pick_image()` uporabljata sistemski izbirnik fotografij, ki ne potrebuje dovoljenja. `get_assets()` in `get_screenshots_album()` ob prvi uporabi zaprosita za dostop do knjižnice fotografij. Njihovi elementi so kopije v `~/Cove SDK/Photos`, zato jih lahko berete, ne morete pa jih urejati ali brisati v knjižnici.

Najnovejše fotografije v knjižnici so pogosto v formatu HEIC, ki ga Pillow ne more odpreti. `Asset.get_image()` vas takrat na to opozori. Slike iz `pick_image()`, `pick_asset()` in `capture_image()` so v formatu JPEG.

## Zvok in govor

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

`Recorder.record()` v aplikaciji Cove potrebuje dolžino v sekundah in snemanje traja toliko časa: `stop()` pred koncem sproži `NotImplementedError`. `recorder.wait()` je dodatek v aplikaciji Cove: počaka, da se datoteka shrani.

`play_effect()` predvaja zvočno datoteko, kot je `.wav`, `.mp3` ali `.m4a`, ki jo postavite poleg skripta. Vgrajenih zvokov aplikacije Pythonista ni v aplikaciji Cove.

## Obvestila

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Povezava, kot je `pythonista3://Scripts/log.py?action=run&args=morning`, postane obvestilo, ki ob dotiku zažene `Scripts/log.py` v aplikaciji Cove. Pot se vzame iz mape aplikacije Cove. Katera koli druga povezava se odpre takšna, kot je.

## Veriga ključev, stiki in opomniki

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Modul `keychain` hrani svoja gesla poleg tistih, ki jih vaši skripti shranijo z [data.keychain.set](reference/data.md#data.keychain.set). `contacts` in `reminders` ob prvi uporabi zaprosita za dostop, tako kot v aplikaciji Pythonista. V aplikaciji Cove so ID-ji stikov besedilo, ne številke.

## Osebni podatki iz terminala

Ko program v terminalu prvič prebere odložišče, verigo ključev ali druge osebne podatke, vas Cove enkrat vpraša, ali smejo programi v terminalu to početi (glejte [Koncepti](concepts.md)).

## Nadaljevanje s paketom Cove SDK

Moduli iz aplikacije Pythonista so hiter način za prenos starih skriptov. Za nove skripte zmore modul `cove` več: koledarje, pripomočke, Aktivnosti v živo, Bližnjice, model v napravi, vreme, zemljevide, Zdravje, NFC in še več. Začnite z [Uvodom](getting-started.md) ali poiščite katero koli metodo v [referenci](reference/index.md).

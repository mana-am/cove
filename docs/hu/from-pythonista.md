# Áttérés a Pythonistából

A Cove olyan modulokat kínál, amelyek neve és függvényei megegyeznek a Pythonista moduljaival: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` és `keychain`. Sok Pythonista-szkript változtatás nélkül fut a Cove-ban.

Ezek a modulok a Cove SDK-ra (`import cove`) épülnek, így mindenhol működnek, ahol az `import cove` is. Ha a Pythonista tud valamit, amit a Cove nem, a függvény `NotImplementedError` hibát dob, és megmondja, mit érdemes használni helyette. Soha nem tesz úgy, mintha működne.

## Bekapcsolás

Futtasd ezt egyszer a Cove termináljában:

```sh
python3 -m cove.pythonista
```

Ettől kezdve minden Python-szkript használhatja az `import console`, `import dialogs` és a többi utasítást. Másold be a Pythonista-szkriptet a Cove mappájába, és futtasd.

A parancs létrehoz egy kis fájlt (`cove_pythonista.pth`) a Python csomagok mappájában. Virtuális környezetben futtasd a környezeten belül. A modulok újbóli kikapcsolásához futtasd a `python3 -m cove.pythonista --remove` parancsot.

Egyetlen szkripthez elég két sor a fájl elején:

```python
import cove.pythonista
cove.pythonista.activate()
```

## A főbb különbségek

- **Valódi Python.** A Cove Pythonja CPython pippel és terminállal. A szkripted bármilyen csomagot használhat a Pythonista moduljai mellett.
- **Nincs `ui` és nincs Pythonista `scene`.** A Pythonista `ui` modulja és `scene` API-ja nem érhető el a Cove-ban. Párbeszédablakokhoz használd a `dialogs` és `console` modulokat, vagy jeleníts meg saját weboldalt a [ui.showWebPage](reference/ui.md#ui.showWebPage) segítségével. Az `ui` vagy `scene` importálása `ImportError` hibát dob egy rövid útmutatóval.
- **A Mégse gomb ugyanúgy működik, mint a Pythonistában.** Egy figyelmeztetés Mégse gombja (`console.alert`, `input_alert` ...) `KeyboardInterrupt` kivételt dob. Egy bezárt párbeszédablak (`list_dialog`, `form_dialog`, `date_dialog` ...) `None` értékkel tér vissza.
- **A képek PIL-képek.** A képet visszaadó függvények a Pythonistához hasonlóan PIL-képet adnak, amikor a Pillow elérhető (a Cove Python alapból tartalmazza a Pillow-t; Pillow nélküli környezetben a fájl bájtjait adják vissza).
- **Egyszerre egy hang.** A Cove egyetlen lejátszóval rendelkezik. Az új hang felváltja az éppen játszottat.
- **A saját moduljaid élveznek elsőbbséget.** A Python minden más után, utoljára keresi a Pythonista neveit. Ha pippel telepítesz egy azonos nevű csomagot (például `keyboard` vagy `sound`), vagy van egy `sound.py` fájl a szkripted mellett, a Python a tiédet használja.

## Minden modul

| Pythonista | Működik a Cove-ban | Nem működik |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` 0-nál nagyobb indexszel |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; a `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` nem csinál semmit | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, valamint a `console` figyelmeztetései | az űrlapmezők `tint_color` és `icon` tulajdonságai (figyelmen kívül hagyva) |
| `notification` | `schedule` késleltetéssel, dátumalapú indítással, ismétlésekkel (óránként, naponta, hetente, havonta), linkkel, gombokkal és egy képpel; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | helyalapú indítások, szövegmezős gombok, gombonként eltérő link, egyedi hangok (az alapértelmezett hang szól) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | más albumok, fotók szerkesztése, elrejtése, kedvencnek jelölése vagy törlése, `get_ui_image`, metaadatok. A `get_assets` és az albumok a legújabb 100 fotót tartalmazzák |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; a `start_updates` és `stop_updates` elfogadott | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; a `start_updates` és `stop_updates` elfogadott | minden leolvasás körülbelül egy tizedmásodpercet vesz igénybe |
| `sound` | `play_effect` hangfájllal, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` hosszal | a Pythonista beépített hangjai (`'arcade:Coin_1'`), `pitch` és `pan` (figyelmen kívül hagyva), felvétel korai leállítása, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; nevek, szervezet, munkakör, telefonszámok, e-mailek, webcímek és születésnapok | megjegyzések, képek, címek módosítása (olvashatók), fonetikus nevek, elő- és utótagok, kapcsolódó nevek, közösségi profilok, csoportok létrehozása vagy módosítása |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` a `save()` metódussal, `delete_reminder`, egy `Alarm` dátummal | listák létrehozása, átnevezése vagy törlése, helyalapú riasztások, egynél több riasztás |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | a `webbrowser.open(url)` megnyitja a Safarit | a Pythonista beépített böngészője |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | importálásuk megmondja, mit használj helyettük |

## Figyelmeztetések és párbeszédablakok

Ez a Pythonista-szkript változtatás nélkül fut a Cove-ban:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

A Mégse gombra koppintva az `input_alert` `KeyboardInterrupt` kivételt dob és leállítja a szkriptet. A `list_dialog` bezárása `None` értékkel tér vissza.

Ugyanez a Cove SDK-val, ahol a Mégse soha nem állítja le a szkriptet:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

A `form_dialog`, `text_dialog` és `edit_list_dialog` egy kis weboldalt jelenít meg egy lapon. A Kész gomb visszaadja az értékeket, a lap bezárása pedig `None` értékkel tér vissza.

## Fotók és a kamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

A `photos.pick_asset()` és a `photos.pick_image()` a rendszer fotóválasztóját használja, amelyhez nincs szükség engedélyre. A `get_assets()` és a `get_screenshots_album()` az első alkalommal hozzáférést kér a fotókönyvtárhoz. Az elemeik másolatok a `~/Cove SDK/Photos` mappában, így olvashatod őket, de a könyvtárban nem szerkesztheted vagy törölheted őket.

A könyvtár legújabb fotói gyakran HEIC formátumúak, a Pillow pedig nem tudja megnyitni a HEIC-et. Az `Asset.get_image()` ilyenkor jelzi ezt. A `pick_image()`, `pick_asset()` és `capture_image()` által adott képek JPEG formátumúak.

## Hang és beszéd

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

A `Recorder.record()` másodpercben megadott hosszt igényel a Cove-ban, és a felvétel addig tart: a vége előtti `stop()` `NotImplementedError` hibát dob. A `recorder.wait()` a Cove saját kiegészítése: megvárja, amíg a fájl mentésre kerül.

A `play_effect()` egy hangfájlt játszik le, például egy `.wav`, `.mp3` vagy `.m4a` fájlt, amelyet a szkripted mellé raksz. A Pythonista beépített hangjai nincsenek benne a Cove-ban.

## Értesítések

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Egy olyan link, mint a `pythonista3://Scripts/log.py?action=run&args=morning`, olyan értesítéssé válik, amely rákoppintáskor elindítja a `Scripts/log.py` fájlt a Cove-ban. Az útvonalat a Cove mappájából veszi. Minden más link változatlanul nyílik meg.

## Kulcskarika, kontaktok és emlékeztetők

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

A `keychain` modul ugyanott tárolja a jelszavait, ahol a szkriptjeid a [data.keychain.set](reference/data.md#data.keychain.set) segítségével mentenek. A `contacts` és a `reminders` az első alkalommal hozzáférést kérnek, akárcsak a Pythonistában. A Cove-ban a kontaktazonosítók szövegek, nem számok.

## Személyes adatok a terminálból

Amikor egy terminálos program először olvassa a vágólapot, a kulcskarikát vagy más személyes adatot, a Cove egyszer megkérdezi, hogy a terminálos programok megtehetik-e ezt (lásd az [Alapfogalmak](concepts.md) oldalt).

## Továbblépés a Cove SDK-ra

A Pythonista moduljai gyors módot adnak a régi szkriptek áthozására. Új szkriptekhez a `cove` modul többet tud: naptárak, widgetek, Élő tevékenységek, Parancsok, az eszközön futó modell, időjárás, térképek, Egészség, NFC és még sok más. Kezdd az [Első lépések](getting-started.md) oldallal, vagy keress bármilyen metódust a [referenciában](reference/index.md).

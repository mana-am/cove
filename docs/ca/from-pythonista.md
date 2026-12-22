# Si véns de Pythonista

Cove té mòduls amb els noms i les funcions dels de Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` i `keychain`. Molts scripts de Pythonista s'executen a Cove sense cap canvi.

Aquests mòduls es basen en el Cove SDK (`import cove`), de manera que funcionen allà on funcioni `import cove`. Quan Pythonista pot fer alguna cosa que Cove no pot, la funció llança `NotImplementedError` i indica què cal fer servir en lloc seu. Mai no fingeix que funciona.

## Activa'ls

Executa això una vegada al terminal de Cove:

```sh
python3 -m cove.pythonista
```

A partir d'aleshores, qualsevol script de Python pot fer `import console`, `import dialogs` i la resta. Copia un script de Pythonista a la carpeta de Cove i executa'l.

L'ordre afegeix un fitxer petit, `cove_pythonista.pth`, a la carpeta de paquets del teu Python. En un entorn virtual, executa-la dins de l'entorn. Per tornar a desactivar els mòduls, executa `python3 -m cove.pythonista --remove`.

Per a un sol script, dues línies al principi fan el mateix:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Les diferències principals

- **Python real.** El Python de Cove és CPython amb pip i un terminal. El teu script pot fer servir qualsevol paquet al costat dels mòduls de Pythonista.
- **Sense `ui` ni el `scene` de Pythonista.** El mòdul `ui` de Pythonista i la seva API `scene` no són a Cove. Fes servir `dialogs` i `console` per als diàlegs, o mostra la teva pròpia pàgina web amb [ui.showWebPage](reference/ui.md#ui.showWebPage). Importar `ui` o `scene` llança `ImportError` amb una pista breu.
- **Cancel·lar funciona com a Pythonista.** El botó Cancel·lar d'una alerta (`console.alert`, `input_alert` ...) llança `KeyboardInterrupt`. Un diàleg cancel·lat (`list_dialog`, `form_dialog`, `date_dialog` ...) retorna `None`.
- **Les imatges són imatges PIL.** Les funcions que retornen una imatge donen una imatge PIL, com a Pythonista, sempre que Pillow estigui disponible (Cove Python inclou Pillow de sèrie; en un entorn sense Pillow retornen els bytes del fitxer).
- **Un so cada vegada.** Cove té un sol reproductor. Un so nou substitueix el que s'està reproduint.
- **Els teus propis mòduls van primer.** Python cerca els noms de Pythonista al final, després de tota la resta. Si instal·les un paquet amb pip que té el mateix nom (per exemple `keyboard` o `sound`), o tens un fitxer com `sound.py` al costat del teu script, Python fa servir el teu.

## Cada mòdul

| Pythonista | Funciona a Cove | No funciona |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` amb un índex superior a 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` no fan res | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, i les alertes de `console` | `tint_color` i `icon` dels camps de formulari (s'ignoren) |
| `notification` | `schedule` amb retard, activador per data, repeticions (cada hora, diària, setmanal, mensual), un enllaç, botons i una imatge; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | activadors d'ubicació, botons amb camp de text, un enllaç diferent per botó, sons personalitzats (sona el so per defecte) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | altres àlbums, editar, amagar, marcar com a preferides o eliminar fotos, `get_ui_image`, metadades. `get_assets` i els àlbums contenen les 100 fotos més recents |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` i `stop_updates` s'accepten | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` i `stop_updates` s'accepten | cada lectura triga aproximadament una dècima de segon |
| `sound` | `play_effect` amb un fitxer de so, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` amb durada | sons integrats de Pythonista (`'arcade:Coin_1'`), `pitch` i `pan` (s'ignoren), aturar un enregistrament abans d'hora, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; noms, organització, feina, telèfons, correus electrònics, adreces web i aniversaris | notes, imatges, canviar adreces (es poden llegir), noms fonètics, prefixos i sufixos, noms relacionats, perfils socials, crear o modificar grups |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` amb `save()`, `delete_reminder`, una `Alarm` amb data | crear, canviar el nom o eliminar llistes, alarmes d'ubicació, més d'una alarma |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` obre Safari | el navegador integrat de Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | importar-los indica què cal fer servir en lloc seu |

## Alertes i diàlegs

Aquest script de Pythonista s'executa a Cove sense cap canvi:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Tocar Cancel·lar a `input_alert` llança `KeyboardInterrupt` i atura l'script. Tancar `list_dialog` retorna `None`.

El mateix amb el Cove SDK, on cancel·lar mai no atura l'script:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` i `edit_list_dialog` mostren una petita pàgina web en un full. El botó Fet retorna els valors, i tancar el full retorna `None`.

## Fotos i la càmera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` i `photos.pick_image()` fan servir el selector de fotos del sistema, que no necessita permís. `get_assets()` i `get_screenshots_album()` demanen accés a la fototeca la primera vegada. Els seus recursos són còpies a `~/Cove SDK/Photos`, així que els pots llegir, però no editar-los ni eliminar-los de la fototeca.

Les fotos més recents de la fototeca sovint són HEIC, i Pillow no pot obrir HEIC. Aleshores `Asset.get_image()` ho indica. Les imatges de `pick_image()`, `pick_asset()` i `capture_image()` són JPEG.

## So i veu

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

`Recorder.record()` necessita una durada en segons a Cove, i l'enregistrament dura aquest temps: cridar `stop()` abans del final llança `NotImplementedError`. `recorder.wait()` és un afegit de Cove: espera fins que el fitxer s'ha desat.

`play_effect()` reprodueix un fitxer de so, com ara un `.wav`, `.mp3` o `.m4a` que posis al costat del teu script. Els sons integrats de Pythonista no són a Cove.

## Notificacions

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Un enllaç com `pythonista3://Scripts/log.py?action=run&args=morning` es converteix en una notificació que executa `Scripts/log.py` a Cove quan es toca. El camí es pren de la carpeta de Cove. Qualsevol altre enllaç s'obre tal qual.

## Clauer, contactes i recordatoris

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

El mòdul `keychain` desa les contrasenyes al costat de les que els teus scripts desen amb [data.keychain.set](reference/data.md#data.keychain.set). `contacts` i `reminders` demanen accés la primera vegada, com a Pythonista. A Cove, els identificadors de contacte són text, no números.

## Dades personals des del terminal

La primera vegada que un programa al terminal llegeix el porta-retalls, el Clauer o altres dades personals, Cove et pregunta una vegada si els programes del terminal poden fer-ho (consulta [Conceptes](concepts.md)).

## Passar al Cove SDK

Els mòduls de Pythonista són una manera ràpida de portar scripts antics. Per a scripts nous, el mòdul `cove` pot fer més coses: calendaris, ginys, Activitats en directe, Dreceres, el model integrat al dispositiu, temps, mapes, Salut, NFC i més. Comença amb [Primers passos](getting-started.md), o cerca qualsevol mètode a la [referència](reference/index.md).

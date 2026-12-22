# Fra Pythonista til Cove

Cove har moduler med navnene og funktionerne fra Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` og `keychain`. Mange Pythonista-scripts kører i Cove uden ændringer.

Disse moduler er bygget oven på Cove SDK (`import cove`), så de virker overalt, hvor `import cove` virker. Når Pythonista kan noget, som Cove ikke kan, kaster funktionen `NotImplementedError` og fortæller, hvad du kan bruge i stedet. Den lader aldrig som om, noget virker.

## Slå dem til

Kør dette én gang i Coves terminal:

```sh
python3 -m cove.pythonista
```

Derefter kan ethvert Python-script køre `import console`, `import dialogs` og resten. Kopiér et Pythonista-script ind i Coves mappe, og kør det.

Kommandoen tilføjer en lille fil, `cove_pythonista.pth`, til din Pythons packages-mappe. I et virtuelt miljø skal du køre den inde i miljøet. For at slå modulerne fra igen skal du køre `python3 -m cove.pythonista --remove`.

For et enkelt script gør to linjer øverst det samme:

```python
import cove.pythonista
cove.pythonista.activate()
```

## De vigtigste forskelle

- **Rigtig Python.** Coves Python er CPython med pip og en terminal. Dit script kan bruge enhver pakke side om side med Pythonistas moduler.
- **Intet `ui` og intet Pythonista `scene`.** Pythonistas `ui`-modul og dets `scene`-API findes ikke i Cove. Brug `dialogs` og `console` til dialoger, eller vis din egen webside med [ui.showWebPage](reference/ui.md#ui.showWebPage). Import af `ui` eller `scene` kaster `ImportError` med et kort tip.
- **Annullering virker som i Pythonista.** Knappen Annuller i en advarsel (`console.alert`, `input_alert` ...) kaster `KeyboardInterrupt`. En annulleret dialog (`list_dialog`, `form_dialog`, `date_dialog` ...) returnerer `None`.
- **Billeder er PIL-billeder.** Funktioner, der returnerer et billede, giver et PIL-billede ligesom i Pythonista, når Pillow er tilgængelig (Cove Python inkluderer Pillow som standard; i et miljø uden Pillow returnerer de filens bytes).
- **Én lyd ad gangen.** Cove har én afspiller. En ny lyd erstatter den, der spiller.
- **Dine egne moduler kommer først.** Python leder efter Pythonistas navne til sidst, efter alt andet. Hvis du installerer en pakke med pip, der har samme navn (for eksempel `keyboard` eller `sound`), eller har en fil som `sound.py` liggende ved siden af dit script, bruger Python din.

## Alle moduler

| Pythonista | Virker i Cove | Virker ikke |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` med et indeks over 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` gør ingenting | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, og advarslerne fra `console` | `tint_color` og `icon` på formularfelter (ignoreres) |
| `notification` | `schedule` med en forsinkelse, en datoudløser, gentagelser (hver time, dagligt, ugentligt, månedligt), et link, knapper og ét billede; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | lokalitetsudløsere, knapper med et tekstfelt, forskellige links pr. knap, brugerdefinerede lyde (standardlyden afspilles) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | andre album, redigering, skjul, favoritter eller sletning af fotos, `get_ui_image`, metadata. `get_assets` og albummerne indeholder de nyeste 100 fotos |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` og `stop_updates` accepteres | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` og `stop_updates` accepteres | hver måling tager cirka en tiendedel af et sekund |
| `sound` | `play_effect` med en lydfil, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` med en varighed | Pythonistas indbyggede lyde (`'arcade:Coin_1'`), `pitch` og `pan` (ignoreres), at stoppe en optagelse før tid, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; navne, organisation, job, telefonnumre, e-mails, webadresser og fødselsdage | noter, billeder, ændring af adresser (de kan læses), fonetiske navne, præfikser og suffikser, relaterede navne, sociale profiler, oprettelse eller ændring af grupper |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` med `save()`, `delete_reminder`, én `Alarm` med en dato | oprettelse, omdøbning eller sletning af lister, lokalitetsalarmer, mere end én alarm |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` åbner Safari | Pythonistas indbyggede browser |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | import af dem fortæller, hvad du skal bruge i stedet |

## Advarsler og dialoger

Dette Pythonista-script kører i Cove uden ændringer:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Tryk på Annuller i `input_alert` kaster `KeyboardInterrupt` og stopper scriptet. Lukning af `list_dialog` returnerer `None`.

Det samme med Cove SDK, hvor Annuller aldrig stopper scriptet:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` og `edit_list_dialog` viser en lille webside i et ark. Knappen OK returnerer værdierne, og lukning af arket returnerer `None`.

## Fotos og kamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` og `photos.pick_image()` bruger systemets fotovælger, som ikke kræver tilladelse. `get_assets()` og `get_screenshots_album()` beder om adgang til fotobiblioteket første gang. Deres aktiver er kopier i `~/Cove SDK/Photos`, så du kan læse dem, men ikke redigere eller slette dem i biblioteket.

De nyeste fotos i biblioteket er ofte HEIC, og Pillow kan ikke åbne HEIC. `Asset.get_image()` giver derefter besked om det. Billeder fra `pick_image()`, `pick_asset()` og `capture_image()` er JPEG.

## Lyd og tale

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

`Recorder.record()` kræver en varighed i sekunder i Cove, og optagelsen kører så længe: `stop()` før slutningen kaster `NotImplementedError`. `recorder.wait()` er en Cove-tilføjelse: den venter, indtil filen er gemt.

`play_effect()` afspiller en lydfil, såsom en `.wav`, `.mp3` eller `.m4a`, du lægger ved siden af dit script. Pythonistas indbyggede lyde findes ikke i Cove.

## Notifikationer

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Et link som `pythonista3://Scripts/log.py?action=run&args=morning` bliver til en notifikation, der kører `Scripts/log.py` i Cove, når der trykkes på den. Stien tages fra Coves mappe. Alle andre links åbnes, som de er.

## Nøglering, kontakter og påmindelser

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

`keychain`-modulet gemmer sine adgangskoder ved siden af dem, dine scripts gemmer med [data.keychain.set](reference/data.md#data.keychain.set). `contacts` og `reminders` beder om adgang første gang, ligesom i Pythonista. I Cove er kontakt-id'er tekst, ikke tal.

## Personlige data fra terminalen

Første gang et program i terminalen læser udklipsholderen, nøgleringen eller andre personlige data, spørger Cove dig én gang, om terminalprogrammer må gøre det (se [Koncepter](concepts.md)).

## Videre til Cove SDK

Pythonistas moduler er en hurtig måde at flytte gamle scripts over på. Til nye scripts kan `cove`-modulet mere: kalendere, widgets, Liveaktiviteter, Genveje, modellen på enheden, vejr, kort, Sundhed, NFC og mere. Start med [Kom godt i gang](getting-started.md), eller find enhver metode i [referencen](reference/index.md).

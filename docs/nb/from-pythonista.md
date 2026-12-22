# Komme fra Pythonista

Cove har moduler med navnene og funksjonene fra Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` og `keychain`. Mange Pythonista-skript kjører uendret i Cove.

Disse modulene er bygget på Cove SDK (`import cove`), så de fungerer overalt der `import cove` fungerer. Når Pythonista kan gjøre noe Cove ikke kan, kaster funksjonen `NotImplementedError` og sier hva du kan bruke i stedet. Den later aldri som om den fungerer.

## Slå dem på

Kjør dette én gang i terminalen i Cove:

```sh
python3 -m cove.pythonista
```

Fra da av kan ethvert Python-skript kjøre `import console`, `import dialogs` og resten. Kopier et Pythonista-skript inn i mappen til Cove og kjør det.

Kommandoen legger til en liten fil, `cove_pythonista.pth`, i pakkemappen til Python. I et virtuelt miljø kjører du den inne i miljøet. For å slå av modulene igjen kjører du `python3 -m cove.pythonista --remove`.

For et enkelt skript gjør to linjer øverst det samme:

```python
import cove.pythonista
cove.pythonista.activate()
```

## De viktigste forskjellene

- **Ekte Python.** Python i Cove er CPython med pip og en terminal. Skriptet ditt kan bruke hvilken som helst pakke sammen med Pythonistas moduler.
- **Ingen `ui` og ingen Pythonista `scene`.** Pythonistas `ui`-modul og `scene`-API-et finnes ikke i Cove. Bruk `dialogs` og `console` til dialoger, eller vis din egen nettside med [ui.showWebPage](reference/ui.md#ui.showWebPage). Å importere `ui` eller `scene` kaster `ImportError` med et kort hint.
- **Avbryt fungerer som i Pythonista.** Avbryt-knappen i et varsel (`console.alert`, `input_alert` ...) kaster `KeyboardInterrupt`. En avbrutt dialog (`list_dialog`, `form_dialog`, `date_dialog` ...) returnerer `None`.
- **Bilder er PIL-bilder.** Funksjoner som returnerer et bilde, gir et PIL-bilde, som i Pythonista, når Pillow er tilgjengelig (Cove Python inkluderer Pillow som standard; i et miljø uten Pillow gir de filens byte).
- **Én lyd om gangen.** Cove har én spiller. En ny lyd erstatter den som spilles av.
- **Dine egne moduler kommer først.** Python leter etter Pythonistas navn sist, etter alt annet. Hvis du installerer en pakke med pip som har samme navn (for eksempel `keyboard` eller `sound`), eller har en fil som `sound.py` ved siden av skriptet ditt, bruker Python din.

## Alle moduler

| Pythonista | Fungerer i Cove | Fungerer ikke |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` med indeks over 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` gjør ingenting | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, og varslene fra `console` | `tint_color` og `icon` på skjemafelt (ignoreres) |
| `notification` | `schedule` med forsinkelse, datoutløser, gjentakelser (hver time, daglig, ukentlig, månedlig), lenke, knapper og ett bilde; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | posisjonsutløsere, knapper med tekstfelt, forskjellig lenke per knapp, egendefinerte lyder (standardlyden spilles) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | andre albumer, redigering, skjuling, favorittmerking eller sletting av bilder, `get_ui_image`, metadata. `get_assets` og albumene inneholder de 100 nyeste bildene |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` og `stop_updates` godtas | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` og `stop_updates` godtas | hver avlesning tar omtrent et tidels sekund |
| `sound` | `play_effect` med en lydfil, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` med varighet | Pythonistas innebygde lyder (`'arcade:Coin_1'`), `pitch` og `pan` (ignoreres), å stoppe et opptak tidlig, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; navn, organisasjon, jobb, telefonnumre, e-postadresser, nettadresser og bursdager | notater, bilder, endring av adresser (de kan leses), fonetiske navn, prefikser og suffikser, relaterte navn, sosiale profiler, oppretting eller endring av grupper |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` med `save()`, `delete_reminder`, én `Alarm` med dato | oppretting, navneendring eller sletting av lister, posisjonsalarmer, mer enn én alarm |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` åpner Safari | Pythonistas innebygde nettleser |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | å importere dem sier hva du kan bruke i stedet |

## Varsler og dialoger

Dette Pythonista-skriptet kjører uendret i Cove:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Å trykke på Avbryt i `input_alert` kaster `KeyboardInterrupt` og stopper skriptet. Å lukke `list_dialog` returnerer `None`.

Det samme med Cove SDK, der Avbryt aldri stopper skriptet:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` og `edit_list_dialog` viser en liten nettside i et ark. Ferdig-knappen returnerer verdiene, og å lukke arket returnerer `None`.

## Bilder og kameraet

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` og `photos.pick_image()` bruker systemets bildevelger, som ikke krever tillatelse. `get_assets()` og `get_screenshots_album()` ber om tilgang til bildebiblioteket første gang. Ressursene deres er kopier i `~/Cove SDK/Photos`, så du kan lese dem, men ikke redigere eller slette dem i biblioteket.

De nyeste bildene i biblioteket er ofte HEIC, og Pillow kan ikke åpne HEIC. `Asset.get_image()` sier da fra om det. Bilder fra `pick_image()`, `pick_asset()` og `capture_image()` er JPEG.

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

`Recorder.record()` trenger en varighet i sekunder i Cove, og opptaket varer så lenge: `stop()` før slutten kaster `NotImplementedError`. `recorder.wait()` er et tillegg i Cove: den venter til filen er lagret.

`play_effect()` spiller av en lydfil, for eksempel en `.wav`, `.mp3` eller `.m4a` som du legger ved siden av skriptet ditt. Pythonistas innebygde lyder finnes ikke i Cove.

## Varsler

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

En lenke som `pythonista3://Scripts/log.py?action=run&args=morning` blir et varsel som kjører `Scripts/log.py` i Cove når du trykker på det. Banen tas fra mappen til Cove. Alle andre lenker åpnes som de er.

## Nøkkelring, kontakter og påminnelser

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

`keychain`-modulen lagrer passordene sine ved siden av dem skriptene dine lagrer med [data.keychain.set](reference/data.md#data.keychain.set). `contacts` og `reminders` ber om tilgang første gang, som i Pythonista. I Cove er kontakt-ID-er tekst, ikke tall.

## Personopplysninger fra terminalen

Første gang et program i terminalen leser utklippstavlen, nøkkelringen eller andre personopplysninger, spør Cove deg én gang om terminalprogrammer får gjøre det (se [Konsepter](concepts.md)).

## Gå videre til Cove SDK

Pythonistas moduler er en rask måte å få over gamle skript på. For nye skript kan `cove`-modulen gjøre mer: kalendere, widgeter, Live-aktiviteter, Snarveier, modellen på enheten, vær, kart, Helse, NFC og mer. Start med [Kom i gang](getting-started.md), eller finn en hvilken som helst metode i [referansen](reference/index.md).

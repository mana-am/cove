# Att komma från Pythonista

Cove har moduler med samma namn och funktioner som Pythonistas: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` och `keychain`. Många Pythonista-skript körs i Cove utan ändringar.

Dessa moduler bygger på Cove SDK (`import cove`), så de fungerar överallt där `import cove` fungerar. När Pythonista kan göra något som Cove inte kan, genererar funktionen `NotImplementedError` och talar om vad du ska använda istället. Den låtsas aldrig att det fungerar.

## Aktivera dem

Kör detta en gång i Coves terminal:

```sh
python3 -m cove.pythonista
```

Från och med då kan varje Python-skript köra `import console`, `import dialogs` och resten. Kopiera ett Pythonista-skript till Coves mapp och kör det.

Kommandot lägger till en liten fil, `cove_pythonista.pth`, i din Python-paketmapp. I en virtuell miljö kör du det inuti miljön. För att stänga av modulerna igen, kör `python3 -m cove.pythonista --remove`.

För ett enskilt skript gör två rader överst samma sak:

```python
import cove.pythonista
cove.pythonista.activate()
```

## De viktigaste skillnaderna

- **Riktig Python.** Coves Python är CPython med pip och en terminal. Ditt skript kan använda vilket paket som helst vid sidan av Pythonistas moduler.
- **Inget `ui` och inget Pythonista `scene`.** Pythonistas `ui`-modul och dess `scene`-API finns inte i Cove. Använd `dialogs` och `console` för dialogrutor, eller visa din egen webbsida med [ui.showWebPage](reference/ui.md#ui.showWebPage). Att importera `ui` eller `scene` genererar `ImportError` med en kort ledtråd.
- **Avbryt fungerar som i Pythonista.** En avbryt-knapp i en varningsruta (`console.alert`, `input_alert` ...) genererar `KeyboardInterrupt`. En avbruten dialogruta (`list_dialog`, `form_dialog`, `date_dialog` ...) returnerar `None`.
- **Bilder är PIL-bilder.** Funktioner som returnerar en bild ger en PIL-bild, precis som i Pythonista, när Pillow är tillgängligt (Cove Python inkluderar Pillow från start; i en miljö utan Pillow ger de filens byte).
- **Ett ljud i taget.** Cove har en spelare. Ett nytt ljud ersätter det som spelas.
- **Dina egna moduler kommer först.** Python letar efter Pythonistas namn sist, efter allt annat. Om du installerar ett paket med pip som har samma namn (till exempel `keyboard` eller `sound`), eller har en fil som `sound.py` bredvid ditt skript, använder Python din.

## Varje modul

| Pythonista | Fungerar i Cove | Fungerar inte |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` med ett index över 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` gör ingenting | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, samt varningsrutorna från `console` | `tint_color` och `icon` för formulärfält (ignoreras) |
| `notification` | `schedule` med fördröjning, datumutlösare, upprepningar (varje timme, dagligen, veckovis, månadsvis), en länk, knappar och en bild; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | platsutlösare, knappar med textfält, olika länkar per knapp, anpassade ljud (standardljudet spelas) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | andra album, redigering, dölja, favoritmarkera eller radera bilder, `get_ui_image`, metadata. `get_assets` och albumen innehåller de 100 senaste bilderna |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` och `stop_updates` accepteras | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` och `stop_updates` accepteras | varje avläsning tar ungefär en tiondels sekund |
| `sound` | `play_effect` med en ljudfil, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` med en längd | Pythonistas inbyggda ljud (`'arcade:Coin_1'`), `pitch` och `pan` (ignoreras), att stoppa en inspelning i förtid, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; namn, organisation, jobb, telefonnummer, e-postadresser, webbadresser och födelsedagar | anteckningar, bilder, ändring av adresser (de kan läsas), fonetiska namn, prefix och suffix, relaterade namn, sociala profiler, att skapa eller ändra grupper |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` med `save()`, `delete_reminder`, ett `Alarm` med ett datum | att skapa, byta namn på eller radera listor, platslarm, fler än ett larm |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` öppnar Safari | Pythonistas inbyggda webbläsare |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | att importera dem talar om vad du ska använda istället |

## Varningsrutor och dialogrutor

Detta Pythonista-skript körs i Cove utan ändringar:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Att trycka på Avbryt i `input_alert` genererar `KeyboardInterrupt` och stoppar skriptet. Att stänga `list_dialog` returnerar `None`.

Samma sak med Cove SDK, där Avbryt aldrig stoppar skriptet:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` och `edit_list_dialog` visar en liten webbsida i ett blad. Dess Klar-knapp returnerar värdena, och att stänga bladet returnerar `None`.

## Bilder och kameran

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` och `photos.pick_image()` använder systemets bildväljare, vilket inte kräver någon behörighet. `get_assets()` och `get_screenshots_album()` ber om åtkomst till bildbiblioteket första gången. Deras resurser är kopior i `~/Cove SDK/Photos`, så du kan läsa dem, men inte redigera eller radera dem i biblioteket.

De senaste bilderna i biblioteket är ofta i HEIC-format, och Pillow kan inte öppna HEIC. `Asset.get_image()` meddelar då detta. Bilder från `pick_image()`, `pick_asset()` och `capture_image()` är i JPEG-format.

## Ljud och tal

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

`Recorder.record()` behöver en längd i sekunder i Cove, och inspelningen pågår så länge: `stop()` före slutet genererar `NotImplementedError`. `recorder.wait()` är ett tillägg i Cove: det väntar tills filen är sparad.

`play_effect()` spelar en ljudfil, till exempel en `.wav`, `.mp3` eller `.m4a` som du lägger bredvid ditt skript. Pythonistas inbyggda ljud finns inte i Cove.

## Notiser

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

En länk som `pythonista3://Scripts/log.py?action=run&args=morning` blir en notis som kör `Scripts/log.py` i Cove när man trycker på den. Sökvägen tas från Coves mapp. Alla andra länkar öppnas som de är.

## Nyckelring, kontakter och påminnelser

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Modulen keychain sparar sina lösenord bredvid de som dina skript sparar med [data.keychain.set](reference/data.md#data.keychain.set). `contacts` och `reminders` ber om åtkomst första gången, precis som i Pythonista. I Cove är kontakt-id:n text, inte siffror.

## Personuppgifter från terminalen

Första gången ett program i terminalen läser urklipp, nyckelringen eller andra personuppgifter frågar Cove dig en gång om terminalprogram får göra det (se [Koncept](concepts.md)).

## Gå vidare till Cove SDK

Pythonistas moduler är ett snabbt sätt att flytta över gamla skript. För nya skript kan modulen `cove` göra mer: kalendrar, widgetar, Liveaktiviteter, Genvägar, modellen på enheten, väder, kartor, Hälsa, NFC och mycket mer. Börja med [Kom igång](getting-started.md), eller hitta valfri metod i [referensen](reference/index.md).

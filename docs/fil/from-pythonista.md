# Mula sa Pythonista

May mga module ang Cove na may kaparehong pangalan at function ng sa Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` at `keychain`. Maraming Pythonista script ang gumagana sa Cove nang walang binabago.

Nakabatay ang mga module na ito sa Cove SDK (`import cove`), kaya gumagana ang mga ito saanman gumagana ang `import cove`. Kapag may nagagawa ang Pythonista na hindi kaya ng Cove, maglalabas ang function ng `NotImplementedError` at sasabihin kung ano ang dapat gamitin sa halip. Hindi ito nagkukunwaring gumagana.

## I-on ang mga ito

Patakbuhin ito nang isang beses sa terminal ng Cove:

```sh
python3 -m cove.pythonista
```

Mula noon, maaari nang mag-`import console`, `import dialogs` at iba pa ang bawat Python script. Kopyahin ang isang Pythonista script sa folder ng Cove at patakbuhin ito.

Nagdaragdag ang command na ito ng maliit na file, ang `cove_pythonista.pth`, sa packages folder ng iyong Python. Sa isang virtual environment, patakbuhin ito sa loob ng environment. Para i-off muli ang mga module, patakbuhin ang `python3 -m cove.pythonista --remove`.

Para sa iisang script lang, pareho ang nagagawa ng dalawang linyang ito sa itaas:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Mga pangunahing pagkakaiba

- **Totoong Python.** Ang Python ng Cove ay CPython na may pip at terminal. Puwedeng gumamit ang script mo ng kahit anong package kasama ng mga module ng Pythonista.
- **Walang `ui` at walang `scene` ng Pythonista.** Wala sa Cove ang `ui` module ng Pythonista at ang `scene` API nito. Gamitin ang `dialogs` at `console` para sa mga dialog, o magpakita ng sarili mong web page gamit ang [ui.showWebPage](reference/ui.md#ui.showWebPage). Ang pag-import ng `ui` o `scene` ay maglalabas ng `ImportError` na may maikling pahiwatig.
- **Gumagana ang Cancel tulad ng sa Pythonista.** Ang Cancel button ng isang alert (`console.alert`, `input_alert` ...) ay naglalabas ng `KeyboardInterrupt`. Ang kinanselang dialog (`list_dialog`, `form_dialog`, `date_dialog` ...) ay nagbabalik ng `None`.
- **PIL image ang mga larawan.** Ang mga function na nagbabalik ng larawan ay nagbibigay ng PIL image, tulad ng sa Pythonista, tuwing available ang Pillow (may kasamang Pillow ang Cove Python; sa environment na walang Pillow, ibinibigay nito ang bytes ng file).
- **Isang tunog lang nang sabay-sabay.** May isang player lang ang Cove. Pinapalitan ng bagong tunog ang kasalukuyang tumutugtog.
- **Nauuna ang sarili mong mga module.** Pinakahuling hinahanap ng Python ang mga pangalan ng Pythonista, pagkatapos ng lahat. Kung mag-i-install ka ng package gamit ang pip na may parehong pangalan (halimbawa `keyboard` o `sound`), o may file kang `sound.py` sa tabi ng script mo, ang sa iyo ang gagamitin ng Python.

## Bawat module

| Pythonista | Gumagana sa Cove | Hindi gumagana |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` na may index na lampas sa 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; walang ginagawa ang `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, at ang mga alert mula sa `console` | ang `tint_color` at `icon` ng mga form field (hindi pinapansin) |
| `notification` | `schedule` na may delay, date trigger, pag-uulit (oras-oras, araw-araw, lingguhan, buwanan), link, mga button at isang larawan; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | mga location trigger, mga button na may text field, magkaibang link bawat button, mga custom na tunog (default na tunog ang tumutugtog) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | ibang mga album, pag-edit, pagtatago, pag-favorite o pagbura ng mga larawan, `get_ui_image`, metadata. Hawak ng `get_assets` at mga album ang pinakabagong 100 larawan |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; tinatanggap ang `start_updates` at `stop_updates` | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; tinatanggap ang `start_updates` at `stop_updates` | bawat pagbasa ay tumatagal nang humigit-kumulang ikasampung bahagi ng isang segundo |
| `sound` | `play_effect` na may sound file, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` na may haba | mga built-in na tunog ng Pythonista (`'arcade:Coin_1'`), `pitch` at `pan` (hindi pinapansin), maagang pagtigil ng recording, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; mga pangalan, organisasyon, trabaho, telepono, email, web address at kaarawan | mga tala, larawan, pagbabago ng address (nababasa lang ang mga ito), phonetic names, mga prefix at suffix, mga kaugnay na pangalan, social profile, paggawa o pagbabago ng mga grupo |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` na may `save()`, `delete_reminder`, isang `Alarm` na may petsa | paggawa, pagpapalit ng pangalan o pagbura ng mga listahan, mga location alarm, higit sa isang alarm |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | binubuksan ng `webbrowser.open(url)` ang Safari | built-in na browser ng Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | sinasabi ng pag-import sa kanila kung ano ang gagamitin sa halip |

## Mga alert at dialog

Gumagana ang Pythonista script na ito sa Cove nang walang binabago:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Ang pag-tap sa Cancel sa `input_alert` ay naglalabas ng `KeyboardInterrupt` at pinapatigil ang script. Ang pagsasara ng `list_dialog` ay nagbabalik ng `None`.

Ganito rin sa Cove SDK, kung saan hindi kailanman pinapatigil ng Cancel ang script:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

Nagpapakita ang `form_dialog`, `text_dialog` at `edit_list_dialog` ng maliit na web page sa isang sheet. Ibinabalik ng Done button nito ang mga value, at nagbabalik ng `None` ang pagsasara ng sheet.

## Mga larawan at camera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

Ginagamit ng `photos.pick_asset()` at `photos.pick_image()` ang system photo picker, na hindi nangangailangan ng pahintulot. Humihingi ng access sa photo library sa unang pagkakataon ang `get_assets()` at `get_screenshots_album()`. Ang mga asset nila ay mga kopya sa `~/Cove SDK/Photos`, kaya nababasa mo ang mga ito, ngunit hindi mo mae-edit o mabubura sa library.

Madalas na HEIC ang mga pinakabagong larawan sa library, at hindi kayang buksan ng Pillow ang HEIC. Sasabihin ito ng `Asset.get_image()`. JPEG ang mga larawang galing sa `pick_image()`, `pick_asset()` at `capture_image()`.

## Tunog at pananalita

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

Kailangan ng `Recorder.record()` ng haba sa segundo sa Cove, at tatagal ang recording nang ganoon katagal: maglalabas ng `NotImplementedError` ang `stop()` bago matapos. Idinagdag ng Cove ang `recorder.wait()`: naghihintay ito hanggang ma-save ang file.

Nagpapatugtog ang `play_effect()` ng sound file, tulad ng `.wav`, `.mp3` o `.m4a` na nilagay mo sa tabi ng script mo. Wala sa Cove ang mga built-in na tunog ng Pythonista.

## Mga notification

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Ang isang link tulad ng `pythonista3://Scripts/log.py?action=run&args=morning` ay nagiging notification na nagpapatakbo ng `Scripts/log.py` sa Cove kapag na-tap. Kinukuha ang path mula sa folder ng Cove. Ang iba pang link ay bubukas nang walang pagbabago.

## Keychain, contacts at reminders

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Itinatabi ng keychain module ang mga password nito katabi ng mga sini-save ng mga script mo gamit ang [data.keychain.set](reference/data.md#data.keychain.set). Humihingi ng access sa unang pagkakataon ang `contacts` at `reminders`, tulad ng sa Pythonista. Sa Cove, text ang mga contact id, hindi numero.

## Personal na data mula sa terminal

Sa unang pagkakataon na magbasa ang isang program sa terminal ng clipboard, keychain o iba pang personal na data, tatanungin ka ng Cove nang isang beses kung pinapayagan ang mga terminal program na gawin iyon (tingnan ang [Mga Konsepto](concepts.md)).

## Paglipat sa Cove SDK

Mabilis na paraan ang mga module ng Pythonista para mailipat ang mga lumang script. Para sa mga bagong script, mas maraming magagawa ang `cove` module: mga kalendaryo, widget, Live Activities, Shortcuts, on-device model, panahon, mapa, Health, NFC at iba pa. Magsimula sa [Pagsisimula](getting-started.md), o maghanap ng kahit anong method sa [reperensya](reference/index.md).

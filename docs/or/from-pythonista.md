# Pythonista ରୁ ଆସିବା

Cove ରେ Pythonista ର ନାମ ଏବଂ ଫଙ୍କସନ୍ ସହିତ ମଡ୍ୟୁଲ୍ ଅଛି: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` ଏବଂ `keychain`। ଅନେକ Pythonista ସ୍କ୍ରିପ୍ଟ ବିନା କୌଣସି ପରିବର୍ତ୍ତନରେ Cove ରେ ଚାଲେ।

ଏହି ମଡ୍ୟୁଲ୍‌ଗୁଡ଼ିକ Cove SDK (`import cove`) ଉପରେ ନିର୍ମିତ, ତେଣୁ ଯେଉଁଠାରେ `import cove` କାମ କରେ ସେଠାରେ ଏଗୁଡ଼ିକ କାମ କରେ। ଯେତେବେଳେ Pythonista କିଛି କରିପାରେ ଯାହା Cove କରିପାରିବ ନାହିଁ, ଫଙ୍କସନ୍ `NotImplementedError` ଉଠାଏ ଏବଂ ତାହା ବଦଳରେ କ'ଣ ବ୍ୟବହାର କରିବାକୁ ହେବ ତାହା କୁହେ। ଏହା କେବେବି କାମ କରିବାର ଅଭିନୟ କରେ ନାହିଁ।

## ସେଗୁଡ଼ିକୁ ଚାଲୁ କରନ୍ତୁ

Cove ର ଟର୍ମିନାଲରେ ଏହାକୁ ଥରେ ଚଲାନ୍ତୁ:

```sh
python3 -m cove.pythonista
```

ସେବେଠାରୁ, ପ୍ରତ୍ୟେକ Python ସ୍କ୍ରିପ୍ଟ `import console`, `import dialogs` ଏବଂ ବାକିଗୁଡ଼ିକୁ ଇମ୍ପୋର୍ଟ କରିପାରିବ। Cove ର ଫୋଲ୍ଡରରେ ଏକ Pythonista ସ୍କ୍ରିପ୍ଟ କପି କରନ୍ତୁ ଏବଂ ଏହାକୁ ଚଲାନ୍ତୁ।

ଏହି କମାଣ୍ଡ ଆପଣଙ୍କ Python ର ପ୍ୟାକେଜ୍ ଫୋଲ୍ଡରରେ ଏକ ଛୋଟ ଫାଇଲ୍ `cove_pythonista.pth` ଯୋଡ଼େ। ଏକ ଭର୍ଚୁଆଲ୍ ପରିବେଶରେ, ଏହାକୁ ପରିବେଶ ଭିତରେ ଚଲାନ୍ତୁ। ମଡ୍ୟୁଲ୍‌ଗୁଡ଼ିକୁ ପୁଣି ବନ୍ଦ କରିବାକୁ, `python3 -m cove.pythonista --remove` ଚଲାନ୍ତୁ।

ଗୋଟିଏ ସ୍କ୍ରିପ୍ଟ ପାଇଁ, ଉପରେ ଦୁଇଟି ଧାଡ଼ି ସମାନ କାମ କରେ:

```python
import cove.pythonista
cove.pythonista.activate()
```

## ମୁଖ୍ୟ ପାର୍ଥକ୍ୟଗୁଡ଼ିକ

- **ପ୍ରକୃତ Python।** Cove ର Python ହେଉଛି pip ଏବଂ ଏକ ଟର୍ମିନାଲ୍ ସହିତ CPython। ଆପଣଙ୍କ ସ୍କ୍ରିପ୍ଟ Pythonista ର ମଡ୍ୟୁଲ୍ ପାଖରେ ଯେକୌଣସି ପ୍ୟାକେଜ୍ ବ୍ୟବହାର କରିପାରିବ।
- **କୌଣସି `ui` ଏବଂ Pythonista `scene` ନାହିଁ।** Pythonista ର `ui` ମଡ୍ୟୁଲ୍ ଏବଂ ଏହାର `scene` API Cove ରେ ନାହିଁ। ଡାଏଲଗ୍ ପାଇଁ `dialogs` ଏବଂ `console` ବ୍ୟବହାର କରନ୍ତୁ, କିମ୍ବା [ui.showWebPage](reference/ui.md#ui.showWebPage) ସହିତ ଆପଣଙ୍କ ନିଜସ୍ୱ ୱେବ୍ ପୃଷ୍ଠା ଦେଖାନ୍ତୁ। `ui` କିମ୍ବା `scene` ଇମ୍ପୋର୍ଟ କଲେ ଏକ ଛୋଟ ସୂଚନା ସହିତ `ImportError` ଉଠେ।
- **Pythonista ପରି Cancel କାମ କରେ।** ଏକ ଆଲର୍ଟର Cancel ବଟନ୍ (`console.alert`, `input_alert` ...) `KeyboardInterrupt` ଉଠାଏ। ଏକ ବାତିଲ୍ ହୋଇଥିବା ଡାଏଲଗ୍ (`list_dialog`, `form_dialog`, `date_dialog` ...) `None` ଫେରାଏ।
- **ଛବିଗୁଡ଼ିକ PIL ଛବି ଅଟେ।** ଯେତେବେଳେ Pillow ଉପଲବ୍ଧ ଥାଏ (Cove Python ରେ ପୂର୍ବରୁ Pillow ଅନ୍ତର୍ଭୁକ୍ତ ଥାଏ; Pillow ବିନା ଏକ ପରିବେଶରେ ସେଗୁଡ଼ିକ ଫାଇଲର ବାଇଟ୍ ଦିଏ), ସେତେବେଳେ ଚିତ୍ର ଫେରାଉଥିବା ଫଙ୍କସନ୍‌ଗୁଡ଼ିକ Pythonista ପରି ଏକ PIL ଛବି ଦିଅନ୍ତି।
- **ଥରକେ ଗୋଟିଏ ଶବ୍ଦ।** Cove ରେ ଗୋଟିଏ ପ୍ଲେୟାର ଅଛି। ଏକ ନୂଆ ଶବ୍ଦ ଚାଲୁଥିବା ଶବ୍ଦକୁ ବଦଳାଇ ଦିଏ।
- **ଆପଣଙ୍କ ନିଜସ୍ୱ ମଡ୍ୟୁଲ୍ ପ୍ରଥମେ ଆସେ।** Python ଅନ୍ୟ ସବୁକିଛି ପରେ ଶେଷରେ Pythonista ର ନାମ ଖୋଜେ। ଯଦି ଆପଣ pip ସହିତ ସମାନ ନାମ ଥିବା ଏକ ପ୍ୟାକେଜ୍ ଇନଷ୍ଟଲ୍ କରନ୍ତି (ଉଦାହରଣ ସ୍ୱରୂପ `keyboard` କିମ୍ବା `sound`), କିମ୍ବା ଆପଣଙ୍କ ସ୍କ୍ରିପ୍ଟ ପାଖରେ `sound.py` ପରି ଏକ ଫାଇଲ୍ ରଖନ୍ତି, ତେବେ Python ଆପଣଙ୍କର ବ୍ୟବହାର କରେ।

## ପ୍ରତ୍ୟେକ ମଡ୍ୟୁଲ୍

| Pythonista | Cove ରେ କାମ କରେ | କାମ କରେ ନାହିଁ |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | 0 ରୁ ଅଧିକ ଇଣ୍ଡେକ୍ସ ସହିତ `get_image(idx)` |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` କିଛି କରନ୍ତି ନାହିଁ | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, ଏବଂ `console` ରୁ ଆଲର୍ଟଗୁଡ଼ିକ | ଫର୍ମ ଫିଲ୍ଡଗୁଡ଼ିକର `tint_color` ଏବଂ `icon` (ଅଣଦେଖା କରାଯାଏ) |
| `notification` | ବିଳମ୍ବ, ତାରିଖ ଟ୍ରିଗର, ପୁନରାବୃତ୍ତି (ଘଣ୍ଟା ପ୍ରତି, ଦୈନିକ, ସାପ୍ତାହିକ, ମାସିକ), ଏକ ଲିଙ୍କ୍, ବଟନ୍ ଏବଂ ଗୋଟିଏ ଚିତ୍ର ସହିତ `schedule`; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | ଅବସ୍ଥାନ ଟ୍ରିଗର, ଟେକ୍ସ୍ଟ ଫିଲ୍ଡ ସହିତ ବଟନ୍, ପ୍ରତି ବଟନ୍ ପାଇଁ ଏକ ଭିନ୍ନ ଲିଙ୍କ୍, କଷ୍ଟମ୍ ଶବ୍ଦ (ଡିଫଲ୍ଟ ଶବ୍ଦ ବାଜେ) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | ଅନ୍ୟ ଆଲବମ୍, ଏଡିଟିଂ, ଲୁଚାଇବା, ପ୍ରିୟ କରିବା କିମ୍ବା ଫଟୋ ଡିଲିଟ୍ କରିବା, `get_ui_image`, ମେଟାଡାଟା। `get_assets` ଏବଂ ଆଲବମ୍‌ଗୁଡ଼ିକରେ ସବୁଠାରୁ ନୂଆ 100ଟି ଫଟୋ ରହେ |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` ଏବଂ `stop_updates` ଗ୍ରହଣ କରାଯାଏ | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` ଏବଂ `stop_updates` ଗ୍ରହଣ କରାଯାଏ | ପ୍ରତ୍ୟେକ ରିଡିଂ ପ୍ରାୟ ଏକ ସେକେଣ୍ଡର ଦଶମାଂଶ ସମୟ ନିଏ |
| `sound` | ଏକ ଶବ୍ଦ ଫାଇଲ୍ ସହିତ `play_effect`, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, ଲମ୍ବ ସହିତ `Recorder` | Pythonista ର ବିଲ୍ଟ-ଇନ୍ ଶବ୍ଦ (`'arcade:Coin_1'`), `pitch` ଏବଂ `pan` (ଅଣଦେଖା କରାଯାଏ), ରେକର୍ଡିଂ ଶୀଘ୍ର ବନ୍ଦ କରିବା, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; ନାମ, ସଂଗଠନ, ଚାକିରି, ଫୋନ୍, ଇମେଲ୍, ୱେବ୍ ଠିକଣା ଏବଂ ଜନ୍ମଦିନ | ନୋଟ୍, ଚିତ୍ର, ଠିକଣା ପରିବର୍ତ୍ତନ (ସେଗୁଡ଼ିକୁ ପଢ଼ିହେବ), ଫୋନେଟିକ୍ ନାମ, ଉପସର୍ଗ ଏବଂ ପ୍ରତ୍ୟୟ, ସମ୍ବନ୍ଧିତ ନାମ, ସୋସିଆଲ୍ ପ୍ରୋଫାଇଲ୍, ଗ୍ରୁପ୍ ତିଆରି କିମ୍ବା ପରିବର୍ତ୍ତନ |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `save()` ସହିତ `Reminder`, `delete_reminder`, ତାରିଖ ସହିତ ଗୋଟିଏ `Alarm` | ତାଲିକା ତିଆରି, ନାମ ପରିବର୍ତ୍ତନ କିମ୍ବା ଡିଲିଟ୍ କରିବା, ଅବସ୍ଥାନ ଆଲାର୍ମ, ଗୋଟିଏରୁ ଅଧିକ ଆଲାର୍ମ |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` Safari ଖୋଲେ | Pythonista ର ବିଲ୍ଟ-ଇନ୍ ବ୍ରାଉଜର୍ |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | ସେଗୁଡ଼ିକୁ ଇମ୍ପୋର୍ଟ କଲେ ତାହା ବଦଳରେ କ'ଣ ବ୍ୟବହାର କରିବାକୁ ହେବ ତାହା କୁହେ |

## ଆଲର୍ଟ ଏବଂ ଡାଏଲଗ୍

ଏହି Pythonista ସ୍କ୍ରିପ୍ଟ ବିନା କୌଣସି ପରିବର୍ତ୍ତନରେ Cove ରେ ଚାଲେ:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert` ରେ Cancel ଟ୍ୟାପ୍ କଲେ `KeyboardInterrupt` ଉଠେ ଏବଂ ସ୍କ୍ରିପ୍ଟ ବନ୍ଦ ହୋଇଯାଏ। `list_dialog` ବନ୍ଦ କଲେ `None` ଫେରାଏ।

Cove SDK ସହିତ ସମାନ, ଯେଉଁଠାରେ Cancel କେବେବି ସ୍କ୍ରିପ୍ଟକୁ ବନ୍ଦ କରେ ନାହିଁ:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` ଏବଂ `edit_list_dialog` ଏକ ସିଟ୍‌ରେ ଏକ ଛୋଟ ୱେବ୍ ପୃଷ୍ଠା ଦେଖାଏ। ଏହାର Done ବଟନ୍ ମୂଲ୍ୟଗୁଡ଼ିକୁ ଫେରାଏ, ଏବଂ ସିଟ୍ ବନ୍ଦ କଲେ `None` ଫେରାଏ।

## ଫଟୋ ଏବଂ କ୍ୟାମେରା

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` ଏବଂ `photos.pick_image()` ସିଷ୍ଟମ୍ ଫଟୋ ପିକର୍ ବ୍ୟବହାର କରନ୍ତି, ଯାହା ପାଇଁ କୌଣସି ଅନୁମତି ଆବଶ୍ୟକ ନାହିଁ। `get_assets()` ଏବଂ `get_screenshots_album()` ପ୍ରଥମ ଥର ଫଟୋ ଲାଇବ୍ରେରୀକୁ ଆକ୍ସେସ୍ ମାଗନ୍ତି। ସେମାନଙ୍କର ଆସେଟ୍‌ଗୁଡ଼ିକ `~/Cove SDK/Photos` ରେ କପି ହୋଇଥାଏ, ତେଣୁ ଆପଣ ସେଗୁଡ଼ିକୁ ପଢ଼ିପାରିବେ, କିନ୍ତୁ ଲାଇବ୍ରେରୀରେ ସେଗୁଡ଼ିକୁ ଏଡିଟ୍ କିମ୍ବା ଡିଲିଟ୍ କରିପାରିବେ ନାହିଁ।

ଲାଇବ୍ରେରୀରେ ଥିବା ସବୁଠାରୁ ନୂଆ ଫଟোগୁଡ଼ିକ ପ୍ରାୟତଃ HEIC ହୋଇଥାଏ, ଏବଂ Pillow HEIC ଖୋଲିପାରିବ ନାହିଁ। `Asset.get_image()` ସେତେବେଳେ ତାହା କୁହେ। `pick_image()`, `pick_asset()` ଏବଂ `capture_image()` ରୁ ଆସିଥିବା ଚିତ୍ରଗୁଡ଼ିକ JPEG ଅଟେ।

## ଶବ୍ଦ ଏବଂ ବକ୍ତବ୍ୟ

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

`Recorder.record()` କୁ Cove ରେ ସେକେଣ୍ଡରେ ଏକ ଲମ୍ବ ଆବଶ୍ୟକ, ଏବଂ ରେକର୍ଡିଂ ସେତେ ସମୟ ପର୍ଯ୍ୟନ୍ତ ଚାଲେ: ଶେଷ ପୂର୍ବରୁ `stop()` କଲେ `NotImplementedError` ଉଠେ। `recorder.wait()` ହେଉଛି ଏକ Cove ଯୋଗ: ଏହା ଫାଇଲ୍ ସେଭ୍ ହେବା ପର୍ଯ୍ୟନ୍ତ ଅପେକ୍ଷା କରେ।

`play_effect()` ଏକ ଶବ୍ଦ ଫାଇଲ୍ ଚଲାଏ, ଯେପରିକି ଆପଣଙ୍କ ସ୍କ୍ରିପ୍ଟ ପାଖରେ ରଖିଥିବା ଏକ `.wav`, `.mp3` କିମ୍ବା `.m4a`। Pythonista ର ବିଲ୍ଟ-ଇନ୍ ଶବ୍ଦଗୁଡ଼ିକ Cove ରେ ନାହିଁ।

## ବିଜ୍ଞପ୍ତି

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning` ପରି ଏକ ଲିଙ୍କ୍ ଏକ ବିଜ୍ଞପ୍ତି ହୋଇଯାଏ ଯାହା ଟ୍ୟାପ୍ କଲେ Cove ରେ `Scripts/log.py` ଚଲାଏ। ପଥଟି Cove ର ଫୋଲ୍ଡରରୁ ନିଆଯାଏ। ଅନ୍ୟ ଯେକୌଣସି ଲିଙ୍କ୍ ଯେପରି ଅଛି ସେପରି ଖୋଲେ।

## Keychain, କଣ୍ଟାକ୍ଟସ୍ ଏବଂ ରିମାଇଣ୍ଡର୍ସ

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

keychain ମଡ୍ୟୁଲ୍ ଏହାର ପାସୱାର୍ଡଗୁଡ଼ିକୁ ଆପଣଙ୍କ ସ୍କ୍ରିପ୍ଟ [data.keychain.set](reference/data.md#data.keychain.set) ସହିତ ସେଭ୍ କରୁଥିବା ପାସୱାର୍ଡ ପାଖରେ ରଖେ। `contacts` ଏବଂ `reminders` Pythonista ପରି ପ୍ରଥମ ଥର ଆକ୍ସେସ୍ ମାଗନ୍ତି। Cove ରେ, କଣ୍ଟାକ୍ଟ ଆଇଡିଗୁଡ଼ିକ ସଂଖ୍ୟା ନୁହେଁ, ଟେକ୍ସ୍ଟ ଅଟେ।

## ଟର୍ମିନାଲରୁ ବ୍ୟକ୍ତିଗତ ଡାଟା

ପ୍ରଥମ ଥର ଟର୍ମିନାଲରେ ଏକ ପ୍ରୋଗ୍ରାମ୍ କ୍ଲିପ୍‌ବୋର୍ଡ, keychain କିମ୍ବା ଅନ୍ୟ ବ୍ୟକ୍ତିଗତ ଡାଟା ପଢ଼ିଲେ, Cove ଆପଣଙ୍କୁ ଥରେ ପଚାରେ ଯେ ଟର୍ମିନାଲ୍ ପ୍ରୋଗ୍ରାମ୍‌ଗୁଡ଼ିକ ତାହା କରିପାରିବେ କି ନାହିଁ ([ଧାରଣାଗୁଡ଼ିକ](concepts.md) ଦେଖନ୍ତୁ)।

## Cove SDK ଆଡ଼କୁ ଆଗକୁ ବଢ଼ିବା

ପୁରୁଣା ସ୍କ୍ରିପ୍ଟ ଆଣିବା ପାଇଁ Pythonista ର ମଡ୍ୟୁଲ୍‌ଗୁଡ଼ିକ ଏକ ଦ୍ରୁତ ଉପାୟ। ନୂଆ ସ୍କ୍ରିପ୍ଟ ପାଇଁ, `cove` ମଡ୍ୟୁଲ୍ ଅଧିକ କିଛି କରିପାରିବ: କ୍ୟାଲେଣ୍ଡର, ୱିଜେଟ୍, Live Activities, Shortcuts, ଅନ୍-ଡିଭାଇସ୍ ମଡେଲ୍, ପାଣିପାଗ, ମ୍ୟାପ୍, Health, NFC ଏବଂ ଆହୁରି ଅନେକ। [ଆରମ୍ଭ କରିବା](getting-started.md) ରୁ ଆରମ୍ଭ କରନ୍ତୁ, କିମ୍ବା [ରେଫରେନ୍ସ](reference/index.md) ରେ ଯେକୌଣସି ମେଥଡ୍ ଖୋଜନ୍ତୁ।

# ከPythonista መምጣት

Cove የPythonista ስሞች እና ተግባራት ያላቸው ሞጁሎች አሉት፦ `clipboard`፣ `console`፣ `dialogs`፣ `notification`፣ `photos`፣ `location`፣ `motion`፣ `sound`፣ `speech`፣ `contacts`፣ `reminders` እና `keychain`። ብዙ የPythonista ስክሪፕቶች በCove ውስጥ ምንም ለውጥ ሳይደረግባቸው ይሰራሉ።

እነዚህ ሞጁሎች በCove SDK (`import cove`) ላይ የተገነቡ ናቸው፣ ስለዚህ `import cove` በሚሰራበት ቦታ ሁሉ ይሰራሉ። Pythonista ሊያደርገው የሚችለውን ነገር Cove ማድረግ በማይችልበት ጊዜ፣ ተግባሩ `NotImplementedError` ያነሳል እና በምትኩ ምን መጠቀም እንደሚቻል ይናገራል። የሚሰራ አስመስሎ አይቀርብም።

## ያብሯቸው

በCove ተርሚናል ውስጥ ይህንን አንድ ጊዜ ያሂዱ፦

```sh
python3 -m cove.pythonista
```

ከዚያ ጊዜ ጀምሮ፣ እያንዳንዱ የPython ስክሪፕት `import console`፣ `import dialogs` እና ቀሪዎቹን ማስመጣት (import) ይችላል። የPythonista ስክሪፕትን ወደ Cove አቃፊ ይቅዱ እና ያሂዱት።

ትዕዛዙ `cove_pythonista.pth` የተባለ ትንሽ ፋይል ወደ Python ፓኬጆች አቃፊዎ ያክላል። በምናባዊ አካባቢ (virtual environment) ውስጥ ከሆኑ፣ በአካባቢው ውስጥ ያሂዱት። ሞጁሎቹን እንደገና ለማጥፋት `python3 -m cove.pythonista --remove` ያሂዱ።

ለአንድ ስክሪፕት፣ ከላይ ያሉት ሁለት መስመሮች ተመሳሳይ ነገር ያደርጋሉ፦

```python
import cove.pythonista
cove.pythonista.activate()
```

## ዋናዎቹ ልዩነቶች

- **እውነተኛ Python።** የCove Python ከpip እና ተርሚናል ጋር CPython ነው። ስክሪፕትዎ ከPythonista ሞጁሎች ጎን ለጎን ማንኛውንም ፓኬጅ መጠቀም ይችላል።
- **`ui` የለም እና የPythonista `scene` የለም።** የPythonista `ui` ሞጁል እና የ`scene` ኤፒአይ (API) በCove ውስጥ የሉም። ለመገናኛ ሳጥኖች `dialogs` እና `console` ይጠቀሙ፣ ወይም በ[ui.showWebPage](reference/ui.md#ui.showWebPage) የራስዎን ድረ-ገጽ ያሳዩ። `ui` ወይም `scene` ማስመጣት ከአጭር ፍንጭ ጋር `ImportError` ያነሳል።
- **ሰርዝ (Cancel) ልክ እንደ Pythonista ይሰራል።** የማንቂያ ሰርዝ ቁልፍ (`console.alert`፣ `input_alert` ...) `KeyboardInterrupt` ያነሳል። የተሰረዘ መገናኛ ሳጥን (`list_dialog`፣ `form_dialog`፣ `date_dialog` ...) `None` ይመልሳል።
- **ምስሎች የPIL ምስሎች ናቸው።** Pillow በሚገኝበት ጊዜ ሁሉ ምስል የሚመልሱ ተግባራት እንደ Pythonista ሁሉ የPIL ምስል ይሰጣሉ (Cove Python ከሳጥኑ ውጭ Pillow ያካትታል፤ Pillow በሌለበት አካባቢ የፋይሉን ባይቶች ይሰጣሉ)።
- **በአንድ ጊዜ አንድ ድምጽ።** Cove አንድ ማጫወቻ አለው። አዲስ ድምጽ እየተጫወተ ያለውን ይተካል።
- **የራስዎ ሞጁሎች ቅድሚያ ይሰጣቸዋል።** Python የPythonistaን ስሞች የሚፈልገው ከሁሉም በኋላ መጨረሻ ላይ ነው። ተመሳሳይ ስም ያለው ፓኬጅ በpip ከጫኑ (ለምሳሌ `keyboard` ወይም `sound`)፣ ወይም እንደ `sound.py` ያለ ፋይል ከስክሪፕትዎ አጠገብ ካስቀመጡ፣ Python የእርስዎን ይጠቀማል።

## እያንዳንዱ ሞጁል

| Pythonista | በCove ውስጥ ይሰራል | አይሰራም |
| --- | --- | --- |
| `clipboard` | `get`፣ `set`፣ `get_image`፣ `set_image` | ከ0 በላይ የሆነ ኢንዴክስ ያለው `get_image(idx)` |
| `console` | `alert`፣ `input_alert`፣ `password_alert`፣ `login_alert`፣ `hud_alert`፣ `clear`፣ `quicklook`፣ `open_in`፣ `show_image`፣ `secure_input`፣ `set_idle_timer_disabled`፣ `write_link`፤ `set_color`፣ `set_font`፣ `hide_output`፣ `show_activity`፣ `hide_activity` ምንም አያደርጉም | `is_in_background` |
| `dialogs` | `list_dialog`፣ `form_dialog`፣ `text_dialog`፣ `edit_list_dialog`፣ `date_dialog`፣ `time_dialog`፣ `datetime_dialog`፣ `duration_dialog`፣ `share_text`፣ `share_url`፣ `share_image`፣ `pick_document` እና ከ`console` የሚመጡ ማንቂያዎች | የቅጽ መስኮች `tint_color` እና `icon` (ችላ ይባላሉ) |
| `notification` | `schedule` ከዘግይቶ፣ የቀን ቀስቃሽ፣ ድግግሞሾች (በሰዓት፣ በየቀኑ፣ በየሳምንቱ፣ በየወሩ)፣ አገናኝ፣ ቁልፎች እና አንድ ምስል ጋር፤ `get_scheduled`፣ `cancel`፣ `cancel_all`፣ `remove_delivered`፣ `remove_all_delivered` | የአካባቢ ቀስቃሾች፣ የጽሑፍ መስክ ያላቸው ቁልፎች፣ በእያንዳንዱ ቁልፍ የተለየ አገናኝ፣ ብጁ ድምጾች (ነባሪው ድምጽ ይጫወታል) |
| `photos` | `pick_asset`፣ `pick_image`፣ `capture_image`፣ `save_image`፣ `get_assets`፣ `get_screenshots_album`፣ `get_recently_added_album`፣ `create_image_asset`፣ `get_image`፤ `Asset.get_image`፣ `get_image_data` | ሌሎች አልበሞች፣ ፎቶዎችን ማረም፣ መደበቅ፣ መውደድ ወይም መሰረዝ፣ `get_ui_image`፣ ሜታዳታ። `get_assets` እና አልበሞቹ በጣም አዲሶቹን 100 ፎቶዎች ይይዛሉ |
| `location` | `get_location`፣ `geocode`፣ `reverse_geocode`፣ `is_authorized`፤ `start_updates` እና `stop_updates` ተቀባይነት አላቸው | `render_map_snapshot` |
| `motion` | `get_gravity`፣ `get_user_acceleration`፣ `get_attitude`፣ `get_magnetic_field`፤ `start_updates` እና `stop_updates` ተቀባይነት አላቸው | እያንዳንዱ ንባብ የአንድ ሰከንድ አንድ አስረኛ ያህል ይወስዳል |
| `sound` | `play_effect` ከድምጽ ፋይል ጋር፣ `stop_effect`፣ `stop_all_effects`፣ `set_volume`፣ `Player`፣ `Recorder` ከርዝመት ጋር | የPythonista አብሮገነብ ድምጾች (`'arcade:Coin_1'`)፣ `pitch` እና `pan` (ችላ ይባላሉ)፣ ቀረጻን ቀድሞ ማቆም፣ `Recorder.pause`፣ `meters`፣ `MIDIPlayer` |
| `speech` | `say`፣ `stop`፣ `is_speaking`፣ `recognize`፣ `get_synthesis_languages`፣ `get_recognition_languages` | |
| `contacts` | `get_all_people`፣ `find`፣ `get_person`፣ `add_person`፣ `remove_person`፣ `save`፣ `revert`፣ `get_all_groups`፣ `get_group`፣ `Group.get_members`፤ ስሞች፣ ድርጅት፣ ሥራ፣ ስልኮች፣ ኢሜይሎች፣ የድር አድራሻዎች እና የልደት ቀናት | ማስታወሻዎች፣ ምስሎች፣ አድራሻዎችን መቀየር (ሊነበቡ ይችላሉ)፣ የፎነቲክ ስሞች፣ ቅድመ-ቅጥያዎች እና ድህረ-ቅጥያዎች፣ ተዛማጅ ስሞች፣ የማህበራዊ መገለጫዎች፣ ቡድኖችን መፍጠር ወይም መቀየር |
| `reminders` | `get_reminders`፣ `get_all_calendars`፣ `get_default_calendar`፣ `get_calendar`፣ `Reminder` ከ`save()` ጋር፣ `delete_reminder`፣ አንድ `Alarm` ከቀን ጋር | ዝርዝሮችን መፍጠር፣ እንደገና መሰየም ወይም መሰረዝ፣ የአካባቢ ማንቂያዎች፣ ከአንድ በላይ ማንቂያ |
| `keychain` | `get_password`፣ `set_password`፣ `delete_password`፣ `get_services`፣ `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` Safariን ይከፍታል | የPythonista አብሮገነብ አሳሽ |
| `ui`፣ `scene`፣ `objc_util`፣ `appex`፣ `editor`፣ `keyboard`፣ `canvas`፣ `cb` | | እነሱን ማስመጣት በምትኩ ምን መጠቀም እንደሚቻል ይናገራል |

## ማንቂያዎች እና መገናኛ ሳጥኖች

ይህ የPythonista ስክሪፕት በCove ውስጥ ምንም ለውጥ ሳይደረግበት ይሰራል፦

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

በ`input_alert` ውስጥ ሰርዝን መታ ማድረግ `KeyboardInterrupt` ያነሳል እና ስክሪፕቱን ያቆማል። `list_dialog`ን መዝጋት `None` ይመልሳል።

ከCove SDK ጋር ተመሳሳይ ነው፣ እዚያም ሰርዝ ስክሪፕቱን በጭራሽ አያቆምም፦

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`፣ `text_dialog` እና `edit_list_dialog` በሉህ (sheet) ውስጥ ትንሽ ድረ-ገጽ ያሳያሉ። የእሱ ተከናውኗል (Done) ቁልፍ እሴቶቹን ይመልሳል፣ እና ሉሁን መዝጋት `None` ይመልሳል።

## ፎቶዎች እና ካሜራ

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` እና `photos.pick_image()` የስርዓቱን የፎቶ መምረጫ ይጠቀማሉ፣ ይህም ምንም ፈቃድ አያስፈልገውም። `get_assets()` እና `get_screenshots_album()` ለመጀመሪያ ጊዜ ወደ ፎቶ ቤተ-መጽሐፍት መዳረሻ ይጠይቃሉ። ንብረቶቻቸው በ`~/Cove SDK/Photos` ውስጥ ያሉ ቅጂዎች ናቸው፣ ስለዚህ ማንበብ ይችላሉ፣ ነገር ግን በቤተ-መጽሐፍቱ ውስጥ ማረም ወይም መሰረዝ አይችሉም።

በቤተ-መጽሐፍቱ ውስጥ ያሉት በጣም አዲሶቹ ፎቶዎች ብዙውን ጊዜ HEIC ናቸው፣ እና Pillow HEICን መክፈት አይችልም። `Asset.get_image()` ያንን ይናገራል። ከ`pick_image()`፣ `pick_asset()` እና `capture_image()` የሚመጡ ምስሎች JPEG ናቸው።

## ድምጽ እና ንግግር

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

`Recorder.record()` በCove ውስጥ በሰከንዶች ውስጥ ርዝመት ይፈልጋል፣ እና ቀረጻው ለዚያ ያህል ጊዜ ይሰራል፦ ከመጨረሻው በፊት `stop()` ማድረግ `NotImplementedError` ያነሳል። `recorder.wait()` የCove ተጨማሪ ነው፦ ፋይሉ እስኪቀመጥ ድረስ ይጠብቃል።

`play_effect()` ከስክሪፕትዎ አጠገብ ያስቀመጡትን እንደ `.wav`፣ `.mp3` ወይም `.m4a` ያለ የድምጽ ፋይል ያጫውታል። የPythonista አብሮገነብ ድምጾች በCove ውስጥ የሉም።

## ማሳወቂያዎች

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

እንደ `pythonista3://Scripts/log.py?action=run&args=morning` ያለ አገናኝ ሲነካ በCove ውስጥ `Scripts/log.py`ን የሚያሄድ ማሳወቂያ ይሆናል። መንገዱ ከCove አቃፊ ይወሰዳል። ሌላ ማንኛውም አገናኝ እንዳለ ይከፈታል።

## Keychain፣ እውቂያዎች እና አስታዋሾች

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

የkeychain ሞጁል የይለፍ ቃሎቹን ስክሪፕቶችዎ በ[data.keychain.set](reference/data.md#data.keychain.set) ከሚያስቀምጧቸው ጎን ያስቀምጣል። `contacts` እና `reminders` እንደ Pythonista ሁሉ ለመጀመሪያ ጊዜ መዳረሻ ይጠይቃሉ። በCove ውስጥ፣ የእውቂያ መታወቂያዎች ቁጥሮች ሳይሆኑ ጽሑፍ ናቸው።

## ከተርሚናል የግል ውሂብ

በተርሚናል ውስጥ ያለ ፕሮግራም ለመጀመሪያ ጊዜ ቅንጥብ ሰሌዳውን (clipboard)፣ keychainን ወይም ሌላ የግል ውሂብን ሲያነብ፣ Cove የተርሚናል ፕሮግራሞች ያንን ማድረግ ይችሉ እንደሆነ አንድ ጊዜ ይጠይቅዎታል ([ጽንሰ-ሐሳቦችን](concepts.md) ይመልከቱ)።

## ወደ Cove SDK መሸጋገር

የPythonista ሞጁሎች የድሮ ስክሪፕቶችን ለማምጣት ፈጣን መንገድ ናቸው። ለአዳዲስ ስክሪፕቶች፣ የ`cove` ሞጁል የበለጠ ማድረግ ይችላል፦ የቀን መቁጠሪያዎች፣ መግብሮች፣ የቀጥታ እንቅስቃሴዎች (Live Activities)፣ Shortcuts፣ በመሳሪያው ላይ ያለው ሞዴል፣ የአየር ሁኔታ፣ ካርታዎች፣ ጤና፣ NFC እና ሌሎችም። በ[መጀመር](getting-started.md) ይጀምሩ፣ ወይም ማንኛውንም ዘዴ በ[ማጣቀሻ](reference/index.md) ውስጥ ያግኙ።

# Pythonista වෙතින් පැමිණීම

Cove හි Pythonista හි නම් සහ ශ්‍රිත සහිත මොඩියුල ඇත: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` සහ `keychain`. බොහෝ Pythonista ස්ක්‍රිප්ට් කිසිදු වෙනසකින් තොරව Cove හි ධාවනය වේ.

මෙම මොඩියුල Cove SDK (`import cove`) මත ගොඩනගා ඇති බැවින් `import cove` ක්‍රියා කරන ඕනෑම තැනක ඒවා ක්‍රියා කරයි. Cove හට කළ නොහැකි දෙයක් Pythonista හට කළ හැකි විට, එම ශ්‍රිතය `NotImplementedError` මතු කර ඒ වෙනුවට භාවිත කළ යුත්තේ කුමක්දැයි පවසයි. එය කිසිවිටෙකත් ක්‍රියා කරන බව අඟවන්නේ නැත.

## ඒවා ක්‍රියාත්මක කරන්න

Cove හි ටර්මිනලයේ මෙය එක් වරක් ධාවනය කරන්න:

```sh
python3 -m cove.pythonista
```

එතැන් සිට, සෑම Python ස්ක්‍රිප්ට් එකකටම `import console`, `import dialogs` සහ ඉතිරි ඒවා භාවිත කළ හැක. Pythonista ස්ක්‍රිප්ට් එකක් Cove හි ෆෝල්ඩරයට පිටපත් කර එය ධාවනය කරන්න.

මෙම විධානය ඔබේ Python හි පැකේජ ෆෝල්ඩරයට `cove_pythonista.pth` නම් කුඩා ගොනුවක් එක් කරයි. අතථ්‍ය පරිසරයක (virtual environment) නම්, එම පරිසරය තුළ එය ධාවනය කරන්න. මොඩියුල නැවත අක්‍රිය කිරීමට, `python3 -m cove.pythonista --remove` ධාවනය කරන්න.

තනි ස්ක්‍රිප්ට් එකක් සඳහා, ඉහළින් ඇති පේළි දෙකක් එම කාර්යයම ඉටු කරයි:

```python
import cove.pythonista
cove.pythonista.activate()
```

## ප්‍රධාන වෙනස්කම්

- **සැබෑ Python.** Cove හි Python යනු pip සහ ටර්මිනලයක් සහිත CPython වේ. ඔබේ ස්ක්‍රිප්ට් එකට Pythonista හි මොඩියුලවලට අමතරව ඕනෑම පැකේජයක් භාවිත කළ හැක.
- **`ui` සහ Pythonista `scene` නොමැත.** Pythonista හි `ui` මොඩියුලය සහ එහි `scene` API Cove හි නොමැත. සංවාද කොටු (dialogs) සඳහා `dialogs` සහ `console` භාවිත කරන්න, නැතහොත් [ui.showWebPage](reference/ui.md#ui.showWebPage) සමඟ ඔබේම වෙබ් පිටුවක් පෙන්වන්න. `ui` හෝ `scene` ආයාත කිරීමෙන් කෙටි ඉඟියක් සමඟ `ImportError` මතු වේ.
- **Cancel Pythonista හි මෙන් ක්‍රියා කරයි.** අවවාදයක (alert) Cancel බොත්තම (`console.alert`, `input_alert` ...) `KeyboardInterrupt` මතු කරයි. අවලංගු කළ සංවාද කොටුවක් (`list_dialog`, `form_dialog`, `date_dialog` ...) `None` ආපසු ලබා දෙයි.
- **රූප PIL රූප වේ.** පින්තූරයක් ආපසු ලබා දෙන ශ්‍රිත, Pillow ඇති සෑම විටම Pythonista හි මෙන් PIL රූපයක් ලබා දෙයි (Cove Python හි Pillow පෙරනිමියෙන් ඇතුළත් වේ; Pillow නොමැති පරිසරයකදී ඒවා ගොනුවේ බයිට් ලබා දෙයි).
- **වරකට එක් ශබ්දයක් පමණි.** Cove හි ඇත්තේ එක් වාදකයක් (player) පමණි. නව ශබ්දයක් දැනට වාදනය වන ශබ්දය ප්‍රතිස්ථාපනය කරයි.
- **ඔබේම මොඩියුල පළමුව පැමිණේ.** Python අනෙක් සියල්ලටම පසුව අවසානයේදී Pythonista හි නම් සොයයි. ඔබ pip සමඟ එකම නම ඇති පැකේජයක් (උදාහරණයක් ලෙස `keyboard` හෝ `sound`) ස්ථාපනය කළහොත්, හෝ ඔබේ ස්ක්‍රිප්ට් එක අසල `sound.py` වැනි ගොනුවක් තබා ගන්නේ නම්, Python ඔබේ එක භාවිත කරයි.

## සෑම මොඩියුලයක්ම

| Pythonista | Cove හි ක්‍රියා කරයි | ක්‍රියා නොකරයි |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | 0 ට වැඩි දර්ශකයක් සහිත `get_image(idx)` |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` කිසිවක් නොකරයි | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, සහ `console` වෙතින් ලැබෙන alerts | පෝරම ක්ෂේත්‍රවල `tint_color` සහ `icon` (නොසලකා හරිනු ලැබේ) |
| `notification` | ප්‍රමාදයක්, දින ප්‍රේරකයක් (date trigger), පුනරාවර්තන (පැයකට වරක්, දිනපතා, සතිපතා, මාසිකව), සබැඳියක්, බොත්තම් සහ එක් පින්තූරයක් සහිත `schedule`; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | ස්ථාන ප්‍රේරක (location triggers), පෙළ ක්ෂේත්‍රයක් සහිත බොත්තම්, බොත්තමකට වෙනස් සබැඳියක්, අභිරුචි ශබ්ද (පෙරනිමි ශබ්දය වාදනය වේ) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | වෙනත් ඇල්බම, ඡායාරූප සංස්කරණය කිරීම, සැඟවීම, ප්‍රියතම කිරීම හෝ මැකීම, `get_ui_image`, පාරදත්ත (metadata). `get_assets` සහ ඇල්බමවල නවතම ඡායාරූප 100 අඩංගු වේ |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` සහ `stop_updates` පිළිගනු ලැබේ | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` සහ `stop_updates` පිළිගනු ලැබේ | සෑම කියවීමක්ම තත්පරයෙන් දහයෙන් පංගුවක් පමණ ගත වේ |
| `sound` | ශබ්ද ගොනුවක් සහිත `play_effect`, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, දිගක් සහිත `Recorder` | Pythonista හි අභ්‍යන්තර ශබ්ද (`'arcade:Coin_1'`), `pitch` සහ `pan` (නොසලකා හරිනු ලැබේ), පටිගත කිරීමක් කල්තියා නැවැත්වීම, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; නම්, ආයතනය, රැකියාව, දුරකථන, ඊමේල්, වෙබ් ලිපින සහ උපන්දින | සටහන්, පින්තූර, ලිපින වෙනස් කිරීම (ඒවා කියවිය හැක), ශබ්ද නාම, උපසර්ග සහ ප්‍රත්‍යයන්, අදාළ නම්, සමාජ පැතිකඩ, කණ්ඩායම් සෑදීම හෝ වෙනස් කිරීම |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `save()` සහිත `Reminder`, `delete_reminder`, දිනයක් සහිත එක් `Alarm` එකක් | ලැයිස්තු සෑදීම, නැවත නම් කිරීම හෝ මැකීම, ස්ථාන අනතුරු ඇඟවීම්, එක් අනතුරු ඇඟවීමකට වඩා වැඩි ගණනක් |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` Safari විවෘත කරයි | Pythonista හි අභ්‍යන්තර බ්‍රව්සරය |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | ඒවා ආයාත කිරීමේදී ඒ වෙනුවට භාවිත කළ යුත්තේ කුමක්දැයි පවසයි |

## අවවාද (Alerts) සහ සංවාද කොටු (Dialogs)

මෙම Pythonista ස්ක්‍රිප්ට් එක කිසිදු වෙනසකින් තොරව Cove හි ධාවනය වේ:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert` හි Cancel තට්ටු කිරීමෙන් `KeyboardInterrupt` මතු වී ස්ක්‍රිප්ට් එක නතර වේ. `list_dialog` වැසීමෙන් `None` ආපසු ලැබේ.

Cove SDK සමඟ එයම කිරීමේදී Cancel මඟින් ස්ක්‍රිප්ට් එක කිසිවිටෙකත් නතර නොකරයි:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` සහ `edit_list_dialog` පත්‍රයක (sheet) කුඩා වෙබ් පිටුවක් පෙන්වයි. එහි Done බොත්තම අගයන් ආපසු ලබා දෙන අතර, පත්‍රය වැසීමෙන් `None` ආපසු ලැබේ.

## ඡායාරූප සහ කැමරාව

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` සහ `photos.pick_image()` පද්ධති ඡායාරූප තෝරකය (system photo picker) භාවිත කරන අතර, ඒ සඳහා අවසර අවශ්‍ය නොවේ. `get_assets()` සහ `get_screenshots_album()` පළමු වරට ඡායාරූප පුස්තකාලයට ප්‍රවේශය ඉල්ලා සිටී. ඒවායේ වත්කම් `~/Cove SDK/Photos` හි පිටපත් වන බැවින් ඔබට ඒවා කියවිය හැකි නමුත් පුස්තකාලය තුළ සංස්කරණය කිරීමට හෝ මැකීමට නොහැක.

පුස්තකාලයේ ඇති නවතම ඡායාරූප බොහෝ විට HEIC වන අතර Pillow හට HEIC විවෘත කළ නොහැක. එවිට `Asset.get_image()` ඒ බව පවසයි. `pick_image()`, `pick_asset()` සහ `capture_image()` වෙතින් ලැබෙන පින්තූර JPEG වේ.

## ශබ්දය සහ කථනය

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

Cove හි `Recorder.record()` සඳහා තත්පර ගණනකින් දිගක් අවශ්‍ය වන අතර, පටිගත කිරීම එම කාලය පුරාම ක්‍රියාත්මක වේ: අවසන් වීමට පෙර `stop()` කිරීමෙන් `NotImplementedError` මතු වේ. `recorder.wait()` යනු Cove හි අමතර අංගයකි: ගොනුව සුරකින තෙක් එය බලා සිටී.

`play_effect()` ඔබේ ස්ක්‍රිප්ට් එක අසල තබන `.wav`, `.mp3` හෝ `.m4a` වැනි ශබ්ද ගොනුවක් වාදනය කරයි. Pythonista හි අභ්‍යන්තර ශබ්ද Cove හි නොමැත.

## දැනුම්දීම් (Notifications)

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning` වැනි සබැඳියක් තට්ටු කළ විට Cove හි `Scripts/log.py` ධාවනය කරන දැනුම්දීමක් බවට පත්වේ. මාර්ගය Cove හි ෆෝල්ඩරයෙන් ලබා ගනී. වෙනත් ඕනෑම සබැඳියක් එලෙසම විවෘත වේ.

## Keychain, සම්බන්ධතා සහ සිහිකැඳවීම්

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Keychain මොඩියුලය එහි මුරපද [data.keychain.set](reference/data.md#data.keychain.set) සමඟ ඔබේ ස්ක්‍රිප්ට් සුරකින ඒවා අසල තබා ගනී. `contacts` සහ `reminders` Pythonista හි මෙන් පළමු වරට ප්‍රවේශය ඉල්ලා සිටී. Cove හි, සම්බන්ධතා හැඳුනුම්පත් (contact ids) යනු අංක නොව පෙළ (text) වේ.

## ටර්මිනලයෙන් පුද්ගලික දත්ත

ටර්මිනලයේ ඇති වැඩසටහනක් පළමු වරට clipboard, keychain හෝ වෙනත් පුද්ගලික දත්ත කියවන විට, ටර්මිනල් වැඩසටහන්වලට එසේ කළ හැකිදැයි Cove ඔබෙන් එක් වරක් අසයි ([සංකල්ප](concepts.md) බලන්න).

## Cove SDK වෙත ඉදිරියට යාම

පැරණි ස්ක්‍රිප්ට් ගෙන ඒමට Pythonista හි මොඩියුල ඉක්මන් ක්‍රමයකි. නව ස්ක්‍රිප්ට් සඳහා, `cove` මොඩියුලයට තවත් බොහෝ දේ කළ හැක: දින දර්ශන, විජට්, Live Activities, Shortcuts, උපාංගයේ මාදිලිය (on-device model), කාලගුණය, සිතියම්, Health, NFC සහ තවත් දේ. [ආරම්භ කිරීම](getting-started.md) සමඟ ආරම්භ කරන්න, නැතහොත් [යොමුව](reference/index.md) තුළ ඕනෑම ක්‍රමයක් සොයා ගන්න.

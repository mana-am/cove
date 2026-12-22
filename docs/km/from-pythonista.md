# មកពី Pythonista

Cove មានម៉ូឌុលដែលមានឈ្មោះ និងមុខងារដូច Pythonista៖ `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` និង `keychain`។ ស្គ្រីប Pythonista ជាច្រើនអាចដំណើរការក្នុង Cove ដោយមិនបាច់កែប្រែឡើយ។

ម៉ូឌុលទាំងនេះត្រូវបានបង្កើតឡើងនៅលើ Cove SDK (`import cove`) ដូច្នេះវាដំណើរការនៅគ្រប់ទីកន្លែងដែល `import cove` ដំណើរការ។ នៅពេលដែល Pythonista អាចធ្វើអ្វីមួយដែល Cove មិនអាចធ្វើបាន មុខងារនោះនឹងបង្ហាញ `NotImplementedError` ហើយប្រាប់ពីអ្វីដែលត្រូវប្រើជំនួសវិញ។ វាមិនដែលធ្វើពុតជាដំណើរការឡើយ។

## បើកដំណើរការពួកវា

ដំណើរការពាក្យបញ្ជានេះម្តងក្នុង terminal របស់ Cove៖

```sh
python3 -m cove.pythonista
```

ចាប់ពីពេលនោះមក រាល់ស្គ្រីប Python អាច `import console`, `import dialogs` និងម៉ូឌុលផ្សេងទៀតបាន។ ចម្លងស្គ្រីប Pythonista ចូលទៅក្នុងថតរបស់ Cove ហើយដំណើរការវា។

ពាក្យបញ្ជានេះបន្ថែមឯកសារតូចមួយឈ្មោះ `cove_pythonista.pth` ទៅក្នុងថត packages របស់ Python របស់អ្នក។ នៅក្នុង virtual environment សូមដំណើរការវានៅខាងក្នុង environment នោះ។ ដើម្បីបិទម៉ូឌុលទាំងនេះវិញ សូមដំណើរការ `python3 -m cove.pythonista --remove`។

សម្រាប់ស្គ្រីបតែមួយ ការបន្ថែមពីរបន្ទាត់នៅខាងលើគេនឹងធ្វើដូចគ្នា៖

```python
import cove.pythonista
cove.pythonista.activate()
```

## ភាពខុសគ្នាសំខាន់ៗ

- **Python ពិតប្រាកដ។** Python របស់ Cove គឺជា CPython ដែលមាន pip និង terminal។ ស្គ្រីបរបស់អ្នកអាចប្រើ package ណាមួយនៅជាប់នឹងម៉ូឌុលរបស់ Pythonista បាន។
- **គ្មាន `ui` និងគ្មាន `scene` របស់ Pythonista ទេ។** ម៉ូឌុល `ui` របស់ Pythonista និង API `scene` របស់វាមិនមានក្នុង Cove ទេ។ សូមប្រើ `dialogs` និង `console` សម្រាប់ប្រអប់សន្ទនា ឬបង្ហាញទំព័រ web ផ្ទាល់ខ្លួនរបស់អ្នកជាមួយ [ui.showWebPage](reference/ui.md#ui.showWebPage)។ ការ import `ui` ឬ `scene` នឹងបង្ហាញ `ImportError` ជាមួយការណែនាំខ្លីមួយ។
- **ការបោះបង់ដំណើរការដូចក្នុង Pythonista ដែរ។** ប៊ូតុង Cancel របស់ប្រអប់ជូនដំណឹង (`console.alert`, `input_alert` ...) បង្ហាញ `KeyboardInterrupt`។ ប្រអប់សន្ទនាដែលត្រូវបានបោះបង់ (`list_dialog`, `form_dialog`, `date_dialog` ...) ត្រឡប់ `None`។
- **រូបភាពគឺជារូបភាព PIL។** មុខងារដែលត្រឡប់រូបភាពនឹងផ្តល់ជារូបភាព PIL ដូចក្នុង Pythonista ដែរ នៅពេលណាដែលមាន Pillow (Cove Python រួមបញ្ចូល Pillow មកស្រាប់; នៅក្នុង environment ដែលគ្មាន Pillow ពួកវានឹងផ្តល់ជា bytes របស់ឯកសារ)។
- **សំឡេងម្តងមួយ។** Cove មានឧបករណ៍ចាក់សំឡេងតែមួយប៉ុណ្ណោះ។ សំឡេងថ្មីនឹងជំនួសសំឡេងដែលកំពុងចាក់។
- **ម៉ូឌុលផ្ទាល់ខ្លួនរបស់អ្នកមកមុនគេ។** Python ស្វែងរកឈ្មោះរបស់ Pythonista ចុងក្រោយគេ បន្ទាប់ពីអ្វីៗផ្សេងទៀត។ ប្រសិនបើអ្នកដំឡើង package ជាមួយ pip ដែលមានឈ្មោះដូចគ្នា (ឧទាហរណ៍ `keyboard` ឬ `sound`) ឬទុកឯកសារដូចជា `sound.py` នៅជាប់ស្គ្រីបរបស់អ្នក Python នឹងប្រើរបស់អ្នក។

## រាល់ម៉ូឌុលទាំងអស់

| Pythonista | ដំណើរការក្នុង Cove | មិនដំណើរការ |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` ដែលមាន index លើសពី 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` មិនធ្វើអ្វីទេ | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` និងប្រអប់ជូនដំណឹងពី `console` | `tint_color` និង `icon` នៃវាលទម្រង់ (ត្រូវបានមិនអើពើ) |
| `notification` | `schedule` ជាមួយការពន្យារពេល, កាលបរិច្ឆេទកំណត់, ការធ្វើម្តងទៀត (រៀងរាល់ម៉ោង, ថ្ងៃ, សប្តាហ៍, ខែ), តំណភ្ជាប់, ប៊ូតុង និងរូបភាពមួយ; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | ការកំណត់ទីតាំង, ប៊ូតុងដែលមានប្រអប់អត្ថបទ, តំណភ្ជាប់ផ្សេងគ្នាសម្រាប់ប៊ូតុងនីមួយៗ, សំឡេងផ្ទាល់ខ្លួន (ចាក់សំឡេងលំនាំដើម) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | អាល់ប៊ុមផ្សេងទៀត, ការកែសម្រួល, ការលាក់, ការដាក់ចូលចិត្ត ឬការលុបរូបភាព, `get_ui_image`, metadata។ `get_assets` និងអាល់ប៊ុមផ្ទុករូបភាពថ្មីបំផុតចំនួន 100 |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` និង `stop_updates` ត្រូវបានទទួលយក | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` និង `stop_updates` ត្រូវបានទទួលយក | ការអាននីមួយៗចំណាយពេលប្រហែល ០.១ វិនាទី |
| `sound` | `play_effect` ជាមួយឯកសារសំឡេង, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` ដែលមានប្រវែងកំណត់ | សំឡេងដែលមានស្រាប់របស់ Pythonista (`'arcade:Coin_1'`), `pitch` និង `pan` (ត្រូវបានមិនអើពើ), ការបញ្ឈប់ការថតមុនពេលកំណត់, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; ឈ្មោះ, អង្គភាព, ការងារ, លេខទូរសព្ទ, អ៊ីមែល, អាសយដ្ឋានវេបសាយ និងថ្ងៃកំណើត | កំណត់ចំណាំ, រូបភាព, ការផ្លាស់ប្តូរអាសយដ្ឋាន (អាចអានបាន), ឈ្មោះសូរសព្ទ, បុព្វបទ និងបច្ច័យ, ឈ្មោះពាក់ព័ន្ធ, ប្រវត្តិរូបសង្គម, ការបង្កើត ឬកែប្រែក្រុម |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` ជាមួយ `save()`, `delete_reminder`, `Alarm` មួយដែលមានកាលបរិច្ឆេទ | ការបង្កើត, ប្តូរឈ្មោះ ឬលុបបញ្ជី, ការជូនដំណឹងតាមទីតាំង, ការជូនដំណឹងច្រើនជាងមួយ |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` បើក Safari | កម្មវិធីរុករកដែលមានស្រាប់របស់ Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | ការ import ពួកវានឹងប្រាប់ពីអ្វីដែលត្រូវប្រើជំនួស |

## ប្រអប់ជូនដំណឹង និងប្រអប់សន្ទនា

ស្គ្រីប Pythonista នេះដំណើរការក្នុង Cove ដោយមិនបាច់កែប្រែ៖

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

ការចុច Cancel ក្នុង `input_alert` នឹងបង្ហាញ `KeyboardInterrupt` ហើយបញ្ឈប់ស្គ្រីប។ ការបិទ `list_dialog` នឹងត្រឡប់ `None`។

ដូចគ្នានឹង Cove SDK ដែរ ដែល Cancel មិនដែលបញ្ឈប់ស្គ្រីបទេ៖

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` និង `edit_list_dialog` បង្ហាញទំព័រ web តូចមួយនៅក្នុងផ្ទាំង sheet។ ប៊ូតុង Done របស់វាត្រឡប់តម្លៃ ហើយការបិទផ្ទាំង sheet ត្រឡប់ `None`។

## រូបភាព និងកាមេរ៉ា

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` និង `photos.pick_image()` ប្រើឧបករណ៍ជ្រើសរើសរូបភាពរបស់ប្រព័ន្ធ ដែលមិនត្រូវការការអនុញ្ញាតទេ។ `get_assets()` និង `get_screenshots_album()` ស្នើសុំសិទ្ធិចូលប្រើបណ្ណាល័យរូបភាពនៅពេលប្រើដំបូង។ ទ្រព្យសម្បត្តិរបស់ពួកវាគឺជាច្បាប់ចម្លងនៅក្នុង `~/Cove SDK/Photos` ដូច្នេះអ្នកអាចអានពួកវាបាន ប៉ុន្តែមិនអាចកែសម្រួល ឬលុបពួកវានៅក្នុងបណ្ណាល័យបានទេ។

រូបភាពថ្មីបំផុតនៅក្នុងបណ្ណាល័យច្រើនតែជា HEIC ហើយ Pillow មិនអាចបើក HEIC បានទេ។ ពេលនោះ `Asset.get_image()` នឹងប្រាប់ដូច្នេះ។ រូបភាពពី `pick_image()`, `pick_asset()` និង `capture_image()` គឺជា JPEG។

## សំឡេង និងការនិយាយ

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

`Recorder.record()` ត្រូវការប្រវែងគិតជាវិនាទីនៅក្នុង Cove ហើយការថតនឹងដំណើរការរយៈពេលប៉ុណ្ណោះ៖ `stop()` មុនពេលចប់នឹងបង្ហាញ `NotImplementedError`។ `recorder.wait()` គឺជាការបន្ថែមរបស់ Cove៖ វារង់ចាំរហូតដល់ឯកសារត្រូវបានរក្សាទុក។

`play_effect()` ចាក់ឯកសារសំឡេង ដូចជា `.wav`, `.mp3` ឬ `.m4a` ដែលអ្នកដាក់នៅជាប់ស្គ្រីបរបស់អ្នក។ សំឡេងដែលមានស្រាប់របស់ Pythonista មិនមានក្នុង Cove ទេ។

## ការជូនដំណឹង

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

តំណភ្ជាប់ដូចជា `pythonista3://Scripts/log.py?action=run&args=morning` ក្លាយជាការជូនដំណឹងដែលដំណើរការ `Scripts/log.py` ក្នុង Cove នៅពេលចុចលើវា។ ផ្លូវត្រូវបានយកចេញពីថតរបស់ Cove។ តំណភ្ជាប់ផ្សេងទៀតបើកដូចដើម។

## Keychain ទំនាក់ទំនង និងការរំលឹក

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

ម៉ូឌុល keychain រក្សាទុកពាក្យសម្ងាត់របស់វានៅជាប់នឹងពាក្យសម្ងាត់ដែលស្គ្រីបរបស់អ្នករក្សាទុកជាមួយ [data.keychain.set](reference/data.md#data.keychain.set)។ `contacts` និង `reminders` ស្នើសុំសិទ្ធិចូលប្រើនៅពេលប្រើដំបូង ដូចក្នុង Pythonista ដែរ។ នៅក្នុង Cove លេខសម្គាល់ទំនាក់ទំនងគឺជាអត្ថបទ មិនមែនជាលេខទេ។

## ទិន្នន័យផ្ទាល់ខ្លួនពី terminal

នៅពេលដំបូងដែលកម្មវិធីក្នុង terminal អាន clipboard, keychain ឬទិន្នន័យផ្ទាល់ខ្លួនផ្សេងទៀត Cove នឹងសួរអ្នកម្តងថាតើកម្មវិធី terminal អាចធ្វើដូច្នេះបានឬអត់ (សូមមើល [គោលគំនិត](concepts.md))។

## ការបន្តទៅ Cove SDK

ម៉ូឌុលរបស់ Pythonista គឺជាវិធីរហ័សដើម្បីនាំយកស្គ្រីបចាស់ៗមកប្រើ។ សម្រាប់ស្គ្រីបថ្មីៗ ម៉ូឌុល `cove` អាចធ្វើបានច្រើនជាងនេះ៖ ប្រតិទិន, ធាតុក្រាហ្វិក, សកម្មភាពផ្ទាល់, ផ្លូវកាត់, ម៉ូដែលនៅលើឧបករណ៍, អាកាសធាតុ, ផែនទី, សុខភាព, NFC និងច្រើនទៀត។ ចាប់ផ្តើមជាមួយ [ការចាប់ផ្តើម](getting-started.md) ឬស្វែងរកវិធីសាស្ត្រណាមួយនៅក្នុង [ឯកសារយោង](reference/index.md)។

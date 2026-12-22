# Pythonista-യിൽ നിന്ന് വരുമ്പോൾ

Pythonista-യുടെ `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders`, `keychain` എന്നീ മൊഡ്യൂളുകളുടെ പേരുകളും ഫംഗ്ഷനുകളും Cove-ലും ഉണ്ട്. നിരവധി Pythonista സ്ക്രിപ്റ്റുകൾ മാറ്റങ്ങളില്ലാതെ Cove-ൽ പ്രവർത്തിക്കും.

ഈ മൊഡ്യൂളുകൾ Cove SDK (`import cove`) അടിസ്ഥാനമാക്കിയാണ് നിർമ്മിച്ചിരിക്കുന്നത്, അതിനാൽ `import cove` പ്രവർത്തിക്കുന്നിടത്തെല്ലാം ഇവയും പ്രവർത്തിക്കും. Cove-ന് ചെയ്യാൻ കഴിയാത്ത എന്തെങ്കിലും Pythonista-യ്ക്ക് ചെയ്യാൻ കഴിയുമ്പോൾ, ആ ഫംഗ്ഷൻ `NotImplementedError` നൽകുകയും പകരം എന്താണ് ഉപയോഗിക്കേണ്ടതെന്ന് പറയുകയും ചെയ്യും. ഇത് ഒരിക്കലും പ്രവർത്തിക്കുന്നതായി നടിക്കില്ല.

## ഇവ ഓണാക്കുക

Cove-ന്റെ ടെർമിനലിൽ ഇത് ഒരിക്കൽ പ്രവർത്തിപ്പിക്കുക:

```sh
python3 -m cove.pythonista
```

അപ്പോൾ മുതൽ, എല്ലാ Python സ്ക്രിപ്റ്റിനും `import console`, `import dialogs` എന്നിവയും ബാക്കിയുള്ളവയും ഉപയോഗിക്കാം. ഒരു Pythonista സ്ക്രിപ്റ്റ് Cove-ന്റെ ഫോൾഡറിലേക്ക് പകർത്തി പ്രവർത്തിപ്പിക്കുക.

ഈ കമാൻഡ് നിങ്ങളുടെ Python പാക്കേജ് ഫോൾഡറിലേക്ക് `cove_pythonista.pth` എന്ന ഒരു ചെറിയ ഫയൽ ചേർക്കുന്നു. ഒരു വെർച്വൽ എൻവയോൺമെന്റിൽ ആണെങ്കിൽ, ആ എൻവയോൺമെന്റിനുള്ളിൽ ഇത് പ്രവർത്തിപ്പിക്കുക. മൊഡ്യൂളുകൾ വീണ്ടും ഓഫാക്കാൻ, `python3 -m cove.pythonista --remove` പ്രവർത്തിപ്പിക്കുക.

ഒരു സ്ക്രിപ്റ്റിന് മാത്രമായി, മുകളിൽ രണ്ട് വരികൾ ചേർത്താലും ഇത് തന്നെയാണ് ചെയ്യുന്നത്:

```python
import cove.pythonista
cove.pythonista.activate()
```

## പ്രധാന വ്യത്യാസങ്ങൾ

- **യഥാർത്ഥ Python.** Cove-ന്റെ Python എന്നത് pip-ഉം ടെർമിനലും ഉള്ള CPython ആണ്. Pythonista-യുടെ മൊഡ്യൂളുകൾക്കൊപ്പം നിങ്ങളുടെ സ്ക്രിപ്റ്റിന് ഏത് പാക്കേജും ഉപയോഗിക്കാം.
- **`ui`-യും Pythonista `scene`-ഉം ഇല്ല.** Pythonista-യുടെ `ui` മൊഡ്യൂളും അതിന്റെ `scene` API-യും Cove-ൽ ഇല്ല. ഡയലോഗുകൾക്കായി `dialogs`, `console` എന്നിവ ഉപയോഗിക്കുക, അല്ലെങ്കിൽ [ui.showWebPage](reference/ui.md#ui.showWebPage) ഉപയോഗിച്ച് നിങ്ങളുടെ സ്വന്തം വെബ് പേജ് കാണിക്കുക. `ui` അല്ലെങ്കിൽ `scene` ഇമ്പോർട്ട് ചെയ്യുന്നത് ഒരു ചെറിയ സൂചനയോടെ `ImportError` നൽകും.
- **Cancel Pythonista-യിലേതുപോലെ പ്രവർത്തിക്കുന്നു.** ഒരു അലേർട്ടിലെ Cancel ബട്ടൺ (`console.alert`, `input_alert` ...) `KeyboardInterrupt` നൽകുന്നു. റദ്ദാക്കിയ ഡയലോഗ് (`list_dialog`, `form_dialog`, `date_dialog` ...) `None` നൽകുന്നു.
- **ചിത്രങ്ങൾ PIL ചിത്രങ്ങളാണ്.** Pillow ലഭ്യമാകുമ്പോഴെല്ലാം (Cove Python-ൽ Pillow മുൻകൂട്ടി ഉൾപ്പെടുത്തിയിട്ടുണ്ട്; Pillow ഇല്ലാത്ത എൻവയോൺമെന്റിൽ അവ ഫയലിന്റെ ബൈറ്റുകൾ നൽകുന്നു), Pythonista-യിലേതുപോലെ ഒരു ചിത്രം നൽകുന്ന ഫംഗ്ഷനുകൾ PIL ചിത്രം നൽകുന്നു.
- **ഒരു സമയം ഒരു ശബ്ദം.** Cove-ൽ ഒരു പ്ലെയർ മാത്രമേയുള്ളൂ. ഒരു പുതിയ ശബ്ദം നിലവിൽ പ്ലേ ചെയ്യുന്ന ശബ്ദത്തിന് പകരമാകുന്നു.
- **നിങ്ങളുടെ സ്വന്തം മൊഡ്യൂളുകൾക്ക് മുൻഗണന.** മറ്റെല്ലാത്തിനും ശേഷമാണ് Python Pythonista-യുടെ പേരുകൾക്കായി തിരയുന്നത്. ഇതേ പേരുള്ള ഒരു പാക്കേജ് (ഉദാഹരണത്തിന് `keyboard` അല്ലെങ്കിൽ `sound`) നിങ്ങൾ pip ഉപയോഗിച്ച് ഇൻസ്റ്റാൾ ചെയ്യുകയോ, നിങ്ങളുടെ സ്ക്രിപ്റ്റിന് അടുത്ത് `sound.py` പോലുള്ള ഒരു ഫയൽ സൂക്ഷിക്കുകയോ ചെയ്താൽ, Python നിങ്ങളുടേത് ഉപയോഗിക്കും.

## എല്ലാ മൊഡ്യൂളുകളും

| Pythonista | Cove-ൽ പ്രവർത്തിക്കുന്നവ | പ്രവർത്തിക്കാത്തവ |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | 0-ന് മുകളിലുള്ള ഇൻഡക്സോടുകൂടിയ `get_image(idx)` |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` എന്നിവ ഒന്നും ചെയ്യുന്നില്ല | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, കൂടാതെ `console`-ൽ നിന്നുള്ള അലേർട്ടുകൾ | ഫോം ഫീൽഡുകളുടെ `tint_color`, `icon` (അവഗണിക്കുന്നു) |
| `notification` | ഡിലേ, തീയതി ട്രിഗർ, ആവർത്തനങ്ങൾ (മണിക്കൂർതോറും, ദിവസേന, ആഴ്ചതോറും, മാസംതോറും), ലിങ്ക്, ബട്ടണുകൾ, ഒരു ചിത്രം എന്നിവയോടുകൂടിയ `schedule`; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | ലൊക്കേഷൻ ട്രിഗറുകൾ, ടെക്സ്റ്റ് ഫീൽഡുള്ള ബട്ടണുകൾ, ഓരോ ബട്ടണിലും വ്യത്യസ്ത ലിങ്ക്, കസ്റ്റം ശബ്ദങ്ങൾ (ഡിഫോൾട്ട് ശബ്ദം പ്ലേ ചെയ്യുന്നു) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | മറ്റ് ആൽബങ്ങൾ, ഫോട്ടോകൾ എഡിറ്റ് ചെയ്യുക, മറയ്ക്കുക, പ്രിയപ്പെട്ടതാക്കുക അല്ലെങ്കിൽ ഇല്ലാതാക്കുക, `get_ui_image`, മെറ്റാഡാറ്റ. `get_assets`-ഉം ആൽബങ്ങളും ഏറ്റവും പുതിയ 100 ഫോട്ടോകൾ സൂക്ഷിക്കുന്നു |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates`, `stop_updates` എന്നിവ സ്വീകരിക്കുന്നു | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates`, `stop_updates` എന്നിവ സ്വീകരിക്കുന്നു | ഓരോ റീഡിംഗിനും ഏകദേശം ഒരു സെക്കൻഡിന്റെ പത്തിലൊന്ന് സമയമെടുക്കുന്നു |
| `sound` | ഒരു സൗണ്ട് ഫയലിനൊപ്പം `play_effect`, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, ദൈർഘ്യമുള്ള `Recorder` | Pythonista-യുടെ ബിൽറ്റ്-ഇൻ ശബ്ദങ്ങൾ (`'arcade:Coin_1'`), `pitch`, `pan` (അവഗണിക്കുന്നു), റെക്കോർഡിംഗ് നേരത്തെ നിർത്തുന്നത്, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; പേരുകൾ, സ്ഥാപനം, ജോലി, ഫോണുകൾ, ഇമെയിലുകൾ, വെബ് വിലാസങ്ങൾ, ജന്മദിനങ്ങൾ | കുറിപ്പുകൾ, ചിത്രങ്ങൾ, വിലാസങ്ങൾ മാറ്റുന്നത് (അവ വായിക്കാം), ഫോണറ്റിക് പേരുകൾ, പ്രിഫിക്സുകളും സഫിക്സുകളും, അനുബന്ധ പേരുകൾ, സോഷ്യൽ പ്രൊഫൈലുകൾ, ഗ്രൂപ്പുകൾ ഉണ്ടാക്കുകയോ മാറ്റുകയോ ചെയ്യുന്നത് |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `save()` ഉള്ള `Reminder`, `delete_reminder`, തീയതിയുള്ള ഒരു `Alarm` | ലിസ്റ്റുകൾ ഉണ്ടാക്കുക, പേര് മാറ്റുക അല്ലെങ്കിൽ ഇല്ലാതാക്കുക, ലൊക്കേഷൻ അലാറങ്ങൾ, ഒന്നിൽ കൂടുതൽ അലാറങ്ങൾ |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` Safari തുറക്കുന്നു | Pythonista-യുടെ ബിൽറ്റ്-ഇൻ ബ്രൗസർ |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | ഇവ ഇമ്പോർട്ട് ചെയ്യുന്നത് പകരം എന്താണ് ഉപയോഗിക്കേണ്ടതെന്ന് പറയുന്നു |

## അലേർട്ടുകളും ഡയലോഗുകളും

ഈ Pythonista സ്ക്രിപ്റ്റ് മാറ്റങ്ങളില്ലാതെ Cove-ൽ പ്രവർത്തിക്കും:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert`-ൽ Cancel ടാപ്പ് ചെയ്യുന്നത് `KeyboardInterrupt` നൽകുകയും സ്ക്രിപ്റ്റ് നിർത്തുകയും ചെയ്യുന്നു. `list_dialog` അടയ്ക്കുന്നത് `None` നൽകുന്നു.

ഇത് തന്നെയാണ് Cove SDK-യിലും, എന്നാൽ അവിടെ Cancel ഒരിക്കലും സ്ക്രിപ്റ്റ് നിർത്തുന്നില്ല:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog`, `edit_list_dialog` എന്നിവ ഒരു ഷീറ്റിൽ ചെറിയ വെബ് പേജ് കാണിക്കുന്നു. അതിലെ Done ബട്ടൺ മൂല്യങ്ങൾ നൽകുന്നു, ഷീറ്റ് അടയ്ക്കുന്നത് `None` നൽകുന്നു.

## ഫോട്ടോകളും ക്യാമറയും

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()`, `photos.pick_image()` എന്നിവ സിസ്റ്റം ഫോട്ടോ പിക്കർ ഉപയോഗിക്കുന്നു, ഇതിന് അനുമതി ആവശ്യമില്ല. `get_assets()`, `get_screenshots_album()` എന്നിവ ആദ്യമായി ഫോട്ടോ ലൈബ്രറിയിലേക്ക് ആക്സസ് ചോദിക്കുന്നു. അവയുടെ അസറ്റുകൾ `~/Cove SDK/Photos`-ലുള്ള പകർപ്പുകളാണ്, അതിനാൽ നിങ്ങൾക്ക് അവ വായിക്കാൻ കഴിയും, പക്ഷേ ലൈബ്രറിയിൽ എഡിറ്റ് ചെയ്യാനോ ഇല്ലാതാക്കാനോ കഴിയില്ല.

ലൈബ്രറിയിലെ ഏറ്റവും പുതിയ ഫോട്ടോകൾ പലപ്പോഴും HEIC ആണ്, Pillow-ന് HEIC തുറക്കാൻ കഴിയില്ല. `Asset.get_image()` അപ്പോൾ അത് അറിയിക്കും. `pick_image()`, `pick_asset()`, `capture_image()` എന്നിവയിൽ നിന്നുള്ള ചിത്രങ്ങൾ JPEG ആണ്.

## ശബ്ദവും സംസാരവും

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

Cove-ൽ `Recorder.record()`-ന് സെക്കൻഡുകളിൽ ദൈർഘ്യം ആവശ്യമാണ്, റെക്കോർഡിംഗ് അത്രയും സമയം പ്രവർത്തിക്കുന്നു: അവസാനിക്കുന്നതിന് മുമ്പ് `stop()` വിളിക്കുന്നത് `NotImplementedError` നൽകുന്നു. `recorder.wait()` എന്നത് Cove-ന്റെ ഒരു കൂട്ടിച്ചേർക്കലാണ്: ഫയൽ സേവ് ആകുന്നത് വരെ ഇത് കാത്തിരിക്കുന്നു.

നിങ്ങളുടെ സ്ക്രിപ്റ്റിന് അടുത്ത് വച്ചിരിക്കുന്ന `.wav`, `.mp3` അല്ലെങ്കിൽ `.m4a` പോലുള്ള ഒരു സൗണ്ട് ഫയൽ `play_effect()` പ്ലേ ചെയ്യുന്നു. Pythonista-യുടെ ബിൽറ്റ്-ഇൻ ശബ്ദങ്ങൾ Cove-ൽ ഇല്ല.

## അറിയിപ്പുകൾ

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning` പോലുള്ള ഒരു ലിങ്ക് ടാപ്പ് ചെയ്യുമ്പോൾ Cove-ൽ `Scripts/log.py` പ്രവർത്തിപ്പിക്കുന്ന ഒരു അറിയിപ്പായി മാറുന്നു. പാത Cove-ന്റെ ഫോൾഡറിൽ നിന്നാണ് എടുക്കുന്നത്. മറ്റേതൊരു ലിങ്കും അതുപോലെ തന്നെ തുറക്കുന്നു.

## Keychain, കോൺടാക്റ്റുകൾ, റിമൈൻഡറുകൾ

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

നിങ്ങളുടെ സ്ക്രിപ്റ്റുകൾ [data.keychain.set](reference/data.md#data.keychain.set) ഉപയോഗിച്ച് സേവ് ചെയ്യുന്നവയ്ക്ക് അടുത്തായി keychain മൊഡ്യൂൾ അതിന്റെ പാസ്‌വേഡുകൾ സൂക്ഷിക്കുന്നു. Pythonista-യിലേതുപോലെ `contacts`, `reminders` എന്നിവ ആദ്യമായി ആക്സസ് ചോദിക്കുന്നു. Cove-ൽ, കോൺടാക്റ്റ് ഐഡികൾ അക്കങ്ങളല്ല, ടെക്സ്റ്റാണ്.

## ടെർമിനലിൽ നിന്നുള്ള സ്വകാര്യ ഡാറ്റ

ടെർമിനലിലെ ഒരു പ്രോഗ്രാം ആദ്യമായി ക്ലിപ്പ്ബോർഡ്, കീചെയിൻ അല്ലെങ്കിൽ മറ്റ് സ്വകാര്യ ഡാറ്റ വായിക്കുമ്പോൾ, ടെർമിനൽ പ്രോഗ്രാമുകൾക്ക് അത് ചെയ്യാമോ എന്ന് Cove നിങ്ങളോട് ഒരിക്കൽ ചോദിക്കും ([ആശയങ്ങൾ](concepts.md) കാണുക).

## Cove SDK-യിലേക്ക് മാറുന്നു

പഴയ സ്ക്രിപ്റ്റുകൾ കൊണ്ടുവരാനുള്ള വേഗത്തിലുള്ള മാർഗമാണ് Pythonista-യുടെ മൊഡ്യൂളുകൾ. പുതിയ സ്ക്രിപ്റ്റുകൾക്കായി, `cove` മൊഡ്യൂളിന് കൂടുതൽ കാര്യങ്ങൾ ചെയ്യാൻ കഴിയും: കലണ്ടറുകൾ, വിജറ്റുകൾ, Live Activities, Shortcuts, ഓൺ-ഡിവൈസ് മോഡൽ, കാലാവസ്ഥ, മാപ്പുകൾ, Health, NFC എന്നിവയും അതിലേറെയും. [ആരംഭിക്കുക](getting-started.md) എന്നതിൽ നിന്ന് തുടങ്ങുക, അല്ലെങ്കിൽ [റഫറൻസിൽ](reference/index.md) ഏതെങ്കിലും മെത്തേഡ് കണ്ടെത്തുക.

# Pythonista ದಿಂದ ಬರುತ್ತಿದ್ದೀರಾ

Cove ನಲ್ಲಿ Pythonista ದ ಹೆಸರುಗಳು ಮತ್ತು ಫಂಕ್ಷನ್‌ಗಳನ್ನು ಹೊಂದಿರುವ ಮಾಡ್ಯೂಲ್‌ಗಳಿವೆ: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` ಮತ್ತು `keychain`. ಅನೇಕ Pythonista ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು Cove ನಲ್ಲಿ ಯಾವುದೇ ಬದಲಾವಣೆಯಿಲ್ಲದೆ ಚಲಿಸುತ್ತವೆ.

ಈ ಮಾಡ್ಯೂಲ್‌ಗಳನ್ನು Cove SDK (`import cove`) ಮೇಲೆ ನಿರ್ಮಿಸಲಾಗಿದೆ, ಆದ್ದರಿಂದ `import cove` ಕೆಲಸ ಮಾಡುವಲ್ಲೆಲ್ಲಾ ಇವೂ ಕೆಲಸ ಮಾಡುತ್ತವೆ. Cove ಮಾಡಲು ಸಾಧ್ಯವಾಗದ ಏನನ್ನಾದರೂ Pythonista ಮಾಡಲು ಸಾಧ್ಯವಾದಾಗ, ಆ ಫಂಕ್ಷನ್ `NotImplementedError` ಅನ್ನು ನೀಡುತ್ತದೆ ಮತ್ತು ಅದರ ಬದಲಿಗೆ ಏನನ್ನು ಬಳಸಬೇಕೆಂದು ತಿಳಿಸುತ್ತದೆ. ಅದು ಎಂದಿಗೂ ಕೆಲಸ ಮಾಡುವಂತೆ ನಟಿಸುವುದಿಲ್ಲ.

## ಅವುಗಳನ್ನು ಆನ್ ಮಾಡಿ

Cove ನ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಇದನ್ನು ಒಮ್ಮೆ ಚಲಾಯಿಸಿ:

```sh
python3 -m cove.pythonista
```

ಅಂದಿನಿಂದ, ಪ್ರತಿಯೊಂದು Python ಸ್ಕ್ರಿಪ್ಟ್ ಸಹ `import console`, `import dialogs` ಮತ್ತು ಉಳಿದವುಗಳನ್ನು ಮಾಡಬಹುದು. Pythonista ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು Cove ನ ಫೋಲ್ಡರ್‌ಗೆ ನಕಲಿಸಿ ಮತ್ತು ಅದನ್ನು ಚಲಾಯಿಸಿ.

ಈ ಕಮಾಂಡ್ ನಿಮ್ಮ Python ನ ಪ್ಯಾಕೇಜ್‌ಗಳ ಫೋಲ್ಡರ್‌ಗೆ `cove_pythonista.pth` ಎಂಬ ಸಣ್ಣ ಫೈಲ್ ಅನ್ನು ಸೇರಿಸುತ್ತದೆ. ವರ್ಚುವಲ್ ಎನ್ವಿರಾನ್‌ಮೆಂಟ್‌ನಲ್ಲಿ, ಅದನ್ನು ಆ ಎನ್ವಿರಾನ್‌ಮೆಂಟ್‌ನ ಒಳಗೆ ಚಲಾಯಿಸಿ. ಮಾಡ್ಯೂಲ್‌ಗಳನ್ನು ಮತ್ತೆ ಆಫ್ ಮಾಡಲು, `python3 -m cove.pythonista --remove` ಅನ್ನು ಚಲಾಯಿಸಿ.

ಒಂದೇ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಾಗಿ, ಮೇಲ್ಭಾಗದಲ್ಲಿರುವ ಎರಡು ಸಾಲುಗಳು ಅದೇ ಕೆಲಸವನ್ನು ಮಾಡುತ್ತವೆ:

```python
import cove.pythonista
cove.pythonista.activate()
```

## ಮುಖ್ಯ ವ್ಯತ್ಯಾಸಗಳು

- **ನಿಜವಾದ Python.** Cove ನ Python ಎಂದರೆ pip ಮತ್ತು ಟರ್ಮಿನಲ್ ಹೊಂದಿರುವ CPython ಆಗಿದೆ. ನಿಮ್ಮ ಸ್ಕ್ರಿಪ್ಟ್ Pythonista ದ ಮಾಡ್ಯೂಲ್‌ಗಳ ಜೊತೆಗೆ ಯಾವುದೇ ಪ್ಯಾಕೇಜ್ ಅನ್ನು ಬಳಸಬಹುದು.
- **`ui` ಇಲ್ಲ ಮತ್ತು Pythonista ದ `scene` ಇಲ್ಲ.** Pythonista ದ `ui` ಮಾಡ್ಯೂಲ್ ಮತ್ತು ಅದರ `scene` API Cove ನಲ್ಲಿ ಇಲ್ಲ. ಡೈಲಾಗ್‌ಗಳಿಗಾಗಿ `dialogs` ಮತ್ತು `console` ಬಳಸಿ, ಅಥವಾ [ui.showWebPage](reference/ui.md#ui.showWebPage) ಮೂಲಕ ನಿಮ್ಮದೇ ವೆಬ್ ಪುಟವನ್ನು ತೋರಿಸಿ. `ui` ಅಥವಾ `scene` ಅನ್ನು ಇಂಪೋರ್ಟ್ ಮಾಡಿದರೆ ಸಣ್ಣ ಸುಳಿವಿನೊಂದಿಗೆ `ImportError` ಬರುತ್ತದೆ.
- **Cancel Pythonista ದಂತೆಯೇ ಕೆಲಸ ಮಾಡುತ್ತದೆ.** ಅಲರ್ಟ್‌ನ Cancel ಬಟನ್ (`console.alert`, `input_alert` ...) `KeyboardInterrupt` ಅನ್ನು ನೀಡುತ್ತದೆ. ರದ್ದುಗೊಳಿಸಿದ ಡೈಲಾಗ್ (`list_dialog`, `form_dialog`, `date_dialog` ...) `None` ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ.
- **ಚಿತ್ರಗಳು PIL ಚಿತ್ರಗಳಾಗಿರುತ್ತವೆ.** Pillow ಲಭ್ಯವಿದ್ದಾಗಲೆಲ್ಲಾ ಚಿತ್ರವನ್ನು ಹಿಂತಿರುಗಿಸುವ ಫಂಕ್ಷನ್‌ಗಳು Pythonista ದಂತೆಯೇ PIL ಚಿತ್ರವನ್ನು ನೀಡುತ್ತವೆ (Cove Python ನಲ್ಲಿ Pillow ಮೊದಲೇ ಇರುತ್ತದೆ; Pillow ಇಲ್ಲದ ಎನ್ವಿರಾನ್‌ಮೆಂಟ್‌ನಲ್ಲಿ ಅವು ಫೈಲ್‌ನ ಬೈಟ್‌ಗಳನ್ನು ನೀಡುತ್ತವೆ).
- **ಒಂದು ಸಮಯದಲ್ಲಿ ಒಂದು ಧ್ವನಿ.** Cove ನಲ್ಲಿ ಒಂದು ಪ್ಲೇಯರ್ ಇದೆ. ಹೊಸ ಧ್ವನಿಯು ಪ್ರಸ್ತುತ ಪ್ಲೇ ಆಗುತ್ತಿರುವ ಧ್ವನಿಯನ್ನು ಬದಲಾಯಿಸುತ್ತದೆ.
- **ನಿಮ್ಮ ಸ್ವಂತ ಮಾಡ್ಯೂಲ್‌ಗಳಿಗೆ ಮೊದಲ ಆದ್ಯತೆ.** Python ಉಳಿದೆಲ್ಲವನ್ನೂ ನೋಡಿದ ನಂತರ ಕೊನೆಯಲ್ಲಿ Pythonista ದ ಹೆಸರುಗಳನ್ನು ಹುಡುಕುತ್ತದೆ. ನೀವು pip ಮೂಲಕ ಅದೇ ಹೆಸರಿನ ಪ್ಯಾಕೇಜ್ ಅನ್ನು ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಿದರೆ (ಉದಾಹರಣೆಗೆ `keyboard` ಅಥವಾ `sound`), ಅಥವಾ ನಿಮ್ಮ ಸ್ಕ್ರಿಪ್ಟ್ ಪಕ್ಕದಲ್ಲಿ `sound.py` ನಂತಹ ಫೈಲ್ ಅನ್ನು ಇರಿಸಿದರೆ, Python ನಿಮ್ಮದನ್ನು ಬಳಸುತ್ತದೆ.

## ಪ್ರತಿಯೊಂದು ಮಾಡ್ಯೂಲ್

| Pythonista | Cove ನಲ್ಲಿ ಕೆಲಸ ಮಾಡುತ್ತದೆ | ಕೆಲಸ ಮಾಡುವುದಿಲ್ಲ |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | 0 ಕ್ಕಿಂತ ಹೆಚ್ಚಿನ ಇಂಡೆಕ್ಸ್ ಹೊಂದಿರುವ `get_image(idx)` |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` ಏನನ್ನೂ ಮಾಡುವುದಿಲ್ಲ | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, ಮತ್ತು `console` ನಿಂದ ಅಲರ್ಟ್‌ಗಳು | ಫಾರ್ಮ್ ಫೀಲ್ಡ್‌ಗಳ `tint_color` ಮತ್ತು `icon` (ನಿರ್ಲಕ್ಷಿಸಲಾಗುತ್ತದೆ) |
| `notification` | ವಿಳಂಬದೊಂದಿಗೆ `schedule`, ದಿನಾಂಕದ ಟ್ರಿಗರ್, ಪುನರಾವರ್ತನೆಗಳು (ಗಂಟೆಗೊಮ್ಮೆ, ಪ್ರತಿದಿನ, ವಾರಕ್ಕೊಮ್ಮೆ, ತಿಂಗಳಿಗೊಮ್ಮೆ), ಲಿಂಕ್, ಬಟನ್‌ಗಳು ಮತ್ತು ಒಂದು ಚಿತ್ರ; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | ಲೊಕೇಶನ್ ಟ್ರಿಗರ್‌ಗಳು, ಟೆಕ್ಸ್ಟ್ ಫೀಲ್ಡ್ ಇರುವ ಬಟನ್‌ಗಳು, ಪ್ರತಿ ಬಟನ್‌ಗೆ ಬೇರೆ ಲಿಂಕ್, ಕಸ್ಟಮ್ ಧ್ವನಿಗಳು (ಡೀಫಾಲ್ಟ್ ಧ್ವನಿ ಪ್ಲೇ ಆಗುತ್ತದೆ) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | ಇತರ ಆಲ್ಬಮ್‌ಗಳು, ಫೋಟೋಗಳನ್ನು ಎಡಿಟ್ ಮಾಡುವುದು, ಮರೆಮಾಡುವುದು, ಫೇವರಿಟ್ ಮಾಡುವುದು ಅಥವಾ ಅಳಿಸುವುದು, `get_ui_image`, ಮೆಟಾಡೇಟಾ. `get_assets` ಮತ್ತು ಆಲ್ಬಮ್‌ಗಳು ಹೊಸ 100 ಫೋಟೋಗಳನ್ನು ಹೊಂದಿರುತ್ತವೆ |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` ಮತ್ತು `stop_updates` ಸ್ವೀಕರಿಸಲಾಗುತ್ತದೆ | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` ಮತ್ತು `stop_updates` ಸ್ವೀಕರಿಸಲಾಗುತ್ತದೆ | ಪ್ರತಿ ರೀಡಿಂಗ್ ಸುಮಾರು ಒಂದು ಸೆಕೆಂಡಿನ ಹತ್ತನೇ ಒಂದು ಭಾಗವನ್ನು ತೆಗೆದುಕೊಳ್ಳುತ್ತದೆ |
| `sound` | ಧ್ವನಿ ಫೈಲ್‌ನೊಂದಿಗೆ `play_effect`, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, ಉದ್ದದೊಂದಿಗೆ `Recorder` | Pythonista ದ ಬಿಲ್ಟ್-ಇನ್ ಧ್ವನಿಗಳು (`'arcade:Coin_1'`), `pitch` ಮತ್ತು `pan` (ನಿರ್ಲಕ್ಷಿಸಲಾಗುತ್ತದೆ), ರೆಕಾರ್ಡಿಂಗ್ ಅನ್ನು ಬೇಗನೆ ನಿಲ್ಲಿಸುವುದು, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; ಹೆಸರುಗಳು, ಸಂಸ್ಥೆ, ಉದ್ಯೋಗ, ಫೋನ್‌ಗಳು, ಇಮೇಲ್‌ಗಳು, ವೆಬ್ ವಿಳಾಸಗಳು ಮತ್ತು ಜನ್ಮದಿನಗಳು | ಟಿಪ್ಪಣಿಗಳು, ಚಿತ್ರಗಳು, ವಿಳಾಸಗಳನ್ನು ಬದಲಾಯಿಸುವುದು (ಅವುಗಳನ್ನು ಓದಬಹುದು), ಫೋನೆಟಿಕ್ ಹೆಸರುಗಳು, ಪೂರ್ವಪ್ರತ್ಯಯಗಳು ಮತ್ತು ಉತ್ತರಪ್ರತ್ಯಯಗಳು, ಸಂಬಂಧಿತ ಹೆಸರುಗಳು, ಸಾಮಾಜಿಕ ಪ್ರೊಫೈಲ್‌ಗಳು, ಗುಂಪುಗಳನ್ನು ರಚಿಸುವುದು ಅಥವಾ ಬದಲಾಯಿಸುವುದು |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `save()` ಜೊತೆಗೆ `Reminder`, `delete_reminder`, ದಿನಾಂಕದೊಂದಿಗೆ ಒಂದು `Alarm` | ಪಟ್ಟಿಗಳನ್ನು ರಚಿಸುವುದು, ಮರುಹೆಸರಿಸುವುದು ಅಥವಾ ಅಳಿಸುವುದು, ಲೊಕೇಶನ್ ಅಲಾರ್ಮ್‌ಗಳು, ಒಂದಕ್ಕಿಂತ ಹೆಚ್ಚು ಅಲಾರ್ಮ್ |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` Safari ಅನ್ನು ತೆರೆಯುತ್ತದೆ | Pythonista ದ ಬಿಲ್ಟ್-ಇನ್ ಬ್ರೌಸರ್ |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | ಅವುಗಳನ್ನು ಇಂಪೋರ್ಟ್ ಮಾಡಿದರೆ ಬದಲಿಗೆ ಏನನ್ನು ಬಳಸಬೇಕೆಂದು ತಿಳಿಸುತ್ತದೆ |

## ಅಲರ್ಟ್‌ಗಳು ಮತ್ತು ಡೈಲಾಗ್‌ಗಳು

ಈ Pythonista ಸ್ಕ್ರಿಪ್ಟ್ Cove ನಲ್ಲಿ ಯಾವುದೇ ಬದಲಾವಣೆಯಿಲ್ಲದೆ ಚಲಿಸುತ್ತದೆ:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert` ನಲ್ಲಿ Cancel ಅನ್ನು ಟ್ಯಾಪ್ ಮಾಡಿದರೆ `KeyboardInterrupt` ಬರುತ್ತದೆ ಮತ್ತು ಸ್ಕ್ರಿಪ್ಟ್ ನಿಲ್ಲುತ್ತದೆ. `list_dialog` ಅನ್ನು ಮುಚ್ಚಿದರೆ `None` ಹಿಂತಿರುಗುತ್ತದೆ.

Cove SDK ನಲ್ಲಿಯೂ ಇದೇ ರೀತಿ, ಆದರೆ ಇಲ್ಲಿ Cancel ಎಂದಿಗೂ ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು ನಿಲ್ಲಿಸುವುದಿಲ್ಲ:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` ಮತ್ತು `edit_list_dialog` ಶೀಟ್‌ನಲ್ಲಿ ಒಂದು ಸಣ್ಣ ವೆಬ್ ಪುಟವನ್ನು ತೋರಿಸುತ್ತವೆ. ಅದರ Done ಬಟನ್ ಮೌಲ್ಯಗಳನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ, ಮತ್ತು ಶೀಟ್ ಅನ್ನು ಮುಚ್ಚಿದರೆ `None` ಹಿಂತಿರುಗುತ್ತದೆ.

## ಫೋಟೋಗಳು ಮತ್ತು ಕ್ಯಾಮೆರಾ

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` ಮತ್ತು `photos.pick_image()` ಸಿಸ್ಟಮ್ ಫೋಟೋ ಪಿಕರ್ ಅನ್ನು ಬಳಸುತ್ತವೆ, ಇದಕ್ಕೆ ಯಾವುದೇ ಅನುಮತಿಯ ಅಗತ್ಯವಿಲ್ಲ. `get_assets()` ಮತ್ತು `get_screenshots_album()` ಮೊದಲ ಬಾರಿಗೆ ಫೋಟೋ ಲೈಬ್ರರಿಗೆ ಪ್ರವೇಶವನ್ನು ಕೇಳುತ್ತವೆ. ಅವುಗಳ ಅಸೆಟ್‌ಗಳು `~/Cove SDK/Photos` ನಲ್ಲಿರುವ ಪ್ರತಿಗಳಾಗಿರುತ್ತವೆ, ಆದ್ದರಿಂದ ನೀವು ಅವುಗಳನ್ನು ಓದಬಹುದು, ಆದರೆ ಲೈಬ್ರರಿಯಲ್ಲಿ ಅವುಗಳನ್ನು ಎಡಿಟ್ ಮಾಡಲು ಅಥವಾ ಅಳಿಸಲು ಸಾಧ್ಯವಿಲ್ಲ.

ಲೈಬ್ರರಿಯಲ್ಲಿರುವ ಹೊಸ ಫೋಟೋಗಳು ಸಾಮಾನ್ಯವಾಗಿ HEIC ಆಗಿರುತ್ತವೆ, ಮತ್ತು Pillow ಗೆ HEIC ಅನ್ನು ತೆರೆಯಲು ಸಾಧ್ಯವಾಗುವುದಿಲ್ಲ. ಆಗ `Asset.get_image()` ಅದನ್ನು ತಿಳಿಸುತ್ತದೆ. `pick_image()`, `pick_asset()` ಮತ್ತು `capture_image()` ನಿಂದ ಬರುವ ಚಿತ್ರಗಳು JPEG ಆಗಿರುತ್ತವೆ.

## ಧ್ವನಿ ಮತ್ತು ಮಾತು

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

Cove ನಲ್ಲಿ `Recorder.record()` ಗೆ ಸೆಕೆಂಡುಗಳಲ್ಲಿ ಉದ್ದದ ಅಗತ್ಯವಿದೆ, ಮತ್ತು ರೆಕಾರ್ಡಿಂಗ್ ಅಷ್ಟು ಸಮಯದವರೆಗೆ ನಡೆಯುತ್ತದೆ: ಕೊನೆಯಾಗುವ ಮೊದಲು `stop()` ಮಾಡಿದರೆ `NotImplementedError` ಬರುತ್ತದೆ. `recorder.wait()` ಎಂಬುದು Cove ನ ಹೆಚ್ಚುವರಿ ಸೌಲಭ್ಯವಾಗಿದೆ: ಫೈಲ್ ಸೇವ್ ಆಗುವವರೆಗೆ ಅದು ಕಾಯುತ್ತದೆ.

`play_effect()` ನಿಮ್ಮ ಸ್ಕ್ರಿಪ್ಟ್ ಪಕ್ಕದಲ್ಲಿ ನೀವು ಇರಿಸಿದ `.wav`, `.mp3` ಅಥವಾ `.m4a` ನಂತಹ ಧ್ವನಿ ಫೈಲ್ ಅನ್ನು ಪ್ಲೇ ಮಾಡುತ್ತದೆ. Pythonista ದ ಬಿಲ್ಟ್-ಇನ್ ಧ್ವನಿಗಳು Cove ನಲ್ಲಿ ಇಲ್ಲ.

## ನೋಟಿಫಿಕೇಶನ್‌ಗಳು

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning` ನಂತಹ ಲಿಂಕ್ ಅನ್ನು ಟ್ಯಾಪ್ ಮಾಡಿದಾಗ, ಅದು Cove ನಲ್ಲಿ `Scripts/log.py` ಅನ್ನು ಚಲಾಯಿಸುವ ನೋಟಿಫಿಕೇಶನ್ ಆಗುತ್ತದೆ. ಪಥವನ್ನು Cove ನ ಫೋಲ್ಡರ್‌ನಿಂದ ತೆಗೆದುಕೊಳ್ಳಲಾಗುತ್ತದೆ. ಬೇರೆ ಯಾವುದೇ ಲಿಂಕ್ ಇದ್ದಂತೆಯೇ ತೆರೆಯುತ್ತದೆ.

## Keychain, ಸಂಪರ್ಕಗಳು ಮತ್ತು ರಿಮೈಂಡರ್‌ಗಳು

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

ಕೀಚೈನ್ ಮಾಡ್ಯೂಲ್ ತನ್ನ ಪಾಸ್‌ವರ್ಡ್‌ಗಳನ್ನು ನಿಮ್ಮ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು [data.keychain.set](reference/data.md#data.keychain.set) ಮೂಲಕ ಸೇವ್ ಮಾಡುವ ಪಾಸ್‌ವರ್ಡ್‌ಗಳ ಪಕ್ಕದಲ್ಲೇ ಇರಿಸುತ್ತದೆ. Pythonista ದಂತೆಯೇ `contacts` ಮತ್ತು `reminders` ಮೊದಲ ಬಾರಿಗೆ ಪ್ರವೇಶವನ್ನು ಕೇಳುತ್ತವೆ. Cove ನಲ್ಲಿ, ಸಂಪರ್ಕ ಐಡಿಗಳು ಸಂಖ್ಯೆಗಳಲ್ಲ, ಟೆಕ್ಸ್ಟ್ ಆಗಿರುತ್ತವೆ.

## ಟರ್ಮಿನಲ್‌ನಿಂದ ವೈಯಕ್ತಿಕ ಡೇಟಾ

ಟರ್ಮಿನಲ್‌ನಲ್ಲಿರುವ ಪ್ರೋಗ್ರಾಂ ಮೊದಲ ಬಾರಿಗೆ ಕ್ಲಿಪ್‌ಬೋರ್ಡ್, ಕೀಚೈನ್ ಅಥವಾ ಇತರ ವೈಯಕ್ತಿಕ ಡೇಟಾವನ್ನು ಓದಿದಾಗ, ಟರ್ಮಿನಲ್ ಪ್ರೋಗ್ರಾಂಗಳು ಅದನ್ನು ಮಾಡಬಹುದೇ ಎಂದು Cove ನಿಮಗೆ ಒಮ್ಮೆ ಕೇಳುತ್ತದೆ ([ಪರಿಕಲ್ಪನೆಗಳು](concepts.md) ನೋಡಿ).

## Cove SDK ಗೆ ಮುಂದುವರಿಯುವುದು

ಹಳೆಯ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ತರಲು Pythonista ದ ಮಾಡ್ಯೂಲ್‌ಗಳು ತ್ವರಿತ ಮಾರ್ಗವಾಗಿದೆ. ಹೊಸ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳಿಗಾಗಿ, `cove` ಮಾಡ್ಯೂಲ್ ಇನ್ನೂ ಹೆಚ್ಚಿನದನ್ನು ಮಾಡಬಲ್ಲದು: ಕ್ಯಾಲೆಂಡರ್‌ಗಳು, ವಿಜೆಟ್‌ಗಳು, ಲೈವ್ ಚಟುವಟಿಕೆಗಳು, ಶಾರ್ಟ್‌ಕಟ್‌ಗಳು, ಆನ್-ಡಿವೈಸ್ ಮಾಡೆಲ್, ಹವಾಮಾನ, ನಕ್ಷೆಗಳು, Health, NFC ಮತ್ತು ಇನ್ನಷ್ಟು. [ಪ್ರಾರಂಭಿಸಿ](getting-started.md) ನೊಂದಿಗೆ ಶುರುಮಾಡಿ, ಅಥವಾ [ಉಲ್ಲೇಖದಲ್ಲಿ](reference/index.md) ಯಾವುದೇ ಮೆಥಡ್ ಅನ್ನು ಹುಡುಕಿ.

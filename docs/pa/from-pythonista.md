# Pythonista ਤੋਂ ਆਉਣਾ

Cove ਵਿੱਚ Pythonista ਦੇ ਨਾਵਾਂ ਅਤੇ ਫੰਕਸ਼ਨਾਂ ਵਾਲੇ ਮੋਡਿਊਲ ਹਨ: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` ਅਤੇ `keychain`। Pythonista ਦੀਆਂ ਕਈ ਸਕ੍ਰਿਪਟਾਂ Cove ਵਿੱਚ ਬਿਨਾਂ ਕਿਸੇ ਬਦਲਾਅ ਦੇ ਚੱਲਦੀਆਂ ਹਨ।

ਇਹ ਮੋਡਿਊਲ Cove SDK (`import cove`) 'ਤੇ ਬਣੇ ਹਨ, ਇਸ ਲਈ ਇਹ ਉੱਥੇ ਹੀ ਕੰਮ ਕਰਦੇ ਹਨ ਜਿੱਥੇ `import cove` ਕੰਮ ਕਰਦਾ ਹੈ। ਜਦੋਂ Pythonista ਕੋਈ ਅਜਿਹਾ ਕੰਮ ਕਰ ਸਕਦਾ ਹੈ ਜੋ Cove ਨਹੀਂ ਕਰ ਸਕਦਾ, ਤਾਂ ਫੰਕਸ਼ਨ `NotImplementedError` ਦਿੰਦਾ ਹੈ ਅਤੇ ਦੱਸਦਾ ਹੈ ਕਿ ਇਸ ਦੀ ਬਜਾਏ ਕੀ ਵਰਤਣਾ ਹੈ। ਇਹ ਕਦੇ ਵੀ ਕੰਮ ਕਰਨ ਦਾ ਦਿਖਾਵਾ ਨਹੀਂ ਕਰਦਾ।

## ਇਹਨਾਂ ਨੂੰ ਚਾਲੂ ਕਰੋ

Cove ਦੇ ਟਰਮੀਨਲ ਵਿੱਚ ਇਹ ਇੱਕ ਵਾਰ ਚਲਾਓ:

```sh
python3 -m cove.pythonista
```

ਉਸ ਤੋਂ ਬਾਅਦ, ਹਰ Python ਸਕ੍ਰਿਪਟ `import console`, `import dialogs` ਅਤੇ ਬਾਕੀ ਮੋਡਿਊਲ ਵਰਤ ਸਕਦੀ ਹੈ। Pythonista ਸਕ੍ਰਿਪਟ ਨੂੰ Cove ਦੇ ਫੋਲਡਰ ਵਿੱਚ ਕਾਪੀ ਕਰੋ ਅਤੇ ਚਲਾਓ।

ਇਹ ਕਮਾਂਡ ਤੁਹਾਡੇ Python ਦੇ ਪੈਕੇਜ ਫੋਲਡਰ ਵਿੱਚ ਇੱਕ ਛੋਟੀ ਫਾਈਲ, `cove_pythonista.pth`, ਜੋੜਦੀ ਹੈ। ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਵਿੱਚ, ਇਸ ਨੂੰ ਵਾਤਾਵਰਣ ਦੇ ਅੰਦਰ ਚਲਾਓ। ਮੋਡਿਊਲਾਂ ਨੂੰ ਦੁਬਾਰਾ ਬੰਦ ਕਰਨ ਲਈ, `python3 -m cove.pythonista --remove` ਚਲਾਓ।

ਇੱਕ ਸਿੰਗਲ ਸਕ੍ਰਿਪਟ ਲਈ, ਉੱਪਰ ਦਿੱਤੀਆਂ ਦੋ ਲਾਈਨਾਂ ਵੀ ਇਹੀ ਕੰਮ ਕਰਦੀਆਂ ਹਨ:

```python
import cove.pythonista
cove.pythonista.activate()
```

## ਮੁੱਖ ਅੰਤਰ

- **ਅਸਲੀ Python.** Cove ਦਾ Python, pip ਅਤੇ ਟਰਮੀਨਲ ਦੇ ਨਾਲ CPython ਹੈ। ਤੁਹਾਡੀ ਸਕ੍ਰਿਪਟ Pythonista ਦੇ ਮੋਡਿਊਲਾਂ ਦੇ ਨਾਲ ਕੋਈ ਵੀ ਪੈਕੇਜ ਵਰਤ ਸਕਦੀ ਹੈ।
- **ਕੋਈ `ui` ਅਤੇ ਕੋਈ Pythonista `scene` ਨਹੀਂ।** Pythonista ਦਾ `ui` ਮੋਡਿਊਲ ਅਤੇ ਇਸ ਦਾ `scene` API Cove ਵਿੱਚ ਨਹੀਂ ਹਨ। ਡਾਇਲਾਗਾਂ ਲਈ `dialogs` ਅਤੇ `console` ਵਰਤੋ, ਜਾਂ [ui.showWebPage](reference/ui.md#ui.showWebPage) ਨਾਲ ਆਪਣਾ ਵੈੱਬ ਪੇਜ ਦਿਖਾਓ। `ui` ਜਾਂ `scene` ਨੂੰ ਇੰਪੋਰਟ ਕਰਨ ਨਾਲ ਇੱਕ ਛੋਟੇ ਸੰਕੇਤ ਦੇ ਨਾਲ `ImportError` ਆਉਂਦਾ ਹੈ।
- **ਰੱਦ ਕਰਨਾ Pythonista ਵਾਂਗ ਕੰਮ ਕਰਦਾ ਹੈ।** ਅਲਰਟ ਦਾ ਰੱਦ ਕਰੋ ਬਟਨ (`console.alert`, `input_alert` ...) `KeyboardInterrupt` ਦਿੰਦਾ ਹੈ। ਰੱਦ ਕੀਤਾ ਗਿਆ ਡਾਇਲਾਗ (`list_dialog`, `form_dialog`, `date_dialog` ...) `None` ਵਾਪਸ ਕਰਦਾ ਹੈ।
- **ਤਸਵੀਰਾਂ PIL ਤਸਵੀਰਾਂ ਹਨ।** ਤਸਵੀਰ ਵਾਪਸ ਕਰਨ ਵਾਲੇ ਫੰਕਸ਼ਨ, Pythonista ਵਾਂਗ, ਜਦੋਂ ਵੀ Pillow ਉਪਲਬਧ ਹੋਵੇ, ਇੱਕ PIL ਤਸਵੀਰ ਦਿੰਦੇ ਹਨ (Cove Python ਵਿੱਚ Pillow ਪਹਿਲਾਂ ਤੋਂ ਸ਼ਾਮਲ ਹੁੰਦਾ ਹੈ; Pillow ਤੋਂ ਬਿਨਾਂ ਵਾਲੇ ਵਾਤਾਵਰਣ ਵਿੱਚ ਇਹ ਫਾਈਲ ਦੇ ਬਾਈਟਸ ਦਿੰਦੇ ਹਨ)।
- **ਇੱਕ ਸਮੇਂ ਵਿੱਚ ਇੱਕ ਆਵਾਜ਼।** Cove ਵਿੱਚ ਇੱਕ ਪਲੇਅਰ ਹੈ। ਨਵੀਂ ਆਵਾਜ਼ ਚੱਲ ਰਹੀ ਆਵਾਜ਼ ਦੀ ਥਾਂ ਲੈ ਲੈਂਦੀ ਹੈ।
- **ਤੁਹਾਡੇ ਆਪਣੇ ਮੋਡਿਊਲ ਪਹਿਲਾਂ ਆਉਂਦੇ ਹਨ।** Python ਬਾਕੀ ਸਭ ਕੁਝ ਤੋਂ ਬਾਅਦ, ਅੰਤ ਵਿੱਚ Pythonista ਦੇ ਨਾਵਾਂ ਦੀ ਖੋਜ ਕਰਦਾ ਹੈ। ਜੇਕਰ ਤੁਸੀਂ pip ਨਾਲ ਇੱਕੋ ਨਾਮ ਵਾਲਾ ਪੈਕੇਜ ਇੰਸਟਾਲ ਕਰਦੇ ਹੋ (ਉਦਾਹਰਨ ਲਈ `keyboard` ਜਾਂ `sound`), ਜਾਂ ਆਪਣੀ ਸਕ੍ਰਿਪਟ ਦੇ ਕੋਲ `sound.py` ਵਰਗੀ ਫਾਈਲ ਰੱਖਦੇ ਹੋ, ਤਾਂ Python ਤੁਹਾਡੀ ਫਾਈਲ ਵਰਤਦਾ ਹੈ।

## ਹਰ ਮੋਡਿਊਲ

| Pythonista | Cove ਵਿੱਚ ਕੰਮ ਕਰਦਾ ਹੈ | ਕੰਮ ਨਹੀਂ ਕਰਦਾ |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | 0 ਤੋਂ ਉੱਪਰ ਦੇ ਇੰਡੈਕਸ ਵਾਲਾ `get_image(idx)` |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` ਕੁਝ ਨਹੀਂ ਕਰਦੇ | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, ਅਤੇ `console` ਤੋਂ ਅਲਰਟ | ਫਾਰਮ ਫੀਲਡਾਂ ਦਾ `tint_color` ਅਤੇ `icon` (ਨਜ਼ਰਅੰਦਾਜ਼ ਕੀਤਾ ਜਾਂਦਾ ਹੈ) |
| `notification` | ਦੇਰੀ ਨਾਲ `schedule`, ਮਿਤੀ ਟਰਿੱਗਰ, ਦੁਹਰਾਓ (ਘੰਟੇਵਾਰ, ਰੋਜ਼ਾਨਾ, ਹਫ਼ਤਾਵਾਰੀ, ਮਹੀਨਾਵਾਰ), ਲਿੰਕ, ਬਟਨ ਅਤੇ ਇੱਕ ਤਸਵੀਰ; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | ਟਿਕਾਣਾ ਟਰਿੱਗਰ, ਟੈਕਸਟ ਫੀਲਡ ਵਾਲੇ ਬਟਨ, ਪ੍ਰਤੀ ਬਟਨ ਵੱਖਰਾ ਲਿੰਕ, ਕਸਟਮ ਆਵਾਜ਼ਾਂ (ਡਿਫੌਲਟ ਆਵਾਜ਼ ਵੱਜਦੀ ਹੈ) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | ਹੋਰ ਐਲਬਮਾਂ, ਫੋਟੋਆਂ ਨੂੰ ਸੰਪਾਦਿਤ ਕਰਨਾ, ਲੁਕਾਉਣਾ, ਮਨਪਸੰਦ ਬਣਾਉਣਾ ਜਾਂ ਮਿਟਾਉਣਾ, `get_ui_image`, ਮੈਟਾਡੇਟਾ। `get_assets` ਅਤੇ ਐਲਬਮਾਂ ਵਿੱਚ ਸਭ ਤੋਂ ਨਵੀਆਂ 100 ਫੋਟੋਆਂ ਹੁੰਦੀਆਂ ਹਨ |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` ਅਤੇ `stop_updates` ਸਵੀਕਾਰ ਕੀਤੇ ਜਾਂਦੇ ਹਨ | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` ਅਤੇ `stop_updates` ਸਵੀਕਾਰ ਕੀਤੇ ਜਾਂਦੇ ਹਨ | ਹਰ ਰੀਡਿੰਗ ਵਿੱਚ ਲਗਭਗ ਇੱਕ ਸਕਿੰਟ ਦਾ ਦਸਵਾਂ ਹਿੱਸਾ ਲੱਗਦਾ ਹੈ |
| `sound` | ਆਵਾਜ਼ ਫਾਈਲ ਨਾਲ `play_effect`, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, ਲੰਬਾਈ ਵਾਲਾ `Recorder` | Pythonista ਦੀਆਂ ਬਿਲਟ-ਇਨ ਆਵਾਜ਼ਾਂ (`'arcade:Coin_1'`), `pitch` ਅਤੇ `pan` (ਨਜ਼ਰਅੰਦਾਜ਼ ਕੀਤੇ ਜਾਂਦੇ ਹਨ), ਰਿਕਾਰਡਿੰਗ ਨੂੰ ਜਲਦੀ ਰੋਕਣਾ, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; ਨਾਮ, ਸੰਸਥਾ, ਨੌਕਰੀ, ਫ਼ੋਨ, ਈਮੇਲ, ਵੈੱਬ ਪਤੇ ਅਤੇ ਜਨਮਦਿਨ | ਨੋਟਸ, ਤਸਵੀਰਾਂ, ਪਤੇ ਬਦਲਣਾ (ਉਹ ਪੜ੍ਹੇ ਜਾ ਸਕਦੇ ਹਨ), ਧੁਨੀਆਤਮਕ ਨਾਮ, ਅਗੇਤਰ ਅਤੇ ਪਿਛੇਤਰ, ਸੰਬੰਧਿਤ ਨਾਮ, ਸੋਸ਼ਲ ਪ੍ਰੋਫਾਈਲ, ਗਰੁੱਪ ਬਣਾਉਣਾ ਜਾਂ ਬਦਲਣਾ |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `save()` ਨਾਲ `Reminder`, `delete_reminder`, ਮਿਤੀ ਵਾਲਾ ਇੱਕ `Alarm` | ਸੂਚੀਆਂ ਬਣਾਉਣਾ, ਨਾਮ ਬਦਲਣਾ ਜਾਂ ਮਿਟਾਉਣਾ, ਟਿਕਾਣਾ ਅਲਾਰਮ, ਇੱਕ ਤੋਂ ਵੱਧ ਅਲਾਰਮ |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` Safari ਖੋਲ੍ਹਦਾ ਹੈ | Pythonista ਦਾ ਬਿਲਟ-ਇਨ ਬ੍ਰਾਊਜ਼ਰ |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | ਇਹਨਾਂ ਨੂੰ ਇੰਪੋਰਟ ਕਰਨ 'ਤੇ ਦੱਸਿਆ ਜਾਂਦਾ ਹੈ ਕਿ ਇਸ ਦੀ ਬਜਾਏ ਕੀ ਵਰਤਣਾ ਹੈ |

## ਅਲਰਟ ਅਤੇ ਡਾਇਲਾਗ

ਇਹ Pythonista ਸਕ੍ਰਿਪਟ Cove ਵਿੱਚ ਬਿਨਾਂ ਕਿਸੇ ਬਦਲਾਅ ਦੇ ਚੱਲਦੀ ਹੈ:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert` ਵਿੱਚ ਰੱਦ ਕਰੋ 'ਤੇ ਟੈਪ ਕਰਨ ਨਾਲ `KeyboardInterrupt` ਆਉਂਦਾ ਹੈ ਅਤੇ ਸਕ੍ਰਿਪਟ ਰੁਕ ਜਾਂਦੀ ਹੈ। `list_dialog` ਨੂੰ ਬੰਦ ਕਰਨ ਨਾਲ `None` ਵਾਪਸ ਆਉਂਦਾ ਹੈ।

Cove SDK ਨਾਲ ਵੀ ਇਹੀ ਹੈ, ਜਿੱਥੇ ਰੱਦ ਕਰਨਾ ਕਦੇ ਵੀ ਸਕ੍ਰਿਪਟ ਨੂੰ ਨਹੀਂ ਰੋਕਦਾ:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` ਅਤੇ `edit_list_dialog` ਇੱਕ ਸ਼ੀਟ ਵਿੱਚ ਇੱਕ ਛੋਟਾ ਵੈੱਬ ਪੇਜ ਦਿਖਾਉਂਦੇ ਹਨ। ਇਸ ਦਾ ਹੋ ਗਿਆ ਬਟਨ ਮੁੱਲ ਵਾਪਸ ਕਰਦਾ ਹੈ, ਅਤੇ ਸ਼ੀਟ ਨੂੰ ਬੰਦ ਕਰਨ ਨਾਲ `None` ਵਾਪਸ ਆਉਂਦਾ ਹੈ।

## ਫੋਟੋਆਂ ਅਤੇ ਕੈਮਰਾ

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` ਅਤੇ `photos.pick_image()` ਸਿਸਟਮ ਫੋਟੋ ਪਿਕਰ ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹਨ, ਜਿਸ ਨੂੰ ਕਿਸੇ ਇਜਾਜ਼ਤ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ। `get_assets()` ਅਤੇ `get_screenshots_album()` ਪਹਿਲੀ ਵਾਰ ਫੋਟੋ ਲਾਇਬ੍ਰੇਰੀ ਤੱਕ ਪਹੁੰਚ ਦੀ ਮੰਗ ਕਰਦੇ ਹਨ। ਇਹਨਾਂ ਦੀਆਂ ਸੰਪਤੀਆਂ `~/Cove SDK/Photos` ਵਿੱਚ ਕਾਪੀਆਂ ਹੁੰਦੀਆਂ ਹਨ, ਇਸ ਲਈ ਤੁਸੀਂ ਇਹਨਾਂ ਨੂੰ ਪੜ੍ਹ ਸਕਦੇ ਹੋ, ਪਰ ਲਾਇਬ੍ਰੇਰੀ ਵਿੱਚ ਇਹਨਾਂ ਨੂੰ ਸੰਪਾਦਿਤ ਜਾਂ ਮਿਟਾ ਨਹੀਂ ਸਕਦੇ।

ਲਾਇਬ੍ਰੇਰੀ ਵਿੱਚ ਸਭ ਤੋਂ ਨਵੀਆਂ ਫੋਟੋਆਂ ਅਕਸਰ HEIC ਹੁੰਦੀਆਂ ਹਨ, ਅਤੇ Pillow HEIC ਨੂੰ ਨਹੀਂ ਖੋਲ੍ਹ ਸਕਦਾ। `Asset.get_image()` ਫਿਰ ਅਜਿਹਾ ਦੱਸਦਾ ਹੈ। `pick_image()`, `pick_asset()` ਅਤੇ `capture_image()` ਤੋਂ ਤਸਵੀਰਾਂ JPEG ਹੁੰਦੀਆਂ ਹਨ।

## ਆਵਾਜ਼ ਅਤੇ ਬੋਲੀ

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

Cove ਵਿੱਚ `Recorder.record()` ਨੂੰ ਸਕਿੰਟਾਂ ਵਿੱਚ ਲੰਬਾਈ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ, ਅਤੇ ਰਿਕਾਰਡਿੰਗ ਓਨੇ ਸਮੇਂ ਲਈ ਚੱਲਦੀ ਹੈ: ਅੰਤ ਤੋਂ ਪਹਿਲਾਂ `stop()` ਕਰਨ ਨਾਲ `NotImplementedError` ਆਉਂਦਾ ਹੈ। `recorder.wait()` ਇੱਕ Cove ਜੋੜ ਹੈ: ਇਹ ਫਾਈਲ ਦੇ ਸੇਵ ਹੋਣ ਤੱਕ ਉਡੀਕ ਕਰਦਾ ਹੈ।

`play_effect()` ਇੱਕ ਆਵਾਜ਼ ਫਾਈਲ ਚਲਾਉਂਦਾ ਹੈ, ਜਿਵੇਂ ਕਿ `.wav`, `.mp3` ਜਾਂ `.m4a` ਜੋ ਤੁਸੀਂ ਆਪਣੀ ਸਕ੍ਰਿਪਟ ਦੇ ਕੋਲ ਰੱਖਦੇ ਹੋ। Pythonista ਦੀਆਂ ਬਿਲਟ-ਇਨ ਆਵਾਜ਼ਾਂ Cove ਵਿੱਚ ਨਹੀਂ ਹਨ।

## ਸੂਚਨਾਵਾਂ

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning` ਵਰਗਾ ਲਿੰਕ ਇੱਕ ਸੂਚਨਾ ਬਣ ਜਾਂਦਾ ਹੈ ਜੋ ਟੈਪ ਕਰਨ 'ਤੇ Cove ਵਿੱਚ `Scripts/log.py` ਨੂੰ ਚਲਾਉਂਦਾ ਹੈ। ਪਾਥ Cove ਦੇ ਫੋਲਡਰ ਤੋਂ ਲਿਆ ਜਾਂਦਾ ਹੈ। ਕੋਈ ਵੀ ਹੋਰ ਲਿੰਕ ਜਿਵੇਂ ਹੈ ਉਵੇਂ ਹੀ ਖੁੱਲ੍ਹਦਾ ਹੈ।

## ਕੀਚੇਨ, ਸੰਪਰਕ ਅਤੇ ਰਿਮਾਈਂਡਰ

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

keychain ਮੋਡਿਊਲ ਆਪਣੇ ਪਾਸਵਰਡ ਉਹਨਾਂ ਪਾਸਵਰਡਾਂ ਦੇ ਕੋਲ ਰੱਖਦਾ ਹੈ ਜੋ ਤੁਹਾਡੀਆਂ ਸਕ੍ਰਿਪਟਾਂ [data.keychain.set](reference/data.md#data.keychain.set) ਨਾਲ ਸੇਵ ਕਰਦੀਆਂ ਹਨ। `contacts` ਅਤੇ `reminders` ਪਹਿਲੀ ਵਾਰ ਪਹੁੰਚ ਦੀ ਮੰਗ ਕਰਦੇ ਹਨ, ਜਿਵੇਂ ਕਿ Pythonista ਵਿੱਚ ਹੁੰਦਾ ਹੈ। Cove ਵਿੱਚ, ਸੰਪਰਕ ID ਟੈਕਸਟ ਹੁੰਦੇ ਹਨ, ਨੰਬਰ ਨਹੀਂ।

## ਟਰਮੀਨਲ ਤੋਂ ਨਿੱਜੀ ਡੇਟਾ

ਪਹਿਲੀ ਵਾਰ ਜਦੋਂ ਟਰਮੀਨਲ ਵਿੱਚ ਕੋਈ ਪ੍ਰੋਗਰਾਮ ਕਲਿੱਪਬੋਰਡ, ਕੀਚੇਨ ਜਾਂ ਹੋਰ ਨਿੱਜੀ ਡੇਟਾ ਪੜ੍ਹਦਾ ਹੈ, ਤਾਂ Cove ਤੁਹਾਨੂੰ ਇੱਕ ਵਾਰ ਪੁੱਛਦਾ ਹੈ ਕਿ ਕੀ ਟਰਮੀਨਲ ਪ੍ਰੋਗਰਾਮ ਅਜਿਹਾ ਕਰ ਸਕਦੇ ਹਨ (ਵੇਖੋ [ਸੰਕਲਪ](concepts.md))।

## Cove SDK ਵੱਲ ਵਧਣਾ

Pythonista ਦੇ ਮੋਡਿਊਲ ਪੁਰਾਣੀਆਂ ਸਕ੍ਰਿਪਟਾਂ ਨੂੰ ਲਿਆਉਣ ਦਾ ਇੱਕ ਤੇਜ਼ ਤਰੀਕਾ ਹਨ। ਨਵੀਆਂ ਸਕ੍ਰਿਪਟਾਂ ਲਈ, `cove` ਮੋਡਿਊਲ ਹੋਰ ਵੀ ਬਹੁਤ ਕੁਝ ਕਰ ਸਕਦਾ ਹੈ: ਕੈਲੰਡਰ, ਵਿਜੇਟਸ, ਲਾਈਵ ਸਰਗਰਮੀਆਂ, ਸ਼ਾਰਟਕੱਟ, ਆਨ-ਡਿਵਾਈਸ ਮਾਡਲ, ਮੌਸਮ, ਨਕਸ਼ੇ, ਸਿਹਤ, NFC ਅਤੇ ਹੋਰ। [ਸ਼ੁਰੂਆਤ ਕਰਨਾ](getting-started.md) ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ, ਜਾਂ [ਹਵਾਲਾ](reference/index.md) ਵਿੱਚ ਕੋਈ ਵੀ ਵਿਧੀ ਲੱਭੋ।

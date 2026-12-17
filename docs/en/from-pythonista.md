# Coming from Pythonista

Cove has modules with the names and functions of Pythonista's: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` and `keychain`. Many Pythonista scripts run in Cove unchanged.

These modules are built on the Cove SDK (`import cove`), so they work wherever `import cove` works. When Pythonista can do something Cove cannot, the function raises `NotImplementedError` and says what to use instead. It never pretends to work.

## Turn them on

Run this once in Cove's terminal:

```sh
python3 -m cove.pythonista
```

From then on, every Python script can `import console`, `import dialogs` and the rest. Copy a Pythonista script into Cove's folder and run it.

The command adds a small file, `cove_pythonista.pth`, to your Python's packages folder. In a virtual environment, run it inside the environment. To turn the modules off again, run `python3 -m cove.pythonista --remove`.

For a single script, two lines at the top do the same:

```python
import cove.pythonista
cove.pythonista.activate()
```

## The main differences

- **Real Python.** Cove's Python is CPython with pip and a terminal. Your script can use any package next to Pythonista's modules.
- **No `ui` and no Pythonista `scene`.** Pythonista's `ui` module and its `scene` API are not in Cove. Use `dialogs` and `console` for dialogs, or show your own web page with [ui.showWebPage](reference/ui.md#ui.showWebPage). Importing `ui` or `scene` raises `ImportError` with a short hint.
- **Cancel works as in Pythonista.** An alert's Cancel button (`console.alert`, `input_alert` ...) raises `KeyboardInterrupt`. A cancelled dialog (`list_dialog`, `form_dialog`, `date_dialog` ...) returns `None`.
- **Images are PIL images.** Functions that return a picture give a PIL image, as in Pythonista, whenever Pillow is available (Cove Python includes Pillow out of the box; in an environment without Pillow they give the file's bytes).
- **One sound at a time.** Cove has one player. A new sound replaces the one that is playing.
- **Your own modules come first.** Python looks for Pythonista's names last, after everything else. If you install a package with pip that has the same name (for example `keyboard` or `sound`), or keep a file such as `sound.py` next to your script, Python uses yours.

## Every module

| Pythonista | Works in Cove | Does not work |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` with an index above 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` do nothing | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, and the alerts from `console` | the `tint_color` and `icon` of form fields (ignored) |
| `notification` | `schedule` with a delay, a date trigger, repeats (hourly, daily, weekly, monthly), a link, buttons and one picture; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | location triggers, buttons with a text field, a different link per button, custom sounds (the default sound plays) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | other albums, editing, hiding, favoriting or deleting photos, `get_ui_image`, metadata. `get_assets` and the albums hold the newest 100 photos |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` and `stop_updates` are accepted | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` and `stop_updates` are accepted | each reading takes about a tenth of a second |
| `sound` | `play_effect` with a sound file, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` with a length | Pythonista's built-in sounds (`'arcade:Coin_1'`), `pitch` and `pan` (ignored), stopping a recording early, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; names, organization, job, phones, emails, web addresses and birthdays | notes, pictures, changing addresses (they can be read), phonetic names, prefixes and suffixes, related names, social profiles, making or changing groups |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` with `save()`, `delete_reminder`, one `Alarm` with a date | making, renaming or deleting lists, location alarms, more than one alarm |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` opens Safari | Pythonista's built-in browser |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | importing them says what to use instead |

## Alerts and dialogs

This Pythonista script runs in Cove unchanged:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Tapping Cancel in `input_alert` raises `KeyboardInterrupt` and stops the script. Closing `list_dialog` returns `None`.

The same with the Cove SDK, where Cancel never stops the script:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` and `edit_list_dialog` show a small web page in a sheet. Its Done button returns the values, and closing the sheet returns `None`.

## Photos and the camera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` and `photos.pick_image()` use the system photo picker, which needs no permission. `get_assets()` and `get_screenshots_album()` ask for access to the photo library the first time. Their assets are copies in `~/Cove SDK/Photos`, so you can read them, but not edit or delete them in the library.

The newest photos in the library are often HEIC, and Pillow cannot open HEIC. `Asset.get_image()` then says so. Pictures from `pick_image()`, `pick_asset()` and `capture_image()` are JPEG.

## Sound and speech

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

`Recorder.record()` needs a length in seconds in Cove, and the recording runs for that long: `stop()` before the end raises `NotImplementedError`. `recorder.wait()` is a Cove addition: it waits until the file is saved.

`play_effect()` plays a sound file, such as a `.wav`, `.mp3` or `.m4a` you put next to your script. Pythonista's built-in sounds are not in Cove.

## Notifications

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

A link such as `pythonista3://Scripts/log.py?action=run&args=morning` becomes a notification that runs `Scripts/log.py` in Cove when it is tapped. The path is taken from Cove's folder. Any other link opens as it is.

## Keychain, contacts and reminders

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

The keychain module keeps its passwords next to the ones your scripts save with [data.keychain.set](reference/data.md#data.keychain.set). `contacts` and `reminders` ask for access the first time, as in Pythonista. In Cove, contact ids are text, not numbers.

## Personal data from the terminal

The first time a program in the terminal reads the clipboard, the keychain or other personal data, Cove asks you once whether terminal programs may do that (see [Concepts](concepts.md)).

## Moving on to the Cove SDK

Pythonista's modules are a quick way to bring old scripts over. For new scripts, the `cove` module can do more: calendars, widgets, Live Activities, Shortcuts, the on-device model, weather, maps, Health, NFC and more. Start with [Getting started](getting-started.md), or find any method in the [reference](reference/index.md).

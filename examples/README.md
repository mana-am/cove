# Cove SDK examples

The Cove SDK lets your Python, Node and shell scripts use this iPhone or iPad: notifications,
dialogs, photos, the calendar, your location, home screen widgets, Shortcuts and more.
It is built into Cove (`import cove` in Python, `import { ... } from 'cove'` in Node, `cove call`
in the terminal), so there is nothing to install.

## Run a file

Open a `.py` or `.mjs` file and press ▶ in the editor's top-right corner. Or open a terminal in
this folder and type `python3 hello_device.py`, `node calendar_today.mjs` or
`bash device_status.sh`. The comment at the top of each file says what it shows and which permission it
may ask for. If you say no, the example tells you where to turn it on again
(Settings › Apps › Cove). A feature this device does not have (a camera on a simulator,
Bluetooth on some iPads) is skipped with a short message.

| File | What it shows | May ask for |
| --- | --- | --- |
| `hello_device.py` | Model, battery, network and language; a tap you feel; says hello out loud | Nothing |
| `notifications.py` | A reminder in one minute with buttons; tapping it runs the script again | Notifications |
| `dialogs.py` | Ask for text, pick from a list, pick a date, an alert and a banner | Nothing |
| `clipboard.mjs` | Tidy the text you copied and copy it back | Paste from other apps |
| `photo_text.py` | Pick a photo and copy the text in it (read on the device) | Nothing |
| `camera_and_photos.py` | Take a photo, save a picture to Photos, find your newest screenshot | Camera, Photos |
| `calendar_today.mjs` | Today's agenda from your calendars | Calendars |
| `add_reminder.py` | Add a reminder due in one hour | Reminders |
| `contacts.py` | Count your contacts, find one, write them a message | Contacts |
| `where_am_i.py` | Your location, its address, coffee nearby, and the weather | Location |
| `sensors.mjs` | Motion, today's steps, the compass and Bluetooth devices nearby | Motion & Fitness, Bluetooth |
| `voice.py` | Speech to text, or record five seconds and play them back | Microphone, Speech Recognition |
| `remember_api_key.py` | Keep a secret in the Keychain; count runs in iCloud | Nothing |
| `web_summary.mjs` | Get a web page's title and text, summarize it with the on-device model | Nothing |
| `apple_foundation_models.py` | Apple's own `apple_fm_sdk`, as on a Mac: streaming, a typed answer, a tool, a saved conversation | Nothing |
| `widget_counter.py` | A home screen widget with a +1 button | Nothing |
| `water_widget.tsx` | A water widget whose layout is written in JSX (TypeScript) | Nothing |
| `dashboard.widget.tsx` | A multi-size Home Screen widget with gradients, a gauge and a bar chart (`@mana-sdk/widget`) | Nothing |
| `webapp_counter.tsx` | An interactive React 19 Web App using `cove` and offline `@mana-sdk/device` (tap ▶ to run) | Nothing |
| `camera_ar_studio.tsx` | Live 60fps camera and Vision effects underneath a transparent React Web App HUD | Camera |
| `video_player.mjs` | Native full-screen video playback (`media.video.play`) with custom HTTP headers and Picture-in-Picture | Nothing |
| `countdown.mjs` | A Live Activity countdown, and a timer that rings at the end | Alarms & Timers |
| `run_from_link.py` | Run a script from a `cove://` link or from Spotlight; what `cove.context` says | Nothing |
| `device_status.sh` | The same device information from bash with `cove call` and `jq` | Notifications |
| `shortcuts_io.sh` | Take text from a shortcut and give a result back | Nothing |
| `pythonista/tip.py` | A Pythonista script: a tip calculator with a form, a list, an alert and the clipboard | Nothing |
| `pythonista/reminders.py` | A Pythonista script: check off a reminder, or add one due tomorrow | Reminders |
| `Safari Scripts/` | From Safari: `reading_mode.user.js` restyles Wikipedia by itself, `word_count.user.js` counts a page's words, `page_to_markdown.py` saves the page in Cove | Nothing |
| `Share Scripts/` | From the share sheet in any app: `share_inbox.py` collects text, links, pictures and files | Nothing |

Edit any file and run it again: completions and hover help know every `cove` method.

The `cove-sdk-packages` folder next to this one uses the SDK together with packages from pip and npm:
requests, pandas, matplotlib, rich, express, cheerio, dayjs and zod.

## From Safari and the share sheet

Move the `Safari Scripts` and `Share Scripts` folders to the top of Cove's folder, then leave Cove once.
In Safari, turn Cove on in Settings › Apps › Safari › Extensions: files ending in `.user.js` run in web
pages (by themselves on the sites their `@match` lines name, or when you pick them in Safari's page menu
› Cove); other scripts there run in Cove with the page you are on (`extension.safari.getInput`). In any
app, tap Share › Cove and pick a script from `Share Scripts`, then open Cove: the script runs with what
you shared (`extension.share.getInput`).

## Learn more

The full documentation (getting started, guides such as a water widget or a morning agenda, and
every method with Python, Node and terminal examples) is at
[coveide.app/docs](https://coveide.app/docs/). In the terminal, `cove methods` lists every method
and whether it works on this device right now.

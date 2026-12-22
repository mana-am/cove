# Cove Documentation

Everything for coding on iPhone and iPad with Cove: practical coding guides, the built-in Cove SDK (Python, Node.js and terminal), ready-to-run examples, and AI agent skills. Everything runs natively on your device, offline.

## iPad & iPhone coding guides

Step-by-step setup and workflow tutorials for getting real work done on iPad and iPhone:

- **[All Coding Guides](/guides/)**: browse every iPad and iPhone guide in one place.
- **[Run Python & Jupyter Notebooks](/guides/run-python-on-ipad/)**: CPython 3.14, NumPy, Pandas, Matplotlib and offline `.ipynb` notebooks.
- **[Linux Terminal & Remote SSH](/guides/ssh-from-ipad/)**: Debian ARM64 shell, Bash, `apt`, OpenSSH keys and remote folders.
- **[Git, GitHub & Web Development](/guides/clone-github-repo-on-ipad/)**: clone repos, review PRs, run Node.js 24 and preview `localhost`.
- **[Coding on iPhone](/guides/coding-on-iphone/)**: compact layout, Esc/Tab/Ctrl key bar, foldable iPhone and iCloud sync.

## Cove SDK: what you can make

Each of these is a short recipe with the whole script, ready to copy.

- **[Interactive React Web Apps](guides/web-apps.md)**: Run React 19 `.tsx` apps offline with `@mana-sdk/*`, live camera/AR overlays, and pin them to your Home Screen, Widgets, Siri or Control Center.
- **[A widget with a button](guides/water-widget.md)**: Count glasses of water from your Home Screen, without opening Cove.
- **[Your day in one notification](guides/morning-agenda.md)**: Today's events from your calendar, every morning.
- **[Text from a photo](guides/photo-ocr.md)**: Pick a photo and copy the text in it.
- **[Summarize what you copied](guides/summarize-clipboard.md)**: Apple's on-device AI, free and private.
- **[Save a web page](guides/save-web-page.md)**: Keep any article as clean Markdown.
- **[Safari and the Share Sheet](guides/safari-and-share.md)**: Run user scripts in Safari and send pages, text or photos to Cove.
- **[Run it from Shortcuts or Siri](guides/shortcuts.md)**: Pass input in and get a result back.
- **[Where am I, and the weather](guides/location-weather.md)**: Your address, the forecast and coffee nearby.
- **[Ready-made examples](examples.md)**: Already on your device. Open one and press Run.

## Your first script

This takes less than a minute. Open Cove, make a new file called `hello.py` (or `hello.mjs` for Node), and paste this:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
```

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
```

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
```

Press ▶ (Run) at the top right of the editor. The first time, iOS asks whether Cove may send notifications: tap Allow. A notification appears, and your device says hello.

That is all an SDK call is: a name, such as `notify`, and a few values, such as the title. [Getting started](getting-started.md) goes one step further, with a question and an answer.

## What it can do

- Notifications, Home Screen widgets, Live Activities and Spotlight search.
- Your calendars, reminders and contacts, your location, maps, alarms and timers, the weather and Health.
- Photos and the camera, reading text and QR codes, speaking and listening, playing and recording sound.
- The clipboard, the Keychain for passwords and keys, the file picker and iCloud Drive.
- Alerts, lists, date pickers, color pickers, file previews, interactive React 19 / HTML Web Apps (`ui.showWebApp`) and one-tap Add to Phone (`ui.showAddToPhone`), on screen.
- Live camera Vision effects, World AR, native video playback (`media.video.play`), Shortcuts, Siri, Control Center buttons, `cove://app` / `cove://run` links, and Apple's on-device AI and translation.

Everything runs on your device. Cove has no server in between: your calendar, photos and location never leave your iPhone or iPad unless your own script sends them somewhere.

## Words you will see

- **Method**: one thing the SDK can do, such as `pim.calendar.getEvents` (read calendar events). The part before the last dot is its group: `pim` for personal data, `media` for photos and sound, and so on.
- **Parameter**: a value you give a method, such as the `title` of a notification.
- **Permission**: iOS asks you once before Cove can use your calendar, photos, location and other private things. You can change your answer later in Settings › Apps › Cove.
- **JSON**: a simple way to write data as text, such as `{"title": "Hi"}`. The terminal uses it for parameters and results.
- **Promise and await**: in Node, a call gives back a Promise, which means "the answer comes a little later". Write `await` in front of the call to wait for it.

## Where to go next

- [Getting started](getting-started.md): your first scripts in Python, Node and the terminal, step by step.
- [Examples](examples.md): the ready-made scripts, what each one does and how to open it.
- [When something goes wrong](troubleshooting.md): every error in plain words, and what to do.
- [Use with AI assistants](ai-assistants.md): let ChatGPT, Claude, Codex or Cursor write Cove scripts for you.
- [Concepts](concepts.md): how calls, permissions, the background and files work.
- [Coming from Scriptable](from-scriptable.md): every Scriptable API and what to use in Cove instead.
- [Coming from Pythonista](from-pythonista.md): Pythonista's modules in Cove, what works and what does not.
- [Apple's Python package (apple_fm_sdk)](apple-foundation-models.md): Apple's official package for its on-device model, built into Cove: conversations, streaming and tools, with the same code as on a Mac.
- [Reference](reference/index.md): every method, with Python, Node and terminal usage and an example.

## GitHub, Agent Skill & feedback

- **[github.com/mana-am/cove](https://github.com/mana-am/cove)**: official public repository for Cove documentation, `cove-sdk` AI agent skill (`npx skills add https://github.com/mana-am/cove --skill cove-sdk`) and runnable examples.
- **[Report a bug or request a feature](https://github.com/mana-am/cove/issues)**: open an issue on GitHub for bug reports, extension compatibility or feature ideas.

To open these docs from Cove, run **Cove SDK: Open Documentation** from the Help menu, or from the Command Palette (the searchable list of all of Cove's commands; ⇧⌘P on a keyboard). It opens them on this website in your language. An English copy is built into Cove for when you are offline.

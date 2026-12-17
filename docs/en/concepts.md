# Concepts

This page explains how the Cove SDK works: how a call travels, what can go wrong, which permissions it needs, what works in the background, and where files go. Read it once; the guides and the reference build on it.

## How a call works

Every method has one full name, such as `pim.calendar.getEvents`. Cove keeps one table of these methods. Python, Node and the terminal all reach the same table, so the same method behaves the same way everywhere.

- **Python** (Cove Python: `python3` in Cove's terminal, the Run button, notebooks, the Shortcuts actions): `import cove`. A call waits until it is done and returns the result. Names use underscores (`cove.pim.calendar.get_events`) and every parameter is named (`start_date="2026-12-15"`). While a call waits, other Python threads keep running.
- **Node** (Cove Node: `node` in Cove's terminal and the Run button): `import { pim } from 'cove'` or `const { pim } = require('cove')`. A call returns a Promise. Names use camelCase and the parameters are one object (`{ startDate: '2026-12-15' }`).
- **The terminal**: `cove call <method> '<json>'` prints the result as JSON, ready for `jq`; when the result is null (a Cancel, nothing found) it prints nothing, so `[ -z "$answer" ]` tells you. It works from any language and any Linux program. It exits with 0 when the call worked, 1 when it failed, 2 when the method name or the parameters are wrong, and 130 after Ctrl+C. Two short commands: `cove notify "Title" "Text"` and `cove methods`.

Parameters and results are JSON, a simple way to write data as text: text, numbers, true and false, lists and objects. Dates are ISO 8601 text, such as `2026-12-15` or `2026-12-15T09:30` (local time without a zone).

The most used methods have short names in Python and Node: `cove.notify`, `cove.speak`, `cove.copy` and `cove.paste`.

The `cove` module comes with Cove and always matches the app. Do not `pip install` or `npm install` a package called `cove`; Cove's own one is found first anyway. If your Cove is newer than a method you need in the module, call it by name: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` in Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` in Node.

The module works only inside Cove on iPhone and iPad (`python3`, `python3-linux` and Cove `node`). On a computer, or in the Linux `node-linux`, it raises the error `needs-app`. Other Linux programs can use `cove call`.

<a id="errors"></a>

## Errors

A call that does not work raises `cove.CoveError` in Python and `CoveError` in Node. In the terminal, `cove call` prints `cove: <code>: <message>`. The error has a `code`, a message, and `retryable`, which says whether trying again later may work.

| Code | What happened | Retryable |
| --- | --- | --- |
| `permission-denied` | The user did not allow it (a system permission, or terminal access). | no |
| `needs-foreground` | It needs Cove open on screen, and Cove is not (a widget button, a Shortcuts run in the background). | yes |
| `capability-unavailable` | This device or system cannot do it: no camera, an older iOS, Apple Intelligence off, no network. | no |
| `invalid-input` | A parameter is missing, has the wrong type, or a value it cannot take. | no |
| `busy` | Something else is using it right now. | yes |
| `timeout` | It took longer than the method allows. Cove stopped it. | yes |
| `cancelled` | The program stopped it: Ctrl+C, or the program ended first. | no |
| `unknown-method` | No such method in this Cove. Update Cove, or check the name. | no |
| `native-error` | iOS reported an error. The message says what it was. | no |
| `needs-app` | The module runs outside Cove. | no |

What to do about each one, in plain words: [When something goes wrong](troubleshooting.md).

A user who cancels is not an error. When someone taps Cancel in a dialog, closes a picker or a share sheet, the call returns `None` in Python and `null` in Node. Always check for it.

```python
import cove

try:
    photo = cove.media.photo_picker.pick_single()
    if photo is None:
        print("No photo chosen.")
except cove.CoveError as error:
    if error.code == "needs-foreground":
        print("Open Cove and run this again.")
    else:
        raise
```

## Cancelling with Ctrl+C

Press Ctrl+C in the terminal while a call waits, and the call is cancelled too: an open dialog closes, speech stops, a web page stops loading. In Python you get the usual `KeyboardInterrupt`. `cove call` exits with 130. When a Node program ends, its unfinished calls are cancelled.

Every method also has a time limit. When it runs out, Cove cancels the call and it fails with `timeout`. Dialogs and pickers wait up to ten minutes; most other calls 30 seconds. The reference lists each method's limit.

## Permissions

Methods that read personal data or use hardware need the system permission the first time: Calendars, Reminders, Contacts, Location, Photos, Camera, Microphone, Speech Recognition, Notifications, Motion & Fitness, Bluetooth, Health and Alarms. The reference says which permission each method needs.

- The first call shows the system prompt. Make that first call with Cove open on screen, for example by running the script once from the editor.
- If the user says no, calls fail with `permission-denied`. The user changes it in Settings › Apps › Cove.
- Some areas have a method that only asks, such as `pim.calendar.requestAccess`. You do not need it: any call asks when needed.

Scripts in Cove are yours, so Cove does not ask again for every script. iOS decides once for all of Cove.

### The terminal's one-time approval

Any Linux program can run in Cove's terminal, including packages you installed. So the first time a terminal program (`cove call` or a program that runs it) reads one kind of personal data, such as your calendar or your location, Cove asks you: "Allow terminal programs to use calendar?". Your answer is kept for that kind of data.

- Programs in Cove Python and Cove Node (`python3`, `node`, the Run button) do not need this; only other terminal programs do.
- See your answers with `cove call app.terminalAccess.list`. Forget them with `cove call app.terminalAccess.reset`, so you are asked again.
- If you said no, the call fails with `permission-denied`. The question needs Cove on screen; without it the call fails with `needs-foreground`.

<a id="foreground-and-background"></a>

## Foreground and background

Some methods show something on screen: dialogs, lists, pickers, the share sheet, the camera, file previews. Some need Cove on screen for other reasons, such as the current location. They work only while Cove is open on screen.

Scripts can also run without a window: from a Shortcuts action that does not open Cove, from a button on a home screen widget, from a widget's refresh script. There, those methods fail with `needs-foreground`. Everything else works: notifications, the calendar (once allowed), the clipboard writes, the Keychain, files, web pages out of sight, widgets.

Check before you call. `app.capabilities.get` returns, for every method, whether it can be used here and now and why not:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

The reason is `device` (this device does not have it), `os` (it needs a newer iOS), `needs-foreground` (Cove is not on screen) or `entry` (this way of running cannot use it). From the terminal, `cove methods` shows the same list.

<a id="files-and-paths"></a>

## Files and paths

Files the SDK makes for you go to `~/Cove SDK/<kind>`: the Cove SDK folder in the terminal's home folder (`~`), which Linux always has, whatever folder the editor has open. It is inside the app, so the Files app does not show it: to keep a file, move it to Cove's folder or a project, or let the user save it with `data.fileExport.save`. For example:

- `Photos`: photos you picked, or the newest ones from your library.
- `Camera`: photos and videos you took.
- `Scans`: scanned document pages.
- `Imports`: files you picked with the system file picker.
- `Clipboard`: images from the clipboard.
- `Recordings`: sound you recorded.

Screenshots of web pages (`web.screenshot`) get a folder there too. Methods return the full path of each file. The same path works in Cove Python, Cove Node and the terminal, whatever folder you have open. Move or delete these files when you no longer need them.

When you give a method a file path:

- Full paths are safest: `os.path.abspath("notes.txt")` in Python, `path.resolve('notes.txt')` in Node.
- Parameters whose type is `path` in the reference take a relative path as relative to the program's current folder (the terminal's current folder for `cove call`).
- Other file parameters read a relative path as relative to Cove's folder (Documents), such as `Scripts/water.py`. Scripts named by a widget button, a notification or a `cove://run` link work the same way.
- From the terminal, the file must be in a folder Cove opened (such as Cove's own folder or a project you opened), not only inside Linux (such as `/tmp`). The home folder `~` works too, which is where the files above are.

## Where a run came from

Your scripts can start from outside the editor: a link, a home screen widget's button, a tapped notification, or Shortcuts. The script finds out how it started in `cove.context` (Python) or `context` (Node). It is read from the environment variable `COVE_CONTEXT`, so programs in other languages can read it too. When you run a script by hand, it is empty.

| `source` | Started by | Other fields |
| --- | --- | --- |
| `link` | a `cove://run?script=...` link | `url`, `input` |
| `x-callback-url` | a `cove://x-callback-url/run?script=...` link from another app | `url`, `input` |
| `notification` | tapping a notification sent with `run` | `notification`: `{ id, action }` |
| `widget` | a widget's button, or its refresh script | `widget`, `action` (`button` or `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Links:

- `cove://run?script=Scripts/report.py&arg=today` runs the script in a new terminal, so you see its output. Repeat `arg` for more arguments; they arrive as `sys.argv[1:]` or `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` runs it without a window and opens `x-success` with `result=<output>` (`x-error` with `errorMessage=` when it fails). Apps that speak x-callback-url can use it.
- The first time a link names a script, Cove asks whether to run it. "Always Allow" remembers that script.

From Shortcuts, Cove's actions Run Shell Command, Run Python Code and Run Python Script start your script without opening Cove. The script reads the shortcut's input with `shortcuts.getInput` and sets the action's result with `shortcuts.setOutput`. See the [Shortcuts guide](guides/shortcuts.md).

## Checking what works

- `cove methods` in the terminal lists every method and whether it can be used now.
- `app.capabilities.get` gives the same in a script, with the SDK version and the system version.
- Each method's reference entry says where it works, which permission it needs, its time limit, and the Cove version that added it.

For people working on Cove itself: the SDK has a self-test in `sdk/tests` of Cove's source code. It runs every method it can in Python, Node and the terminal, in a simulator, and lists the checks only a person can make.

# When something goes wrong

Find the message you saw below. Each part says what it means in plain words and what to do about it.

## Errors at a glance

When a call does not work, your script stops with an error that has a short code. Python and Node show a `CoveError`, and the terminal prints `cove: <code>: <message>`.

| Code | What it means | What to do |
| --- | --- | --- |
| `permission-denied` | You (or the person using the script) said no to a permission. | Turn it on in Settings › Apps › Cove. [More](#permission-denied) |
| `needs-foreground` | The method shows something on screen, but Cove is not open. | Open Cove and run it there. [More](#needs-foreground) |
| `capability-unavailable` | This device or iOS version cannot do it. | Check with `cove methods`. [More](#capability-unavailable) |
| `timeout` | It took too long, so Cove stopped it. | Try again, or give it more time. [More](#timeout) |
| `invalid-input` | A value you gave is missing, misspelled or the wrong kind. | Compare with the method's page in the reference. [More](#invalid-input) |
| `busy` | Something else is using it right now. | Wait a moment and try again. |
| `cancelled` | The program stopped the call: Ctrl+C, or it ended first. | In Node, `await` every call. |
| `unknown-method` | This Cove does not have that method. | Check the spelling, or update Cove. |
| `native-error` | iOS reported a problem. | Read the message: it says what iOS said. |
| `needs-app` | The script runs outside Cove. | Run it in Cove. [More](#needs-app) |

Tapping Cancel in a dialog or a picker is not an error. The call gives back `None` in Python and `null` in Node, so check for it.

<a id="permission-denied"></a>

## `permission-denied`: you said no

iOS asks once before Cove may use private things: your calendars, reminders, contacts, photos, location, camera, microphone and so on. If you tapped Don't Allow, every later call fails with `permission-denied`, and iOS does not ask again.

To fix it, open the Settings app, go to **Apps › Cove**, and turn the permission on. Then run the script again.

> A permission is asked only while Cove is open on screen. Run a new script once in Cove and answer the questions before you start it from a widget or a shortcut.

<a id="terminal-approval"></a>

## The terminal asks "Allow terminal programs to use …?"

Any Linux program can run in Cove's terminal, including programs you installed. So the first time a terminal program reads one kind of private data with `cove call`, such as your calendar, Cove asks you once. Your answer is kept for that kind of data.

- Python and Node scripts in Cove (`python3`, `node`, the Run button) do not ask. Only other terminal programs do.
- See your answers: `cove call app.terminalAccess.list`.
- Change your mind: `cove call app.terminalAccess.reset` forgets every answer, so you are asked again next time. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` forgets only one.

If you said no, the call fails with `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove is not on screen

Some methods show something: alerts, lists, pickers, the camera, the share sheet. Some need Cove on screen for other reasons, such as your current location or reading the clipboard. They work only while Cove is open.

Scripts started from a widget button, a widget's refresh script or a Shortcuts action that does not open Cove run without a window. There these methods fail with `needs-foreground`.

- Run the script in Cove instead, with ▶ or in the terminal.
- In Shortcuts, use **Run Command in Cove**: it opens Cove first.
- Or check first and do something quieter, such as a notification. `app.capabilities.get` tells you what works right now. See [Foreground and background](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: this device cannot do it

The method exists, but this device or this iOS version cannot do it. Common reasons:

- The device lacks the hardware: an iPad cannot read NFC tags or play haptic patterns, and the simulator has no camera.
- iOS is too old: on-device AI (`ai.local`), translation (`ai.translate`) and alarms (`pim.alarm`) need iOS 26 or later.
- A setting is off: on-device AI needs Apple Intelligence turned on in Settings.
- There is no internet: the weather and maps need it.

Type `cove methods` in the terminal to see every method and whether it works on this device right now. In a script, `app.capabilities.get` gives the same list, with the reason. The [examples](examples.md) skip a missing feature with a short message, so you can copy how they do it.

<a id="timeout"></a>

## `timeout`: it took too long

Every method has a time limit, so a script never waits forever. Alerts and pickers wait up to ten minutes for you; most other calls 30 seconds. Each method's page in the reference says its limit.

- Try again: a slow network or a busy device is often the reason.
- Web pages (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` and iCloud downloads take a `timeout` parameter: give them more seconds.

<a id="invalid-input"></a>

## `invalid-input`: a value is wrong

A parameter is missing, misspelled, or the wrong kind (text where a number belongs). Check these first:

- Names: Python uses underscores (`start_date`), Node uses camelCase in one object (`{ startDate }`), and the terminal uses the same names as Node, in JSON.
- Dates are text such as `2026-12-15` or `2026-12-15T09:30`.
- In the terminal, put the JSON in single quotes: `cove call ui.toast '{"text":"Hi"}'`.

The error message names the parameter. Each method's page in the [reference](reference/index.md) lists its parameters.

## Notifications do not show

- Notifications may be off for Cove. Check Settings › Apps › Cove › Notifications, or run `cove call extension.notification.getStatus`.
- A Focus, such as Do Not Disturb or Sleep, may hide them.
- A notification with a `delay` or a `date` comes later. `extension.notification.getPending` lists the ones still waiting.
- Sending again with the same `id` replaces the earlier one instead of adding another.

<a id="files"></a>

## Where are my files?

Files the SDK makes for you, such as photos you picked, scans, recordings and screenshots of web pages, go to a folder called `Cove SDK` in the terminal's home folder: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` and so on. Methods give back the full path of each file, and that path works in Python, Node and the terminal.

The Files app does not show this folder. To keep a file, move it into Cove's folder or a project, or let the person save it with `data.fileExport.save`. Delete files you no longer need.

When you give a method a file path, a full path is safest. Relative paths are explained in [Files and paths](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, or "No module named cove"

The `cove` module works only inside Cove on iPhone and iPad.

- On a computer, it cannot work: there is no device to talk to. Write the script on the computer, then run it in Cove.
- Do not `pip install cove` or `npm install cove`. Those are other people's packages with the same name. Cove's own module is already there.
- In Cove's terminal, the Linux `node-linux` does not have it (`python3-linux` does). Use Cove's `python3` or `node`, or `cove call` from any other Linux program.

## Still stuck?

- Run `cove methods` and `cove call app.capabilities.get` and look at what they say about the method.
- Try the matching [example](examples.md). If it works, compare it with your script.
- Ask us: [Support](https://coveide.app/support/).

# Run scripts from Shortcuts and links

Cove's Shortcuts actions run your Python, Node or shell scripts without opening Cove; `shortcuts.getInput` and `shortcuts.setOutput` pass text in and out, `shortcuts.run` calls a shortcut from a script, and `cove://run` links start a script from anywhere.

## Cove's actions in Shortcuts

| Action | What it does |
| --- | --- |
| **Run Python Code** | Runs the code you type in Cove Python, without opening Cove. Arguments become `sys.argv[1:]`. Returns what the code printed. |
| **Run Python Script** | Runs a `.py` file from Cove's folder, such as `Scripts/report.py`, without opening Cove. Arguments become `sys.argv[1:]`. |
| **Run Shell Command** | Runs a command in Cove's Linux, in Cove's folder, without opening Cove. Input becomes the standard input. Use it for Node (`node Scripts/tool.mjs`), bash and other languages. |
| **Run Command in Cove** | Opens Cove and runs the command in a new terminal, where you see its output. |

All of them work in personal automations and with Siri. The first three can turn on Stop if It Fails, so the shortcut stops when the script exits with an error.

## Input and output

`shortcuts.getInput()` returns the text the shortcut gave this run: the Input of **Run Shell Command**. It returns `None` (Node: `null`) when the run did not come from Shortcuts. For the Python actions, pass text as Arguments and read `sys.argv`.

`shortcuts.setOutput` sets what the action returns, instead of everything the script printed. Text is returned as it is; lists and objects as JSON text. It returns false when Shortcuts did not start the run.

A Python script for **Run Shell Command** with the command `python3 Scripts/words.py` and some text as Input:

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

The shortcut gets `{"words": 12, "characters": 64}`. Use Get Dictionary from Input to read the values.

The same in Node, with the command `node Scripts/words.mjs`:

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

And in bash, through the terminal command:

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## What works without a window

The actions above, widget buttons and links with x-callback-url run your script while Cove stays closed. Then:

- Quiet methods work: notifications, the calendar, reminders, contacts, files, the Keychain, iCloud, `web.evaluate`, the on-device model, widgets.
- Methods that show something or need Cove on screen fail with `needs-foreground`: `ui.*`, pickers, the camera, the share sheet, reading the clipboard, the current location, haptics, `shortcuts.run`.
- A permission is asked only with Cove open. Run the script once in Cove, answer the questions, then automate it.
- Background apps get less memory. Heavy scripts (large NumPy arrays, big Pandas tables) may be stopped by the system; use **Run Command in Cove** for those.

Check before you try: `cove.app.capabilities.get()["methods"]["ui.alert"]` says `{"available": false, "reason": "needs-foreground"}` when there is no window.

## Run a shortcut from a script

`shortcuts.run` opens the Shortcuts app, runs one of your shortcuts by its exact name, comes back to Cove and returns the shortcut's output as text. Cove must be open on screen.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

It returns `None` (`null`) when the shortcut gave no output or you stopped it, and fails with `timeout` after `timeout` seconds (300 by default) if Shortcuts never comes back. `shortcuts.open(name="Log Water")` only shows the shortcut.

## Start a script with a link

Any app, web page or shortcut (Open URLs) can start a script in Cove's folder:

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` is a path relative to Cove's folder, or absolute. Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby and shell scripts work.
- Each `arg` becomes one argument (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` adds a text the script finds in `cove.context["input"]`.
- Cove opens and runs it in a new terminal. The first time, Cove asks: Run, Always Allow or Cancel. Any web page can open such a link, so only allow scripts you trust to run that way.

To run a script without opening a terminal and get its output back, use the x-callback-url form:

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

When the script ends with status 0, Cove opens `x-success` with `result=<what it printed>`. Otherwise it opens `x-error` with `errorMessage` and `errorCode`.

## Where a run came from

`cove.context` (Python) and `context` (Node) tell a script how it was started. They are `{}` when you ran it yourself, and also for the Shortcuts actions (use `shortcuts.getInput()` there).

| `source` | Started by | Also in the context |
| --- | --- | --- |
| `link` | a `cove://run` link | `url`, `input` |
| `x-callback-url` | a `cove://x-callback-url/run` link | `url`, `input` |
| `notification` | a tap on a notification sent with `run` | `notification`: `{id, action}` (`open` or the button's id) |
| `widget` | a widget's button or refresh script | `widget` (its id), `action` (`button` or `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

The context is JSON in the environment variable `COVE_CONTEXT`, so shell scripts and other languages can read it too.

## What can go wrong

- The action returns nothing: the script printed nothing and did not call `setOutput`. Check Recent Runs in Cove (also a widget) to see what happened.
- `needs-foreground`: the script used a method that needs Cove on screen. See the list above.
- `permission-denied`: a permission was refused. Turn it on in Settings › Apps › Cove.
- A link does nothing: the `script` path does not exist in Cove's folder, or you tapped Cancel.

## Next steps

- Ready-to-run examples in the `cove-sdk` folder of Cove's Examples: `shortcuts_io.sh` (input and output with Run Shell Command) and `run_from_link.py` (a `cove://run` link and a Spotlight item that start it, and what `cove.context` says).
- [Your day in one morning notification](morning-agenda.md) runs every morning from an automation.
- [Save a web page as Markdown](save-web-page.md) runs from Safari's share menu through a shortcut.
- [Concepts](../concepts.md): permissions, background and errors in detail.

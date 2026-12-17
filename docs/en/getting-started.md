# Getting started

Your first Cove SDK script takes a few minutes: it sends a notification and says hello out loud. You need Cove and nothing else: the `cove` module (the part of Cove your scripts talk to) is built in, so there is nothing to install.

## Python

Make a file called `hello.py` in any folder you have open in Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Press ▶ (Run) at the top right of the editor, or type `python3 hello.py` in Cove's terminal. The first time, iOS asks whether Cove may send notifications: tap Allow. Then the notification appears, and your device says "Hello from Cove".

In Python every call waits until it is done and gives back the result. Names use underscores, and every parameter (a value you give the call) is named: `title="..."`.

### Cove Python and Linux Python

Cove includes two Python environments, and the `cove` module works in both:

- **Cove Python (`python3`, `pip`, the ▶ Run button, notebooks and Shortcuts)**: Python 3.14 running natively inside the app. It starts in milliseconds, works offline with NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` and `apple_fm_sdk` already built in, and lets you install pure-Python packages with `pip install`.
- **Linux Python (`python3-linux`, `pip-linux`, or `COVE_PYTHON_DISABLE=1`)**: the full Linux Python inside Cove's terminal environment. Use it when a package needs native C/Rust compilation or Linux system libraries, or when working with files outside Cove's folders.

## JavaScript and TypeScript

Make a file called `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Press ▶ (Run), or type `node hello.mjs` in the terminal. In Node every call returns a Promise: JavaScript's way of saying "the answer comes a little later". Write `await` in front of the call to wait for it. The parameters are one object, `{ title: '...' }`. The `.mjs` ending lets you use `await` at the top of the file. In a `.js` file, use `const { notify } = require('cove')` inside an `async` function. Prefer TypeScript? Call the file `hello.ts`: Cove runs it as it is, and the editor knows every method's types.

## The terminal

Any program in Cove's terminal can use the SDK with `cove call`, so it works from Bash, PHP, Ruby and Linux programs too:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` takes the method's full name and its parameters as JSON (data written as text, such as `{"text":"Hi"}`), and prints the result as JSON. When there is no result (`null`, for example after Cancel), it prints nothing. `cove methods` lists every method and whether it can be used right now.

## Ask a question

Dialogs work the same way. This script asks for your name and greets you:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

When you tap Cancel, the call returns `None` in Python and `null` in Node. That is not an error.

## When something goes wrong

A call that does not work raises an error with a code that says why:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

The most common codes: `permission-denied` (you said no to a permission; change it in Settings › Apps › Cove) and `needs-foreground` (the method shows something on screen, so Cove must be open). Every code, in plain words and with what to do: [When something goes wrong](troubleshooting.md).

## Ready-to-run examples

Cove comes with short example scripts for every part of the SDK. Choose **File › Open Examples** in Cove (or touch and hold Cove's icon and choose **Examples & Courses**), open the `cove-sdk` folder, open a file and press ▶. [Examples](examples.md) lists them all, with what each one does and the permission it may ask for.

- `hello_device.py`: the scripts above in one file: device information, a tap you can feel, a sentence out loud.
- `dialogs.py`: text fields, lists, dates, alerts and banners.
- `notifications.py`: a notification with buttons that runs the script again when you tap it.
- `device_status.sh`: the same from bash, with `cove call` and `jq`.

Each example handles a feature the device does not have (a simulator has no camera) with a short message, so you can run them all.

## Next steps

- Make a home screen widget: [Water widget](guides/water-widget.md).
- Get today's events every morning: [Morning agenda](guides/morning-agenda.md).
- Run a script from Shortcuts or Siri: [Shortcuts](guides/shortcuts.md).
- Talk to Apple's on-device model with Apple's own Python package, the same code as on a Mac: [Apple's Python package (apple_fm_sdk)](apple-foundation-models.md).
- Let an AI assistant write scripts for you: run **Cove SDK: Add Instructions for AI to This Project** from the Command Palette, or see [Use with AI assistants](ai-assistants.md).
- Open these docs from Cove: run **Cove SDK: Open Documentation** from the Command Palette or the Help menu. It opens them on the website in your language, or the English copy built into Cove when you are offline.
- See every method: [Reference](reference/index.md).

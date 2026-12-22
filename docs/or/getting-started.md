# ଆରମ୍ଭ କରନ୍ତୁ

ଆପଣଙ୍କର ପ୍ରଥମ Cove SDK ସ୍କ୍ରିପ୍ଟ ପାଇଁ ମାତ୍ର କିଛି ମିନିଟ୍ ଲାଗେ: ଏହା ଏକ ବିଜ୍ଞପ୍ତି ପଠାଏ ଏବଂ ଉଚ୍ଚ ସ୍ୱରରେ ହ୍ୟାଲୋ କୁହେ। ଆପଣଙ୍କୁ କେବଳ Cove ଦରକାର, ଆଉ କିଛି ନୁହେଁ: `cove` ମଡ୍ୟୁଲ୍ (Cove ର ଯେଉଁ ଅଂଶ ସହ ଆପଣଙ୍କ ସ୍କ୍ରିପ୍ଟ କଥା ହୁଏ) ପୂର୍ବରୁ ଇନବିଲ୍ଟ ଅଛି, ତେଣୁ କିଛି ଇନଷ୍ଟଲ୍ କରିବାର ଆବଶ୍ୟକତା ନାହିଁ।

## Python

Cove ରେ ଖୋଲାଥିବା ଯେକୌଣସି ଫୋଲ୍ଡରରେ `hello.py` ନାମକ ଏକ ଫାଇଲ୍ ତିଆରି କରନ୍ତୁ:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

ଏଡିଟରର ଉପର ଡାହାଣ ପଟେ ▶ (Run) ଦବାନ୍ତୁ, କିମ୍ବା Cove ର ଟର୍ମିନାଲରେ `python3 hello.py` ଟାଇପ୍ କରନ୍ତୁ। ପ୍ରଥମ ଥର, iOS ପଚାରିବ ଯେ Cove ବିଜ୍ଞପ୍ତି ପଠାଇପାରିବ କି ନାହିଁ: Allow ଟ୍ୟାପ୍ କରନ୍ତୁ। ତା’ପରେ ବିଜ୍ଞପ୍ତି ଦେଖାଯିବ, ଏବଂ ଆପଣଙ୍କ ଡିଭାଇସ୍ "Hello from Cove" କହିବ।

Python ରେ ପ୍ରତ୍ୟେକ କଲ୍ ଶେଷ ହେବା ପର୍ଯ୍ୟନ୍ତ ଅପେକ୍ଷା କରେ ଏବଂ ଫଳାଫଳ ଫେରସ୍ତ ଦିଏ। ନାମଗୁଡ଼ିକରେ ଅଣ୍ଡରସ୍କୋର୍ ବ୍ୟବହୃତ ହୁଏ, ଏବଂ ପ୍ରତ୍ୟେକ ପାରାମିଟର (ଆପଣ କଲ୍‌କୁ ଦେଉଥିବା ଏକ ମୂଲ୍ୟ) ନାମିତ ହୋଇଥାଏ: `title="..."`।

### Cove Python ଏବଂ Linux Python

Cove ରେ ଦୁଇଟି Python ଏନଭାୟରନମେଣ୍ଟ ଅନ୍ତର୍ଭୁକ୍ତ, ଏବଂ `cove` ମଡ୍ୟୁଲ୍ ଉଭୟରେ କାମ କରେ:

- **Cove Python (`python3`, `pip`, ▶ Run ବଟନ୍, ନୋଟବୁକ୍ ଏବଂ Shortcuts)**: ଆପ୍ ଭିତରେ ସ୍ୱାଭାବିକ ଭାବରେ ଚାଲୁଥିବା Python 3.14। ଏହା ମିଲିସେକେଣ୍ଡରେ ଆରମ୍ଭ ହୁଏ, NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` ଏବଂ `apple_fm_sdk` ପୂର୍ବରୁ ଇନବିଲ୍ଟ ଥାଇ ଅଫଲାଇନରେ କାମ କରେ, ଏବଂ `pip install` ସହ ପ୍ୟୋର୍-Python ପ୍ୟାକେଜ୍ ଇନଷ୍ଟଲ୍ କରିବାକୁ ଦିଏ।
- **Linux Python (`python3-linux`, `pip-linux`, କିମ୍ବା `COVE_PYTHON_DISABLE=1`)**: Cove ର ଟର୍ମିନାଲ୍ ଏନଭାୟରନମେଣ୍ଟ ଭିତରେ ସମ୍ପୂର୍ଣ୍ଣ Linux Python। ଯେତେବେଳେ କୌଣସି ପ୍ୟାକେଜ୍‌କୁ ନେଟିଭ୍ C/Rust କମ୍ପାଇଲେସନ୍ କିମ୍ବା Linux ସିଷ୍ଟମ୍ ଲାଇବ୍ରେରୀ ଦରକାର ହୁଏ, କିମ୍ବା Cove ର ଫୋଲ୍ଡର୍ ବାହାରେ ଥିବା ଫାଇଲ୍ ସହ କାମ କରିବା ସମୟରେ ଏହାକୁ ବ୍ୟବହାର କରନ୍ତୁ।

## JavaScript ଏବଂ TypeScript

`hello.mjs` ନାମକ ଏକ ଫାଇଲ୍ ତିଆରି କରନ୍ତୁ:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (Run) ଦବାନ୍ତୁ, କିମ୍ବା ଟର୍ମିନାଲରେ `node hello.mjs` ଟାଇପ୍ କରନ୍ତୁ। Node ରେ ପ୍ରତ୍ୟେକ କଲ୍ ଏକ Promise ଫେରସ୍ତ କରେ: "ଉତ୍ତର ଟିକେ ପରେ ଆସିବ" ବୋଲି କହିବାର JavaScript ର ଉପାୟ। ଏହା ପାଇଁ ଅପେକ୍ଷା କରିବାକୁ କଲ୍ ଆଗରେ `await` ଲେଖନ୍ତୁ। ପାରାମିଟରଗୁଡ଼ିକ ଗୋଟିଏ ଅବଜେକ୍ଟ, `{ title: '...' }`। `.mjs` ଶେଷାଂଶ ଆପଣଙ୍କୁ ଫାଇଲର ଶୀର୍ଷରେ `await` ବ୍ୟବହାର କରିବାକୁ ଦିଏ। ଏକ `.js` ଫାଇଲରେ, `async` ଫଙ୍କସନ୍ ଭିତରେ `const { notify } = require('cove')` ବ୍ୟବହାର କରନ୍ତୁ। TypeScript ପସନ୍ଦ କରନ୍ତି କି? ଫାଇଲର ନାମ `hello.ts` ରଖନ୍ତୁ: Cove ଏହାକୁ ଯେପରି ଅଛି ସେପରି ଚଳାଏ, ଏବଂ ଏଡିଟର୍ ପ୍ରତ୍ୟେକ ମେଥଡ୍‌ର ଟାଇପ୍ ଜାଣେ।

## ଟର୍ମିନାଲ୍

Cove ର ଟର୍ମିନାଲରେ ଥିବା ଯେକୌଣସି ପ୍ରୋଗ୍ରାମ୍ `cove call` ସହ SDK ବ୍ୟବହାର କରିପାରିବ, ତେଣୁ ଏହା Bash, PHP, Ruby ଏବଂ Linux ପ୍ରୋଗ୍ରାମ୍‌ରୁ ମଧ୍ୟ କାମ କରେ:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` ମେଥଡ୍‌ର ସମ୍ପୂର୍ଣ୍ଣ ନାମ ଏବଂ ଏହାର ପାରାମିଟରଗୁଡ଼ିକୁ JSON (ଟେକ୍ସଟ୍ ଭାବରେ ଲେଖାଯାଇଥିବା ଡାଟା, ଯେପରିକି `{"text":"Hi"}`) ଭାବରେ ନିଏ, ଏବଂ ଫଳାଫଳକୁ JSON ଭାବରେ ପ୍ରିଣ୍ଟ କରେ। ଯେତେବେଳେ କୌଣସି ଫଳାଫଳ ନଥାଏ (`null`, ଉଦାହରଣ ସ୍ୱରୂପ Cancel ପରେ), ଏହା କିଛି ପ୍ରିଣ୍ଟ କରେ ନାହିଁ। `cove methods` ପ୍ରତ୍ୟେକ ମେଥଡ୍ ଏବଂ ଏହା ବର୍ତ୍ତମାନ ବ୍ୟବହାର କରାଯାଇପାରିବ କି ନାହିଁ ତାହା ତାଲିକାଭୁକ୍ତ କରେ।

## ଏକ ପ୍ରଶ୍ନ ପଚାରନ୍ତୁ

ଡାଏଲଗ୍‌ଗୁଡ଼ିକ ସମାନ ଭାବରେ କାମ କରେ। ଏହି ସ୍କ୍ରିପ୍ଟ ଆପଣଙ୍କ ନାମ ପଚାରେ ଏବଂ ଆପଣଙ୍କୁ ଅଭିବାଦନ ଜଣାଏ:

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

ଯେତେବେଳେ ଆପଣ Cancel ଟ୍ୟାପ୍ କରନ୍ତି, କଲ୍ Python ରେ `None` ଏବଂ Node ରେ `null` ଫେରସ୍ତ କରେ। ତାହା କୌଣସି ତ୍ରୁଟି ନୁହେଁ।

## ଯେତେବେଳେ କିଛି ଭୁଲ୍ ହୁଏ

କାମ ନକରୁଥିବା ଏକ କଲ୍ କାହିଁକି ତାହା କହୁଥିବା ଏକ କୋଡ୍ ସହ ଏକ ତ୍ରୁଟି ଉଠାଏ:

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

ସବୁଠାରୁ ସାଧାରଣ କୋଡ୍‌ଗୁଡ଼ିକ: `permission-denied` (ଆପଣ ଏକ ଅନୁମତିକୁ ନା କହିଛନ୍ତି; Settings › Apps › Cove ରେ ଏହାକୁ ବଦଳାନ୍ତୁ) ଏବଂ `needs-foreground` (ମେଥଡ୍ ସ୍କ୍ରିନରେ କିଛି ଦେଖାଏ, ତେଣୁ Cove ଖୋଲା ରହିବା ଆବଶ୍ୟକ)। ପ୍ରତ୍ୟେକ କୋଡ୍, ସରଳ ଶବ୍ଦରେ ଏବଂ କ’ଣ କରିବାକୁ ହେବ ତାହା ସହ: [ଯେତେବେଳେ କିଛି ଭୁଲ୍ ହୁଏ](troubleshooting.md)।

## ଚଳାଇବା ପାଇଁ ପ୍ରସ୍ତୁତ ଉଦାହରଣଗୁଡ଼ିକ

Cove SDK ର ପ୍ରତ୍ୟେକ ଅଂଶ ପାଇଁ ଛୋଟ ଉଦାହରଣ ସ୍କ୍ରିପ୍ଟ ସହ ଆସେ। Cove ରେ **File › Open Examples** ବାଛନ୍ତୁ (କିମ୍ବା Cove ର ଆଇକନ୍‌କୁ ସ୍ପର୍ଶ କରି ଧରି ରଖନ୍ତୁ ଏବଂ **Examples & Courses** ବାଛନ୍ତୁ), `cove-sdk` ଫୋଲ୍ଡର୍ ଖୋଲନ୍ତୁ, ଏକ ଫାଇଲ୍ ଖୋଲନ୍ତୁ ଏବଂ ▶ ଦବାନ୍ତୁ। [ଉଦାହରଣଗୁଡ଼ିକ](examples.md) ସେସବୁକୁ ତାଲିକାଭୁକ୍ତ କରେ, ପ୍ରତ୍ୟେକଟି କ’ଣ କରେ ଏବଂ ଏହା କେଉଁ ଅନୁମତି ମାଗିପାରେ ତାହା ସହ।

- `hello_device.py`: ଉପରୋକ୍ତ ସ୍କ୍ରିପ୍ଟଗୁଡ଼ିକ ଗୋଟିଏ ଫାଇଲରେ: ଡିଭାଇସ୍ ସୂଚନା, ଆପଣ ଅନୁଭବ କରିପାରୁଥିବା ଏକ ଟ୍ୟାପ୍, ଉଚ୍ଚ ସ୍ୱରରେ ଏକ ବାକ୍ୟ।
- `dialogs.py`: ଟେକ୍ସଟ୍ ଫିଲ୍ଡ, ତାଲିକା, ତାରିଖ, ଆଲର୍ଟ ଏବଂ ବ୍ୟାନର୍।
- `notifications.py`: ବଟନ୍ ସହ ଏକ ବିଜ୍ଞପ୍ତି ଯାହାକୁ ଆପଣ ଟ୍ୟାପ୍ କଲେ ସ୍କ୍ରିପ୍ଟକୁ ପୁଣି ଚଳାଏ।
- `device_status.sh`: bash ରୁ ସମାନ ଜିନିଷ, `cove call` ଏବଂ `jq` ସହ।

ପ୍ରତ୍ୟେକ ଉଦାହରଣ ଡିଭାଇସରେ ନଥିବା ଏକ ବୈଶିଷ୍ଟ୍ୟକୁ (ଏକ ସିମୁଲେଟରରେ କ୍ୟାମେରା ନଥାଏ) ଏକ ଛୋଟ ବାର୍ତ୍ତା ସହ ପରିଚାଳନା କରେ, ତେଣୁ ଆପଣ ସେସବୁକୁ ଚଳାଇପାରିବେ।

## ପରବର୍ତ୍ତୀ ପଦକ୍ଷେପ

- ଏକ ହୋମ୍ ସ୍କ୍ରିନ୍ ୱିଜେଟ୍ ତିଆରି କରନ୍ତୁ: [ୱାଟର୍ ୱିଜେଟ୍](guides/water-widget.md)।
- ପ୍ରତିଦିନ ସକାଳେ ଆଜିର ଇଭେଣ୍ଟଗୁଡ଼ିକ ପାଆନ୍ତୁ: [ସକାଳର କାର୍ଯ୍ୟସୂଚୀ](guides/morning-agenda.md)।
- Shortcuts କିମ୍ବା Siri ରୁ ଏକ ସ୍କ୍ରିପ୍ଟ ଚଳାନ୍ତୁ: [Shortcuts](guides/shortcuts.md)।
- Apple ର ନିଜସ୍ୱ Python ପ୍ୟାକେଜ୍ ସହ Apple ର ଅନ୍-ଡିଭାଇସ୍ ମଡେଲ୍ ସହ କଥା ହୁଅନ୍ତୁ, Mac ପରି ସମାନ କୋଡ୍: [Apple ର Python ପ୍ୟାକେଜ୍ (apple_fm_sdk)](apple-foundation-models.md)।
- ଜଣେ AI ସହାୟକଙ୍କୁ ଆପଣଙ୍କ ପାଇଁ ସ୍କ୍ରିପ୍ଟ ଲେଖିବାକୁ ଦିଅନ୍ତୁ: Command Palette ରୁ **Cove SDK: Add Instructions for AI to This Project** ଚଳାନ୍ତୁ, କିମ୍ବା [AI ସହାୟକଙ୍କ ସହ ବ୍ୟବହାର କରନ୍ତୁ](ai-assistants.md) ଦେଖନ୍ତୁ।
- Cove ରୁ ଏହି ଡକ୍ସଗୁଡ଼ିକୁ ଖୋଲନ୍ତୁ: Command Palette କିମ୍ବା Help ମେନୁରୁ **Cove SDK: Open Documentation** ଚଳାନ୍ତୁ। ଏହା ସେଗୁଡ଼ିକୁ ଆପଣଙ୍କ ଭାଷାରେ ୱେବସାଇଟରେ ଖୋଲେ, କିମ୍ବା ଆପଣ ଅଫଲାଇନ୍ ଥିବାବେଳେ Cove ଭିତରେ ଇନବିଲ୍ଟ ଇଂରାଜୀ କପି ଖୋଲେ।
- ପ୍ରତ୍ୟେକ ମେଥଡ୍ ଦେଖନ୍ତୁ: [ରେଫରେନ୍ସ](reference/index.md)।

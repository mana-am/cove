# Shortcuts ଓ ଲିଙ୍କରୁ ସ୍କ୍ରିପ୍ଟ ଚଲାନ୍ତୁ

Shortcutsରେ Coveର ଆକ୍ସନ୍‌ଗୁଡ଼ିକ Cove ନ ଖୋଲି Python, Node କିମ୍ବା ଶେଲ୍ ସ୍କ୍ରିପ୍ଟ ଚଲାଏ। `shortcuts.getInput` ଓ `shortcuts.setOutput` ଲେଖା ନିଏ ଓ ଫେରାଏ। `shortcuts.run` ସ୍କ୍ରିପ୍ଟରୁ ସର୍ଟକଟ୍ ଚଲାଏ ଓ `cove://run` ଲିଙ୍କ ଯେକୌଣସି ଜାଗାରୁ ସ୍କ୍ରିପ୍ଟ ଆରମ୍ଭ କରେ।

## Shortcutsରେ Coveର ଆକ୍ସନ୍

| ଆକ୍ସନ୍ | କାମ |
| --- | --- |
| **Python କୋଡ୍ ଚଲାନ୍ତୁ** | ଆପଣ ଲେଖିଥିବା କୋଡ୍ Cove ନ ଖୋଲି Cove Pythonରେ ଚଲାଏ। ଆର୍ଗୁମେଣ୍ଟଗୁଡ଼ିକ `sys.argv[1:]` ହୁଏ। କୋଡ୍ ପ୍ରିଣ୍ଟ କରିଥିବା ଲେଖା ଫେରାଏ। |
| **Python ସ୍କ୍ରିପ୍ଟ ଚଲାନ୍ତୁ** | Cove ନ ଖୋଲି ତାହାର ଫୋଲ୍ଡରରୁ `Scripts/report.py` ଭଳି ଏକ `.py` ଫାଇଲ୍ ଚଲାଏ। ଆର୍ଗୁମେଣ୍ଟଗୁଡ଼ିକ `sys.argv[1:]` ହୁଏ। |
| **ଶେଲ୍ କମାଣ୍ଡ ଚଲାନ୍ତୁ** | Cove ନ ଖୋଲି ତାହାର Linux ପରିବେଶରେ, Cove ଫୋଲ୍ଡରରୁ କମାଣ୍ଡ ଚଲାଏ। ଇନପୁଟ୍‌କୁ ଷ୍ଟାଣ୍ଡାର୍ଡ ଇନପୁଟ୍ ଭାବେ ଦିଏ। Node (`node Scripts/tool.mjs`), Bash ଓ ଅନ୍ୟ ଭାଷା ପାଇଁ ଏହା ବ୍ୟବହାର କରନ୍ତୁ। |
| **Coveରେ କମାଣ୍ଡ ଚଲାନ୍ତୁ** | Cove ଖୋଲି ନୂଆ ଟର୍ମିନାଲ୍‌ରେ କମାଣ୍ଡ ଚଲାଏ। ସେଠାରେ ଆଉଟପୁଟ୍ ଦେଖିପାରିବେ। |

ସବୁ ଆକ୍ସନ୍ ବ୍ୟକ୍ତିଗତ ଅଟୋମେସନ୍ ଓ Siri ସହ କାମ କରେ। ପ୍ରଥମ ତିନୋଟିରେ ‘ବିଫଳ ହେଲେ ଅଟକାନ୍ତୁ’ ବିକଳ୍ପ ଚାଲୁ କରିପାରିବେ। ସ୍କ୍ରିପ୍ଟ ତ୍ରୁଟି ସହ ବନ୍ଦ ହେଲେ ସର୍ଟକଟ୍ ଅଟକିଯାଏ।

## ଇନପୁଟ୍ ଓ ଆଉଟପୁଟ୍

`shortcuts.getInput()` ଏହିଥର ସର୍ଟକଟ୍‌ରୁ ଆସିଥିବା ଲେଖା ଦିଏ। ଏହା **ଶେଲ୍ କମାଣ୍ଡ ଚଲାନ୍ତୁ** ଆକ୍ସନ୍‌ର ଇନପୁଟ୍। Shortcutsରୁ ସ୍କ୍ରିପ୍ଟ ଆରମ୍ଭ ହୋଇ ନଥିଲେ `None` (Nodeରେ `null`) ମିଳେ। Python ଆକ୍ସନ୍ ପାଇଁ ଆର୍ଗୁମେଣ୍ଟ ଭାବେ ଲେଖା ଦିଅନ୍ତୁ ଓ `sys.argv` ପଢ଼ନ୍ତୁ।

`shortcuts.setOutput` ଆକ୍ସନ୍‌ର ଫଳ ଧାର୍ଯ୍ୟ କରେ। ଏହା ଧାର୍ଯ୍ୟ କଲେ ସ୍କ୍ରିପ୍ଟ ପ୍ରିଣ୍ଟ କରିଥିବା ସବୁ ଲେଖା ବଦଳରେ ସେହି ଫଳ ମିଳେ। ଲେଖା ଯେମିତି ଅଛି ସେମିତି ମିଳେ। ତାଲିକା ଓ ଅବଜେକ୍ଟ JSON ଲେଖା ଭାବେ ମିଳେ। Shortcuts ସ୍କ୍ରିପ୍ଟ ଆରମ୍ଭ କରି ନଥିଲେ ଏହା false ଫେରାଏ।

**ଶେଲ୍ କମାଣ୍ଡ ଚଲାନ୍ତୁ** ପାଇଁ ଏକ Python ସ୍କ୍ରିପ୍ଟ। `python3 Scripts/words.py` କମାଣ୍ଡ ଓ ଇନପୁଟ୍‌ରେ କିଛି ଲେଖା ଦିଅନ୍ତୁ।

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

ସର୍ଟକଟ୍ `{"words": 12, "characters": 64}` ପାଏ। ମୂଲ୍ୟଗୁଡ଼ିକ ପଢ଼ିବା ପାଇଁ ‘ଇନପୁଟ୍‌ରୁ ଡିକ୍ସନରି ନିଅନ୍ତୁ’ ଆକ୍ସନ୍ ବ୍ୟବହାର କରନ୍ତୁ।

Nodeରେ ସେହି କାମ ପାଇଁ `node Scripts/words.mjs` କମାଣ୍ଡ ବ୍ୟବହାର କରନ୍ତୁ।

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bashରେ ଟର୍ମିନାଲ୍ କମାଣ୍ଡ ଦ୍ୱାରା ସେହି କାମ କରନ୍ତୁ।

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## ୱିଣ୍ଡୋ ବିନା କ’ଣ କାମ କରେ

ଉପରୋକ୍ତ ଆକ୍ସନ୍, ୱିଜେଟ୍ ବଟନ୍ ଓ x-callback-url ଲିଙ୍କ Cove ବନ୍ଦ ଥିଲେ ମଧ୍ୟ ସ୍କ୍ରିପ୍ଟ ଚଲାନ୍ତି। ସେତେବେଳେ ଏହି ନିୟମ ଲାଗୁ ହୁଏ।

- ସ୍କ୍ରିନ୍ ଦରକାର ନଥିବା ମେଥଡ୍ କାମ କରେ। ଯେପରିକି ନୋଟିଫିକେସନ୍, କ୍ୟାଲେଣ୍ଡର, ରିମାଇଣ୍ଡର୍, ସମ୍ପର୍କ, ଫାଇଲ୍, Keychain, iCloud, `web.evaluate`, ଡିଭାଇସ୍‌ର ମଡେଲ୍ ଓ ୱିଜେଟ୍।
- ସ୍କ୍ରିନ୍‌ରେ କିଛି ଦେଖାଉଥିବା କିମ୍ବା Cove ଖୋଲା ଥିବା ଆବଶ୍ୟକ କରୁଥିବା ମେଥଡ୍‌ରେ `needs-foreground` ମିଳେ। ଏଥିରେ `ui.*`, ପିକର୍, କ୍ୟାମେରା, ସେୟାର୍ ଶିଟ୍, କ୍ଲିପବୋର୍ଡ ପଢ଼ିବା, ବର୍ତ୍ତମାନ ଅବସ୍ଥାନ, ହାପ୍ଟିକ୍ସ ଓ `shortcuts.run` ଅନ୍ତର୍ଭୁକ୍ତ।
- Cove ଖୋଲା ଥିଲେ ହିଁ ଅନୁମତି ମଗାଯାଏ। ଅଟୋମେସନ୍ କରିବା ପୂର୍ବରୁ Coveରେ ଥରେ ସ୍କ୍ରିପ୍ଟ ଚଲାଇ ଅନୁମତି ପ୍ରଶ୍ନର ଉତ୍ତର ଦିଅନ୍ତୁ।
- ପୃଷ୍ଠଭୂମିରେ ଆପ୍‌କୁ କମ୍ ମେମୋରି ମିଳେ। ବଡ଼ NumPy ଆରେ କିମ୍ବା Pandas ଟେବୁଲ୍ ସହ କାମ କରୁଥିବା ଭାରୀ ସ୍କ୍ରିପ୍ଟକୁ ସିଷ୍ଟମ୍ ବନ୍ଦ କରିପାରେ। ସେଥିପାଇଁ **Coveରେ କମାଣ୍ଡ ଚଲାନ୍ତୁ** ବ୍ୟବହାର କରନ୍ତୁ।

ଆଗରୁ ଯାଞ୍ଚ କରିବା ପାଇଁ `cove.app.capabilities.get()["methods"]["ui.alert"]` ଦେଖନ୍ତୁ। ୱିଣ୍ଡୋ ନଥିଲେ `{"available": false, "reason": "needs-foreground"}` ମିଳେ।

## ସ୍କ୍ରିପ୍ଟରୁ ସର୍ଟକଟ୍ ଚଲାନ୍ତୁ

`shortcuts.run` Shortcuts ଆପ୍ ଖୋଲେ, ସଠିକ୍ ନାମରେ ଆପଣଙ୍କ ସର୍ଟକଟ୍ ଚଲାଏ ଓ Coveକୁ ଫେରି ଫଳଟି ଲେଖା ଭାବେ ଦିଏ। Cove ସ୍କ୍ରିନ୍‌ରେ ଖୋଲା ଥିବା ଦରକାର।

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

ସର୍ଟକଟ୍ କିଛି ଫଳ ନ ଦେଲେ କିମ୍ବା ଆପଣ ଏହାକୁ ବନ୍ଦ କଲେ `None` (`null`) ମିଳେ। Shortcutsରୁ Coveକୁ ଫେରି ନ ଆସିଲେ `timeout` ସେକେଣ୍ଡ ପରେ (ଡିଫଲ୍ଟ 300) `timeout` ତ୍ରୁଟି ମିଳେ। `shortcuts.open(name="Log Water")` କେବଳ ସର୍ଟକଟ୍‌ଟିକୁ ଦେଖାଏ।

## ଲିଙ୍କରୁ ସ୍କ୍ରିପ୍ଟ ଆରମ୍ଭ କରନ୍ତୁ

ଯେକୌଣସି ଆପ୍, ୱେବ୍ ପୃଷ୍ଠା କିମ୍ବା ସର୍ଟକଟ୍ (‘URL ଖୋଲନ୍ତୁ’) Cove ଫୋଲ୍ଡରର ସ୍କ୍ରିପ୍ଟ ଆରମ୍ଭ କରିପାରେ।

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` ହେଉଛି Cove ଫୋଲ୍ଡର ସାପେକ୍ଷ ପଥ କିମ୍ବା ପୂର୍ଣ୍ଣ ପଥ। Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby ଓ ଶେଲ୍ ସ୍କ୍ରିପ୍ଟ ଚାଲେ।
- ପ୍ରତ୍ୟେକ `arg` ଗୋଟିଏ ଆର୍ଗୁମେଣ୍ଟ ହୁଏ (`sys.argv[1:]`, `process.argv.slice(2)`)।
- `input=` ଦ୍ୱାରା ଦିଆ ଲେଖା ସ୍କ୍ରିପ୍ଟ `cove.context["input"]`ରେ ପାଏ।
- Cove ଖୋଲି ନୂଆ ଟର୍ମିନାଲ୍‌ରେ ସ୍କ୍ରିପ୍ଟ ଚଲାଏ। ପ୍ରଥମ ଥର Cove ‘ଚଲାନ୍ତୁ’, ‘ସବୁବେଳେ ଅନୁମତି ଦିଅନ୍ତୁ’ ଓ ‘ବାତିଲ କରନ୍ତୁ’ ବିକଳ୍ପ ଦେଖାଏ। ଯେକୌଣସି ୱେବ୍ ପୃଷ୍ଠା ଏପରି ଲିଙ୍କ ଖୋଲିପାରେ, ତେଣୁ କେବଳ ଭରସା କରୁଥିବା ସ୍କ୍ରିପ୍ଟକୁ ଏପରି ଚଲାଇବାକୁ ଦିଅନ୍ତୁ।

ଟର୍ମିନାଲ୍ ନ ଖୋଲି ସ୍କ୍ରିପ୍ଟ ଚଲାଇବା ଓ ତାହାର ଆଉଟପୁଟ୍ ପାଇବାକୁ x-callback-url ଫର୍ମାଟ୍ ବ୍ୟବହାର କରନ୍ତୁ।

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

ସ୍କ୍ରିପ୍ଟ 0 ଷ୍ଟାଟସ୍ ସହ ଶେଷ ହେଲେ Cove `result=<what it printed>` ସହ `x-success` ଖୋଲେ। ଅନ୍ୟଥା `errorMessage` ଓ `errorCode` ସହ `x-error` ଖୋଲେ।

## ସ୍କ୍ରିପ୍ଟ କେଉଁଠୁ ଆରମ୍ଭ ହେଲା

`cove.context` (Python) ଓ `context` (Node) ସ୍କ୍ରିପ୍ଟକୁ ତାହା କିପରି ଆରମ୍ଭ ହେଲା ଜଣାଏ। ଆପଣ ନିଜେ ଚଲାଇଲେ କିମ୍ବା Shortcuts ଆକ୍ସନ୍‌ରୁ ଚାଲିଲେ ଏହା `{}` ହୁଏ। Shortcuts ଆକ୍ସନ୍‌ରେ `shortcuts.getInput()` ବ୍ୟବହାର କରନ୍ତୁ।

| `source` | କେଉଁଠୁ ଆରମ୍ଭ | କଣ୍ଟେକ୍ସଟ୍‌ରେ ଆଉ କ’ଣ ଥାଏ |
| --- | --- | --- |
| `link` | `cove://run` ଲିଙ୍କ | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run` ଲିଙ୍କ | `url`, `input` |
| `notification` | `run` ସହ ପଠାଯାଇଥିବା ନୋଟିଫିକେସନ୍‌ରେ ଟ୍ୟାପ୍ | `notification`: `{id, action}` (`open` କିମ୍ବା ବଟନ୍‌ର id) |
| `widget` | ୱିଜେଟ୍‌ର ବଟନ୍ କିମ୍ବା ରିଫ୍ରେଶ୍ ସ୍କ୍ରିପ୍ଟ | `widget` (ତାହାର id), `action` (`button` କିମ୍ବା `refresh`) |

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

କଣ୍ଟେକ୍ସଟ୍ ତଥ୍ୟ `COVE_CONTEXT` ଏନଭାୟରନ୍‌ମେଣ୍ଟ ଭେରିଏବଲ୍‌ରେ JSON ଭାବେ ଥାଏ। ଶେଲ୍ ସ୍କ୍ରିପ୍ଟ ଓ ଅନ୍ୟ ଭାଷା ବି ଏହା ପଢ଼ିପାରନ୍ତି।

## କ’ଣ ଅସୁବିଧା ହୋଇପାରେ

- ଆକ୍ସନ୍ କିଛି ଫେରାଉନି। ସ୍କ୍ରିପ୍ଟ କିଛି ପ୍ରିଣ୍ଟ କରିନି କିମ୍ବା `setOutput` କଲ୍ କରିନି। କ’ଣ ହେଲା ଦେଖିବାକୁ Coveର ‘ସାମ୍ପ୍ରତିକ ରନ୍’ ଦେଖନ୍ତୁ। ଏହା ୱିଜେଟ୍ ଭାବେ ମଧ୍ୟ ମିଳେ।
- `needs-foreground` — ସ୍କ୍ରିପ୍ଟ ଏମିତି ଏକ ମେଥଡ୍ ବ୍ୟବହାର କରିଛି ଯାହା ପାଇଁ Cove ସ୍କ୍ରିନ୍‌ରେ ଥିବା ଦରକାର। ଉପର ତାଲିକା ଦେଖନ୍ତୁ।
- `permission-denied` — ଅନୁମତି ଦିଆଯାଇନି। Settings › Apps › Coveରେ ଏହାକୁ ଚାଲୁ କରନ୍ତୁ।
- ଲିଙ୍କରୁ କିଛି ହେଉନି। Cove ଫୋଲ୍ଡରରେ `script` ପଥଟି ନାହିଁ କିମ୍ବା ଆପଣ ବାତିଲ କରିଛନ୍ତି।

## ଏହା ପରେ

- Coveର ଉଦାହରଣଗୁଡ଼ିକର `cove-sdk` ଫୋଲ୍ଡରରେ ସିଧା ଚଲାଇପାରିବା ଭଳି ସ୍କ୍ରିପ୍ଟ ଅଛି। `shortcuts_io.sh` ଶେଲ୍ କମାଣ୍ଡର ଇନପୁଟ୍ ଓ ଆଉଟପୁଟ୍ ଦେଖାଏ। `run_from_link.py` ଦେଖାଏ କିପରି `cove://run` ଲିଙ୍କ ଓ Spotlight ଆଇଟମ୍‌ରୁ ସ୍କ୍ରିପ୍ଟ ଆରମ୍ଭ ହୁଏ ଏବଂ `cove.context`ରେ କ’ଣ ମିଳେ।
- [ସକାଳର ଗୋଟିଏ ନୋଟିଫିକେସନ୍‌ରେ ଦିନର କାର୍ଯ୍ୟସୂଚୀ](morning-agenda.md) ଅଟୋମେସନ୍‌ରୁ ପ୍ରତି ସକାଳେ ଚାଲେ।
- [ୱେବ୍ ପୃଷ୍ଠାକୁ Markdown ଭାବେ ସେଭ୍ କରନ୍ତୁ](save-web-page.md) Safariର ସେୟାର୍ ମେନୁରୁ ଏକ ସର୍ଟକଟ୍ ମାଧ୍ୟମରେ ଚାଲେ।
- ଅନୁମତି, ପୃଷ୍ଠଭୂମିରେ ସ୍କ୍ରିପ୍ଟ ଚଲାଇବା ଓ ତ୍ରୁଟି ବିଷୟରେ [ମୂଳ ଧାରଣା](../concepts.md) ଦେଖନ୍ତୁ।

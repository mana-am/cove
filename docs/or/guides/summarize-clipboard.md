# ଡିଭାଇସ୍‌ର ମଡେଲ୍‌ରେ କ୍ଲିପବୋର୍ଡର ଲେଖା ସଂକ୍ଷେପ କରନ୍ତୁ

`ai.local.generate` Appleର ମଡେଲ୍ ଦ୍ୱାରା ଡିଭାଇସ୍‌ରେ ହିଁ ପ୍ରମ୍ପ୍ଟର ଉତ୍ତର ଦିଏ। ସ୍କ୍ରିପ୍ଟଟି କପି କରା ଲେଖା ପଢ଼ି ତାହାର ସାରାଂଶ କ୍ଲିପବୋର୍ଡରେ ରଖିପାରେ। ସବୁ କାମ ଡିଭାଇସ୍‌ରେ ଅଫଲାଇନ୍‌ରେ ହୁଏ।

## କ’ଣ ତିଆରି କରିବେ

ଏକ ଲେଖା କିମ୍ବା ଲମ୍ବା ମେସେଜ୍ କପି କରି ସ୍କ୍ରିପ୍ଟ ଚଲାନ୍ତୁ। ଏକ ଆଲର୍ଟରେ ତିନୋଟି ବାକ୍ୟର ସାରାଂଶ ଦେଖିବେ। ‘Copy’ ଟ୍ୟାପ୍ କଲେ କ୍ଲିପବୋର୍ଡରେ ସାରାଂଶଟି ରହିବ।

## କ’ଣ ଦରକାର

- iOS କିମ୍ବା iPadOS 26 ବା ପରବର୍ତ୍ତୀ ସଂସ୍କରଣ, Apple Intelligence ସମର୍ଥନ କରୁଥିବା ଡିଭାଇସ୍ ଓ Settingsରେ Apple Intelligence ଚାଲୁ ଥିବା ଦରକାର।
- କ୍ଲିପବୋର୍ଡ ପଢ଼ିବା ଓ ଆଲର୍ଟ ଦେଖାଇବା ପାଇଁ Cove ସ୍କ୍ରିନ୍‌ରେ ଖୋଲା ଥିବା ଦରକାର।
- ନେଟୱର୍କ କିମ୍ବା API କୀ ଦରକାର ହୁଏନି। ସବୁ ତଥ୍ୟ ଡିଭାଇସ୍‌ରେ ରହେ।

ମଡେଲ୍‌ଟି ଛୋଟ। ଏହା ସାରାଂଶ, ପୁନର୍ଲେଖନ ଓ ଲେଖାରୁ ବିବରଣୀ ବାହାର କରିବାରେ ଭଲ କାମ କରେ। ନିଜ ଜ୍ଞାନରୁ ତଥ୍ୟ ଦେବାରେ ଏହାର କ୍ଷମତା ସୀମିତ।

## ମଡେଲ୍ ଉପଲବ୍ଧ କି ନାହିଁ ଦେଖନ୍ତୁ

```python
import cove

print(cove.ai.local.get_status())
```

ମଡେଲ୍ ବ୍ୟବହାର କରିହେଲେ `available`ର ମୂଲ୍ୟ true ହୁଏ। ଅନ୍ୟଥା `reason`ରେ `os` (ସିଷ୍ଟମ୍ ସଂସ୍କରଣ 26ରୁ ପୁରୁଣା) କିମ୍ବା `device` ମିଳେ। `detail`ରେ ଅଧିକ ବିବରଣୀ ମିଳେ, ଯେପରିକି `appleIntelligenceNotEnabled` କିମ୍ବା `modelNotReady` (ଡାଉନଲୋଡ୍ ଚାଲିଛି)। `message`ରେ ଦେଖାଇବା ପାଇଁ ଏକ ବାକ୍ୟ ମିଳେ।

<a id="in-python"></a>

## Python ସ୍କ୍ରିପ୍ଟ

ଏହାକୁ `Scripts/summarize.py` ଭାବେ ସେଭ୍ କରନ୍ତୁ।

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()` ଓ `cove.copy()` ହେଉଛି ଯଥାକ୍ରମେ `cove.data.clipboard.read()` ଓ `cove.data.clipboard.write()`ର ଛୋଟ ନାମ।
- `ui.alert` ଟ୍ୟାପ୍ କରା ବଟନ୍‌ର ଇଣ୍ଡେକ୍ସ ଦିଏ। 0 ହେଉଛି ‘Copy’। କିଛି ନ ବାଛି ଆଲର୍ଟ ବନ୍ଦ କଲେ `None` ମିଳେ।
- ଲେଖାକୁ 12,000 ଅକ୍ଷରରେ ସୀମିତ ରଖାଯାଏ। ମଡେଲ୍ ଏକାଥରେ ସୀମିତ ଲେଖା ପଢ଼ିପାରେ। ଅତି ଲମ୍ବା ଲେଖାରେ ତ୍ରୁଟି ହୁଏ।

<a id="in-node"></a>

## Node ସ୍କ୍ରିପ୍ଟ

ଏହାକୁ `Scripts/summarize.mjs` ଭାବେ ସେଭ୍ କରନ୍ତୁ।

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## ସ୍କ୍ରିପ୍ଟ ଚଲାନ୍ତୁ

କିଛି ଲେଖା କପି କରି Coveକୁ ଫେରନ୍ତୁ। ‘Run’ ଟ୍ୟାପ୍ କରନ୍ତୁ କିମ୍ବା ଟର୍ମିନାଲ୍‌ରେ ଏହା ଲେଖନ୍ତୁ।

```sh
python3 Scripts/summarize.py
```

ଅନ୍ୟ ଆପ୍‌ରୁ ପେଷ୍ଟ କରିବାକୁ ସିଷ୍ଟମ୍ Cove ପାଇଁ ଅନୁମତି ମାଗିପାରେ। ‘Allow Paste’ ଟ୍ୟାପ୍ କରନ୍ତୁ।

## ନିର୍ଦ୍ଦିଷ୍ଟ ଗଠନରେ ଉତ୍ତର

`ai.local.generate_object` (Nodeରେ `ai.local.generateObject`) ଉତ୍ତରକୁ JSON Schema ଅନୁଯାୟୀ ଗଠିତ ତଥ୍ୟ ଭାବେ ଦିଏ। ଉଦାହରଣ ପାଇଁ, ଏକ ମେସେଜ୍‌ରେ ଥିବା କରଣୀୟ କାମର ତାଲିକା।

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

ଉତ୍ତର ସବୁବେଳେ ସେହି ଗଠନରେ ମିଳେ। ପ୍ରତ୍ୟେକ ପ୍ରପର୍ଟିର `description` ମଡେଲ୍‌କୁ ଦିଗନିର୍ଦ୍ଦେଶ ଦିଏ।

## କ’ଣ ଅସୁବିଧା ହୋଇପାରେ

- `capability-unavailable` — ଏଠାରେ ମଡେଲ୍ ବ୍ୟବହାର କରିହେବନି। କାରଣ ଜାଣିବା ପାଇଁ `ai.local.getStatus()` ଦେଖନ୍ତୁ।
- `needs-foreground` — କ୍ଲିପବୋର୍ଡ ଓ ଆଲର୍ଟ ପାଇଁ Cove ସ୍କ୍ରିନ୍‌ରେ ଖୋଲା ଥିବା ଦରକାର। ତେଣୁ ୱିଜେଟ୍ ବଟନ୍ କିମ୍ବା ପୃଷ୍ଠଭୂମିରେ ଚାଲୁଥିବା ସର୍ଟକଟ୍‌ରୁ ଏହି ସ୍କ୍ରିପ୍ଟ ଚାଲିବନି। ସେପରି ଚଲାଇବାକୁ ଲେଖାକୁ ସର୍ଟକଟ୍‌ର ଇନପୁଟ୍‌ରେ ଦିଅନ୍ତୁ ଓ ସାରାଂଶକୁ ନୋଟିଫିକେସନ୍ ଭାବେ ପଠାନ୍ତୁ।
- `invalid-input` — ପ୍ରମ୍ପ୍ଟ ଓ ଉତ୍ତର ମଡେଲ୍ ପାଇଁ ଅତି ଲମ୍ବା, କିମ୍ବା ଲେଖାଟି ଅସମର୍ଥିତ ଭାଷାରେ ଅଛି। ସମର୍ଥିତ ଭାଷାଗୁଡ଼ିକ `status["languages"]`ରେ ମିଳିବ।

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## ଏହା ପରେ

- Coveର ଉଦାହରଣଗୁଡ଼ିକର `cove-sdk` ଫୋଲ୍ଡରରେ ସିଧା ଚଲାଇପାରିବା ଭଳି ସ୍କ୍ରିପ୍ଟ ଅଛି। `web_summary.mjs` ୱେବ୍ ପୃଷ୍ଠାର ସାରାଂଶ ଦିଏ କିମ୍ବା ମଡେଲ୍ କାହିଁକି ଉପଲବ୍ଧ ନାହିଁ ଜଣାଏ। `clipboard.mjs` କପି କରା ଲେଖାକୁ ସଜାଡ଼େ।
- [ai.translate.translate](../reference/ai.md#ai.translate.translate) ଦ୍ୱାରା ସାରାଂଶକୁ ଅଫଲାଇନ୍‌ରେ ଅନୁବାଦ କରନ୍ତୁ।
- ସାରାଂଶ ଶୁଣିବା ପାଇଁ `cove.speak(text=summary)` ବ୍ୟବହାର କରନ୍ତୁ।
- ୱେବ୍ ପୃଷ୍ଠାର ସାରାଂଶ ପାଇଁ [ୱେବ୍ ପୃଷ୍ଠାକୁ Markdown ଭାବେ ସେଭ୍ କରନ୍ତୁ](save-web-page.md) ଦେଖନ୍ତୁ।

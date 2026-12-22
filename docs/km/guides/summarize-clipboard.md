# សង្ខេបអត្ថបទដែលបានចម្លងដោយប្រើម៉ូដែលលើឧបករណ៍

`ai.local.generate` ឆ្លើយតបនឹងសំណើដោយប្រើម៉ូដែលរបស់ Apple លើឧបករណ៍។ ស្គ្រីបអាចអានអត្ថបទដែលអ្នកបានចម្លង សង្ខេបវា និងដាក់សេចក្តីសង្ខេបចូលក្នុងក្ដារតម្បៀតខ្ទាស់វិញ។ ការងារទាំងអស់ធ្វើនៅលើឧបករណ៍ដោយមិនប្រើអ៊ីនធឺណិត។

## អ្វីដែលអ្នកនឹងបង្កើត

ចម្លងអត្ថបទ ឬសារវែងមួយ រួចដំណើរការស្គ្រីប។ ផ្ទាំងជូនដំណឹងនឹងបង្ហាញសេចក្តីសង្ខេបបីប្រយោគ។ ប៉ះ «ចម្លង» ដើម្បីដាក់សេចក្តីសង្ខេបជំនួសខ្លឹមសារក្នុងក្ដារតម្បៀតខ្ទាស់។

## អ្វីដែលអ្នកត្រូវការ

- iOS ឬ iPadOS 26 ឬថ្មីជាងនេះ និងឧបករណ៍ដែលគាំទ្រ Apple Intelligence។ បើក Apple Intelligence ក្នុងការកំណត់។
- បើក Cove លើអេក្រង់ ដើម្បីអានក្ដារតម្បៀតខ្ទាស់ និងបង្ហាញផ្ទាំងជូនដំណឹង។
- អ្នកមិនត្រូវការបណ្ដាញ ឬសោ API ទេ។ ទិន្នន័យទាំងអស់ស្ថិតនៅលើឧបករណ៍។

ម៉ូដែលនេះតូច ហើយពូកែសង្ខេប សរសេរឡើងវិញ និងស្រង់ព័ត៌មាន។ វាមិនសូវពូកែឆ្លើយសំណួរដែលត្រូវការចំណេះដឹងពីខាងក្រៅទេ។

## ពិនិត្យថាម៉ូដែលអាចប្រើបាន

```python
import cove

print(cove.ai.local.get_status())
```

`available` មានតម្លៃ true នៅពេលអាចប្រើម៉ូដែលបាន។ បើប្រើមិនបាន `reason` ប្រាប់មូលហេតុជា `os` (ប្រព័ន្ធចាស់ជាងកំណែ 26) ឬ `device`។ `detail` ប្រាប់លម្អិតបន្ថែម ដូចជា `appleIntelligenceNotEnabled` ឬ `modelNotReady` (កំពុងទាញយក)។ `message` ជាប្រយោគដែលអ្នកអាចបង្ហាញបាន។

<a id="in-python"></a>

## ស្គ្រីប Python

រក្សាទុកជា `Scripts/summarize.py`។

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

- `cove.paste()` និង `cove.copy()` ជាឈ្មោះខ្លីរបស់ `cove.data.clipboard.read()` និង `cove.data.clipboard.write()`។
- `ui.alert` ផ្តល់លេខលំដាប់របស់ប៊ូតុងដែលបានប៉ះ។ 0 ត្រូវនឹងប៊ូតុងចម្លង។ បើបិទផ្ទាំងដោយមិនជ្រើសប៊ូតុង វាផ្តល់ `None`។
- ស្គ្រីបយកតែ 12,000 តួអក្សរដំបូង។ ម៉ូដែលអានអត្ថបទបានក្នុងបរិមាណកំណត់ក្នុងមួយលើក ដូច្នេះអត្ថបទវែងពេកនឹងបរាជ័យ។

<a id="in-node"></a>

## ស្គ្រីប Node

រក្សាទុកជា `Scripts/summarize.mjs`។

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

## ដំណើរការស្គ្រីប

ចម្លងអត្ថបទ រួចប្ដូរទៅ Cove ហើយប៉ះ «ដំណើរការ» ឬវាយពាក្យបញ្ជានេះក្នុងស្ថានីយ៖

```sh
python3 Scripts/summarize.py
```

ប្រព័ន្ធអាចសួរថាតើអនុញ្ញាតឱ្យ Cove បិទភ្ជាប់ពីកម្មវិធីផ្សេងទៀតឬអត់។ ប៉ះ «អនុញ្ញាតឱ្យបិទភ្ជាប់»។

## ចម្លើយមានរចនាសម្ព័ន្ធ

`ai.local.generate_object` (Node៖ `ai.local.generateObject`) ផ្តល់ទិន្នន័យតាមទម្រង់ JSON Schema ជំនួសអត្ថបទធម្មតា។ ឧទាហរណ៍ អ្នកអាចស្រង់កិច្ចការដែលត្រូវធ្វើពីសារមួយ៖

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

ចម្លើយតែងតែមានទម្រង់នេះ។ `description` របស់លក្ខណៈសម្បត្តិនីមួយៗផ្តល់ការណែនាំដល់ម៉ូដែល។

## បញ្ហាដែលអាចកើតឡើង

- `capability-unavailable`៖ មិនអាចប្រើម៉ូដែលនៅទីនេះបានទេ។ `ai.local.getStatus()` ប្រាប់មូលហេតុ។
- `needs-foreground`៖ ក្ដារតម្បៀតខ្ទាស់ និងផ្ទាំងជូនដំណឹងត្រូវការ Cove បើកលើអេក្រង់។ ស្គ្រីបនេះមិនអាចដំណើរការពីប៊ូតុងធាតុក្រាហ្វិក ឬផ្លូវកាត់នៅផ្ទៃខាងក្រោយទេ។ អ្នកអាចផ្តល់អត្ថបទជាទិន្នន័យចូលរបស់ផ្លូវកាត់ ហើយផ្ញើសេចក្តីសង្ខេបជាការជូនដំណឹង។
- `invalid-input`៖ សំណើនិងចម្លើយវែងពេកសម្រាប់ម៉ូដែល ឬអត្ថបទប្រើភាសាដែលម៉ូដែលមិនគាំទ្រ។ `status["languages"]` រាយភាសាដែលវាគាំទ្រ។

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## ជំហានបន្ទាប់

- ឧទាហរណ៍ដែលអាចដំណើរការភ្លាមៗក្នុងថត `cove-sdk` នៃផ្នែកឧទាហរណ៍របស់ Cove មាន `web_summary.mjs` (សង្ខេបទំព័របណ្ដាញ ឬប្រាប់មូលហេតុដែលម៉ូដែលមិនអាចប្រើបាន) និង `clipboard.mjs` (រៀបចំអត្ថបទដែលបានចម្លង)។
- បកប្រែសេចក្តីសង្ខេបដោយគ្មានអ៊ីនធឺណិតជាមួយ [ai.translate.translate](../reference/ai.md#ai.translate.translate)។
- អានសេចក្តីសង្ខេបឮៗដោយប្រើ `cove.speak(text=summary)`។
- សង្ខេបទំព័របណ្ដាញតាមមគ្គុទ្ទេសក៍ [រក្សាទុកទំព័របណ្ដាញជា Markdown](save-web-page.md)។

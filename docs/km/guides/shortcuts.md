# ដំណើរការស្គ្រីបពី Shortcuts និងតំណ

សកម្មភាព Shortcuts របស់ Cove ដំណើរការស្គ្រីប Python, Node ឬ shell ដោយមិនបើក Cove។ `shortcuts.getInput` និង `shortcuts.setOutput` ផ្ទេរអត្ថបទចូលនិងចេញ។ `shortcuts.run` ហៅផ្លូវកាត់ពីស្គ្រីប ហើយតំណ `cove://run` អាចចាប់ផ្ដើមស្គ្រីបពីគ្រប់ទីកន្លែង។

## សកម្មភាពរបស់ Cove ក្នុង Shortcuts

| សកម្មភាព | មុខងារ |
| --- | --- |
| **ដំណើរការកូដ Python** | ដំណើរការកូដដែលអ្នកវាយក្នុង Cove Python ដោយមិនបើក Cove។ អាគុយម៉ង់ចូលទៅ `sys.argv[1:]`។ លទ្ធផលជាអ្វីដែលកូដបានបោះពុម្ព។ |
| **ដំណើរការស្គ្រីប Python** | ដំណើរការឯកសារ `.py` ពីថត Cove ដូចជា `Scripts/report.py` ដោយមិនបើក Cove។ អាគុយម៉ង់ចូលទៅ `sys.argv[1:]`។ |
| **ដំណើរការពាក្យបញ្ជា Shell** | ដំណើរការពាក្យបញ្ជាក្នុង Linux របស់ Cove ពីថត Cove ដោយមិនបើកកម្មវិធី។ ទិន្នន័យចូលត្រូវបានផ្ញើទៅច្រកចូលស្តង់ដារ។ ប្រើវាសម្រាប់ Node (`node Scripts/tool.mjs`), Bash និងភាសាផ្សេងទៀត។ |
| **ដំណើរការពាក្យបញ្ជាក្នុង Cove** | បើក Cove ហើយដំណើរការពាក្យបញ្ជាក្នុងស្ថានីយថ្មី ដែលអ្នកអាចឃើញលទ្ធផល។ |

សកម្មភាពទាំងអស់អាចប្រើក្នុងស្វ័យប្រវត្តិកម្មផ្ទាល់ខ្លួន និងជាមួយ Siri។ សម្រាប់សកម្មភាពបីដំបូង អ្នកអាចបើក «ឈប់បើបរាជ័យ» ដើម្បីឱ្យផ្លូវកាត់ឈប់ពេលស្គ្រីបបញ្ចប់ដោយមានកំហុស។

## ទិន្នន័យចូល និងលទ្ធផល

`shortcuts.getInput()` ផ្តល់អត្ថបទដែលផ្លូវកាត់បានផ្ដល់សម្រាប់ការដំណើរការលើកនេះ គឺទិន្នន័យចូលរបស់ **ដំណើរការពាក្យបញ្ជា Shell**។ វាផ្តល់ `None` (Node៖ `null`) ពេល Shortcuts មិនមែនជាអ្នកចាប់ផ្ដើម។ សម្រាប់សកម្មភាព Python សូមផ្ដល់អត្ថបទជាអាគុយម៉ង់ ហើយអាន `sys.argv`។

`shortcuts.setOutput` កំណត់លទ្ធផលដែលសកម្មភាពបញ្ជូនត្រឡប់ ជំនួសឱ្យអ្វីទាំងអស់ដែលស្គ្រីបបានបោះពុម្ព។ អត្ថបទត្រូវបញ្ជូនដដែល ឯបញ្ជីនិង object ត្រូវបម្លែងជាអត្ថបទ JSON។ វាផ្តល់ false បើការដំណើរការមិនបានចាប់ផ្ដើមពី Shortcuts។

នេះជាស្គ្រីប Python សម្រាប់ **ដំណើរការពាក្យបញ្ជា Shell** ដោយប្រើពាក្យបញ្ជា `python3 Scripts/words.py` និងផ្ដល់អត្ថបទជាទិន្នន័យចូល៖

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

ផ្លូវកាត់ទទួលបាន `{"words": 12, "characters": 64}`។ ប្រើសកម្មភាព «យកវចនានុក្រមពីទិន្នន័យចូល» ដើម្បីអានតម្លៃទាំងនេះ។

ធ្វើដូចគ្នាក្នុង Node ដោយប្រើពាក្យបញ្ជា `node Scripts/words.mjs`៖

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

ក្នុង Bash អ្នកអាចធ្វើតាមពាក្យបញ្ជានៅស្ថានីយ៖

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## អ្វីដែលដំណើរការពេល Cove បិទ

សកម្មភាពខាងលើ ប៊ូតុងធាតុក្រាហ្វិក និងតំណ x-callback-url អាចដំណើរការស្គ្រីបពេល Cove នៅតែបិទ។ ក្នុងករណីនេះ៖

- មេតូដដែលមិនត្រូវការផ្ទាំងកម្មវិធីអាចដំណើរការ រួមមានការជូនដំណឹង ប្រតិទិន ការរំលឹក ទំនាក់ទំនង ឯកសារ Keychain, iCloud, `web.evaluate` ម៉ូដែលលើឧបករណ៍ និងធាតុក្រាហ្វិក។
- មេតូដដែលបង្ហាញអ្វីមួយ ឬត្រូវការ Cove បើកលើអេក្រង់ នឹងបរាជ័យដោយមានកូដ `needs-foreground`។ រួមមាន `ui.*` ឧបករណ៍ជ្រើសរើស កាមេរ៉ា ផ្ទាំងចែករំលែក ការអានក្ដារតម្បៀតខ្ទាស់ ទីតាំងបច្ចុប្បន្ន រំញ័រ និង `shortcuts.run`។
- ប្រព័ន្ធស្នើសិទ្ធិតែពេល Cove បើក។ ដំណើរការស្គ្រីបក្នុង Cove ម្ដង ឆ្លើយសំណួរ រួចដាក់ឱ្យដំណើរការស្វ័យប្រវត្តិ។
- កម្មវិធីនៅផ្ទៃខាងក្រោយទទួលបានអង្គចងចាំតិចជាង។ ប្រព័ន្ធអាចបញ្ឈប់ស្គ្រីបដែលប្រើអង្គចងចាំច្រើន ដូចជាស្គ្រីបប្រើអារេ NumPy ឬតារាង Pandas ធំៗ។ សម្រាប់ស្គ្រីបទាំងនេះ សូមប្រើ **ដំណើរការពាក្យបញ្ជាក្នុង Cove**។

ពិនិត្យជាមុនដោយប្រើ `cove.app.capabilities.get()["methods"]["ui.alert"]`។ វាផ្តល់ `{"available": false, "reason": "needs-foreground"}` ពេលគ្មានផ្ទាំងកម្មវិធី។

## ដំណើរការផ្លូវកាត់ពីស្គ្រីប

`shortcuts.run` បើកកម្មវិធី Shortcuts ដំណើរការផ្លូវកាត់មួយតាមឈ្មោះពិតរបស់វា រួចត្រឡប់មក Cove និងផ្ដល់លទ្ធផលជាអត្ថបទ។ Cove ត្រូវបើកលើអេក្រង់។

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

វាផ្តល់ `None` (`null`) បើផ្លូវកាត់គ្មានលទ្ធផល ឬអ្នកបានបញ្ឈប់វា។ បើ Shortcuts មិនត្រឡប់មកវិញ វានឹងបរាជ័យដោយមានកូដ `timeout` ក្រោយរង់ចាំ `timeout` វិនាទី (លំនាំដើម 300)។ `shortcuts.open(name="Log Water")` គ្រាន់តែបង្ហាញផ្លូវកាត់។

## ចាប់ផ្ដើមស្គ្រីបដោយប្រើតំណ

កម្មវិធី ទំព័របណ្ដាញ ឬផ្លូវកាត់ណាក៏អាចចាប់ផ្ដើមស្គ្រីបក្នុងថត Cove បាន។ ក្នុងផ្លូវកាត់ ប្រើសកម្មភាព «បើក URL»៖

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` ជាផ្លូវគិតពីថត Cove ឬជាផ្លូវពេញ។ វាគាំទ្រ Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby និងស្គ្រីប shell។
- `arg` នីមួយៗក្លាយជាអាគុយម៉ង់មួយ (`sys.argv[1:]`, `process.argv.slice(2)`)។
- `input=` បន្ថែមអត្ថបទដែលស្គ្រីបអាចអានពី `cove.context["input"]`។
- Cove បើក ហើយដំណើរការស្គ្រីបក្នុងស្ថានីយថ្មី។ លើកដំបូង Cove សួរឱ្យអ្នកជ្រើស «ដំណើរការ» «អនុញ្ញាតជានិច្ច» ឬ «បោះបង់»។ ទំព័របណ្ដាញណាក៏អាចបើកតំណនេះបាន ដូច្នេះអនុញ្ញាតតែស្គ្រីបដែលអ្នកទុកចិត្តប៉ុណ្ណោះ។

ដើម្បីដំណើរការស្គ្រីបដោយមិនបើកស្ថានីយ ហើយទទួលលទ្ធផលមកវិញ សូមប្រើទម្រង់ x-callback-url៖

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

ពេលស្គ្រីបបញ្ចប់ដោយស្ថានភាព 0 Cove បើក `x-success` ដោយភ្ជាប់ `result=<what it printed>`។ បើមិនដូច្នោះទេ វាបើក `x-error` ដោយភ្ជាប់ `errorMessage` និង `errorCode`។

## អ្វីដែលបានចាប់ផ្ដើមស្គ្រីប

`cove.context` (Python) និង `context` (Node) ប្រាប់ស្គ្រីបពីរបៀបដែលវាត្រូវបានចាប់ផ្ដើម។ តម្លៃគឺ `{}` ពេលអ្នកដំណើរការដោយផ្ទាល់ និងពេលសកម្មភាព Shortcuts ដំណើរការវា (ក្នុងករណីនេះ ប្រើ `shortcuts.getInput()`)។

| `source` | ចាប់ផ្ដើមដោយ | ទិន្នន័យបន្ថែមក្នុងបរិបទ |
| --- | --- | --- |
| `link` | តំណ `cove://run` | `url`, `input` |
| `x-callback-url` | តំណ `cove://x-callback-url/run` | `url`, `input` |
| `notification` | ការប៉ះការជូនដំណឹងដែលបានផ្ញើដោយប្រើ `run` | `notification`៖ `{id, action}` (`open` ឬលេខសម្គាល់ប៊ូតុង) |
| `widget` | ប៊ូតុង ឬស្គ្រីបធ្វើបច្ចុប្បន្នភាពធាតុក្រាហ្វិក | `widget` (លេខសម្គាល់របស់វា), `action` (`button` ឬ `refresh`) |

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

ទិន្នន័យបរិបទមានទម្រង់ JSON ក្នុងអថេរបរិស្ថាន `COVE_CONTEXT`។ ស្គ្រីប shell និងភាសាផ្សេងទៀតក៏អាចអានវាបានដែរ។

## បញ្ហាដែលអាចកើតឡើង

- សកម្មភាពមិនផ្ដល់លទ្ធផល។ ស្គ្រីបមិនបានបោះពុម្ពអ្វី និងមិនបានហៅ `setOutput`។ ពិនិត្យផ្នែក «ការដំណើរការថ្មីៗ» ក្នុង Cove ដែលមានជាធាតុក្រាហ្វិកផងដែរ។
- `needs-foreground`៖ ស្គ្រីបបានប្រើមេតូដដែលត្រូវការ Cove បើកលើអេក្រង់។ មើលបញ្ជីខាងលើ។
- `permission-denied`៖ សិទ្ធិមួយត្រូវបានបដិសេធ។ បើកសិទ្ធិក្នុងការកំណត់ › កម្មវិធី › Cove។
- បើកតំណហើយគ្មានអ្វីកើតឡើង។ ផ្លូវ `script` មិនមានក្នុងថត Cove ឬអ្នកបានប៉ះ «បោះបង់»។

## ជំហានបន្ទាប់

- ឧទាហរណ៍ដែលអាចដំណើរការភ្លាមៗក្នុងថត `cove-sdk` នៃផ្នែកឧទាហរណ៍របស់ Cove មាន `shortcuts_io.sh` (ទិន្នន័យចូល និងលទ្ធផលជាមួយសកម្មភាពដំណើរការពាក្យបញ្ជា Shell) និង `run_from_link.py` (ប្រើតំណ `cove://run` ឬធាតុ Spotlight ដើម្បីចាប់ផ្ដើម ហើយបង្ហាញព័ត៌មានពី `cove.context`)។
- [កម្មវិធីប្រចាំថ្ងៃក្នុងការជូនដំណឹងពេលព្រឹកតែមួយ](morning-agenda.md) ដំណើរការរាល់ព្រឹកតាមស្វ័យប្រវត្តិកម្ម។
- [រក្សាទុកទំព័របណ្ដាញជា Markdown](save-web-page.md) ដំណើរការពីម៉ឺនុយចែករំលែករបស់ Safari តាមរយៈផ្លូវកាត់។
- [គោលគំនិត](../concepts.md) ពន្យល់លម្អិតពីសិទ្ធិ ការដំណើរការនៅផ្ទៃខាងក្រោយ និងកំហុស។

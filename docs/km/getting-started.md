# ចាប់ផ្តើម

ស្គ្រីប Cove SDK ដំបូងរបស់អ្នកចំណាយពេលត្រឹមប៉ុន្មាននាទីប៉ុណ្ណោះ៖ វាផ្ញើការជូនដំណឹង ហើយនិយាយសួស្តីឮៗ។ អ្នកត្រូវការតែ Cove ប៉ុណ្ណោះ មិនបាច់មានអ្វីផ្សេងទេ៖ ម៉ូឌុល `cove` (ផ្នែកនៃ Cove ដែលស្គ្រីបរបស់អ្នកទាក់ទងជាមួយ) ត្រូវបានបញ្ចូលស្រាប់ ដូច្នេះមិនចាំបាច់ដំឡើងអ្វីឡើយ។

## Python

បង្កើតឯកសារឈ្មោះ `hello.py` នៅក្នុងថតណាមួយដែលអ្នកបានបើកក្នុង Cove៖

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

ចុច ▶ (Run) នៅផ្នែកខាងស្តាំខាងលើនៃកម្មវិធីកែសម្រួល ឬវាយ `python3 hello.py` ក្នុង terminal របស់ Cove។ នៅពេលដំបូង iOS នឹងសួរថាតើ Cove អាចផ្ញើការជូនដំណឹងបានឬទេ៖ ចុច អនុញ្ញាត។ បន្ទាប់មក ការជូនដំណឹងនឹងបង្ហាញឡើង ហើយឧបករណ៍របស់អ្នកនឹងនិយាយថា "Hello from Cove"។

នៅក្នុង Python រាល់ការហៅនីមួយៗនឹងរង់ចាំរហូតដល់ចប់ ហើយផ្តល់លទ្ធផលមកវិញ។ ឈ្មោះប្រើសញ្ញាគូសក្រោម (underscore) ហើយរាល់ប៉ារ៉ាម៉ែត្រ (តម្លៃដែលអ្នកផ្តល់ឱ្យការហៅ) ត្រូវបានដាក់ឈ្មោះ៖ `title="..."`។

### Cove Python និង Linux Python

Cove រួមបញ្ចូលបរិស្ថាន Python ពីរ ហើយម៉ូឌុល `cove` ដំណើរការក្នុងទាំងពីរ៖

- **Cove Python (`python3`, `pip`, ប៊ូតុង ▶ Run, notebooks និង Shortcuts)**៖ Python 3.14 ដែលដំណើរការដោយផ្ទាល់នៅក្នុងកម្មវិធី។ វាចាប់ផ្តើមក្នុងរយៈពេលត្រឹមមិល្លីវិនាទី ដំណើរការក្រៅបណ្តាញជាមួយ NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` និង `apple_fm_sdk` ដែលបានបញ្ចូលស្រាប់ ហើយអនុញ្ញាតឱ្យអ្នកដំឡើងកញ្ចប់ pure-Python ជាមួយ `pip install`។
- **Linux Python (`python3-linux`, `pip-linux`, ឬ `COVE_PYTHON_DISABLE=1`)**៖ Linux Python ពេញលេញនៅក្នុងបរិស្ថាន terminal របស់ Cove។ ប្រើវានៅពេលកញ្ចប់ត្រូវការការចងក្រង C/Rust ដើម ឬបណ្ណាល័យប្រព័ន្ធ Linux ឬនៅពេលធ្វើការជាមួយឯកសារនៅខាងក្រៅថតរបស់ Cove។

## JavaScript និង TypeScript

បង្កើតឯកសារឈ្មោះ `hello.mjs`៖

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

ចុច ▶ (Run) ឬវាយ `node hello.mjs` ក្នុង terminal។ នៅក្នុង Node រាល់ការហៅនីមួយៗត្រឡប់មកវិញនូវ Promise៖ ជាវិធីរបស់ JavaScript ក្នុងការនិយាយថា "ចម្លើយនឹងមកដល់បន្តិចទៀត"។ សរសេរ `await` នៅពីមុខការហៅដើម្បីរង់ចាំវា។ ប៉ារ៉ាម៉ែត្រគឺជា object មួយ `{ title: '...' }`។ កន្ទុយ `.mjs` អនុញ្ញាតឱ្យអ្នកប្រើ `await` នៅផ្នែកខាងលើនៃឯកសារ។ នៅក្នុងឯកសារ `.js` សូមប្រើ `const { notify } = require('cove')` នៅខាងក្នុងអនុគមន៍ `async`។ ចូលចិត្ត TypeScript មែនទេ? ដាក់ឈ្មោះឯកសារថា `hello.ts`៖ Cove ដំណើរការវាភ្លាមៗ ហើយកម្មវិធីកែសម្រួលស្គាល់ប្រភេទនៃរាល់វិធីសាស្ត្រទាំងអស់។

## Terminal

កម្មវិធីណាមួយនៅក្នុង terminal របស់ Cove អាចប្រើ SDK ជាមួយ `cove call` ដូច្នេះវាក៏ដំណើរការពីកម្មវិធី Bash, PHP, Ruby និង Linux ផងដែរ៖

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` ទទួលយកឈ្មោះពេញនៃវិធីសាស្ត្រ និងប៉ារ៉ាម៉ែត្ររបស់វាជា JSON (ទិន្នន័យដែលសរសេរជាអក្សរ ដូចជា `{"text":"Hi"}`) ហើយបោះពុម្ពលទ្ធផលជា JSON។ នៅពេលគ្មានលទ្ធផល (`null` ឧទាហរណ៍បន្ទាប់ពីចុច Cancel) វាមិនបោះពុម្ពអ្វីឡើយ។ `cove methods` រាយបញ្ជីរាល់វិធីសាស្ត្រទាំងអស់ និងថាតើវាអាចប្រើបានឥឡូវនេះឬទេ។

## សួរសំណួរ

ប្រអប់សន្ទនាដំណើរការដូចគ្នា។ ស្គ្រីបនេះសួរឈ្មោះរបស់អ្នក ហើយស្វាគមន៍អ្នក៖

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

នៅពេលអ្នកចុច Cancel ការហៅនឹងត្រឡប់ `None` ក្នុង Python និង `null` ក្នុង Node។ នោះមិនមែនជាកំហុសទេ។

## នៅពេលមានបញ្ហាកើតឡើង

ការហៅដែលមិនដំណើរការនឹងបង្ហាញកំហុសជាមួយកូដដែលប្រាប់ពីមូលហេតុ៖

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

កូដដែលជួបញឹកញាប់បំផុត៖ `permission-denied` (អ្នកបានបដិសេធសិទ្ធិ; ប្តូរវានៅក្នុង ការកំណត់ › កម្មវិធី › Cove) និង `needs-foreground` (វិធីសាស្ត្រនេះបង្ហាញអ្វីមួយនៅលើអេក្រង់ ដូច្នេះ Cove ត្រូវតែបើក)។ រាល់កូដទាំងអស់ ជាពាក្យសាមញ្ញ និងអ្វីដែលត្រូវធ្វើ៖ [នៅពេលមានបញ្ហាកើតឡើង](troubleshooting.md)។

## ឧទាហរណ៍ដែលត្រៀមរួចជាស្រេចសម្រាប់ដំណើរការ

Cove ភ្ជាប់មកជាមួយស្គ្រីបឧទាហរណ៍ខ្លីៗសម្រាប់គ្រប់ផ្នែកនៃ SDK។ ជ្រើសរើស **File › Open Examples** នៅក្នុង Cove (ឬចុចឱ្យជាប់លើរូបតំណាង Cove ហើយជ្រើសរើស **Examples & Courses**) បើកថត `cove-sdk` បើកឯកសារមួយ ហើយចុច ▶។ [ឧទាហរណ៍](examples.md) រាយបញ្ជីពួកវាទាំងអស់ ជាមួយនឹងអ្វីដែលនីមួយៗធ្វើ និងសិទ្ធិដែលវាអាចស្នើសុំ។

- `hello_device.py`៖ ស្គ្រីបខាងលើនៅក្នុងឯកសារតែមួយ៖ ព័ត៌មានឧបករណ៍ ការប៉ះដែលអ្នកអាចមានអារម្មណ៍ ប្រយោគដែលនិយាយឮៗ។
- `dialogs.py`៖ ប្រអប់បញ្ចូលអក្សរ បញ្ជី កាលបរិច្ឆេទ ការជូនដំណឹង និងបដា។
- `notifications.py`៖ ការជូនដំណឹងដែលមានប៊ូតុងសម្រាប់ដំណើរការស្គ្រីបម្តងទៀតនៅពេលអ្នកចុចលើវា។
- `device_status.sh`៖ ដូចគ្នាពី bash ជាមួយ `cove call` និង `jq`។

ឧទាហរណ៍នីមួយៗដោះស្រាយមុខងារដែលឧបករណ៍មិនមាន (កម្មវិធីក្លែងធ្វើមិនមានកាមេរ៉ាទេ) ដោយបង្ហាញសារខ្លីមួយ ដូច្នេះអ្នកអាចដំណើរការពួកវាទាំងអស់បាន។

## ជំហានបន្ទាប់

- បង្កើត widget អេក្រង់ដើម៖ [Water widget](guides/water-widget.md)។
- ទទួលបានព្រឹត្តិការណ៍ថ្ងៃនេះរៀងរាល់ព្រឹក៖ [របៀបវារៈពេលព្រឹក](guides/morning-agenda.md)។
- ដំណើរការស្គ្រីបពី Shortcuts ឬ Siri៖ [Shortcuts](guides/shortcuts.md)។
- ទាក់ទងជាមួយម៉ូដែលនៅលើឧបករណ៍របស់ Apple ដោយប្រើកញ្ចប់ Python ផ្ទាល់របស់ Apple ដែលជាកូដដូចគ្នានឹងនៅលើ Mac៖ [កញ្ចប់ Python របស់ Apple (apple_fm_sdk)](apple-foundation-models.md)។
- អនុញ្ញាតឱ្យជំនួយការ AI សរសេរស្គ្រីបសម្រាប់អ្នក៖ ដំណើរការ **Cove SDK: Add Instructions for AI to This Project** ពី Command Palette ឬមើល [ប្រើប្រាស់ជាមួយជំនួយការ AI](ai-assistants.md)។
- បើកឯកសារទាំងនេះពី Cove៖ ដំណើរការ **Cove SDK: Open Documentation** ពី Command Palette ឬម៉ឺនុយ Help។ វានឹងបើកពួកវានៅលើគេហទំព័រជាភាសារបស់អ្នក ឬច្បាប់ចម្លងជាភាសាអង់គ្លេសដែលបញ្ចូលក្នុង Cove នៅពេលអ្នកគ្មានអ៊ីនធឺណិត។
- មើលរាល់វិធីសាស្ត្រទាំងអស់៖ [ឯកសារយោង](reference/index.md)។

# របៀបវារៈថ្ងៃនេះក្នុងការជូនដំណឹងពេលព្រឹក

ស្គ្រីបប្រហែល ២០ បន្ទាត់អានព្រឹត្តិការណ៍ថ្ងៃនេះពីកម្មវិធីប្រតិទិន រួចផ្ញើការជូនដំណឹងតែមួយ។ មុខងារស្វ័យប្រវត្តិកម្មក្នុង Shortcuts ដំណើរការវារាល់ព្រឹកដោយមិនបើក Cove។

## អ្វីដែលអ្នកនឹងបង្កើត

នៅម៉ោង 7:00 ការជូនដំណឹង «ព្រឹត្តិការណ៍ ៣ ថ្ងៃនេះ» លេចឡើង ដោយរាយព្រឹត្តិការណ៍មួយក្នុងមួយបន្ទាត់ («09:30 ប្រជុំក្រុមខ្លី», «13:00 ញ៉ាំបាយថ្ងៃត្រង់ជាមួយ Sam»)។ បើថ្ងៃណាគ្មានគម្រោង វាក៏ប្រាប់អ្នកដែរ។

## អ្វីដែលអ្នកត្រូវការ

- Cove លើ iPhone ឬ iPad និងថតរបស់ Cove ក្នុងកម្មវិធីឯកសារ (លើ iPhone របស់ខ្ញុំ › Cove)។
- សិទ្ធិចូលប្រតិទិន និងសិទ្ធិបង្ហាញការជូនដំណឹង។ Cove សុំសិទ្ធិទាំងពីរនៅលើកដំបូង ដូច្នេះសូមដំណើរការស្គ្រីបក្នុង Cove ម្តង មុនកំណត់ឱ្យវាដំណើរការស្វ័យប្រវត្តិ។
- កម្មវិធី Shortcuts សម្រាប់ដំណើរការស្គ្រីបរៀងរាល់ថ្ងៃ។

<a id="in-python"></a>

## ស្គ្រីបក្នុង Python

រក្សាទុកជា `Scripts/agenda.py` ក្នុងថត Cove។

```python
from datetime import date, datetime, timedelta

import cove

today = date.today()
events = cove.pim.calendar.get_events(
    start_date=today.isoformat(),
    end_date=(today + timedelta(days=1)).isoformat(),
)

lines = []
for event in events:
    if event["allDay"]:
        lines.append(f"All day  {event['title']}")
    else:
        start = datetime.fromisoformat(event["startDate"]).astimezone()
        lines.append(f"{start:%H:%M}  {event['title']}")

if lines:
    title = f"{len(lines)} event{'s' if len(lines) > 1 else ''} today"
    body = "\n".join(lines)
else:
    title, body = "Nothing planned today", "Enjoy the free day."

cove.notify(title=title, body=body, id="morning-agenda")
print(title)
print(body)
```

`get_events` បញ្ជូនព្រឹត្តិការណ៍ទាំងអស់រវាងកាលបរិច្ឆេទទាំងពីរ ដោយរៀបតាមម៉ោងពីមុនទៅក្រោយ។ ព្រឹត្តិការណ៍ដែលកើតឡើងដដែលៗបង្ហាញម្តងក្នុងថ្ងៃនីមួយៗដែលវាកើតឡើង។ កាលបរិច្ឆេទត្រឡប់មកជាអត្ថបទ ISO 8601 ហើយ `astimezone()` បម្លែងវាទៅជាម៉ោងក្នុងតំបន់របស់អ្នក។

`id` ធ្វើឱ្យការជូនដំណឹងថ្មីជំនួសការជូនដំណឹងកាលពីម្សិលមិញ ដូច្នេះមជ្ឈមណ្ឌលជូនដំណឹងទុកតែមួយ។

<a id="in-node"></a>

## ស្គ្រីបក្នុង Node

រក្សាទុកជា `Scripts/agenda.mjs`។

```js
import { pim, extension } from 'cove';

const today = new Date();
const day = (d) => d.toLocaleDateString('en-CA'); // YYYY-MM-DD, local time
const tomorrow = new Date(today.getTime() + 24 * 60 * 60 * 1000);

const events = await pim.calendar.getEvents({ startDate: day(today), endDate: day(tomorrow) });

const lines = events.map((e) => {
  if (e.allDay) return `All day  ${e.title}`;
  const time = new Date(e.startDate).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  return `${time}  ${e.title}`;
});

const title = lines.length ? `${lines.length} event${lines.length > 1 ? 's' : ''} today` : 'Nothing planned today';
const body = lines.length ? lines.join('\n') : 'Enjoy the free day.';

await extension.notification.send({ title, body, id: 'morning-agenda' });
console.log(title);
console.log(body);
```

## ដំណើរការម្តងក្នុង Cove

បើកឯកសារ ហើយចុច Run ឬវាយក្នុងស្ថានីយ៖

```sh
python3 Scripts/agenda.py
```

Cove សុំសិទ្ធិចូលប្រតិទិន រួចសុំសិទ្ធិបង្ហាញការជូនដំណឹង។ ចុចអនុញ្ញាតទាំងពីរលើក។ ការជូនដំណឹងលេចឡើងភ្លាម ទោះបី Cove កំពុងបើកក៏ដោយ។

អ្នកក៏អាចសាកមុខងារនីមួយៗពីស្ថានីយ៖

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

ពេលកម្មវិធីស្ថានីយអានប្រតិទិនរបស់អ្នកជាលើកដំបូង Cove សួរម្តងថាតើអនុញ្ញាតឱ្យកម្មវិធីស្ថានីយអានប្រតិទិនឬទេ។

## ដំណើរការរាល់ព្រឹក

1. បើកកម្មវិធី Shortcuts ហើយចុច Automation។
2. ចុចប៊ូតុងបូក ជ្រើស Time of Day កំណត់ម៉ោង 7:00 និង Daily ហើយជ្រើស Run Immediately។
3. បន្ថែមសកម្មភាព **Run Python Script** របស់ Cove។ កំណត់ Script ទៅ `Scripts/agenda.py`។
4. សម្រាប់កំណែ Node បន្ថែម **Run Shell Command** ជាមួយពាក្យបញ្ជា `node Scripts/agenda.mjs`។

សកម្មភាពនេះដំណើរការស្គ្រីបដោយមិនបើក Cove ហើយបញ្ជូនអត្ថបទដែលស្គ្រីបបង្ហាញមកវិញ។ ការហៅប្រតិទិន និងការជូនដំណឹងដំណើរការដោយគ្មានបង្អួច។ ប្រអប់សន្ទនាត្រូវការបង្អួច។ [គោលគំនិត](../concepts.md)

## បញ្ហាដែលអាចកើតឡើង

- `permission-denied`៖ សិទ្ធិប្រតិទិន ឬការជូនដំណឹងត្រូវបានបិទ។ បើកវិញនៅ ការកំណត់ › កម្មវិធី › Cove។
- `needs-foreground`៖ អ្នកមិនទាន់ឆ្លើយសំណើសុំសិទ្ធិ។ ដំណើរការស្គ្រីបម្តងក្នុង Cove។
- បើការជូនដំណឹងមិនលេចឡើង សូមពិនិត្យមុខងារ Focus និង ការកំណត់ › ការជូនដំណឹង › Cove។

ដើម្បីដោះស្រាយកំហុសដោយខ្លួនឯង៖

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## ជំហានបន្ទាប់

- ក្នុងថត `cove-sdk` នៃឧទាហរណ៍របស់ Cove មាន `calendar_today.mjs` (ព្រឹត្តិការណ៍ថ្ងៃនេះ) និង `notifications.py` (ការជូនដំណឹងមានប៊ូតុងសម្រាប់ដំណើរការស្គ្រីប) ដែលអាចប្រើបានភ្លាម។
- បន្ថែមការរំលឹកថ្ងៃនេះដោយប្រើ [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) និង `due_before`។
- បន្ថែមអាកាសធាតុដោយប្រើ [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (មើល [ទីតាំង និងអាកាសធាតុ](location-weather.md))។
- បើកំណត់ពេលជូនដំណឹងពី Cove ដោយប្រើ `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` វាបង្ហាញអត្ថបទដដែលរៀងរាល់ថ្ងៃ។ ស្វ័យប្រវត្តិកម្មខាងលើបង្កើតអត្ថបទថ្មីរៀងរាល់ថ្ងៃ។

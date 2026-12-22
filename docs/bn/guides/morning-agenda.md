# সকালের এক নোটিফিকেশনে সারাদিনের সূচি

প্রায় ২০ লাইনের একটি স্ক্রিপ্ট Calendar অ্যাপ থেকে আজকের ইভেন্ট পড়ে এক নোটিফিকেশনে পাঠায়। Shortcuts-এর অটোমেশন প্রতিদিন সকালে Cove না খুলেই স্ক্রিপ্টটি চালায়।

## যা বানাবেন

সকাল ৭টায় “আজ ৩টি ইভেন্ট” নোটিফিকেশন আসবে। প্রতিটি ইভেন্ট আলাদা লাইনে থাকবে, যেমন “০৯:৩০ স্ট্যান্ডআপ” বা “১৩:০০ স্যামের সঙ্গে দুপুরের খাবার”। কোনো পরিকল্পনা না থাকলে নোটিফিকেশনে সেটিও জানাবে।

## যা লাগবে

- iPhone বা iPad-এ Cove এবং Files অ্যাপে Cove-এর ফোল্ডার (On My iPhone › Cove)।
- ক্যালেন্ডার পড়া ও নোটিফিকেশন দেখানোর অনুমতি। দুটিই প্রথমবার চাওয়া হয়, তাই অটোমেশন তৈরির আগে Cove-এ স্ক্রিপ্টটি একবার চালান।
- প্রতিদিন স্ক্রিপ্ট চালানোর জন্য Shortcuts অ্যাপ।

<a id="in-python"></a>

## Python স্ক্রিপ্ট

Cove-এর ফোল্ডারে `Scripts/agenda.py` নামে সেভ করুন।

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

`get_events` দুই তারিখের মধ্যকার সব ইভেন্ট সময়ের ক্রমে ফেরত দেয়, সবচেয়ে আগেরটি প্রথমে। পুনরাবৃত্ত ইভেন্ট যেদিন ঘটে সেদিন একবার করে দেখা যায়। তারিখ ISO 8601 টেক্সট হিসেবে আসে। `astimezone()` সেটিকে স্থানীয় সময়ে বদলায়।

একই `id` দেওয়ায় নতুন নোটিফিকেশন গতকালেরটির জায়গা নেয়। ফলে Notification Center-এ একটিই থাকে।

<a id="in-node"></a>

## Node স্ক্রিপ্ট

`Scripts/agenda.mjs` নামে সেভ করুন।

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

## Cove-এ একবার চালান

ফাইল খুলে Run চাপুন বা টার্মিনালে লিখুন।

```sh
python3 Scripts/agenda.py
```

Cove প্রথমে ক্যালেন্ডার পড়ার অনুমতি চাইবে, তারপর নোটিফিকেশন দেখানোর অনুমতি চাইবে। দুবারই Allow চাপুন। Cove খোলা থাকলেও নোটিফিকেশন সঙ্গে সঙ্গে দেখা যাবে।

টার্মিনাল থেকে অংশগুলো আলাদাভাবেও চালিয়ে দেখতে পারেন।

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

কোনো টার্মিনাল প্রোগ্রাম প্রথমবার ক্যালেন্ডার পড়তে গেলে Cove জিজ্ঞেস করবে টার্মিনাল প্রোগ্রামগুলোকে সেই অনুমতি দেবেন কি না।

## প্রতিদিন সকালে চালান

1. Shortcuts অ্যাপ খুলে Automation-এ ট্যাপ করুন।
2. প্লাস বোতাম চাপুন, Time of Day বেছে নিয়ে সময় ৭:০০ ও Daily সেট করুন এবং Run Immediately বেছে নিন।
3. Cove-এর **Run Python Script** অ্যাকশন যোগ করুন। Script হিসেবে `Scripts/agenda.py` দিন।
4. Node সংস্করণের জন্য এর জায়গায় **Run Shell Command** যোগ করে `node Scripts/agenda.mjs` কমান্ডটি দিন।

অ্যাকশনটি Cove না খুলেই স্ক্রিপ্ট চালায় এবং স্ক্রিপ্ট যা দেখিয়েছে তা ফেরত দেয়। ক্যালেন্ডার ও নোটিফিকেশনের কল উইন্ডো ছাড়াই চলে। ডায়ালগ খুলতে Cove স্ক্রিনে খোলা থাকতে হয়। [মূল ধারণা](../concepts.md)।

## কী সমস্যা হতে পারে

- `permission-denied` এলে ক্যালেন্ডার পড়া বা নোটিফিকেশন দেখানোর অনুমতি বন্ধ আছে। Settings › Apps › Cove-এ চালু করুন।
- `needs-foreground` এলে অনুমতির প্রশ্নের উত্তর এখনো দেওয়া হয়নি। Cove-এ স্ক্রিপ্টটি একবার চালান।
- নোটিফিকেশন দেখা না গেলে Focus মোড ও Settings › Notifications › Cove দেখুন।

স্ক্রিপ্টেই ত্রুটি সামলাতে নিচের কোড ব্যবহার করুন।

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## এরপর যা করতে পারেন

- Cove-এর Examples-এর `cove-sdk` ফোল্ডারে সরাসরি চালানোর উদাহরণ আছে। `calendar_today.mjs` আজকের ইভেন্ট দেখায় এবং `notifications.py` বোতামসহ নোটিফিকেশন পাঠায়, যা থেকে স্ক্রিপ্ট চালানো যায়।
- আজকের রিমাইন্ডার যোগ করতে `due_before` ব্যবহার করুন। [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders)।
- আবহাওয়া যোগ করুন। [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) ও [লোকেশন ও আবহাওয়া](location-weather.md)।
- Cove থেকেই নোটিফিকেশনের সময় ঠিক করতে `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` ব্যবহার করুন। এতে একই লেখা প্রতিদিন আসে। ওপরের অটোমেশন প্রতিদিন নতুন লেখা তৈরি করে।

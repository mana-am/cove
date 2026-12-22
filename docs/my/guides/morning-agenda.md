# မနက်ခင်း အသိပေးချက်တစ်ခုထဲက တစ်နေ့တာအစီအစဉ်

စာကြောင်း ၂၀ လောက်ပါတဲ့ script က Calendar အက်ပ်ထဲက ဒီနေ့အစီအစဉ်တွေကို ဖတ်ပြီး အသိပေးချက်တစ်ခုနဲ့ ပို့ပေးပါတယ်။ Shortcuts အလိုအလျောက်လုပ်ဆောင်မှုက Cove မဖွင့်ဘဲ script ကို မနက်တိုင်း လုပ်ဆောင်ပေးပါတယ်။

## ဖန်တီးမယ့်အရာ

မနက် ၇ နာရီမှာ «ဒီနေ့ အစီအစဉ် ၃ ခု ရှိပါတယ်» ဆိုတဲ့ အသိပေးချက် ပေါ်လာပါတယ်။ «09:30 မနက်ခင်းအစည်းအဝေး»၊ «13:00 Sam နဲ့ နေ့လယ်စာ» စသဖြင့် အစီအစဉ်တစ်ခုကို တစ်ကြောင်းစီ ပြပေးပါတယ်။ အစီအစဉ်မရှိတဲ့နေ့မှာလည်း အသိပေးပါတယ်။

## လိုအပ်တာများ

- iPhone သို့မဟုတ် iPad မှာ Cove ရှိပြီး Files အက်ပ် (On My iPhone › Cove) ထဲမှာ Cove ဖိုင်တွဲ ရှိရပါမယ်။
- ပြက္ခဒိန်ဖတ်ခွင့်နဲ့ အသိပေးချက်ပြခွင့် လိုပါတယ်။ ပထမဆုံးအကြိမ်မှာ နှစ်ခုလုံးကို မေးမှာဖြစ်လို့ အလိုအလျောက် မလုပ်ခိုင်းခင် Cove ထဲမှာ script ကို တစ်ကြိမ် လုပ်ဆောင်ပါ။
- နေ့တိုင်း လုပ်ဆောင်ဖို့ Shortcuts အက်ပ် လိုပါတယ်။

<a id="in-python"></a>

## Python နဲ့ ရေးထားတဲ့ script

Cove ဖိုင်တွဲထဲမှာ `Scripts/agenda.py` အဖြစ် သိမ်းပါ။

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

`get_events` က ရက်စွဲနှစ်ခုကြားက အစီအစဉ်အားလုံးကို အစောဆုံးကနေ စီပြီး ပြန်ပေးပါတယ်။ ထပ်ကျော့ အစီအစဉ်တွေက ကျင်းပတဲ့ရက်တိုင်းမှာ တစ်ကြိမ်စီ ပေါ်ပါတယ်။ ရက်စွဲတွေကို ISO 8601 စာသားနဲ့ ပြန်ပေးပြီး `astimezone()` က သင့်ဒေသစံတော်ချိန်ကို ပြောင်းပေးပါတယ်။

`id` ကြောင့် အသိပေးချက်အသစ်က မနေ့က အသိပေးချက်ကို အစားထိုးလို့ Notification Center မှာ တစ်ခုပဲ ကျန်ပါတယ်။

<a id="in-node"></a>

## Node နဲ့ ရေးထားတဲ့ script

`Scripts/agenda.mjs` အဖြစ် သိမ်းပါ။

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

## Cove ထဲမှာ တစ်ကြိမ် စမ်းလုပ်ဆောင်ခြင်း

ဖိုင်ကို ဖွင့်ပြီး Run ကို နှိပ်ပါ သို့မဟုတ် terminal မှာ အောက်က command ကို ရိုက်ပါ။

```sh
python3 Scripts/agenda.py
```

Cove က ပြက္ခဒိန်ဖတ်ခွင့် အရင်မေးပြီး အသိပေးချက်ပြခွင့် ဆက်မေးပါတယ်။ နှစ်ကြိမ်လုံး Allow ကို နှိပ်ပါ။ Cove ဖွင့်ထားတုန်းမှာပါ အသိပေးချက် ချက်ချင်း ပေါ်လာပါတယ်။

အပိုင်းတစ်ခုချင်းစီကို terminal ကနေလည်း စမ်းနိုင်ပါတယ်။

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

terminal ပရိုဂရမ်က ပြက္ခဒိန်ကို ပထမဆုံး ဖတ်တဲ့အခါ terminal ပရိုဂရမ်တွေကို ဖတ်ခွင့်ပေးမလား Cove က တစ်ကြိမ် မေးပါတယ်။

## မနက်တိုင်း လုပ်ဆောင်စေခြင်း

1. Shortcuts အက်ပ်ကို ဖွင့်ပြီး Automation ကို နှိပ်ပါ။
2. အပေါင်းခလုတ်ကို နှိပ်ပြီး Time of Day ကို ရွေးပါ။ 7:00 နဲ့ Daily သတ်မှတ်ပြီး Run Immediately ကို ရွေးပါ။
3. Cove ရဲ့ **Run Python Script** action ကို ထည့်ပြီး Script မှာ `Scripts/agenda.py` သတ်မှတ်ပါ။
4. Node နမူနာအတွက် **Run Shell Command** ကို ထည့်ပြီး `node Scripts/agenda.mjs` command ကို သတ်မှတ်ပါ။

Action က Cove မဖွင့်ဘဲ script ကို လုပ်ဆောင်ပြီး ထွက်လာတဲ့စာကို ပြန်ပေးပါတယ်။ ပြက္ခဒိန်နဲ့ အသိပေးချက်တွေက ဝင်းဒိုးမပါဘဲ အလုပ်လုပ်ပါတယ်။ ဒိုင်ယာလော့ဂ် ပြဖို့ Cove ကို ဖွင့်ထားဖို့ လိုပါတယ်။ [အခြေခံသဘောတရားများ](../concepts.md) ကို ကြည့်ပါ။

## ဖြစ်နိုင်တဲ့ ပြဿနာများ

- `permission-denied`: ပြက္ခဒိန်သုံးခွင့် သို့မဟုတ် အသိပေးချက်ပြခွင့် ပိတ်ထားပါတယ်။ Settings › Apps › Cove မှာ ဖွင့်ပါ။
- `needs-foreground`: ခွင့်တောင်းတဲ့ မေးခွန်းကို မဖြေရသေးပါဘူး။ Cove မှာ script ကို တစ်ကြိမ် လုပ်ဆောင်ပါ။
- အသိပေးချက် မပေါ်ပါက Focus mode တွေနဲ့ Settings › Notifications › Cove ကို စစ်ပါ။

အမှားတွေကို ကိုယ်တိုင် ကိုင်တွယ်ဖို့ အောက်ကနမူနာကို သုံးပါ။

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## ဆက်လုပ်ကြည့်ရန်

- Cove ရဲ့ Examples ထဲက `cove-sdk` ဖိုင်တွဲမှာ အသင့်သုံး `calendar_today.mjs` (ဒီနေ့အစီအစဉ်တွေ) နဲ့ `notifications.py` (script လုပ်ဆောင်ပေးတဲ့ ခလုတ်ပါ အသိပေးချက်) ရှိပါတယ်။
- ဒီနေ့ သတိပေးမှတ်စုတွေကို [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) နဲ့ `due_before` သုံးပြီး ထည့်ပါ။
- ရာသီဥတုကို [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) နဲ့ ထည့်ပါ ([တည်နေရာနဲ့ ရာသီဥတု](location-weather.md) ကို ကြည့်ပါ)။
- Cove ကနေ အချိန်သတ်မှတ်ပြီး ပို့နိုင်ပါတယ်။ `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` က တူညီတဲ့စာကို နေ့တိုင်း ပို့ပေးပါတယ်။ အထက်က အလိုအလျောက်လုပ်ဆောင်မှုကတော့ နေ့တိုင်း စာအသစ် ဖန်တီးပေးပါတယ်။

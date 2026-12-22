# एकै बिहानको सूचनामा आजको तालिका

करिब २० हरफको स्क्रिप्टले Calendar एपबाट आजका कार्यक्रम पढेर एउटै सूचनामा पठाउँछ। Shortcuts को अटोमेसनले हरेक बिहान Cove नखोली यसलाई चलाउँछ।

## के बनाउने

बिहान ७ बजे «आज ३ कार्यक्रम» भन्ने सूचना देखिन्छ। हरेक कार्यक्रम छुट्टै हरफमा हुन्छ, जस्तै «०९:३० टोलीको छोटो बैठक» वा «१३:०० स्यामसँग खाना»। कुनै कार्यक्रम नभएको दिन सूचनाले त्यही बताउँछ।

## के चाहिन्छ

- iPhone वा iPad मा Cove र Files एपमा Cove को फोल्डर (On My iPhone › Cove)।
- पात्रो पढ्ने र सूचना देखाउने अनुमति। दुवै अनुमति पहिलोपटक मागिन्छन्। अटोमेसन बनाउनुअघि Cove मा स्क्रिप्ट एकपटक चलाउनुहोस्।
- हरेक दिन स्क्रिप्ट चलाउन Shortcuts एप।

<a id="in-python"></a>

## Python को स्क्रिप्ट

Cove को फोल्डरमा `Scripts/agenda.py` नाममा सेभ गर्नुहोस्।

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

`get_events` ले दुई मितिबीचका सबै कार्यक्रम समयअनुसार फर्काउँछ। दोहोरिने कार्यक्रम आफू पर्ने हरेक दिन एकपटक देखिन्छ। मिति र समय ISO 8601 पाठमा आउँछन्। `astimezone()` ले तिनलाई तपाईंको स्थानीय समयमा बदल्छ।

एउटै `id` दिएकाले नयाँ सूचनाले हिजोको सूचना हटाएर त्यसको ठाउँ लिन्छ। Notification Center मा एउटा मात्र रहन्छ।

<a id="in-node"></a>

## Node को स्क्रिप्ट

`Scripts/agenda.mjs` नाममा सेभ गर्नुहोस्।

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

## Cove मा एकपटक चलाउनुहोस्

फाइल खोलेर Run ट्याप गर्नुहोस् वा टर्मिनलमा यो टाइप गर्नुहोस्।

```sh
python3 Scripts/agenda.py
```

Cove ले पहिले पात्रोको पहुँच, अनि सूचना देखाउने अनुमति माग्छ। दुवैपटक Allow ट्याप गर्नुहोस्। Cove खुला हुँदा पनि सूचना तुरुन्तै देखिन्छ।

टर्मिनलबाट यी काम छुट्टाछुट्टै पनि जाँच्न सक्नुहुन्छ।

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

टर्मिनलको प्रोग्रामले पहिलोपटक पात्रो पढ्दा Cove ले टर्मिनलका प्रोग्रामलाई त्यसो गर्न दिने कि भनेर एकपटक सोध्छ।

## हरेक बिहान चलाउनुहोस्

1. Shortcuts एप खोलेर Automation ट्याप गर्नुहोस्।
2. प्लस बटन ट्याप गरेर Time of Day छान्नुहोस्। समय 7:00 र आवृत्ति Daily राख्नुहोस् अनि Run Immediately छान्नुहोस्।
3. Cove को **Run Python Script** एक्शन थप्नुहोस्। Script मा `Scripts/agenda.py` राख्नुहोस्।
4. Node संस्करणका लागि **Run Shell Command** एक्शन थपेर `node Scripts/agenda.mjs` कमान्ड दिनुहोस्।

एक्शनले Cove नखोली स्क्रिप्ट चलाउँछ र त्यसले छापेको पाठ फर्काउँछ। पात्रो र सूचनाका कललाई विन्डो चाहिँदैन, त्यसैले यहाँ चल्छन्। स्क्रिनमा देखिने डायलगका लागि Cove खुला हुनुपर्छ। [आधारभूत कुरा](../concepts.md) हेर्नुहोस्।

## समस्या पर्दा

- `permission-denied` आए पात्रोको पहुँच वा सूचना बन्द छ। Settings › Apps › Cove मा खोल्नुहोस्।
- `needs-foreground` आए अनुमतिको प्रश्नको जवाफ दिन बाँकी छ। स्क्रिप्ट Cove मा एकपटक चलाउनुहोस्।
- सूचना देखिएन भने Focus मोड र Settings › Notifications › Cove जाँच्नुहोस्।

स्क्रिप्टमै त्रुटि सम्हाल्न तलको उदाहरण हेर्नुहोस्।

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## अब के गर्ने

- Cove को Examples भित्र `cove-sdk` फोल्डरमा चलाउन तयार उदाहरण छन्। `calendar_today.mjs` ले आजका कार्यक्रम दिन्छ र `notifications.py` ले स्क्रिप्ट चलाउने बटनसहित सूचना पठाउँछ।
- [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) र `due_before` बाट आजका रिमाइन्डर थप्नुहोस्।
- [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) बाट मौसम थप्नुहोस् ([स्थान र मौसम](location-weather.md) हेर्नुहोस्)।
- Cove बाटै सूचनाको समय तोक्न `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` प्रयोग गर्नुहोस्। यसले उही पाठ दोहोर्‍याउँछ। माथिको अटोमेसनले हरेक दिन नयाँ पाठ बनाउँछ।

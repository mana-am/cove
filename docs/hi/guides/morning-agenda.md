# सुबह की एक सूचना में आज का कार्यक्रम

लगभग 20 लाइनों की स्क्रिप्ट कैलेंडर ऐप से आज के इवेंट पढ़कर एक ही सूचना में भेजती है। शॉर्टकट का ऑटोमेशन इसे हर सुबह Cove खोले बिना चलाता है।

## आप क्या बनाएँगे

सुबह 7 बजे “आज 3 इवेंट हैं” जैसी सूचना दिखेगी। हर इवेंट एक अलग लाइन में होगा, जैसे “09:30 स्टैंडअप” या “13:00 सैम के साथ लंच”। जिस दिन कोई इवेंट तय नहीं होगा, सूचना यह भी बताएगी।

## क्या चाहिए

- iPhone या iPad पर Cove और फ़ाइल्ज़ ऐप में उसका फ़ोल्डर (मेरे iPhone पर › Cove)।
- कैलेंडर पढ़ने और सूचनाएँ दिखाने की अनुमति। दोनों पहली बार माँगी जाती हैं, इसलिए ऑटोमेशन बनाने से पहले स्क्रिप्ट एक बार Cove में चलाएँ।
- रोज़ स्क्रिप्ट चलाने के लिए शॉर्टकट ऐप।

<a id="in-python"></a>

## Python में स्क्रिप्ट

इसे Cove के फ़ोल्डर में `Scripts/agenda.py` के नाम से सेव करें।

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

`get_events` दोनों तारीख़ों के बीच के सभी इवेंट समय के क्रम में लौटाता है। दोहराए जाने वाले इवेंट जिस दिन होते हैं, उस दिन एक बार दिखते हैं। तारीख़ें ISO 8601 टेक्स्ट में मिलती हैं। `astimezone()` उन्हें स्थानीय समय में बदलता है।

`id` की वजह से नई सूचना कल की सूचना की जगह लेती है, इसलिए सूचना केंद्र में एक ही सूचना रहती है।

<a id="in-node"></a>

## Node में स्क्रिप्ट

इसे `Scripts/agenda.mjs` के नाम से सेव करें।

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

## Cove में एक बार चलाएँ

फ़ाइल खोलकर Run पर टैप करें या टर्मिनल में यह कमांड टाइप करें।

```sh
python3 Scripts/agenda.py
```

Cove पहले कैलेंडर पढ़ने और फिर सूचनाएँ दिखाने की अनुमति माँगता है। दोनों बार अनुमति दें पर टैप करें। सूचना तुरंत दिखती है, भले ही Cove खुला हो।

टर्मिनल से दोनों हिस्से अलग-अलग भी आज़मा सकते हैं।

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

जब कोई टर्मिनल प्रोग्राम पहली बार आपका कैलेंडर पढ़ता है, तो Cove एक बार पूछता है कि क्या टर्मिनल प्रोग्राम ऐसा कर सकते हैं।

## हर सुबह चलाएँ

1. शॉर्टकट ऐप खोलें और ऑटोमेशन पर टैप करें।
2. प्लस बटन पर टैप करें, दिन का समय चुनें, 7:00 और दैनिक सेट करें, फिर तुरंत चलाएँ चुनें।
3. Cove का **Python स्क्रिप्ट चलाएँ** ऐक्शन जोड़ें। स्क्रिप्ट में `Scripts/agenda.py` सेट करें।
4. Node वाले संस्करण के लिए **शेल कमांड चलाएँ** ऐक्शन जोड़ें और उसमें `node Scripts/agenda.mjs` कमांड दें।

ऐक्शन Cove खोले बिना स्क्रिप्ट चलाता है और उसका प्रिंट किया गया टेक्स्ट लौटाता है। कैलेंडर और सूचना वाली कॉल यहाँ काम करती हैं क्योंकि उन्हें विंडो की ज़रूरत नहीं है। डायलॉग के लिए Cove स्क्रीन पर खुला होना चाहिए। [बुनियादी बातें](../concepts.md) देखें।

## कोई दिक्कत आए तो

- `permission-denied` का मतलब है कि कैलेंडर की अनुमति या सूचनाएँ बंद हैं। उन्हें सेटिंग्ज़ › ऐप्स › Cove में चालू करें।
- `needs-foreground` का मतलब है कि अनुमति के सवाल का अब तक जवाब नहीं दिया गया है। स्क्रिप्ट एक बार Cove में चलाएँ।
- सूचना न दिखे तो फ़ोकस मोड और सेटिंग्ज़ › सूचनाएँ › Cove देखें।

स्क्रिप्ट में त्रुटि सँभालने का एक तरीका देखें।

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## आगे क्या करें

- Cove के उदाहरणों के `cove-sdk` फ़ोल्डर में `calendar_today.mjs` (आज के इवेंट) और `notifications.py` (स्क्रिप्ट चलाने वाली बटनयुक्त सूचना) चलाने के लिए तैयार हैं।
- [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) और `due_before` से आज के रिमाइंडर जोड़ें।
- [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) से मौसम जोड़ें। [लोकेशन और मौसम](location-weather.md) देखें।
- Cove से ही सूचना शेड्यूल करने के लिए `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` इस्तेमाल करें। इससे वही टेक्स्ट रोज़ दिखता है। ऊपर का ऑटोमेशन हर दिन नया टेक्स्ट बनाता है।

# सकाळच्या एका सूचनेत तुमच्या दिवसाचा आढावा

सुमारे २० ओळींची स्क्रिप्ट कॅलेंडर अ‍ॅपमधून आजचे कार्यक्रम वाचते आणि ते एका सूचनेत पाठवते. शॉर्टकट्समधील ऑटोमेशन ती दर सकाळी Cove न उघडता चालवते.

## तुम्ही काय तयार कराल

सकाळी ७:०० वाजता «आज ३ कार्यक्रम» अशी सूचना दिसते. प्रत्येक कार्यक्रमासाठी एक ओळ असते («०९:३० टीमची बैठक», «१३:०० सॅमसोबत जेवण»). काही ठरलेलं नसेल, तर सूचनेत तसं दिसेल.

## काय लागेल

- iPhone किंवा iPad वर Cove आणि फाइल्स अ‍ॅपमध्ये Cove चे फोल्डर (माझ्या iPhone वर › Cove).
- तुमच्या कॅलेंडरचा अ‍ॅक्सेस आणि सूचना दाखवण्याची परवानगी. दोन्ही परवानग्या पहिल्यांदाच विचारल्या जातात. ऑटोमेशन सेट करण्यापूर्वी स्क्रिप्ट Cove मध्ये एकदा चालवा.
- रोज स्क्रिप्ट चालवण्यासाठी शॉर्टकट्स अ‍ॅप.

<a id="in-python"></a>

## Python मधील स्क्रिप्ट

Cove च्या फोल्डरमध्ये `Scripts/agenda.py` या नावाने सेव्ह करा.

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

`get_events` दोन तारखांमधले सर्व कार्यक्रम वेळेच्या क्रमाने देते. पुनरावृत्ती होणारा कार्यक्रम ज्या दिवशी असतो, त्या दिवशी एकदा दिसतो. तारखा ISO 8601 मजकूर म्हणून मिळतात. `astimezone()` त्यांना तुमच्या स्थानिक वेळेत रूपांतरित करते.

`id` मुळे आजची सूचना कालच्या सूचनेची जागा घेते, त्यामुळे सूचना केंद्रात एकच सूचना राहते.

<a id="in-node"></a>

## Node मधील स्क्रिप्ट

`Scripts/agenda.mjs` या नावाने सेव्ह करा.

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

## Cove मध्ये एकदा चालवा

फाइल उघडून Run वर टॅप करा किंवा टर्मिनलमध्ये पुढील कमांड टाइप करा.

```sh
python3 Scripts/agenda.py
```

Cove आधी कॅलेंडरचा अ‍ॅक्सेस आणि मग सूचना दाखवण्याची परवानगी मागते. दोन्ही वेळा परवानगी द्या. Cove उघडं असतानाही सूचना लगेच दिसते.

टर्मिनलमधून प्रत्येक भाग स्वतंत्रपणेही वापरून पाहता येतो.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

टर्मिनलमधील एखादा प्रोग्राम पहिल्यांदा तुमचं कॅलेंडर वाचतो तेव्हा Cove टर्मिनल प्रोग्रामना तसा अ‍ॅक्सेस द्यायचा का, हे एकदा विचारते.

## दर सकाळी चालवा

1. शॉर्टकट्स अ‍ॅप उघडा आणि Automation वर टॅप करा.
2. अधिक चिन्हावर टॅप करा, Time of Day निवडा, वेळ ७:०० आणि वारंवारता Daily ठेवा, मग Run Immediately निवडा.
3. Cove मधील **Run Python Script** कृती जोडा. Script म्हणून `Scripts/agenda.py` सेट करा.
4. Node आवृत्तीसाठी **Run Shell Command** कृती जोडा आणि `node Scripts/agenda.mjs` ही कमांड द्या.

ही कृती Cove न उघडता स्क्रिप्ट चालवते आणि स्क्रिप्टने प्रिंट केलेला मजकूर परत देते. कॅलेंडर आणि सूचनांच्या कॉलना विंडो लागत नसल्यामुळे ते इथे चालतात. डायलॉगसाठी विंडो आवश्यक असते. [संकल्पना](../concepts.md) पाहा.

## कोणत्या अडचणी येऊ शकतात

- `permission-denied` — कॅलेंडरचा अ‍ॅक्सेस किंवा सूचना बंद आहेत. सेटिंग्ज › अ‍ॅप्स › Cove मध्ये त्या सुरू करा.
- `needs-foreground` — परवानगीच्या प्रश्नाचं उत्तर अजून दिलेलं नाही. स्क्रिप्ट Cove मध्ये एकदा चालवा.
- सूचना दिसत नसेल तर फोकस मोड आणि सेटिंग्ज › सूचना › Cove तपासा.

स्क्रिप्टमध्येच त्रुटी हाताळण्यासाठी पुढील कोड वापरा.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## पुढील पावले

- Cove मधील उदाहरणांच्या `cove-sdk` फोल्डरमध्ये चालवण्यासाठी तयार असलेल्या स्क्रिप्ट आहेत. `calendar_today.mjs` आजचे कार्यक्रम दाखवते आणि `notifications.py` स्क्रिप्ट चालवणारी बटणं असलेली सूचना दाखवते.
- [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) आणि `due_before` वापरून आजची स्मरणपत्रं जोडा.
- [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) वापरून हवामान जोडा ([स्थान आणि हवामान](location-weather.md) पाहा).
- Cove मधूनही सूचना नियोजित करता येते. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` दररोज तोच मजकूर दाखवते. वरचं ऑटोमेशन दररोज नवा मजकूर तयार करते.

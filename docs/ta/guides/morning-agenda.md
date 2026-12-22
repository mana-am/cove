# ஒரே காலை அறிவிப்பில் உங்கள் நாள்

சுமார் 20 வரிகள் கொண்ட ஸ்கிரிப்ட், காலெண்டர் செயலியில் இன்றைய நிகழ்வுகளைப் படித்து ஒரே அறிவிப்பாக அனுப்பும். Cove-ஐத் திறக்காமலே Shortcuts தானியக்கம் அதைத் தினமும் காலையில் இயக்கும்.

## என்ன உருவாக்குவீர்கள்?

காலை 7:00 மணிக்கு “இன்று 3 நிகழ்வுகள்” என்ற அறிவிப்பு தோன்றும். “09:30 குழுக் கூட்டம்”, “13:00 சாமுடன் மதிய உணவு” என ஒவ்வொரு நிகழ்வும் தனித்தனி வரியில் இருக்கும். திட்டம் எதுவும் இல்லாத நாட்களில் அதையும் சொல்லும்.

## என்ன தேவை?

- iPhone அல்லது iPad-இல் Cove. கோப்புகள் செயலியில் Cove கோப்புறை இருக்க வேண்டும் (எனது iPhone-இல் › Cove).
- காலெண்டரை அணுகவும் அறிவிப்புகளைக் காட்டவும் அனுமதி. இரண்டையும் முதல்முறை கேட்கும். தானியக்கத்தை அமைப்பதற்கு முன் Cove-இல் ஸ்கிரிப்டை ஒருமுறை இயக்குங்கள்.
- தினமும் இயக்க Shortcuts செயலி.

<a id="in-python"></a>

## Python ஸ்கிரிப்ட்

Cove கோப்புறையில் `Scripts/agenda.py` என்ற பெயரில் சேமியுங்கள்.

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

`get_events` இரண்டு தேதிகளுக்கு இடைப்பட்ட எல்லா நிகழ்வுகளையும் நேர வரிசையில் தரும். மீண்டும் நிகழ்பவை அவை நடக்கும் ஒவ்வொரு நாளிலும் ஒருமுறை தோன்றும். தேதிகள் ISO 8601 உரையாகக் கிடைக்கும். `astimezone()` அவற்றை உங்கள் உள்ளூர் நேரத்துக்கு மாற்றும்.

`id` காரணமாக நேற்றைய அறிவிப்பைப் புதியது மாற்றிவிடும். அறிவிப்பு மையத்தில் ஒன்று மட்டுமே இருக்கும்.

<a id="in-node"></a>

## Node ஸ்கிரிப்ட்

`Scripts/agenda.mjs` என்ற பெயரில் சேமியுங்கள்.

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

## Cove-இல் ஒருமுறை இயக்குங்கள்

கோப்பைத் திறந்து Run என்பதைத் தட்டுங்கள் அல்லது டெர்மினலில் இதைத் தட்டச்சுசெய்யுங்கள்.

```sh
python3 Scripts/agenda.py
```

Cove முதலில் காலெண்டர் அணுகலுக்கும், பிறகு அறிவிப்புகளைக் காட்டவும் அனுமதி கேட்கும். இரு முறையும் அனுமதி என்பதைத் தட்டுங்கள். Cove திறந்திருந்தாலும் அறிவிப்பு உடனே தோன்றும்.

ஒவ்வொரு பகுதியையும் டெர்மினலில் தனியாக முயலலாம்.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

டெர்மினல் நிரல் உங்கள் காலெண்டரை முதன்முறையாகப் படிக்கும்போது, டெர்மினல் நிரல்களுக்கு அனுமதி தரலாமா என Cove ஒருமுறை கேட்கும்.

## தினமும் காலையில் இயக்குங்கள்

1. Shortcuts செயலியைத் திறந்து தானியக்கம் என்பதைத் தட்டுங்கள்.
2. கூட்டல் பொத்தானைத் தட்டி, நாளின் நேரத்தைத் தேர்ந்தெடுங்கள். 7:00 மணியையும் தினசரி என்பதையும் அமைத்து, உடனே இயக்கு என்பதைத் தேர்ந்தெடுங்கள்.
3. Cove-இன் **Run Python Script** செயலைச் சேருங்கள். Script மதிப்பை `Scripts/agenda.py` என அமைக்கவும்.
4. Node பதிப்புக்கு **Run Shell Command** செயலைச் சேர்த்து `node Scripts/agenda.mjs` கட்டளையைக் கொடுங்கள்.

இந்தச் செயல் Cove-ஐத் திறக்காமலே ஸ்கிரிப்டை இயக்கி, அது அச்சிட்டதைத் தரும். காலெண்டர், அறிவிப்பு அழைப்புகளுக்குச் சாளரம் தேவையில்லை. உரையாடல் பெட்டிகளுக்குச் சாளரம் தேவை. [அடிப்படைகளைப்](../concepts.md) பாருங்கள்.

## என்ன சிக்கல் வரலாம்?

- `permission-denied`: காலெண்டர் அணுகலோ அறிவிப்புகளோ முடக்கப்பட்டுள்ளன. அமைப்புகள் › செயலிகள் › Cove வழியாக இயக்குங்கள்.
- `needs-foreground`: அனுமதிக் கேள்விக்கு இன்னும் பதிலளிக்கவில்லை. Cove-இல் ஸ்கிரிப்டை ஒருமுறை இயக்குங்கள்.
- அறிவிப்பு தோன்றாவிட்டால் Focus முறைகளையும் அமைப்புகள் › அறிவிப்புகள் › Cove பகுதியையும் சரிபாருங்கள்.

ஸ்கிரிப்டிலேயே பிழைகளைக் கையாளலாம்.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## அடுத்த படிகள்

- Cove எடுத்துக்காட்டுகளின் `cove-sdk` கோப்புறையில் `calendar_today.mjs` (இன்றைய நிகழ்வுகள்), `notifications.py` (ஸ்கிரிப்டை இயக்கும் பொத்தான்கள் கொண்ட அறிவிப்பு) ஆகியவற்றை இயக்கிப் பாருங்கள்.
- [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders), `due_before` மூலம் இன்றைய நினைவூட்டல்களைச் சேருங்கள்.
- [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) மூலம் வானிலையைச் சேருங்கள். [இருப்பிடமும் வானிலையும்](location-weather.md) வழிகாட்டியைப் பாருங்கள்.
- Cove-இலிருந்தே அறிவிப்பைத் திட்டமிட `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` பயன்படுத்தலாம். அது தினமும் ஒரே உரையை அனுப்பும். மேலுள்ள தானியக்கம் ஒவ்வொரு நாளும் புதிய உரையை உருவாக்கும்.

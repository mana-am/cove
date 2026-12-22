# ഇന്നത്തെ പരിപാടികൾ ഒറ്റ പ്രഭാത അറിയിപ്പിൽ

ഏകദേശം 20 വരിയുള്ള സ്ക്രിപ്റ്റ് Calendar ആപ്പിൽനിന്ന് ഇന്നത്തെ പരിപാടികൾ വായിച്ച് ഒറ്റ അറിയിപ്പായി അയക്കും. Shortcuts ഓട്ടോമേഷൻ എല്ലാ രാവിലെയും Cove തുറക്കാതെ സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കും.

## നിങ്ങൾ തയ്യാറാക്കുന്നത്

രാവിലെ 7 മണിക്ക് “ഇന്ന് 3 പരിപാടികൾ” എന്ന അറിയിപ്പ് ലഭിക്കും. ഓരോ പരിപാടിയും ഓരോ വരിയിലായിരിക്കും. ഉദാഹരണത്തിന് “09:30 ടീം യോഗം”, “13:00 സാമിനൊപ്പം ഉച്ചഭക്ഷണം”. പരിപാടികളൊന്നുമില്ലാത്ത ദിവസവും അത് അറിയിക്കും.

## വേണ്ടത്

- iPhone അല്ലെങ്കിൽ iPad-ൽ Cove. Files ആപ്പിൽ Cove-ന്റെ ഫോൾഡർ ഉണ്ടായിരിക്കണം (On My iPhone › Cove).
- കലണ്ടറുകൾ വായിക്കാനും അറിയിപ്പുകൾ കാണിക്കാനുമുള്ള അനുമതി. ആദ്യ തവണ രണ്ടും ചോദിക്കും. ഓട്ടോമേഷൻ സജ്ജമാക്കുന്നതിനു മുമ്പ് സ്ക്രിപ്റ്റ് Cove-ൽ ഒരിക്കൽ പ്രവർത്തിപ്പിക്കുക.
- എല്ലാ ദിവസവും സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കാൻ Shortcuts ആപ്പ്.

<a id="in-python"></a>

## Python സ്ക്രിപ്റ്റ്

Cove ഫോൾഡറിൽ `Scripts/agenda.py` എന്ന പേരിൽ സേവ് ചെയ്യുക.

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

`get_events` രണ്ടു തീയതികൾക്കിടയിലെ എല്ലാ പരിപാടികളും സമയക്രമത്തിൽ നൽകും. ആവർത്തിക്കുന്ന പരിപാടികൾ അവ നടക്കുന്ന ഓരോ ദിവസവും ഒരിക്കൽ കാണും. തീയതികൾ ISO 8601 ടെക്സ്റ്റായി ലഭിക്കും. `astimezone()` അവയെ നിങ്ങളുടെ പ്രാദേശിക സമയത്തിലേക്ക് മാറ്റും.

`id` ഒരേ ആയതിനാൽ പുതിയ അറിയിപ്പ് ഇന്നലത്തേതിനു പകരം വരും. അറിയിപ്പ് കേന്ദ്രത്തിൽ ഒരെണ്ണം മാത്രമേ ഉണ്ടാകൂ.

<a id="in-node"></a>

## Node സ്ക്രിപ്റ്റ്

`Scripts/agenda.mjs` എന്ന പേരിൽ സേവ് ചെയ്യുക.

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

## Cove-ൽ ഒരിക്കൽ പ്രവർത്തിപ്പിക്കുക

ഫയൽ തുറന്ന് Run ടാപ്പ് ചെയ്യുക. ടെർമിനലിൽ ഇങ്ങനെയും പ്രവർത്തിപ്പിക്കാം.

```sh
python3 Scripts/agenda.py
```

ആദ്യം കലണ്ടറുകൾ ഉപയോഗിക്കാനും പിന്നീട് അറിയിപ്പുകൾ കാണിക്കാനും Cove അനുമതി ചോദിക്കും. രണ്ടു തവണയും Allow ടാപ്പ് ചെയ്യുക. Cove തുറന്നിരിക്കുമ്പോഴും അറിയിപ്പ് ഉടൻ കാണും.

ഓരോ ഭാഗവും ടെർമിനലിൽനിന്ന് പരീക്ഷിക്കാം.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

ഒരു ടെർമിനൽ പ്രോഗ്രാം ആദ്യമായി കലണ്ടർ വായിക്കുമ്പോൾ ടെർമിനൽ പ്രോഗ്രാമുകൾക്ക് അതിനുള്ള അനുമതി നൽകണോ എന്ന് Cove ഒരിക്കൽ ചോദിക്കും.

## എല്ലാ രാവിലെയും പ്രവർത്തിപ്പിക്കുക

1. Shortcuts ആപ്പ് തുറന്ന് Automation ടാപ്പ് ചെയ്യുക.
2. പ്ലസ് ബട്ടൺ ടാപ്പ് ചെയ്ത് Time of Day തിരഞ്ഞെടുക്കുക. സമയം 7:00, ആവൃത്തി Daily എന്നിങ്ങനെ സജ്ജമാക്കി Run Immediately തിരഞ്ഞെടുക്കുക.
3. Cove-ന്റെ **Run Python Script** ആക്ഷൻ ചേർക്കുക. Script ആയി `Scripts/agenda.py` നൽകുക.
4. Node പതിപ്പിന് **Run Shell Command** ആക്ഷൻ ചേർത്ത് `node Scripts/agenda.mjs` എന്ന കമാൻഡ് നൽകുക.

ആക്ഷൻ Cove തുറക്കാതെ സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കുകയും അത് പ്രിന്റ് ചെയ്തവ തിരികെ നൽകുകയും ചെയ്യും. കലണ്ടർ, അറിയിപ്പ് കോളുകൾക്ക് ജാലകം ആവശ്യമില്ലാത്തതിനാൽ അവ ഇവിടെ പ്രവർത്തിക്കും. ഡയലോഗ് തുറക്കാൻ ജാലകം വേണം. വിശദാംശങ്ങൾക്ക് [അടിസ്ഥാന ആശയങ്ങൾ](../concepts.md) കാണുക.

## പ്രശ്നങ്ങൾ വന്നാൽ

- `permission-denied` ലഭിച്ചാൽ കലണ്ടറോ അറിയിപ്പുകളോ ഉപയോഗിക്കാനുള്ള അനുമതി ഓഫാണ്. Settings › Apps › Cove എന്നിടത്ത് അത് ഓണാക്കുക.
- `needs-foreground` ലഭിച്ചാൽ അനുമതി ചോദിച്ചപ്പോൾ ഇതുവരെ മറുപടി നൽകിയിട്ടില്ല. Cove-ൽ ഒരിക്കൽ സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കുക.
- അറിയിപ്പ് കാണുന്നില്ലെങ്കിൽ Focus മോഡുകളും Settings › Notifications › Cove എന്നിടത്തെ ക്രമീകരണങ്ങളും പരിശോധിക്കുക.

പിശകുകൾ സ്ക്രിപ്റ്റിൽത്തന്നെ കൈകാര്യം ചെയ്യാം.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## അടുത്തതായി

- Cove-ലെ Examples വിഭാഗത്തിലെ `cove-sdk` ഫോൾഡറിൽ നേരിട്ട് പ്രവർത്തിപ്പിക്കാവുന്ന `calendar_today.mjs` (ഇന്നത്തെ പരിപാടികൾ), `notifications.py` (സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കുന്ന ബട്ടണുകളുള്ള അറിയിപ്പ്) എന്നിവയുണ്ട്.
- ഇന്നത്തെ ഓർമ്മപ്പെടുത്തലുകൾ ചേർക്കാൻ [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders), `due_before` എന്നിവ ഉപയോഗിക്കുക.
- കാലാവസ്ഥ ചേർക്കാൻ [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) ഉപയോഗിക്കുക. [സ്ഥലവും കാലാവസ്ഥയും](location-weather.md) കാണുക.
- Cove-ൽനിന്നുതന്നെ അറിയിപ്പ് ഷെഡ്യൂൾ ചെയ്യാനും കഴിയും. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` ഒരേ സന്ദേശം ആവർത്തിക്കും. മുകളിലെ ഓട്ടോമേഷൻ ഓരോ ദിവസത്തേക്കും പുതിയ സന്ദേശം ഉണ്ടാക്കും.

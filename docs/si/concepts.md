# සංකල්ප

Cove SDK ක්‍රියා කරන ආකාරය මෙම පිටුවෙන් පැහැදිලි කෙරේ: ඇමතුමක් ගමන් කරන ආකාරය, වැරදිය හැකි දේ, අවශ්‍ය අවසර මොනවාද, පසුබිමේ ක්‍රියා කරන දේ සහ ගොනු යන ස්ථාන. මෙය එක් වරක් කියවන්න; මාර්ගෝපදේශ සහ යොමු ලේඛන මේ මත ගොඩනැගේ.

## ඇමතුමක් ක්‍රියා කරන ආකාරය

සෑම ක්‍රමයකටම `pim.calendar.getEvents` වැනි එක් සම්පූර්ණ නමක් ඇත. Cove මෙම ක්‍රමවල එක් වගුවක් තබා ගනී. Python, Node සහ terminal යන සියල්ලම එකම වගුවට ප්‍රවේශ වන බැවින්, එකම ක්‍රමය සෑම තැනකම එකම ආකාරයෙන් හැසිරේ.

- **Python** (Cove Python: Cove හි terminal තුළ `python3`, Run බොත්තම, notebooks, Shortcuts ක්‍රියා): `import cove`. ඇමතුමක් අවසන් වන තෙක් රැඳී සිට ප්‍රතිඵලය ලබා දෙයි. නම් සඳහා යටි ඉරි (`cove.pim.calendar.get_events`) භාවිතා වන අතර සෑම පරාමිතියක්ම නම් කර ඇත (`start_date="2026-12-15"`). ඇමතුමක් රැඳී සිටින අතරතුර, අනෙකුත් Python threads දිගටම ධාවනය වේ.
- **Node** (Cove Node: Cove හි terminal සහ Run බොත්තම තුළ `node`): `import { pim } from 'cove'` හෝ `const { pim } = require('cove')`. ඇමතුමක් Promise එකක් ලබා දෙයි. නම් camelCase භාවිතා කරන අතර පරාමිතීන් එක් object එකකි (`{ startDate: '2026-12-15' }`).
- **Terminal**: `cove call <method> '<json>'` මගින් ප්‍රතිඵලය `jq` සඳහා සූදානම් JSON ලෙස මුද්‍රණය කරයි; ප්‍රතිඵලය null වූ විට (Cancel කිරීමක්, කිසිවක් හමු නොවූ විට) එය කිසිවක් මුද්‍රණය නොකරයි, එබැවින් `[ -z "$answer" ]` මගින් ඔබට එය දැනගත හැක. එය ඕනෑම භාෂාවකින් සහ ඕනෑම Linux වැඩසටහනකින් ක්‍රියා කරයි. ඇමතුම ක්‍රියා කළ විට 0, අසාර්ථක වූ විට 1, ක්‍රමයේ නම හෝ පරාමිතීන් වැරදි වූ විට 2, සහ Ctrl+C වලින් පසු 130 සමඟින් එය පිටවේ. කෙටි විධාන දෙකක්: `cove notify "Title" "Text"` සහ `cove methods`.

පරාමිතීන් සහ ප්‍රතිඵල JSON වේ, එනම් දත්ත පෙළ ලෙස ලිවීමේ සරල ක්‍රමයකි: පෙළ, සංඛ්‍යා, true සහ false, ලැයිස්තු සහ objects. දිනයන් යනු `2026-12-15` හෝ `2026-12-15T09:30` (කලාපයක් නොමැති දේශීය වේලාව) වැනි ISO 8601 පෙළ වේ.

බහුලව භාවිතා වන ක්‍රමවලට Python සහ Node හි කෙටි නම් ඇත: `cove.notify`, `cove.speak`, `cove.copy` සහ `cove.paste`.

`cove` මොඩියුලය Cove සමඟ පැමිණෙන අතර සෑම විටම යෙදුමට ගැලපේ. `cove` නමින් පැකේජයක් `pip install` හෝ `npm install` නොකරන්න; කෙසේ වෙතත් Cove හි මොඩියුලය මුලින්ම හමු වේ. ඔබේ Cove මොඩියුලයේ ඔබට අවශ්‍ය ක්‍රමයකට වඩා අලුත් නම්, එය නමින් අමතන්න: Python හි `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})`, Node හි `call('pim.calendar.getEvents', { startDate: '2026-12-15' })`.

මෙම මොඩියුලය ක්‍රියා කරන්නේ iPhone සහ iPad හි Cove ඇතුළත පමණි (`python3`, `python3-linux` සහ Cove `node`). පරිගණකයක, හෝ Linux `node-linux` හි, එය `needs-app` දෝෂය මතු කරයි. අනෙකුත් Linux වැඩසටහන් වලට `cove call` භාවිතා කළ හැක.

<a id="errors"></a>

## දෝෂ

ක්‍රියා නොකරන ඇමතුමක් Python හි `cove.CoveError` සහ Node හි `CoveError` මතු කරයි. terminal හි, `cove call` මගින් `cove: <code>: <message>` මුද්‍රණය කරයි. දෝෂයට `code`, පණිවිඩයක් සහ පසුව නැවත උත්සාහ කිරීම ක්‍රියාත්මක විය හැකිද යන්න පවසන `retryable` ඇත.

| කේතය | සිදු වූ දේ | නැවත උත්සාහ කළ හැකිද |
| --- | --- | --- |
| `permission-denied` | පරිශීලකයා එයට ඉඩ දුන්නේ නැත (පද්ධති අවසරයක්, හෝ terminal ප්‍රවේශයක්). | නැත |
| `needs-foreground` | එයට තිරය මත Cove විවෘතව තිබීම අවශ්‍ය වන අතර, Cove විවෘතව නැත (widget බොත්තමක්, පසුබිමේ Shortcuts ධාවනයක්). | ඔව් |
| `capability-unavailable` | මෙම උපාංගයට හෝ පද්ධතියට එය කළ නොහැක: කැමරාවක් නැත, පැරණි iOS එකක්, Apple Intelligence ක්‍රියා විරහිතයි, ජාලයක් නැත. | නැත |
| `invalid-input` | පරාමිතියක් අස්ථානගත වී ඇත, වැරදි වර්ගයක් ඇත, හෝ එයට ගත නොහැකි අගයකි. | නැත |
| `busy` | වෙනත් යමක් මේ මොහොතේ එය භාවිතා කරයි. | ඔව් |
| `timeout` | ක්‍රමය ඉඩ දෙනවාට වඩා වැඩි කාලයක් ගත විය. Cove එය නතර කළේය. | ඔව් |
| `cancelled` | වැඩසටහන එය නතර කළේය: Ctrl+C, හෝ වැඩසටහන මුලින් අවසන් විය. | නැත |
| `unknown-method` | මෙම Cove හි එවැනි ක්‍රමයක් නොමැත. Cove යාවත්කාලීන කරන්න, නැතහොත් නම පරීක්ෂා කරන්න. | නැත |
| `native-error` | iOS දෝෂයක් වාර්තා කළේය. එය කුමක්දැයි පණිවිඩයේ සඳහන් වේ. | නැත |
| `needs-app` | මොඩියුලය Cove පිටත ධාවනය වේ. | නැත |

එක් එක් දෝෂය සඳහා කළ යුතු දේ සරල වචන වලින්: [යමක් වැරදුණු විට](troubleshooting.md).

පරිශීලකයෙකු අවලංගු කිරීම දෝෂයක් නොවේ. යමෙකු සංවාදයක Cancel තට්ටු කළ විට, තෝරකයක් හෝ share sheet එකක් වැසූ විට, ඇමතුම Python හි `None` සහ Node හි `null` ලබා දෙයි. සෑම විටම එය පරීක්ෂා කරන්න.

```python
import cove

try:
    photo = cove.media.photo_picker.pick_single()
    if photo is None:
        print("No photo chosen.")
except cove.CoveError as error:
    if error.code == "needs-foreground":
        print("Open Cove and run this again.")
    else:
        raise
```

## Ctrl+C සමඟ අවලංගු කිරීම

ඇමතුමක් රැඳී සිටින අතරතුර terminal හි Ctrl+C ඔබන්න, එවිට ඇමතුමද අවලංගු වේ: විවෘත සංවාදයක් වැසේ, කථනය නතර වේ, වෙබ් පිටුවක් පූරණය වීම නතර වේ. Python හි ඔබට සුපුරුදු `KeyboardInterrupt` ලැබේ. `cove call` 130 සමඟින් පිටවේ. Node වැඩසටහනක් අවසන් වූ විට, එහි අවසන් නොකළ ඇමතුම් අවලංගු වේ.

සෑම ක්‍රමයකටම කාල සීමාවක් ද ඇත. එය අවසන් වූ විට, Cove ඇමතුම අවලංගු කරන අතර එය `timeout` සමඟ අසාර්ථක වේ. සංවාද සහ තෝරක මිනිත්තු දහයක් දක්වා රැඳී සිටී; අනෙකුත් බොහෝ ඇමතුම් තත්පර 30 කි. යොමු ලේඛනයේ එක් එක් ක්‍රමයේ සීමාව ලැයිස්තුගත කර ඇත.

## අවසර

පුද්ගලික දත්ත කියවන හෝ දෘඩාංග භාවිතා කරන ක්‍රම සඳහා පළමු වරට පද්ධති අවසරය අවශ්‍ය වේ: Calendars, Reminders, Contacts, Location, Photos, Camera, Microphone, Speech Recognition, Notifications, Motion & Fitness, Bluetooth, Health සහ Alarms. එක් එක් ක්‍රමයට අවශ්‍ය අවසරය කුමක්දැයි යොමු ලේඛනයේ සඳහන් වේ.

- පළමු ඇමතුම පද්ධති විමසුම පෙන්වයි. තිරය මත Cove විවෘතව තබාගෙන එම පළමු ඇමතුම සිදු කරන්න, උදාහරණයක් ලෙස සංස්කාරකයෙන් එක් වරක් script එක ධාවනය කිරීමෙන්.
- පරිශීලකයා එපා යැයි පැවසුවහොත්, ඇමතුම් `permission-denied` සමඟ අසාර්ථක වේ. පරිශීලකයා Settings › Apps › Cove හි එය වෙනස් කරයි.
- `pim.calendar.requestAccess` වැනි අවසරය පමණක් ඉල්ලන ක්‍රමයක් සමහර ප්‍රදේශවල ඇත. ඔබට එය අවශ්‍ය නොවේ: අවශ්‍ය විට ඕනෑම ඇමතුමක් අවසරය ඉල්ලයි.

Cove හි Scripts ඔබේ බැවින්, Cove සෑම script එකක් සඳහාම නැවත අසන්නේ නැත. iOS සියලුම Cove සඳහා එක් වරක් තීරණය කරයි.

### terminal හි එක්-වරක් අනුමැතිය

ඔබ ස්ථාපනය කළ පැකේජ ඇතුළුව ඕනෑම Linux වැඩසටහනක් Cove හි terminal තුළ ධාවනය විය හැක. එබැවින් terminal වැඩසටහනක් (`cove call` හෝ එය ධාවනය කරන වැඩසටහනක්) පළමු වරට ඔබේ දින දර්ශනය හෝ ඔබේ ස්ථානය වැනි එක් ආකාරයක පුද්ගලික දත්තයක් කියවන විට, Cove ඔබෙන් අසයි: "Allow terminal programs to use calendar?". එම දත්ත වර්ගය සඳහා ඔබේ පිළිතුර තබා ගනී.

- Cove Python සහ Cove Node (`python3`, `node`, Run බොත්තම) හි වැඩසටහන් වලට මෙය අවශ්‍ය නොවේ; අනෙකුත් terminal වැඩසටහන් වලට පමණක් අවශ්‍ය වේ.
- `cove call app.terminalAccess.list` සමඟ ඔබේ පිළිතුරු බලන්න. `cove call app.terminalAccess.reset` සමඟ ඒවා අමතක කරන්න, එවිට ඔබෙන් නැවත අසනු ඇත.
- ඔබ එපා යැයි පැවසුවහොත්, ඇමතුම `permission-denied` සමඟ අසාර්ථක වේ. ප්‍රශ්නයට තිරය මත Cove අවශ්‍ය වේ; එය නොමැතිව ඇමතුම `needs-foreground` සමඟ අසාර්ථක වේ.

<a id="foreground-and-background"></a>

## පෙරබිම සහ පසුබිම

සමහර ක්‍රම තිරය මත යමක් පෙන්වයි: සංවාද, ලැයිස්තු, තෝරක, share sheet, කැමරාව, ගොනු පෙරදසුන්. වත්මන් ස්ථානය වැනි වෙනත් හේතූන් මත සමහර ඒවාට තිරය මත Cove අවශ්‍ය වේ. ඒවා ක්‍රියා කරන්නේ තිරය මත Cove විවෘතව ඇති විට පමණි.

Scripts කවුළුවක් නොමැතිව ද ධාවනය විය හැක: Cove විවෘත නොකරන Shortcuts ක්‍රියාවකින්, මුල් තිරයේ widget බොත්තමකින්, widget එකක නැවුම් කිරීමේ script එකකින්. එහිදී, එම ක්‍රම `needs-foreground` සමඟ අසාර්ථක වේ. අනෙකුත් සියල්ල ක්‍රියා කරයි: දැනුම්දීම්, දින දර්ශනය (අවසර දුන් පසු), clipboard ලිවීම්, Keychain, ගොනු, නොපෙනෙන වෙබ් පිටු, widgets.

ඔබ ඇමතීමට පෙර පරීක්ෂා කරන්න. `app.capabilities.get` මගින් සෑම ක්‍රමයක් සඳහාම, එය මෙහි සහ දැන් භාවිතා කළ හැකිද සහ නොහැකි නම් ඊට හේතුව ලබා දෙයි:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

හේතුව `device` (මෙම උපාංගයේ එය නොමැත), `os` (එයට නව iOS එකක් අවශ්‍ය වේ), `needs-foreground` (Cove තිරය මත නොමැත) හෝ `entry` (මෙම ධාවන ක්‍රමයට එය භාවිතා කළ නොහැක) වේ. terminal වෙතින්, `cove methods` එම ලැයිස්තුවම පෙන්වයි.

<a id="files-and-paths"></a>

## ගොනු සහ මාර්ග

SDK ඔබ වෙනුවෙන් සාදන ගොනු `~/Cove SDK/<kind>` වෙත යයි: සංස්කාරකය කුමන ෆෝල්ඩරයක් විවෘත කර තිබුණත්, Linux සතුව සැමවිටම ඇති terminal හි මුල් ෆෝල්ඩරයේ (`~`) ඇති Cove SDK ෆෝල්ඩරය. එය යෙදුම ඇතුළත ඇති බැවින්, Files යෙදුම එය නොපෙන්වයි: ගොනුවක් තබා ගැනීමට, එය Cove හි ෆෝල්ඩරයට හෝ ව්‍යාපෘතියකට ගෙන යන්න, නැතහොත් `data.fileExport.save` සමඟ පරිශීලකයාට එය සුරැකීමට ඉඩ දෙන්න. උදාහරණයක් ලෙස:

- `Photos`: ඔබ තෝරාගත් ඡායාරූප, හෝ ඔබේ පුස්තකාලයේ නවතම ඒවා.
- `Camera`: ඔබ ගත් ඡායාරූප සහ වීඩියෝ.
- `Scans`: ස්කෑන් කළ ලේඛන පිටු.
- `Imports`: පද්ධති ගොනු තෝරකය සමඟ ඔබ තෝරාගත් ගොනු.
- `Clipboard`: clipboard වෙතින් පින්තූර.
- `Recordings`: ඔබ පටිගත කළ ශබ්දය.

වෙබ් පිටුවල තිරපිටපත් (`web.screenshot`) සඳහාද එහි ෆෝල්ඩරයක් ලැබේ. ක්‍රම මගින් එක් එක් ගොනුවේ සම්පූර්ණ මාර්ගය ලබා දෙයි. ඔබ කුමන ෆෝල්ඩරයක් විවෘත කර තිබුණත්, එකම මාර්ගය Cove Python, Cove Node සහ terminal හි ක්‍රියා කරයි. ඔබට තවදුරටත් අවශ්‍ය නොවන විට මෙම ගොනු ගෙන යන්න හෝ මකන්න.

ඔබ ක්‍රමයකට ගොනු මාර්ගයක් ලබා දෙන විට:

- සම්පූර්ණ මාර්ග ආරක්ෂිතම වේ: Python හි `os.path.abspath("notes.txt")`, Node හි `path.resolve('notes.txt')`.
- යොමු ලේඛනයේ වර්ගය `path` වන පරාමිතීන් සාපේක්ෂ මාර්ගයක් වැඩසටහනේ වත්මන් ෆෝල්ඩරයට (`cove call` සඳහා terminal හි වත්මන් ෆෝල්ඩරය) සාපේක්ෂව ගනී.
- අනෙකුත් ගොනු පරාමිතීන් `Scripts/water.py` වැනි සාපේක්ෂ මාර්ගයක් Cove හි ෆෝල්ඩරයට (Documents) සාපේක්ෂව කියවයි. widget බොත්තමක්, දැනුම්දීමක් හෝ `cove://run` සබැඳියක් මගින් නම් කරන ලද Scripts එම ආකාරයෙන්ම ක්‍රියා කරයි.
- terminal වෙතින්, ගොනුව Linux ඇතුළත පමණක් (`/tmp` වැනි) නොව, Cove විවෘත කළ ෆෝල්ඩරයක (Cove හිම ෆෝල්ඩරය හෝ ඔබ විවෘත කළ ව්‍යාපෘතියක් වැනි) තිබිය යුතුය. ඉහත ගොනු ඇති මුල් ෆෝල්ඩරය `~` ද ක්‍රියා කරයි.

## ධාවනයක් පැමිණි ස්ථානය

ඔබේ scripts සංස්කාරකයෙන් පිටතින් ආරම්භ කළ හැක: සබැඳියක්, මුල් තිරයේ widget බොත්තමක්, තට්ටු කළ දැනුම්දීමක්, හෝ Shortcuts. script එක ආරම්භ වූ ආකාරය `cove.context` (Python) හෝ `context` (Node) තුළ සොයා ගනී. එය `COVE_CONTEXT` පරිසර විචල්‍යයෙන් කියවනු ලබන බැවින්, අනෙකුත් භාෂාවල වැඩසටහන් වලටද එය කියවිය හැක. ඔබ script එකක් අතින් ධාවනය කරන විට, එය හිස්ය.

| `source` | ආරම්භ කළේ | අනෙකුත් ක්ෂේත්‍ර |
| --- | --- | --- |
| `link` | `cove://run?script=...` සබැඳියක් | `url`, `input` |
| `x-callback-url` | වෙනත් යෙදුමකින් `cove://x-callback-url/run?script=...` සබැඳියක් | `url`, `input` |
| `notification` | `run` සමඟ යවන ලද දැනුම්දීමක් තට්ටු කිරීම | `notification`: `{ id, action }` |
| `widget` | widget එකක බොත්තමක්, හෝ එහි නැවුම් කිරීමේ script එක | `widget`, `action` (`button` හෝ `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

සබැඳි:

- `cove://run?script=Scripts/report.py&arg=today` මගින් script එක නව terminal එකක ධාවනය කරයි, එබැවින් ඔබට එහි ප්‍රතිදානය පෙනේ. තවත් විතර්ක සඳහා `arg` නැවත යොදන්න; ඒවා `sys.argv[1:]` හෝ `process.argv.slice(2)` ලෙස පැමිණේ.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` මගින් එය කවුළුවක් නොමැතිව ධාවනය කරන අතර `result=<output>` සමඟ `x-success` විවෘත කරයි (එය අසාර්ථක වූ විට `errorMessage=` සමඟ `x-error`). x-callback-url කතා කරන යෙදුම් වලට එය භාවිතා කළ හැක.
- සබැඳියක් script එකක් නම් කරන පළමු අවස්ථාවේදී, Cove එය ධාවනය කළ යුතුදැයි අසයි. "Always Allow" එම script එක මතක තබා ගනී.

Shortcuts වෙතින්, Cove හි Run Shell Command, Run Python Code සහ Run Python Script ක්‍රියා Cove විවෘත නොකර ඔබේ script එක ආරම්භ කරයි. script එක `shortcuts.getInput` සමඟ shortcut හි ආදානය කියවන අතර `shortcuts.setOutput` සමඟ ක්‍රියාවේ ප්‍රතිඵලය සකසයි. [Shortcuts මාර්ගෝපදේශය](guides/shortcuts.md) බලන්න.

## ක්‍රියා කරන දේ පරීක්ෂා කිරීම

- terminal හි `cove methods` මගින් සෑම ක්‍රමයක්ම සහ එය දැන් භාවිතා කළ හැකිද යන්න ලැයිස්තුගත කරයි.
- `app.capabilities.get` මගින් script එකක SDK අනුවාදය සහ පද්ධති අනුවාදය සමඟ එයම ලබා දෙයි.
- එක් එක් ක්‍රමයේ යොමු සටහනේ එය ක්‍රියා කරන ස්ථානය, අවශ්‍ය අවසරය, එහි කාල සීමාව සහ එය එක් කළ Cove අනුවාදය සඳහන් වේ.

Cove හිම වැඩ කරන පුද්ගලයින් සඳහා: SDK සතුව Cove හි මූල කේතයේ `sdk/tests` හි ස්වයං-පරීක්ෂණයක් ඇත. එය සිමියුලේටරයක Python, Node සහ terminal හි කළ හැකි සෑම ක්‍රමයක්ම ධාවනය කරන අතර, පුද්ගලයෙකුට පමණක් කළ හැකි පරීක්ෂණ ලැයිස්තුගත කරයි.

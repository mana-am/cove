# ආරම්භ කිරීම

ඔබේ පළමු Cove SDK script එකට ගත වන්නේ මිනිත්තු කිහිපයක් පමණි: එය දැනුම්දීමක් යවා ශබ්ද නඟා ආයුබෝවන් කියයි. ඔබට අවශ්‍ය වන්නේ Cove පමණි, වෙන කිසිවක් නැත: `cove` මොඩියුලය (ඔබේ scripts සම්බන්ධ වන Cove හි කොටස) එය තුළම අඩංගු කර ඇති බැවින් අමතරව කිසිවක් ස්ථාපනය කිරීමට අවශ්‍ය නොවේ.

## Python

Cove හි ඔබ විවෘත කර ඇති ඕනෑම ෆෝල්ඩරයක `hello.py` නමින් ගොනුවක් සාදන්න:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

සංස්කාරකයේ (editor) ඉහළ දකුණු කෙළවරේ ඇති ▶ (Run) ඔබන්න, නැතහොත් Cove හි terminal හි `python3 hello.py` ලෙස ටයිප් කරන්න. පළමු වරට, Cove හට දැනුම්දීම් යැවීමට අවසර දිය යුතුදැයි iOS අසනු ඇත: Allow තට්ටු කරන්න. එවිට දැනුම්දීම දිස්වන අතර, ඔබේ උපාංගය "Hello from Cove" යැයි කියනු ඇත.

Python හි සෑම ඇමතුමක්ම (call) එය අවසන් වන තෙක් රැඳී සිට ප්‍රතිඵලය ආපසු ලබා දෙයි. නම් සඳහා underscores භාවිතා වන අතර, සෑම පරාමිතියක්ම (ඔබ ඇමතුමට ලබා දෙන අගයක්) නම් කර ඇත: `title="..."`.

### Cove Python සහ Linux Python

Cove හි Python පරිසර දෙකක් ඇතුළත් වන අතර, `cove` මොඩියුලය ඒ දෙකෙහිම ක්‍රියා කරයි:

- **Cove Python (`python3`, `pip`, ▶ Run බොත්තම, notebooks සහ Shortcuts)**: යෙදුම තුළම ස්වදේශීයව ක්‍රියාත්මක වන Python 3.14. එය මිලි තත්පර කිහිපයකින් ආරම්භ වේ, NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` සහ `apple_fm_sdk` දැනටමත් ඇතුළත් කර ඇති බැවින් offline ලෙස ක්‍රියා කරයි, සහ `pip install` සමඟ pure-Python පැකේජ ස්ථාපනය කිරීමට ඔබට ඉඩ සලසයි.
- **Linux Python (`python3-linux`, `pip-linux`, හෝ `COVE_PYTHON_DISABLE=1`)**: Cove හි terminal පරිසරය තුළ ඇති සම්පූර්ණ Linux Python. පැකේජයකට native C/Rust compilation හෝ Linux system libraries අවශ්‍ය වූ විට, හෝ Cove හි ෆෝල්ඩරවලින් පිටත ගොනු සමඟ වැඩ කරන විට එය භාවිතා කරන්න.

## JavaScript සහ TypeScript

`hello.mjs` නමින් ගොනුවක් සාදන්න:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (Run) ඔබන්න, නැතහොත් terminal හි `node hello.mjs` ලෙස ටයිප් කරන්න. Node හි සෑම ඇමතුමක්ම Promise එකක් ආපසු ලබා දෙයි: එය "පිළිතුර මොහොතකින් ලැබෙනු ඇත" යන්න පැවසීමට JavaScript භාවිතා කරන ක්‍රමයයි. ඒ සඳහා රැඳී සිටීමට ඇමතුමට ඉදිරියෙන් `await` ලියන්න. පරාමිතීන් `{ title: '...' }` ලෙස එක් object එකකි. `.mjs` අගය ඔබට ගොනුවේ ඉහළින්ම `await` භාවිතා කිරීමට ඉඩ සලසයි. `.js` ගොනුවක නම්, `async` ශ්‍රිතයක් (function) තුළ `const { notify } = require('cove')` භාවිතා කරන්න. TypeScript වඩාත් කැමතිද? ගොනුව `hello.ts` ලෙස නම් කරන්න: Cove එය එලෙසම ක්‍රියාත්මක කරන අතර, සංස්කාරකය සෑම ක්‍රමයකම (method) types දනී.

## terminal එක

Cove හි terminal හි ඇති ඕනෑම වැඩසටහනකට `cove call` සමඟ SDK භාවිතා කළ හැකි බැවින්, එය Bash, PHP, Ruby සහ Linux වැඩසටහන් වලින්ද ක්‍රියා කරයි:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` මඟින් ක්‍රමයේ සම්පූර්ණ නම සහ එහි පරාමිතීන් JSON (උදාහරණයක් ලෙස `{"text":"Hi"}` වැනි පෙළ ලෙස ලියා ඇති දත්ත) ලෙස ලබා ගෙන, ප්‍රතිඵලය JSON ලෙස මුද්‍රණය කරයි. ප්‍රතිඵලයක් නොමැති විට (`null`, උදාහරණයක් ලෙස Cancel කිරීමෙන් පසු), එය කිසිවක් මුද්‍රණය නොකරයි. `cove methods` මඟින් සෑම ක්‍රමයක්ම සහ එය දැන් භාවිතා කළ හැකිද යන්න ලැයිස්තුගත කරයි.

## ප්‍රශ්නයක් අසන්න

සංවාද කොටු (dialogs) ද එලෙසම ක්‍රියා කරයි. මෙම script එක ඔබේ නම අසා ඔබට සුබ පතයි:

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

ඔබ Cancel තට්ටු කළ විට, ඇමතුම Python හි `None` සහ Node හි `null` ආපසු ලබා දෙයි. එය දෝෂයක් නොවේ.

## යමක් වැරදුණු විට

ක්‍රියා නොකරන ඇමතුමක් එයට හේතුව පවසන කේතයක් (code) සමඟ දෝෂයක් (error) මතු කරයි:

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

වඩාත් සුලභ කේත: `permission-denied` (ඔබ අවසරයක් ප්‍රතික්ෂේප කළේය; Settings › Apps › Cove හි එය වෙනස් කරන්න) සහ `needs-foreground` (ක්‍රමය තිරය මත යමක් පෙන්වන බැවින් Cove විවෘතව තිබිය යුතුය). සෑම කේතයක්ම, සරල වචනවලින් සහ කළ යුතු දේ සමඟ: [යමක් වැරදුණු විට](troubleshooting.md).

## ක්‍රියාත්මක කිරීමට සූදානම් උදාහරණ

Cove හි SDK හි සෑම කොටසක් සඳහාම කෙටි උදාහරණ scripts ඇතුළත් වේ. Cove හි **File › Open Examples** තෝරන්න (නැතහොත් Cove හි අයිකනය ස්පර්ශ කර අල්ලාගෙන **Examples & Courses** තෝරන්න), `cove-sdk` ෆෝල්ඩරය විවෘත කර, ගොනුවක් විවෘත කර ▶ ඔබන්න. [උදාහරණ](examples.md) මඟින් ඒ සියල්ල, එක් එක් දෙය කරන දේ සහ එය ඉල්ලා සිටිය හැකි අවසරය සමඟ ලැයිස්තුගත කරයි.

- `hello_device.py`: ඉහත ඇති scripts සියල්ල එක් ගොනුවක: උපාංග තොරතුරු, ඔබට දැනිය හැකි තට්ටු කිරීමක්, ශබ්ද නඟා කියන වාක්‍යයක්.
- `dialogs.py`: පෙළ ක්ෂේත්‍ර (text fields), ලැයිස්තු, දිනයන්, අනතුරු ඇඟවීම් (alerts) සහ බැනර්.
- `notifications.py`: ඔබ එය තට්ටු කළ විට script එක නැවත ක්‍රියාත්මක කරන බොත්තම් සහිත දැනුම්දීමක්.
- `device_status.sh`: `cove call` සහ `jq` සමඟ bash වෙතින් එයම කිරීම.

සෑම උදාහරණයක්ම උපාංගයේ නොමැති විශේෂාංගයක් (simulator එකකට කැමරාවක් නැත) කෙටි පණිවිඩයකින් හසුරුවන බැවින් ඔබට ඒ සියල්ල ක්‍රියාත්මක කළ හැකිය.

## ඊළඟ පියවර

- මුල් තිරයේ (home screen) widget එකක් සාදන්න: [Water widget](guides/water-widget.md).
- සෑම උදෑසනකම අද දවසේ සිදුවීම් ලබා ගන්න: [Morning agenda](guides/morning-agenda.md).
- Shortcuts හෝ Siri වෙතින් script එකක් ක්‍රියාත්මක කරන්න: [Shortcuts](guides/shortcuts.md).
- Mac එකක මෙන්ම එකම කේතය භාවිතා කරමින් Apple හිම Python පැකේජය සමඟ Apple හි on-device මාදිලිය සමඟ කතා කරන්න: [Apple හි Python පැකේජය (apple_fm_sdk)](apple-foundation-models.md).
- AI සහායකයෙකුට ඔබ වෙනුවෙන් scripts ලිවීමට ඉඩ දෙන්න: Command Palette වෙතින් **Cove SDK: Add Instructions for AI to This Project** ක්‍රියාත්මක කරන්න, නැතහොත් [AI සහායකයින් සමඟ භාවිතා කරන්න](ai-assistants.md) බලන්න.
- Cove වෙතින් මෙම ලේඛන විවෘත කරන්න: Command Palette හෝ Help මෙනුවෙන් **Cove SDK: Open Documentation** ක්‍රියාත්මක කරන්න. එය ඔබගේ භාෂාවෙන් වෙබ් අඩවියේ ඒවා විවෘත කරයි, නැතහොත් ඔබ offline සිටින විට Cove තුළ ඇති ඉංග්‍රීසි පිටපත විවෘත කරයි.
- සෑම ක්‍රමයක්ම බලන්න: [යොමුව](reference/index.md).

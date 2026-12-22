# Shortcuts සහ සබැඳි වෙතින් ස්ක්‍රිප්ට් ධාවනය කරන්න

Cove හි Shortcuts ක්‍රියාවලට Cove විවෘත නොකර Python, Node හෝ shell ස්ක්‍රිප්ට් ධාවනය කළ හැකියි. `shortcuts.getInput` සහ `shortcuts.setOutput` මඟින් පෙළ හුවමාරු කරගන්න. `shortcuts.run` ස්ක්‍රිප්ට් එකකින් කෙටිමඟක් ධාවනය කරයි. `cove://run` සබැඳි මඟින් ඕනෑම තැනකින් ස්ක්‍රිප්ට් එකක් අරඹන්න පුළුවන්.

## Shortcuts තුළ Cove ක්‍රියා

| ක්‍රියාව | එයින් කරන දේ |
| --- | --- |
| **Run Python Code** | ඔබ ඇතුළත් කළ කේතය Cove විවෘත නොකර Cove Python තුළ ධාවනය කරයි. Arguments `sys.argv[1:]` වෙත යයි. කේතය මුද්‍රණය කළ දේ ලබා දෙයි. |
| **Run Python Script** | `Scripts/report.py` වැනි Cove ෆෝල්ඩරයේ ඇති `.py` ගොනුවක් Cove විවෘත නොකර ධාවනය කරයි. Arguments `sys.argv[1:]` වෙත යයි. |
| **Run Shell Command** | Cove විවෘත නොකර, එහි Linux පරිසරයේ Cove ෆෝල්ඩරය තුළ විධානයක් ධාවනය කරයි. Input සම්මත ආදානය වෙයි. Node (`node Scripts/tool.mjs`), Bash සහ වෙනත් භාෂා සඳහා මෙය භාවිත කරන්න. |
| **Run Command in Cove** | Cove විවෘත කර අලුත් ටර්මිනලයක විධානය ධාවනය කරයි. එහි ප්‍රතිදානය පෙනෙයි. |

මේ සියල්ල පෞද්ගලික ස්වයංක්‍රියා සහ Siri සමඟ ක්‍රියා කරයි. මුල් ක්‍රියා තුනට Stop if It Fails සක්‍රිය කළ හැකියි. එවිට ස්ක්‍රිප්ට් එක දෝෂයකින් අවසන් වුණොත් කෙටිමඟ නවතියි.

## ආදානය සහ ප්‍රතිදානය

`shortcuts.getInput()` මේ ධාවනයට කෙටිමඟෙන් දුන් පෙළ ලබා දෙයි. ඒ **Run Shell Command** හි Input අගයයි. ධාවනය Shortcuts වෙතින් ඇරඹුණේ නැත්නම් `None` (Node හි `null`) ලැබෙයි. Python ක්‍රියා සඳහා පෙළ Arguments ලෙස දී `sys.argv` කියවන්න.

`shortcuts.setOutput` මඟින් ක්‍රියාව ලබා දෙන ප්‍රතිඵලය සකසයි. එවිට ස්ක්‍රිප්ට් එක මුද්‍රණය කළ සියල්ල වෙනුවට එම අගය ලැබෙයි. පෙළ එලෙසමත් ලැයිස්තු සහ object JSON පෙළ ලෙසත් ලැබෙයි. Shortcuts ධාවනය ආරම්භ කළේ නැත්නම් false ලැබෙයි.

පහත Python ස්ක්‍රිප්ට් එක **Run Shell Command** සමඟ භාවිත කිරීමට `python3 Scripts/words.py` විධානය සහ Input ලෙස පෙළක් දෙන්න.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

කෙටිමඟට `{"words": 12, "characters": 64}` ලැබෙයි. අගයන් කියවීමට Get Dictionary from Input භාවිත කරන්න.

Node හි එයම කිරීමට `node Scripts/words.mjs` විධානය භාවිත කරන්න.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bash තුළ ටර්මිනල් විධානය මඟින් කළ හැකි ආකාරය මෙන්න.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## කවුළුවක් නැතිව ක්‍රියා කරන දේ

ඉහත ක්‍රියා, විජට් බොත්තම් සහ x-callback-url සහිත සබැඳි Cove විවෘත නොකර ස්ක්‍රිප්ට් ධාවනය කරයි. එවිට පහත සීමා අදාළ වෙයි.

- කවුළුවක් අවශ්‍ය නැති ක්‍රම ක්‍රියා කරයි. දැනුම්දීම්, දින දර්ශනය, සිහිකැඳවීම්, සම්බන්ධතා, ගොනු, Keychain, iCloud, `web.evaluate`, උපාංගයේ ආකෘතිය සහ විජට් ඒ අතරයි.
- තිරයේ යමක් පෙන්වන හෝ Cove තිරය මත අවශ්‍ය ක්‍රමවලට `needs-foreground` දෝෂය ලැබෙයි. `ui.*`, තේරීමේ කවුළු, කැමරාව, බෙදාගැනීමේ පැනලය, ක්ලිප්බෝඩ් කියවීම, වත්මන් පිහිටීම, ස්පර්ශ ප්‍රතිචාර සහ `shortcuts.run` ඒ අතරයි.
- අවසර අසන්නේ Cove විවෘතව තිබෙන විට පමණයි. ස්ක්‍රිප්ට් එක Cove තුළ එක් වරක් ධාවනය කර අවසර විමසුම්වලට පිළිතුරු දී පසුව එය ස්වයංක්‍රීය කරන්න.
- පසුබිමේ ඇති යෙදුම්වලට ලැබෙන මතකය අඩුයි. විශාල NumPy array හෝ Pandas වගු භාවිත කරන ස්ක්‍රිප්ට් පද්ධතියෙන් නවත්වන්න පුළුවන්. ඒවා සඳහා **Run Command in Cove** භාවිත කරන්න.

ධාවනය කිරීමට කලින් බලන්න. කවුළුවක් නැති විට `cove.app.capabilities.get()["methods"]["ui.alert"]` මඟින් `{"available": false, "reason": "needs-foreground"}` ලැබෙයි.

## ස්ක්‍රිප්ට් එකකින් කෙටිමඟක් ධාවනය කරන්න

`shortcuts.run` මඟින් Shortcuts යෙදුම විවෘත කර, ඔබේ කෙටිමඟක් එහි නිවැරදි නමින් ධාවනය කර, යළි Cove වෙත පැමිණ ප්‍රතිදානය පෙළ ලෙස ලබා දෙයි. Cove තිරය මත විවෘතව තිබිය යුතුයි.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

කෙටිමඟෙන් ප්‍රතිදානයක් නොලැබුණොත් හෝ ඔබ එය නැවැත්තුවොත් `None` (`null`) ලැබෙයි. Shortcuts වෙතින් යළි Cove වෙත නොපැමිණියොත් `timeout` තත්පර ගණනට පසු (පෙරනිමියෙන් 300) `timeout` දෝෂය ලැබෙයි. `shortcuts.open(name="Log Water")` මඟින් කෙටිමඟ පෙන්වීම පමණක් සිදු කරයි.

## සබැඳියකින් ස්ක්‍රිප්ට් එකක් අරඹන්න

ඕනෑම යෙදුමකින්, වෙබ් පිටුවකින් හෝ කෙටිමඟකින් (Open URLs) Cove ෆෝල්ඩරයේ ස්ක්‍රිප්ට් එකක් අරඹන්න පුළුවන්.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` යනු Cove ෆෝල්ඩරයට සාපේක්ෂ හෝ සම්පූර්ණ මාර්ගයකි. Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby සහ shell ස්ක්‍රිප්ට් ක්‍රියා කරයි.
- එක් එක් `arg` වෙන වෙනම argument එකක් වෙයි (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` මඟින් දෙන පෙළ `cove.context["input"]` හරහා ස්ක්‍රිප්ට් එකට ලැබෙයි.
- Cove විවෘත වී ස්ක්‍රිප්ට් එක අලුත් ටර්මිනලයක ධාවනය කරයි. පළමු වර Cove Run, Always Allow හෝ Cancel තෝරන්න අසයි. ඕනෑම වෙබ් පිටුවකට එවැනි සබැඳියක් විවෘත කළ හැකි නිසා ඔබ විශ්වාස කරන ස්ක්‍රිප්ට්වලට පමණක් එසේ ධාවනය වීමට අවසර දෙන්න.

ටර්මිනලයක් විවෘත නොකර ස්ක්‍රිප්ට් එකක් ධාවනය කර ප්‍රතිදානය ලබාගැනීමට x-callback-url ආකෘතිය භාවිත කරන්න.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

ස්ක්‍රිප්ට් එක 0 තත්ත්ව කේතයෙන් අවසන් වුණොත් Cove `result=<what it printed>` සමඟ `x-success` විවෘත කරයි. අනෙක් අවස්ථාවල `errorMessage` සහ `errorCode` සමඟ `x-error` විවෘත කරයි.

## ධාවනය ඇරඹුණේ කොහෙන්ද?

`cove.context` (Python) සහ `context` (Node) මඟින් ස්ක්‍රිප්ට් එකට එය ඇරඹුණු ආකාරය දැනගන්න පුළුවන්. ඔබම ධාවනය කළ විට සහ Shortcuts ක්‍රියා සඳහා එහි අගය `{}` යි (Shortcuts ක්‍රියා සඳහා `shortcuts.getInput()` භාවිත කරන්න).

| `source` | ඇරඹූ ආකාරය | සන්දර්භයේ ඇති වෙනත් දේ |
| --- | --- | --- |
| `link` | `cove://run` සබැඳියක් | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run` සබැඳියක් | `url`, `input` |
| `notification` | `run` යොදා යැවූ දැනුම්දීමක් තට්ටු කිරීම | `notification` හි `{id, action}` (`open` හෝ බොත්තමේ id එක) |
| `widget` | විජට් බොත්තමක් හෝ යාවත්කාලීන ස්ක්‍රිප්ට් එකක් | `widget` (එහි id එක), `action` (`button` හෝ `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

සන්දර්භය `COVE_CONTEXT` පරිසර විචල්‍යයේ JSON ලෙස තිබෙන නිසා shell ස්ක්‍රිප්ට්වලට සහ වෙනත් භාෂාවලටත් එය කියවන්න පුළුවන්.

## ඇතිවිය හැකි ගැටලු

- ක්‍රියාවෙන් කිසිවක් නොලැබුණොත්, ස්ක්‍රිප්ට් එක කිසිවක් මුද්‍රණය කර නැති අතර `setOutput` කැඳවා නැහැ. සිදු වූ දේ බැලීමට Cove හි Recent Runs බලන්න. එය විජට් එකක් ලෙසත් තිබෙනවා.
- `needs-foreground` දෝෂය ලැබෙන්නේ ස්ක්‍රිප්ට් එක Cove තිරය මත අවශ්‍ය ක්‍රමයක් භාවිත කළ විටයි. ඉහත ලැයිස්තුව බලන්න.
- `permission-denied` දෝෂය ලැබෙන්නේ අවසරයක් ප්‍රතික්ෂේප කළ විටයි. Settings › Apps › Cove වෙතින් එය සක්‍රිය කරන්න.
- සබැඳියෙන් කිසිවක් සිදු නොවුණොත්, `script` මාර්ගය Cove ෆෝල්ඩරයේ නැතිව ඇති හෝ ඔබ Cancel තට්ටු කළා විය හැකියි.

## මීළඟ පියවර

- කෙළින්ම ධාවනය කළ හැකි උදාහරණ Cove හි Examples යටතේ `cove-sdk` ෆෝල්ඩරයේ තිබෙනවා. `shortcuts_io.sh` මඟින් Run Shell Command හි ආදානය සහ ප්‍රතිදානය පෙන්වයි. `run_from_link.py` එය අරඹන `cove://run` සබැඳියක් සහ Spotlight අයිතමයක් ද, `cove.context` ලබා දෙන දේ ද පෙන්වයි.
- [උදෑසන දැනුම්දීමකින් ඔබේ දවස](morning-agenda.md) සෑම උදෑසනකම ස්වයංක්‍රියාවකින් ධාවනය වෙයි.
- [වෙබ් පිටුවක් Markdown ලෙස සුරකින්න](save-web-page.md) කෙටිමඟක් හරහා Safari බෙදාගැනීමේ මෙනුවෙන් ධාවනය වෙයි.
- අවසර, පසුබිම සහ දෝෂ ගැන විස්තර සඳහා [මූලික සංකල්ප](../concepts.md) බලන්න.

# ስክሪፕቶችን ከShortcuts እና ከአገናኞች ማስኬድ

በShortcuts ውስጥ ያሉ የCove እርምጃዎች Coveን ሳይከፍቱ የPython፣ Node ወይም የሼል ስክሪፕቶችን ያስኬዳሉ። `shortcuts.getInput` እና `shortcuts.setOutput` ጽሑፍ ያስገባሉ እና ያስወጣሉ። `shortcuts.run` ከስክሪፕት አቋራጭ ይጠራል። የ`cove://run` አገናኞች ደግሞ ከየትም ሆነው ስክሪፕት ያስጀምራሉ።

## በShortcuts ውስጥ ያሉ የCove እርምጃዎች

| እርምጃ | የሚሠራው |
| --- | --- |
| **Run Python Code** | Coveን ሳይከፍት የጻፉትን ኮድ በCove Python ያስኬዳል። የትእዛዝ ግቤቶቹ በ`sys.argv[1:]` ይገኛሉ። ኮዱ ያተመውን ይመልሳል። |
| **Run Python Script** | Coveን ሳይከፍት ከCove አቃፊ የ`.py` ፋይል ያስኬዳል፣ ለምሳሌ `Scripts/report.py`። የትእዛዝ ግቤቶቹ በ`sys.argv[1:]` ይገኛሉ። |
| **Run Shell Command** | Coveን ሳይከፍት በCove Linux ውስጥ ከCove አቃፊ ትእዛዝ ያስኬዳል። Input ወደ መደበኛው ግቤት ይተላለፋል። ለNode (`node Scripts/tool.mjs`)፣ Bash እና ሌሎች ቋንቋዎች ይጠቀሙበት። |
| **Run Command in Cove** | Coveን ይከፍታል። ትእዛዙን በአዲስ ተርሚናል ያስኬዳል፣ ውጤቱንም እዚያ ያሳያል። |

ሁሉም በግል አውቶሜሽኖችና በSiri ይሠራሉ። ለመጀመሪያዎቹ ሦስት Stop if It Failsን ማብራት ይችላሉ። ስክሪፕቱ በስህተት ከተቋረጠ አቋራጩም ይቆማል።

## ግቤትና ውጤት

`shortcuts.getInput()` አቋራጩ በዚህ ጊዜ የሰጠውን ጽሑፍ፣ ማለትም የ**Run Shell Command** Input መስክ ይመልሳል። ስክሪፕቱ ከShortcuts ካልተነሳ `None` (በNode `null`) ይመልሳል። ለPython እርምጃዎች ጽሑፉን በArguments ያስተላልፉና ከ`sys.argv` ያንብቡት።

`shortcuts.setOutput` ስክሪፕቱ ያተመውን ሁሉ ከመመለስ ይልቅ እርምጃው የሚመልሰውን ውጤት ይወስናል። ጽሑፍ እንዳለ ይመለሳል፣ ዝርዝሮችና ኦብጀክቶች ደግሞ በJSON ጽሑፍ ይመለሳሉ። ስክሪፕቱ ከShortcuts ካልተነሳ false ይመልሳል።

ይህን የPython ስክሪፕት በ**Run Shell Command** ለማስኬድ `python3 Scripts/words.py` የሚለውን ትእዛዝና የተወሰነ ጽሑፍ በInput ያስገቡ።

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

አቋራጩ `{"words": 12, "characters": 64}` ይቀበላል። እሴቶቹን ለማንበብ Get Dictionary from Inputን ይጠቀሙ።

በNode ተመሳሳይ ሥራ ለማከናወን `node Scripts/words.mjs` የሚለውን ትእዛዝ ይጠቀሙ።

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

በBash ደግሞ ይህን የተርሚናል ትእዛዝ ይጠቀሙ።

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## ያለ መስኮት የሚሠሩት

ከላይ ያሉት እርምጃዎች፣ የመግብር አዝራሮችና የx-callback-url አገናኞች Cove ሳይከፈት ስክሪፕትዎን ያስኬዳሉ። በዚህ ሁኔታ፦

- መስኮት የማያስፈልጋቸው ዘዴዎች ይሠራሉ። ከእነዚህም ማሳወቂያዎች፣ የቀን መቁጠሪያ፣ አስታዋሾች፣ እውቂያዎች፣ ፋይሎች፣ Keychain፣ iCloud፣ `web.evaluate`፣ የመሣሪያው ሞዴልና መግብሮች ይገኙበታል።
- የሚታይ ነገር የሚከፍቱ ወይም Cove በማያ ገጹ ላይ ክፍት እንዲሆን የሚፈልጉ ዘዴዎች `needs-foreground` ይመልሳሉ። ለምሳሌ `ui.*`፣ መምረጫዎች፣ ካሜራ፣ የማጋሪያ ሉህ፣ ቅንጥብ ሰሌዳ ማንበብ፣ የአሁኑ አካባቢ፣ የንክኪ ንዝረት እና `shortcuts.run`።
- ፈቃድ የሚጠየቀው Cove ክፍት ሲሆን ብቻ ነው። ስክሪፕቱን በCove አንዴ ያስኪዱ፣ ጥያቄዎቹን ይመልሱና ከዚያ አውቶሜሽኑን ያዘጋጁ።
- ከበስተጀርባ ለሚሠሩ መተግበሪያዎች የሚሰጠው ማህደረ ትውስታ ያነሰ ነው። ስርዓቱ ትልልቅ የNumPy አደራደሮች ወይም የPandas ሰንጠረዦች ያሏቸውን ስክሪፕቶች ሊያቋርጥ ይችላል። ለእነዚህ **Run Command in Cove**ን ይጠቀሙ።

ከማስኬድዎ በፊት ማረጋገጥ ይችላሉ። መስኮት ከሌለ `cove.app.capabilities.get()["methods"]["ui.alert"]` `{"available": false, "reason": "needs-foreground"}` ይመልሳል።

## አቋራጭን ከስክሪፕት ማስኬድ

`shortcuts.run` Shortcutsን ከፍቶ አቋራጩን በትክክለኛው ስሙ ያስኬዳል፣ ወደ Cove ተመልሶም ውጤቱን በጽሑፍ ይሰጣል። Cove በማያ ገጹ ላይ ክፍት መሆን አለበት።

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

አቋራጩ ውጤት ካልሰጠ ወይም ካቆሙት `None` (`null`) ይመልሳል። Shortcuts ወደ Cove ካልተመለሰ፣ በ`timeout` የተወሰነው ጊዜ (በነባሪ 300 ሰከንድ) ሲያልፍ የ`timeout` ስህተት ይመልሳል። `shortcuts.open(name="Log Water")` አቋራጩን ብቻ ያሳያል።

## ስክሪፕትን በአገናኝ ማስጀመር

ማንኛውም መተግበሪያ፣ ድረ ገጽ ወይም አቋራጭ (Open URLs) በCove አቃፊ ያለ ስክሪፕት ማስጀመር ይችላል።

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` ሙሉ ዱካ ወይም ከCove አቃፊ አንጻር የተጻፈ ዱካ ነው። የPython፣ Node (`.js`፣ `.mjs`፣ `.ts`)፣ PHP፣ Ruby እና የሼል ስክሪፕቶች ይሠራሉ።
- እያንዳንዱ `arg` አንድ የትእዛዝ ግቤት ይሆናል (`sys.argv[1:]`፣ `process.argv.slice(2)`)።
- `input=` ስክሪፕቱ በ`cove.context["input"]` የሚያገኘውን ጽሑፍ ያክላል።
- Cove ተከፍቶ ስክሪፕቱን በአዲስ ተርሚናል ያስኬዳል። መጀመሪያ Run፣ Always Allow ወይም Cancel እንዲመርጡ ይጠይቃል። ማንኛውም ድረ ገጽ እንዲህ ያለ አገናኝ ሊከፍት ስለሚችል የሚያምኗቸውን ስክሪፕቶች ብቻ ይፍቀዱ።

ተርሚናል ሳይከፍቱ ስክሪፕት ለማስኬድና ውጤቱን ለመቀበል የx-callback-url ቅርጹን ይጠቀሙ።

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

ስክሪፕቱ በመውጫ ኮድ 0 ሲጠናቀቅ Cove `x-success`ን ከ`result=<what it printed>` ጋር ይከፍታል። ካልሆነ `x-error`ን ከ`errorMessage` እና `errorCode` ጋር ይከፍታል።

## ስክሪፕቱ ከየት ተነሳ?

`cove.context` (Python) እና `context` (Node) ስክሪፕቱ እንዴት እንደተነሳ ይገልጻሉ። ራስዎ ሲያስኬዱትና ከShortcuts እርምጃ ሲነሳ `{}` ይሆናሉ (በShortcuts እርምጃዎች `shortcuts.getInput()`ን ይጠቀሙ)።

| `source` | አስጀማሪ | ተጨማሪ የአውድ መረጃ |
| --- | --- | --- |
| `link` | የ`cove://run` አገናኝ | `url`፣ `input` |
| `x-callback-url` | የ`cove://x-callback-url/run` አገናኝ | `url`፣ `input` |
| `notification` | በ`run` የተላከ ማሳወቂያ ሲነካ | `notification`፦ `{id, action}` (`open` ወይም የአዝራሩ መለያ) |
| `widget` | የመግብር አዝራር ወይም የማደሻ ስክሪፕት | `widget` (መለያው)፣ `action` (`button` ወይም `refresh`) |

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

የአውድ መረጃው በአካባቢ ተለዋዋጩ `COVE_CONTEXT` ውስጥ በJSON ቅርጸት ይገኛል። የሼል ስክሪፕቶችና ሌሎች ቋንቋዎችም ሊያነቡት ይችላሉ።

## ሊያጋጥሙ የሚችሉ ችግሮች

- እርምጃው ውጤት ካልመለሰ፣ ስክሪፕቱ ምንም አላተመም እና `setOutput`ን አልጠራም። ምን እንደተፈጠረ ለማየት በCove Recent Runsን ይመልከቱ። በመግብርም ይገኛል።
- `needs-foreground`፦ ስክሪፕቱ Cove በማያ ገጹ ላይ ክፍት እንዲሆን የሚፈልግ ዘዴ ተጠቅሟል። ከላይ ያለውን ዝርዝር ይመልከቱ።
- `permission-denied`፦ ፈቃድ ተከልክሏል። በSettings › Apps › Cove ያብሩት።
- አገናኙ ምንም ካላደረገ፣ የ`script` ዱካው በCove አቃፊ ውስጥ የለም ወይም Cancelን ነክተዋል።

## ቀጣይ ደረጃዎች

- በCove የምሳሌዎች `cove-sdk` አቃፊ ውስጥ ዝግጁ ስክሪፕቶች አሉ። `shortcuts_io.sh` ግቤትና ውጤትን በRun Shell Command ያሳያል። `run_from_link.py` በ`cove://run` አገናኝና በSpotlight ንጥል ይነሳል፣ `cove.context` የሚሰጠውንም ያሳያል።
- [የዕለቱ ቀጠሮዎች በአንድ የጠዋት ማሳወቂያ](morning-agenda.md) በአውቶሜሽን በየጠዋቱ ይሠራል።
- [ድረ ገጽን በMarkdown ማስቀመጥ](save-web-page.md) ከSafari ማጋሪያ ምናሌ በአቋራጭ ይሠራል።
- ስለ ፈቃዶች፣ ከበስተጀርባ ስለሚሠሩ ስክሪፕቶችና ስህተቶች ዝርዝር መረጃ በ[መሠረታዊ ጽንሰ ሐሳቦች](../concepts.md) ያገኛሉ።

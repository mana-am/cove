# ጽንሰ-ሐሳቦች

ይህ ገጽ Cove SDK እንዴት እንደሚሰራ ያብራራል፡ ጥሪ እንዴት እንደሚጓዝ፣ ምን ሊበላሽ እንደሚችል፣ የትኞቹ ፈቃዶች እንደሚያስፈልጉት፣ ከበስተጀርባ ምን እንደሚሰራ እና ፋይሎች የት እንደሚሄዱ። አንድ ጊዜ ያንብቡት፤ መመሪያዎቹ እና ማጣቀሻው በእሱ ላይ የተመሰረቱ ናቸው።

## ጥሪ እንዴት እንደሚሰራ

እያንዳንዱ ዘዴ አንድ ሙሉ ስም አለው፣ ለምሳሌ `pim.calendar.getEvents`። Cove የእነዚህን ዘዴዎች አንድ ሰንጠረዥ ይይዛል። Python፣ Node እና ተርሚናሉ ሁሉም ወደ ተመሳሳይ ሰንጠረዥ ይደርሳሉ፣ ስለዚህ ተመሳሳይ ዘዴ በሁሉም ቦታ በተመሳሳይ መንገድ ይሰራል።

- **Python** (Cove Python፡ `python3` በCove ተርሚናል ውስጥ፣ የRun ቁልፍ፣ ማስታወሻ ደብተሮች፣ የShortcuts እርምጃዎች)፡ `import cove`። አንድ ጥሪ እስኪያልቅ ድረስ ይጠብቃል እና ውጤቱን ይመልሳል። ስሞች የግርጌ ሰረዝ (`cove.pim.calendar.get_events`) ይጠቀማሉ እና እያንዳንዱ መለኪያ ስም ተሰጥቶታል (`start_date="2026-12-15"`)። ጥሪ በሚጠብቅበት ጊዜ ሌሎች የPython ክሮች (threads) መስራታቸውን ይቀጥላሉ።
- **Node** (Cove Node፡ `node` በCove ተርሚናል እና በRun ቁልፍ ውስጥ)፡ `import { pim } from 'cove'` ወይም `const { pim } = require('cove')`። ጥሪ Promise ይመልሳል። ስሞች camelCase ይጠቀማሉ እና መለኪያዎቹ አንድ ነገር (object) ናቸው (`{ startDate: '2026-12-15' }`)።
- **ተርሚናሉ**፡ `cove call <method> '<json>'` ውጤቱን እንደ JSON ያትማል፣ ለ`jq` ዝግጁ ነው፤ ውጤቱ ባዶ (null) ሲሆን (መሰረዝ፣ ምንም አለመገኘት) ምንም አያትምም፣ ስለዚህ `[ -z "$answer" ]` ይነግርዎታል። ከማንኛውም ቋንቋ እና ከማንኛውም የLinux ፕሮግራም ይሰራል። ጥሪው ሲሰራ በ0፣ ሲከሽፍ በ1፣ የዘዴው ስም ወይም መለኪያዎቹ የተሳሳቱ ሲሆኑ በ2፣ እና ከCtrl+C በኋላ በ130 ይወጣል። ሁለት አጫጭር ትዕዛዞች፡ `cove notify "Title" "Text"` እና `cove methods`።

መለኪያዎች እና ውጤቶች JSON ናቸው፣ ይህም ውሂብን እንደ ጽሑፍ ለመጻፍ ቀላል መንገድ ነው፡ ጽሑፍ፣ ቁጥሮች፣ እውነት እና ሐሰት፣ ዝርዝሮች እና ነገሮች (objects)። ቀኖች የISO 8601 ጽሑፍ ናቸው፣ ለምሳሌ `2026-12-15` ወይም `2026-12-15T09:30` (የሰዓት ሰቅ የሌለው የአካባቢ ሰዓት)።

በብዛት ጥቅም ላይ የዋሉት ዘዴዎች በPython እና Node ውስጥ አጫጭር ስሞች አሏቸው፡ `cove.notify`፣ `cove.speak`፣ `cove.copy` እና `cove.paste`።

የ`cove` ሞጁል ከCove ጋር አብሮ ይመጣል እና ሁልጊዜ ከመተግበሪያው ጋር ይዛመዳል። `cove` የተባለ ጥቅል በ`pip install` ወይም `npm install` አይጫኑ፤ የCove የራሱ የሆነው መጀመሪያ ይገኛል። የእርስዎ Cove በሞጁሉ ውስጥ ከሚፈልጉት ዘዴ የበለጠ አዲስ ከሆነ፣ በስም ይጥሩት፡ በPython `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})`፣ በNode `call('pim.calendar.getEvents', { startDate: '2026-12-15' })`።

ሞጁሉ የሚሰራው በiPhone እና iPad ላይ በCove ውስጥ ብቻ ነው (`python3`፣ `python3-linux` እና Cove `node`)። በኮምፒውተር ላይ፣ ወይም በLinux `node-linux` ውስጥ፣ `needs-app` የሚል ስህተት ያስነሳል። ሌሎች የLinux ፕሮግራሞች `cove call` መጠቀም ይችላሉ።

<a id="errors"></a>

## ስህተቶች

የማይሰራ ጥሪ በPython `cove.CoveError` እና በNode `CoveError` ያስነሳል። በተርሚናል ውስጥ `cove call` `cove: <code>: <message>` ያትማል። ስህተቱ `code`፣ መልዕክት እና `retryable` አለው፣ ይህም በኋላ እንደገና መሞከር ሊሰራ ይችል እንደሆነ ይናገራል።

| ኮድ | ምን ተፈጠረ | እንደገና መሞከር ይቻላል |
| --- | --- | --- |
| `permission-denied` | ተጠቃሚው አልፈቀደውም (የስርዓት ፈቃድ፣ ወይም የተርሚናል መዳረሻ)። | አይቻልም |
| `needs-foreground` | Cove በስክሪኑ ላይ መከፈት አለበት፣ እና Cove አልተከፈተም (የመግብር ቁልፍ፣ ከበስተጀርባ የሚሰራ Shortcuts)። | አዎ |
| `capability-unavailable` | ይህ መሣሪያ ወይም ስርዓት ሊያደርገው አይችልም፡ ካሜራ የለም፣ የቆየ iOS፣ Apple Intelligence ጠፍቷል፣ አውታረ መረብ የለም። | አይቻልም |
| `invalid-input` | መለኪያ ጎድሏል፣ የተሳሳተ ዓይነት አለው፣ ወይም ሊወስደው የማይችለው ዋጋ አለው። | አይቻልም |
| `busy` | አሁን ሌላ ነገር እየተጠቀመበት ነው። | አዎ |
| `timeout` | ዘዴው ከሚፈቅደው በላይ ጊዜ ወስዷል። Cove አቁሞታል። | አዎ |
| `cancelled` | ፕሮግራሙ አቁሞታል፡ Ctrl+C፣ ወይም ፕሮግራሙ መጀመሪያ አልቋል። | አይቻልም |
| `unknown-method` | በዚህ Cove ውስጥ እንዲህ ያለ ዘዴ የለም። Coveን ያዘምኑ፣ ወይም ስሙን ያረጋግጡ። | አይቻልም |
| `native-error` | iOS ስህተት ሪፖርት አድርጓል። መልዕክቱ ምን እንደነበረ ይናገራል። | አይቻልም |
| `needs-app` | ሞጁሉ ከCove ውጭ ይሰራል። | አይቻልም |

ስለ እያንዳንዱ ምን ማድረግ እንዳለበት፣ በግልጽ ቃላት፡ [አንድ ነገር ሲበላሽ](troubleshooting.md)።

የሚሰርዝ ተጠቃሚ ስህተት አይደለም። አንድ ሰው በመገናኛ ውስጥ ሰርዝ (Cancel) ሲነካ፣ መራጭ ወይም የማጋሪያ ሉህ ሲዘጋ፣ ጥሪው በPython `None` እና በNode `null` ይመልሳል። ሁልጊዜ ያረጋግጡት።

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

## በCtrl+C መሰረዝ

ጥሪ በሚጠብቅበት ጊዜ በተርሚናሉ ውስጥ Ctrl+C ን ይጫኑ፣ እና ጥሪውም ይሰረዛል፡ የተከፈተ መገናኛ ይዘጋል፣ ንግግር ይቆማል፣ ድረ-ገጽ መጫኑን ያቆማል። በPython ውስጥ የተለመደውን `KeyboardInterrupt` ያገኛሉ። `cove call` በ130 ይወጣል። የNode ፕሮግራም ሲያልቅ፣ ያልተጠናቀቁ ጥሪዎቹ ይሰረዛሉ።

እያንዳንዱ ዘዴ የጊዜ ገደብም አለው። ሲያልቅ፣ Cove ጥሪውን ይሰርዛል እና በ`timeout` ይከሽፋል። መገናኛዎች እና መራጮች እስከ አስር ደቂቃዎች ይጠብቃሉ፤ አብዛኛዎቹ ሌሎች ጥሪዎች 30 ሰከንዶች። ማጣቀሻው የእያንዳንዱን ዘዴ ገደብ ይዘረዝራል።

## ፈቃዶች

የግል ውሂብን የሚያነቡ ወይም ሃርድዌር የሚጠቀሙ ዘዴዎች ለመጀመሪያ ጊዜ የስርዓት ፈቃድ ያስፈልጋቸዋል፡ የቀን መቁጠሪያዎች፣ አስታዋሾች፣ እውቂያዎች፣ አካባቢ፣ ፎቶዎች፣ ካሜራ፣ ማይክሮፎን፣ የንግግር ማወቂያ፣ ማሳወቂያዎች፣ እንቅስቃሴ እና የአካል ብቃት፣ ብሉቱዝ፣ ጤና እና ማንቂያዎች። ማጣቀሻው እያንዳንዱ ዘዴ የትኛው ፈቃድ እንደሚያስፈልገው ይናገራል።

- የመጀመሪያው ጥሪ የስርዓቱን መጠየቂያ ያሳያል። ያንን የመጀመሪያ ጥሪ Cove በስክሪኑ ላይ ተከፍቶ ያድርጉት፣ ለምሳሌ ስክሪፕቱን አንድ ጊዜ ከአርታዒው በማስኬድ።
- ተጠቃሚው አይሆንም ካለ፣ ጥሪዎች በ`permission-denied` ይከሽፋሉ። ተጠቃሚው በቅንብሮች › መተግበሪያዎች › Cove ውስጥ ይለውጠዋል።
- አንዳንድ ቦታዎች የሚጠይቅ ዘዴ ብቻ አላቸው፣ ለምሳሌ `pim.calendar.requestAccess`። አያስፈልግዎትም፡ ማንኛውም ጥሪ ሲያስፈልግ ይጠይቃል።

በCove ውስጥ ያሉ ስክሪፕቶች የእርስዎ ናቸው፣ ስለዚህ Cove ለእያንዳንዱ ስክሪፕት እንደገና አይጠይቅም። iOS ለሁሉም Cove አንድ ጊዜ ይወስናል።

### የተርሚናሉ የአንድ ጊዜ ማጽደቅ

እርስዎ የጫኗቸውን ጥቅሎች ጨምሮ ማንኛውም የLinux ፕሮግራም በCove ተርሚናል ውስጥ መሮጥ ይችላል። ስለዚህ የተርሚናል ፕሮግራም (`cove call` ወይም እሱን የሚያስኬድ ፕሮግራም) ለመጀመሪያ ጊዜ አንድ ዓይነት የግል ውሂብ ሲያነብ፣ ለምሳሌ የቀን መቁጠሪያዎን ወይም አካባቢዎን፣ Cove ይጠይቅዎታል፡ "Allow terminal programs to use calendar?"። መልስዎ ለዚያ ዓይነት ውሂብ ይቀመጣል።

- በCove Python እና Cove Node (`python3`፣ `node`፣ የRun ቁልፍ) ውስጥ ያሉ ፕሮግራሞች ይህንን አያስፈልጋቸውም፤ ሌሎች የተርሚናል ፕሮግራሞች ብቻ ናቸው የሚያስፈልጋቸው።
- መልሶችዎን በ`cove call app.terminalAccess.list` ይመልከቱ። እንደገና እንዲጠየቁ በ`cove call app.terminalAccess.reset` ይርሷቸው።
- አይሆንም ካሉ፣ ጥሪው በ`permission-denied` ይከሽፋል። ጥያቄው Cove በስክሪኑ ላይ እንዲሆን ይፈልጋል፤ ያለ እሱ ጥሪው በ`needs-foreground` ይከሽፋል።

<a id="foreground-and-background"></a>

## ፊት ለፊት እና ዳራ

አንዳንድ ዘዴዎች በስክሪኑ ላይ አንድ ነገር ያሳያሉ፡ መገናኛዎች፣ ዝርዝሮች፣ መራጮች፣ የማጋሪያ ሉህ፣ ካሜራ፣ የፋይል ቅድመ-ዕይታዎች። አንዳንዶች በሌሎች ምክንያቶች Cove በስክሪኑ ላይ እንዲሆን ይፈልጋሉ፣ ለምሳሌ የአሁኑ አካባቢ። የሚሰሩት Cove በስክሪኑ ላይ ሲከፈት ብቻ ነው።

ስክሪፕቶች ያለ መስኮትም መሮጥ ይችላሉ፡ Coveን ከማይከፍት የShortcuts እርምጃ፣ በመነሻ ስክሪን መግብር ላይ ካለ ቁልፍ፣ ከመግብር የማደስ ስክሪፕት። እዚያ፣ እነዚያ ዘዴዎች በ`needs-foreground` ይከሽፋሉ። ሌላው ሁሉ ይሰራል፡ ማሳወቂያዎች፣ የቀን መቁጠሪያ (አንዴ ከተፈቀደ)፣ የቅንጥብ ሰሌዳ ጽሑፎች፣ Keychain፣ ፋይሎች፣ ከእይታ ውጭ ያሉ ድረ-ገጾች፣ መግብሮች።

ከመጥራትዎ በፊት ያረጋግጡ። `app.capabilities.get` ለእያንዳንዱ ዘዴ እዚህ እና አሁን መጠቀም ይቻል እንደሆነ እና ለምን እንዳልሆነ ይመልሳል፡

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

ምክንያቱ `device` (ይህ መሣሪያ የለውም)፣ `os` (አዲስ iOS ይፈልጋል)፣ `needs-foreground` (Cove በስክሪኑ ላይ የለም) ወይም `entry` (ይህ የማስኬጃ መንገድ ሊጠቀምበት አይችልም) ነው። ከተርሚናሉ `cove methods` ተመሳሳዩን ዝርዝር ያሳያል።

<a id="files-and-paths"></a>

## ፋይሎች እና መንገዶች

SDK ለእርስዎ የሚሰራቸው ፋይሎች ወደ `~/Cove SDK/<kind>` ይሄዳሉ፡ በተርሚናሉ መነሻ አቃፊ (`~`) ውስጥ ያለው የCove SDK አቃፊ፣ ይህም አርታዒው የትኛውም አቃፊ ቢከፈት Linux ሁልጊዜ አለው። በመተግበሪያው ውስጥ ነው፣ ስለዚህ የፋይሎች (Files) መተግበሪያ አያሳየውም፡ ፋይልን ለማስቀመጥ፣ ወደ Cove አቃፊ ወይም ፕሮጀክት ያዛውሩት፣ ወይም ተጠቃሚው በ`data.fileExport.save` እንዲያስቀምጠው ይፍቀዱ። ለምሳሌ፡

- `Photos`፡ የመረጧቸው ፎቶዎች፣ ወይም ከቤተ-መጽሐፍትዎ የቅርብ ጊዜዎቹ።
- `Camera`፡ ያነሷቸው ፎቶዎች እና ቪዲዮዎች።
- `Scans`፡ የተቃኙ የሰነድ ገጾች።
- `Imports`፡ በስርዓት ፋይል መራጭ የመረጧቸው ፋይሎች።
- `Clipboard`፡ ከቅንጥብ ሰሌዳው የመጡ ምስሎች።
- `Recordings`፡ የቀረጹት ድምጽ።

የድረ-ገጾች ቅጽበታዊ ገጽ እይታዎች (`web.screenshot`) እዚያም አቃፊ ያገኛሉ። ዘዴዎች የእያንዳንዱን ፋይል ሙሉ መንገድ ይመልሳሉ። የትኛውም አቃፊ ቢከፈት ተመሳሳዩ መንገድ በCove Python፣ Cove Node እና ተርሚናል ውስጥ ይሰራል። ከአሁን በኋላ በማይፈልጓቸው ጊዜ እነዚህን ፋይሎች ያዛውሩ ወይም ይሰርዙ።

ለአንድ ዘዴ የፋይል መንገድ ሲሰጡ፡

- ሙሉ መንገዶች በጣም አስተማማኝ ናቸው፡ በPython `os.path.abspath("notes.txt")`፣ በNode `path.resolve('notes.txt')`።
- በማጣቀሻው ውስጥ ዓይነታቸው `path` የሆኑ መለኪያዎች አንጻራዊ መንገድን እንደ የፕሮግራሙ የአሁኑ አቃፊ አንጻራዊ አድርገው ይወስዳሉ (ለ`cove call` የተርሚናሉ የአሁኑ አቃፊ)።
- ሌሎች የፋይል መለኪያዎች አንጻራዊ መንገድን እንደ የCove አቃፊ (Documents) አንጻራዊ አድርገው ያነባሉ፣ ለምሳሌ `Scripts/water.py`። በመግብር ቁልፍ፣ በማሳወቂያ ወይም በ`cove://run` አገናኝ የተሰየሙ ስክሪፕቶች በተመሳሳይ መንገድ ይሰራሉ።
- ከተርሚናሉ፣ ፋይሉ Cove በከፈተው አቃፊ ውስጥ መሆን አለበት (እንደ Cove የራሱ አቃፊ ወይም የከፈቱት ፕሮጀክት)፣ በLinux ውስጥ ብቻ (እንደ `/tmp`) አይደለም። የመነሻ አቃፊው `~` እንዲሁ ይሰራል፣ ከላይ ያሉት ፋይሎች ያሉበት ቦታ ነው።

## አሂድ ከየት እንደመጣ

ስክሪፕቶችዎ ከአርታዒው ውጭ ሊጀምሩ ይችላሉ፡ አገናኝ፣ የመነሻ ስክሪን መግብር ቁልፍ፣ የተነካ ማሳወቂያ፣ ወይም Shortcuts። ስክሪፕቱ እንዴት እንደጀመረ በ`cove.context` (Python) ወይም `context` (Node) ውስጥ ያገኛል። ከአካባቢ ተለዋዋጭ `COVE_CONTEXT` ይነበባል፣ ስለዚህ በሌሎች ቋንቋዎች ያሉ ፕሮግራሞችም ሊያነቡት ይችላሉ። ስክሪፕት በእጅ ሲያስኬዱ፣ ባዶ ነው።

| `source` | የተጀመረው በ | ሌሎች መስኮች |
| --- | --- | --- |
| `link` | የ`cove://run?script=...` አገናኝ | `url`, `input` |
| `x-callback-url` | ከሌላ መተግበሪያ የመጣ የ`cove://x-callback-url/run?script=...` አገናኝ | `url`, `input` |
| `notification` | በ`run` የተላከ ማሳወቂያን በመንካት | `notification`: `{ id, action }` |
| `widget` | የመግብር ቁልፍ፣ ወይም የማደስ ስክሪፕቱ | `widget`, `action` (`button` ወይም `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

አገናኞች፡

- `cove://run?script=Scripts/report.py&arg=today` ስክሪፕቱን በአዲስ ተርሚናል ውስጥ ያስኬዳል፣ ስለዚህ ውጤቱን ያያሉ። ለተጨማሪ ነጋሪ እሴቶች `arg` ን ይድገሙት፤ እንደ `sys.argv[1:]` ወይም `process.argv.slice(2)` ይደርሳሉ።
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` ያለ መስኮት ያስኬደዋል እና `x-success` ን በ`result=<output>` (`x-error` ሲከሽፍ በ`errorMessage=`) ይከፍታል። x-callback-url የሚናገሩ መተግበሪያዎች ሊጠቀሙበት ይችላሉ።
- አንድ አገናኝ ስክሪፕትን ለመጀመሪያ ጊዜ ሲሰይም፣ Cove እንዲያስኬደው ይጠይቃል። "Always Allow" ያንን ስክሪፕት ያስታውሳል።

ከShortcuts፣ የCove እርምጃዎች Run Shell Command፣ Run Python Code እና Run Python Script Coveን ሳይከፍቱ ስክሪፕትዎን ይጀምራሉ። ስክሪፕቱ የአቋራጩን ግብዓት በ`shortcuts.getInput` ያነባል እና የእርምጃውን ውጤት በ`shortcuts.setOutput` ያዘጋጃል። የ[Shortcuts መመሪያውን](guides/shortcuts.md) ይመልከቱ።

## ምን እንደሚሰራ ማረጋገጥ

- በተርሚናሉ ውስጥ `cove methods` እያንዳንዱን ዘዴ እና አሁን መጠቀም ይቻል እንደሆነ ይዘረዝራል።
- `app.capabilities.get` በስክሪፕት ውስጥ ተመሳሳዩን ይሰጣል፣ ከSDK ስሪት እና ከስርዓት ስሪት ጋር።
- የእያንዳንዱ ዘዴ ማጣቀሻ ግቤት የት እንደሚሰራ፣ የትኛው ፈቃድ እንደሚያስፈልገው፣ የጊዜ ገደቡን እና ያከለውን የCove ስሪት ይናገራል።

በራሱ በCove ላይ ለሚሰሩ ሰዎች፡ SDK በCove ምንጭ ኮድ `sdk/tests` ውስጥ ራስን መፈተሻ አለው። በሲሙሌተር ውስጥ በPython፣ Node እና ተርሚናል የሚችለውን እያንዳንዱን ዘዴ ያስኬዳል፣ እና አንድ ሰው ብቻ ሊያደርጋቸው የሚችላቸውን ፍተሻዎች ይዘረዝራል።

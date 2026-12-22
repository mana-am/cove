# መጀመር

የመጀመሪያው የ Cove SDK ስክሪፕትዎ ጥቂት ደቂቃዎችን ብቻ ይወስዳል፡ ማሳወቂያ ይልካል እና ጮክ ብሎ ሰላም ይላል። የሚያስፈልግዎ Cove ብቻ ነው፤ ሌላ ምንም አያስፈልግም፡ የ `cove` ሞጁል (ስክሪፕቶችዎ የሚያነጋግሩት የ Cove ክፍል) አብሮ የተገነባ ስለሆነ የሚጫን ምንም ነገር የለም።

## Python

በ Cove ውስጥ በከፈቱት ማንኛውም አቃፊ ውስጥ `hello.py` የሚባል ፋይል ይፍጠሩ፡

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

በአርታዒው ከላይ በስተቀኝ ያለውን ▶ (አሂድ) ይጫኑ፣ ወይም በ Cove ተርሚናል ውስጥ `python3 hello.py` ብለው ይተይቡ። ለመጀመሪያ ጊዜ፣ iOS Cove ማሳወቂያዎችን መላክ ይችል እንደሆነ ይጠይቃል፡ Allow የሚለውን ይንኩ። ከዚያም ማሳወቂያው ይታያል፣ መሣሪያዎም "Hello from Cove" ይላል።

በ Python ውስጥ እያንዳንዱ ጥሪ እስኪያልቅ ድረስ ይጠብቃል እና ውጤቱን ይመልሳል። ስሞች የታችኛው ሰረዝ (underscore) ይጠቀማሉ፣ እና እያንዳንዱ መለኪያ (ለጥሪው የሚሰጡት እሴት) ስም አለው፡ `title="..."`።

### Cove Python እና Linux Python

Cove ሁለት የ Python አካባቢዎችን ያካትታል፣ እና የ `cove` ሞጁል በሁለቱም ውስጥ ይሰራል፡

- **Cove Python (`python3`፣ `pip`፣ የ ▶ Run ቁልፍ፣ ኖትቡኮች እና Shortcuts)**፡ በመተግበሪያው ውስጥ በቀጥታ የሚሰራ Python 3.14 ነው። በሚሊሰከንዶች ውስጥ ይጀምራል፣ ከመስመር ውጭ ከ NumPy፣ pandas፣ Matplotlib፣ SciPy፣ scikit-learn፣ Pillow፣ Plotly፣ SymPy፣ `scene`፣ `audio`፣ `photos`፣ `coreml`፣ `pygame` እና `apple_fm_sdk` አብረው ተገንብተው ይሰራል፣ እንዲሁም `pip install` በመጠቀም ንጹህ የ Python ጥቅሎችን እንዲጭኑ ያስችልዎታል።
- **Linux Python (`python3-linux`፣ `pip-linux`፣ ወይም `COVE_PYTHON_DISABLE=1`)**፡ በ Cove ተርሚናል አካባቢ ውስጥ ያለው ሙሉ Linux Python ነው። አንድ ጥቅል ቤተኛ C/Rust ማጠናቀር ወይም የ Linux ስርዓት ቤተ-መጻሕፍት ሲፈልግ፣ ወይም ከ Cove አቃፊዎች ውጭ ካሉ ፋይሎች ጋር ሲሰሩ ይጠቀሙበት።

## JavaScript እና TypeScript

`hello.mjs` የሚባል ፋይል ይፍጠሩ፡

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (አሂድ) ይጫኑ፣ ወይም በተርሚናሉ ውስጥ `node hello.mjs` ብለው ይተይቡ። በ Node ውስጥ እያንዳንዱ ጥሪ Promise ይመልሳል፡ ይህም የ JavaScript "መልሱ ትንሽ ቆይቶ ይመጣል" የሚል መንገድ ነው። እሱን ለመጠበቅ ከጥሪው ፊት `await` ይጻፉ። መለኪያዎቹ አንድ ነገር (object) ናቸው፡ `{ title: '...' }`። የ `.mjs` መጨረሻ በፋይሉ አናት ላይ `await` እንዲጠቀሙ ያስችልዎታል። በ `.js` ፋይል ውስጥ፣ በ `async` ተግባር ውስጥ `const { notify } = require('cove')` ይጠቀሙ። TypeScript ይመርጣሉ? ፋይሉን `hello.ts` ይበሉት፡ Cove እንዳለ ያስኬደዋል፣ እና አርታዒው የእያንዳንዱን ዘዴ አይነቶች ያውቃል።

## ተርሚናል

በ Cove ተርሚናል ውስጥ ያለ ማንኛውም ፕሮግራም SDKውን በ `cove call` መጠቀም ይችላል፣ ስለዚህ ከ Bash፣ PHP፣ Ruby እና Linux ፕሮግራሞችም ይሰራል፡

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` የዘዴውን ሙሉ ስም እና መለኪያዎቹን እንደ JSON (እንደ ጽሑፍ የተጻፈ መረጃ፣ ለምሳሌ `{"text":"Hi"}`) ይወስዳል፣ እና ውጤቱን እንደ JSON ያትማል። ምንም ውጤት በማይኖርበት ጊዜ (`null`፣ ለምሳሌ Cancel ከተነካ በኋላ) ምንም አያትምም። `cove methods` እያንዳንዱን ዘዴ እና አሁን ጥቅም ላይ ሊውል ይችል እንደሆነ ይዘረዝራል።

## ጥያቄ ይጠይቁ

የመገናኛ ሳጥኖች (Dialogs) በተመሳሳይ መንገድ ይሰራሉ። ይህ ስክሪፕት ስምዎን ይጠይቃል እና ሰላምታ ይሰጥዎታል፡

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

Cancel ን ሲነኩ፣ ጥሪው በ Python ውስጥ `None` እና በ Node ውስጥ `null` ይመልሳል። ያ ስህተት አይደለም።

## አንድ ነገር ሲበላሽ

የማይሰራ ጥሪ ለምን እንደሆነ የሚገልጽ ኮድ ያለው ስህተት ያስነሳል፡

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

በጣም የተለመዱት ኮዶች፡ `permission-denied` (ለፈቃድ አይ ብለዋል፤ በ Settings › Apps › Cove ውስጥ ይቀይሩት) እና `needs-foreground` (ዘዴው በማያ ገጹ ላይ የሆነ ነገር ያሳያል፣ ስለዚህ Cove ክፍት መሆን አለበት)። እያንዳንዱ ኮድ፣ በቀላል ቃላት እና ምን ማድረግ እንዳለበት፡ [አንድ ነገር ሲበላሽ](troubleshooting.md)።

## ለመስራት ዝግጁ የሆኑ ምሳሌዎች

Cove ለእያንዳንዱ የ SDK ክፍል አጫጭር የምሳሌ ስክሪፕቶችን ይዞ ይመጣል። በ Cove ውስጥ **File › Open Examples** የሚለውን ይምረጡ (ወይም የ Cove አዶውን ነክተው ይያዙ እና **Examples & Courses** የሚለውን ይምረጡ)፣ የ `cove-sdk` አቃፊውን ይክፈቱ፣ ፋይል ይክፈቱ እና ▶ ይጫኑ። [ምሳሌዎች](examples.md) ሁሉንም ይዘረዝራል፣ እያንዳንዱ ምን እንደሚሰራ እና ሊጠይቅ የሚችለውን ፈቃድ ጨምሮ።

- `hello_device.py`፡ ከላይ ያሉት ስክሪፕቶች በአንድ ፋይል ውስጥ፡ የመሣሪያ መረጃ፣ ሊሰማዎት የሚችል መታ ማድረግ፣ ጮክ ብሎ የሚነበብ ዓረፍተ ነገር።
- `dialogs.py`፡ የጽሑፍ መስኮች፣ ዝርዝሮች፣ ቀኖች፣ ማንቂያዎች እና ባነሮች።
- `notifications.py`፡ ሲነኩት ስክሪፕቱን እንደገና የሚያስኬድ አዝራሮች ያሉት ማሳወቂያ።
- `device_status.sh`፡ ከ bash ተመሳሳዩን፣ በ `cove call` እና `jq`።

እያንዳንዱ ምሳሌ መሣሪያው የሌለውን ባህሪ (ሲሙሌተር ካሜራ የለውም) በአጭር መልእክት ያስተናግዳል፣ ስለዚህ ሁሉንም ማስኬድ ይችላሉ።

## ቀጣይ እርምጃዎች

- የመነሻ ማያ ገጽ መግብር ይፍጠሩ፡ [የውሃ መግብር](guides/water-widget.md)።
- በየቀኑ ጠዋት የዛሬውን ክስተቶች ያግኙ፡ [የጠዋት አጀንዳ](guides/morning-agenda.md)።
- ስክሪፕት ከ Shortcuts ወይም Siri ያስኬዱ፡ [Shortcuts](guides/shortcuts.md)።
- በ Apple የራሱ የ Python ጥቅል፣ ልክ በ Mac ላይ እንዳለው ተመሳሳይ ኮድ፣ በመሣሪያው ላይ ካለው የ Apple ሞዴል ጋር ይነጋገሩ፡ [የ Apple Python ጥቅል (apple_fm_sdk)](apple-foundation-models.md)።
- የ AI ረዳት ስክሪፕቶችን እንዲጽፍልዎ ያድርጉ፡ ከ Command Palette ውስጥ **Cove SDK: Add Instructions for AI to This Project** የሚለውን ያስኬዱ፣ ወይም [ከ AI ረዳቶች ጋር ይጠቀሙ](ai-assistants.md) የሚለውን ይመልከቱ።
- እነዚህን ሰነዶች ከ Cove ይክፈቱ፡ ከ Command Palette ወይም ከ Help ምናሌ ውስጥ **Cove SDK: Open Documentation** የሚለውን ያስኬዱ። በድረ-ገጹ ላይ በቋንቋዎ ይከፍታቸዋል፣ ወይም ከመስመር ውጭ ሲሆኑ በ Cove ውስጥ የተገነባውን የእንግሊዝኛ ቅጂ ይከፍታል።
- እያንዳንዱን ዘዴ ይመልከቱ፡ [ማጣቀሻ](reference/index.md)።

# የቅንጥብ ሰሌዳውን ጽሑፍ በመሣሪያው ሞዴል ማጠቃለል

`ai.local.generate` በመሣሪያው ላይ በሚሠራው የApple ሞዴል ለጥያቄ መልስ ይሰጣል። በዚህ መንገድ ስክሪፕት የቀዱትን ጽሑፍ አንብቦ ያጠቃልላል፣ ማጠቃለያውንም ወደ ቅንጥብ ሰሌዳው ይመልሳል። ሁሉም በመሣሪያዎ ላይ ያለ ኢንተርኔት ይሠራል።

## የሚሠሩት

ጽሑፍ ወይም ረጅም መልእክት ቀድተው ስክሪፕቱን ያስኪዱ። ማስጠንቀቂያ መስኮቱ በሦስት ዓረፍተ ነገሮች የተጻፈ ማጠቃለያ ያሳያል። Copyን ሲነኩ ማጠቃለያው በቅንጥብ ሰሌዳው ላይ ያለውን ጽሑፍ ይተካል።

## የሚያስፈልግዎት

- iOS ወይም iPadOS 26 ወይም ከዚያ በላይ፣ Apple Intelligenceን የሚደግፍ መሣሪያ እና Apple Intelligence በSettings ውስጥ በርቶ መሆን።
- Cove በማያ ገጹ ላይ ክፍት መሆን። ቅንጥብ ሰሌዳን ለማንበብና ማስጠንቀቂያ ለማሳየት ሁለቱም ይህን ይፈልጋሉ።
- ኢንተርኔትም ሆነ የAPI ቁልፍ አያስፈልግም። ምንም መረጃ ከመሣሪያው አይወጣም።

ሞዴሉ አነስተኛ ነው። ጽሑፍን ለማጠቃለል፣ በአዲስ መልክ ለመጻፍና ዝርዝሮችን ለማውጣት ይጠቅማል። ቀድሞ ማወቅ የሚጠይቁ እውነታዎችን ለመጠየቅ አይመችም።

## ሞዴሉ ዝግጁ መሆኑን ያረጋግጡ

```python
import cove

print(cove.ai.local.get_status())
```

ሞዴሉን መጠቀም ሲቻል `available` true ይሆናል። ካልተቻለ `reason` ምክንያቱን ይገልጻል። `os` ስርዓቱ ከ26 ያነሰ ስሪት ነው ማለት ሲሆን፣ `device` ችግሩ ከመሣሪያው ጋር መያያዙን ያሳያል። `detail` እንደ `appleIntelligenceNotEnabled` ወይም `modelNotReady` (ገና እየወረደ ነው) ያለ ዝርዝር ይጨምራል። `message` ለተጠቃሚው ማሳየት የሚችሉት ዓረፍተ ነገር ነው።

<a id="in-python"></a>

## ስክሪፕቱ በPython

በ`Scripts/summarize.py` ስም ያስቀምጡት።

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()` እና `cove.copy()` የ`cove.data.clipboard.read()` እና የ`cove.data.clipboard.write()` አጭር ስሞች ናቸው።
- `ui.alert` የተነካውን አዝራር ቦታ በቁጥር ይመልሳል። 0 የCopy አዝራር ነው። አዝራር ሳይመረጥ መስኮቱ ከተዘጋ `None` ይመልሳል።
- ጽሑፉ በ12,000 ቁምፊዎች ላይ ይቆረጣል። ሞዴሉ በአንድ ጊዜ ማንበብ የሚችለው መጠን ስለሚገደብ በጣም ረጅም ጽሑፍ ስህተት ያስከትላል።

<a id="in-node"></a>

## ስክሪፕቱ በNode

በ`Scripts/summarize.mjs` ስም ያስቀምጡት።

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## ስክሪፕቱን ያስኪዱ

ጽሑፍ ይቅዱ፣ ወደ Cove ይመለሱና Runን ይንኩ ወይም በተርሚናሉ ይህን ይጻፉ።

```sh
python3 Scripts/summarize.py
```

ስርዓቱ Cove ከሌላ መተግበሪያ እንዲለጥፍ ፈቃድ ሊጠይቅ ይችላል። Allow Pasteን ይንኩ።

## በተወሰነ መዋቅር የሚመለሱ ውጤቶች

`ai.local.generate_object` (በNode `ai.local.generateObject`) ውጤቱን በJSON Schema በተወሰነ መዋቅር ይመልሳል። ለምሳሌ ከአንድ መልእክት የሚከናወኑ ሥራዎችን ለማውጣት ይጠቅማል።

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

ውጤቱ ሁልጊዜ ይህንኑ መዋቅር ይከተላል። የእያንዳንዱ መስክ `description` ሞዴሉን ይመራል።

## ሊያጋጥሙ የሚችሉ ችግሮች

- `capability-unavailable`፦ ሞዴሉን እዚህ መጠቀም አይቻልም። `ai.local.getStatus()` ምክንያቱን ይገልጻል።
- `needs-foreground`፦ ቅንጥብ ሰሌዳን ለማንበብና ማስጠንቀቂያ ለማሳየት Cove በማያ ገጹ ላይ ክፍት መሆን አለበት። ስለዚህ ይህ ስክሪፕት ከመግብር አዝራር ወይም ከበስተጀርባ ከሚሠራ አቋራጭ አይሠራም። ጽሑፉን እንደ አቋራጭ ግቤት አስተላልፈው ማጠቃለያውን በማሳወቂያ ይላኩ።
- `invalid-input`፦ ጥያቄውና መልሱ ለሞዴሉ በጣም ረጅም ናቸው፣ ወይም ጽሑፉ ሞዴሉ በማይደግፈው ቋንቋ ነው (`status["languages"]` የሚደገፉትን ይዘረዝራል)።

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## ቀጣይ ደረጃዎች

- ዝግጁ ምሳሌዎችን በCove የምሳሌዎች `cove-sdk` አቃፊ ውስጥ ያገኛሉ። `web_summary.mjs` ድረ ገጽ ያጠቃልላል ወይም ሞዴሉ ለምን እንደማይገኝ ይገልጻል። `clipboard.mjs` የቀዱትን ጽሑፍ ያስተካክላል።
- ማጠቃለያውን ያለ ኢንተርኔት በ[ai.translate.translate](../reference/ai.md#ai.translate.translate) ይተርጉሙ።
- ማጠቃለያውን በድምፅ ለማንበብ `cove.speak(text=summary)`ን ይጠቀሙ።
- ድረ ገጾችን ለማጠቃለል [ድረ ገጽን በMarkdown ማስቀመጥ](save-web-page.md) ይመልከቱ።

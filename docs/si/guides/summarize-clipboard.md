# උපාංගයේ ආකෘතියෙන් ක්ලිප්බෝඩ් පෙළ සාරාංශ කරන්න

`ai.local.generate` විමසුමකට Apple හි උපාංගය තුළ ක්‍රියා කරන ආකෘතියෙන් පිළිතුරු දෙයි. ඒ නිසා පිටපත් කළ පෙළ කියවා, සාරාංශ කර, සාරාංශය යළි ක්ලිප්බෝඩ් එකට දමන්න ස්ක්‍රිප්ට් එකකට පුළුවන්. මේ සියල්ල අන්තර්ජාලය නැතිව උපාංගය තුළම සිදු වෙයි.

## ඔබ සාදන දේ

ලිපියක් හෝ දිගු පණිවිඩයක් පිටපත් කර ස්ක්‍රිප්ට් එක ධාවනය කරන්න. වාක්‍ය තුනක සාරාංශයක් දැනුම් කවුළුවක පෙන්වයි. Copy තට්ටු කළාම ක්ලිප්බෝඩ් එකේ පෙළ වෙනුවට සාරාංශය තැන්පත් වෙයි.

## ඔබට අවශ්‍ය දේ

- iOS හෝ iPadOS 26 හෝ ඊට පසු අනුවාදයක්, Apple Intelligence සඳහා සහාය දක්වන උපාංගයක් සහ Settings තුළ Apple Intelligence සක්‍රිය කර තිබීම.
- ක්ලිප්බෝඩ් එක කියවීමටත් දැනුම් කවුළුව පෙන්වීමටත් Cove තිරය මත විවෘතව තිබිය යුතුයි.
- ජාල සම්බන්ධතාවක් හෝ API යතුරක් අවශ්‍ය නැහැ. කිසිදු දත්තයක් උපාංගයෙන් පිටතට යන්නේ නැහැ.

මෙය කුඩා ආකෘතියක්. සාරාංශ කිරීමට, නැවත ලිවීමට සහ විස්තර උකහා ගැනීමට එය හොඳයි. මතකයෙන් කරුණු විමසීමට එතරම් සුදුසු නැහැ.

## ආකෘතිය තිබේදැයි බලන්න

```python
import cove

print(cove.ai.local.get_status())
```

භාවිත කළ හැකි නම් `available` සත්‍ය වෙයි. එසේ බැරි නම් `reason` හි `os` (පද්ධති අනුවාදය 26ට පෙර එකක්) හෝ `device` ලෙස හේතුව දක්වයි. `detail` තවත් විස්තර දෙයි. උදාහරණ ලෙස `appleIntelligenceNotEnabled` හෝ `modelNotReady` (තවම බාගත වෙමින් පවතියි). `message` යනු තිරයේ පෙන්විය හැකි වාක්‍යයකි.

<a id="in-python"></a>

## Python ස්ක්‍රිප්ට් එක

`Scripts/summarize.py` ලෙස සුරකින්න.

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

- `cove.paste()` සහ `cove.copy()` යනු `cove.data.clipboard.read()` සහ `cove.data.clipboard.write()` සඳහා කෙටි නම්.
- `ui.alert` තට්ටු කළ බොත්තමේ දර්ශකය ලබා දෙයි. ඒ අනුව 0 යනු Copy යි. බොත්තමක් තෝරන්නේ නැතිව කවුළුව වැසුවොත් `None` ලැබෙයි.
- පෙළ අක්ෂර 12,000කට සීමා කරයි. ආකෘතියට එකවර කියවිය හැකි ප්‍රමාණය සීමිත නිසා ඉතා දිගු පෙළ දෝෂ ඇති කරයි.

<a id="in-node"></a>

## Node ස්ක්‍රිප්ට් එක

`Scripts/summarize.mjs` ලෙස සුරකින්න.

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

## ධාවනය කරන්න

පෙළක් පිටපත් කර Cove වෙත මාරු වන්න. ඉන්පසු Run තට්ටු කරන්න හෝ ටර්මිනලයේ මෙය ඇතුළත් කරන්න.

```sh
python3 Scripts/summarize.py
```

වෙනත් යෙදුමකින් පිටපත් කළ දේ Cove වෙත ඇලවීමට පද්ධතිය අවසර ඉල්ලන්න පුළුවන්. Allow Paste තට්ටු කරන්න.

## ව්‍යුහගත පිළිතුරු

`ai.local.generate_object` (Node හි `ai.local.generateObject`) මඟින් JSON Schema එකකට ගැළපෙන දත්ත ලබාගත හැකියි. උදාහරණයක් ලෙස පණිවිඩයක සඳහන් කළ යුතු වැඩ ලැයිස්තුව ගන්න පුළුවන්.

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

පිළිතුර හැම විටම ඒ ව්‍යුහයට ගැළපෙයි. එක් එක් ගුණාංගයේ `description` ආකෘතියට මඟ පෙන්වයි.

## ඇතිවිය හැකි ගැටලු

- `capability-unavailable` දෝෂය ලැබෙන්නේ මෙහි ආකෘතිය භාවිත කළ නොහැකි විටයි. `ai.local.getStatus()` හේතුව දක්වයි.
- `needs-foreground` දෝෂය ලැබෙන්නේ ක්ලිප්බෝඩ් එකට සහ දැනුම් කවුළුවලට Cove තිරය මත අවශ්‍ය නිසයි. ඒ නිසා මේ ස්ක්‍රිප්ට් එක විජට් බොත්තමකින් හෝ පසුබිමේ ධාවනය වන කෙටිමඟකින් ධාවනය කළ නොහැකියි. පෙළ කෙටිමඟේ ආදානය ලෙස ලබා දී සාරාංශය දැනුම්දීමක් ලෙස යවන්න.
- `invalid-input` දෝෂය ලැබෙන්නේ විමසුම සහ පිළිතුර ආකෘතියට දිග වැඩි විට හෝ පෙළ ආකෘතිය සහාය නොදක්වන භාෂාවකින් තිබෙන විටයි (`status["languages"]` සහාය දක්වන භාෂා දක්වයි).

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## මීළඟ පියවර

- කෙළින්ම ධාවනය කළ හැකි උදාහරණ Cove හි Examples යටතේ `cove-sdk` ෆෝල්ඩරයේ තිබෙනවා. `web_summary.mjs` වෙබ් පිටුවක් සාරාංශ කරයි හෝ ආකෘතිය ලබාගත නොහැකි හේතුව කියයි. `clipboard.mjs` පිටපත් කළ පෙළ පිළිවෙළකට සකසයි.
- අන්තර්ජාලය නැතිව සාරාංශය පරිවර්තනය කිරීමට [ai.translate.translate](../reference/ai.md#ai.translate.translate) භාවිත කරන්න.
- හඬින් කියවීමට `cove.speak(text=summary)` භාවිත කරන්න.
- වෙබ් පිටු සාරාංශ කිරීමට [වෙබ් පිටුවක් Markdown ලෙස සුරකින්න](save-web-page.md) බලන්න.

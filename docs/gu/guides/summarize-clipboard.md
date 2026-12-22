# ઉપકરણ પર ચાલતા મૉડેલથી ક્લિપબોર્ડના લખાણનો સાર કાઢો

`ai.local.generate` Appleના ઉપકરણ પર ચાલતા મૉડેલ વડે પ્રૉમ્પ્ટનો જવાબ આપે છે. તેથી સ્ક્રિપ્ટ તમે કૉપી કરેલું લખાણ વાંચી શકે છે, તેનો સાર કાઢી શકે છે અને ક્લિપબોર્ડમાં મૂકી શકે છે. આ બધું ઉપકરણ પર જ અને ઑફલાઇન થાય છે.

## તમે શું બનાવશો

લેખ કે લાંબો મેસેજ કૉપી કરીને સ્ક્રિપ્ટ ચલાવો. ઍલર્ટમાં ત્રણ વાક્યનો સાર દેખાશે. Copy પર ટૅપ કરો એટલે ક્લિપબોર્ડમાં સાર આવી જશે.

## શું જોઈએ

- iOS કે iPadOS 26 અથવા પછીનું વર્ઝન, Apple Intelligenceને સપોર્ટ કરતું ઉપકરણ અને Settingsમાં Apple Intelligence ચાલુ હોવું જોઈએ.
- ક્લિપબોર્ડ વાંચવા અને ઍલર્ટ બતાવવા Cove સ્ક્રીન પર ખુલ્લી હોવી જોઈએ.
- ઇન્ટરનેટ કે API કીની જરૂર નથી. કોઈ માહિતી ઉપકરણની બહાર જતી નથી.

મૉડેલ નાનું છે. તે સાર કાઢવા, લખાણ ફરી લખવા અને વિગતો શોધવા માટે સારું છે. મૂળ લખાણમાં ન હોય એવી હકીકતો માટે તેની ક્ષમતા મર્યાદિત છે.

## મૉડેલ ઉપલબ્ધ છે કે કેમ તે તપાસો

```python
import cove

print(cove.ai.local.get_status())
```

મૉડેલ વાપરી શકાય ત્યારે `available`નું મૂલ્ય true હોય છે. બાકી વખતે `reason` કારણ બતાવે છે, જેમ કે `os` (સિસ્ટમનું વર્ઝન 26 કરતાં જૂનું છે) અથવા `device`. `detail`માં વધુ વિગતો મળે છે, જેમ કે `appleIntelligenceNotEnabled` અથવા `modelNotReady` (હજી ડાઉનલોડ થઈ રહ્યું છે). `message`માં બતાવી શકાય એવું વાક્ય મળે છે.

<a id="in-python"></a>

## Pythonમાં સ્ક્રિપ્ટ

તેને `Scripts/summarize.py` તરીકે સાચવો.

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

- `cove.paste()` અને `cove.copy()` અનુક્રમે `cove.data.clipboard.read()` અને `cove.data.clipboard.write()`નાં ટૂંકાં નામ છે.
- `ui.alert` ટૅપ કરેલા બટનનો ઇન્ડેક્સ આપે છે. અહીં 0 એટલે Copy. કોઈ બટન પસંદ કર્યા વિના ઍલર્ટ બંધ કરો તો `None` મળે છે.
- સ્ક્રિપ્ટ લખાણના પહેલા 12,000 અક્ષર લે છે. મૉડેલ એકસાથે મર્યાદિત લખાણ વાંચી શકે છે અને બહુ લાંબું લખાણ આપો તો ભૂલ આવે છે.

<a id="in-node"></a>

## Nodeમાં સ્ક્રિપ્ટ

તેને `Scripts/summarize.mjs` તરીકે સાચવો.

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

## સ્ક્રિપ્ટ ચલાવો

થોડું લખાણ કૉપી કરો, Coveમાં પાછા ફરો અને Run પર ટૅપ કરો અથવા ટર્મિનલમાં લખો.

```sh
python3 Scripts/summarize.py
```

સિસ્ટમ પૂછી શકે છે કે Cove બીજી ઍપમાંથી પેસ્ટ કરી શકે કે કેમ. Allow Paste પર ટૅપ કરો.

## નક્કી કરેલા માળખામાં જવાબ

`ai.local.generate_object` (Nodeમાં `ai.local.generateObject`) સાદા ટેક્સ્ટની જગ્યાએ JSON Schema મુજબ ડેટા આપે છે. દાખલા તરીકે, મેસેજમાંથી કરવાનાં કામની યાદી કાઢી શકો છો.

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

જવાબ હંમેશાં એ જ માળખામાં મળે છે. દરેક પ્રૉપર્ટીનું `description` મૉડેલને જણાવે છે કે તેમાં શું આપવું.

## શક્ય સમસ્યાઓ

- `capability-unavailable` એટલે અહીં મૉડેલ વાપરી શકાતું નથી. `ai.local.getStatus()` તેનું કારણ જણાવે છે.
- `needs-foreground` એટલે ક્લિપબોર્ડ અને ઍલર્ટ માટે Cove સ્ક્રીન પર ખુલ્લી હોવી જોઈએ. તેથી સ્ક્રિપ્ટ વિજેટના બટન કે બૅકગ્રાઉન્ડ શૉર્ટકટમાંથી ચાલી શકતી નથી. શૉર્ટકટના ઇનપુટ તરીકે લખાણ આપો અને સૂચનામાં સાર મોકલો.
- `invalid-input` એટલે પ્રૉમ્પ્ટ અને જવાબ મૉડેલ માટે બહુ લાંબા છે અથવા લખાણ એવી ભાષામાં છે જેને મૉડેલ સપોર્ટ કરતું નથી. `status["languages"]` સપોર્ટેડ ભાષાઓની યાદી આપે છે.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## આગળ શું?

- તરત ચલાવી શકાય એવાં ઉદાહરણો Coveના Examplesમાં `cove-sdk` ફોલ્ડરમાં છે. `web_summary.mjs` વેબપેજનો સાર કાઢે છે અથવા મૉડેલ કેમ ઉપલબ્ધ નથી તે જણાવે છે. `clipboard.mjs` કૉપી કરેલું લખાણ ગોઠવે છે.
- સારનો ઑફલાઇન અનુવાદ કરવા [ai.translate.translate](../reference/ai.md#ai.translate.translate) વાપરો.
- સાર અવાજમાં સાંભળવા `cove.speak(text=summary)` વાપરો.
- વેબપેજનો સાર કાઢવા [વેબપેજ Markdownમાં સાચવો](save-web-page.md) જુઓ.

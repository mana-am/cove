# ફોટામાંથી લખાણ કૉપી કરો

`media.photoPicker.pickSingle` વડે ફોટો પસંદ કરો. `media.scan.text` ઉપકરણ પર જ તેમાંનું લખાણ વાંચે છે. આમ, દસ લાઇનની સ્ક્રિપ્ટથી પાનાં, સાઇનબોર્ડ કે રસીદના ફોટામાંથી કૉપી કરી શકાય એવું લખાણ મળે છે.

## તમે શું બનાવશો

સ્ક્રિપ્ટ ચલાવીને ફોટો પસંદ કરો. તેમાંનું લખાણ પ્રિન્ટ થશે અને ક્લિપબોર્ડ પર કૉપી થશે.

## શું જોઈએ

- iPhone કે iPadની સ્ક્રીન પર Cove ખુલ્લું હોવું જોઈએ (ફોટો પસંદ કરવા માટે વિન્ડો ખૂલે છે).
- કોઈ પરવાનગી જરૂરી નથી. સિસ્ટમનું ફોટો પિકર ફક્ત તમે પસંદ કરેલો ફોટો આપે છે. લખાણ ઉપકરણ પર જ વંચાય છે, એટલે નેટવર્કની જરૂર નથી.

<a id="in-python"></a>

## Pythonમાં સ્ક્રિપ્ટ

તેને `Scripts/photo_text.py` તરીકે સાચવો.

```python
import sys

import cove

photo = cove.media.photo_picker.pick_single(type="image")
if photo is None:
    sys.exit("No photo picked.")

result = cove.media.scan.text(path=photo["path"])
if not result["text"]:
    sys.exit("No text found in the photo.")

print(result["text"])
cove.copy(text=result["text"])
cove.ui.toast(text=f"Copied {len(result['lines'])} lines", style="success")
```

- `pick_single` ફોટો `~/Cove SDK/Photos`માં કૉપી કરે છે અને `{path, type, width, height, ...}` આપે છે. પસંદગી રદ કરો તો `None` મળે છે.
- `scan.text` પરિણામે `{text, lines}` આપે છે. દરેક લાઇનમાં `text`, `confidence` (0થી 1) અને `box` હોય છે. `box` ચિત્રના ઉપરના ડાબા ખૂણાથી લાઇનનું સ્થાન અપૂર્ણાંકોમાં દર્શાવે છે.
- ફોટા ઘણી વાર HEIC ફૉર્મેટમાં હોય છે. `scan.text` HEIC, JPEG અને PNG વાંચે છે.

<a id="in-node"></a>

## Nodeમાં સ્ક્રિપ્ટ

તેને `Scripts/photo-text.mjs` તરીકે સાચવો.

```js
import { data, media, ui } from 'cove';

const photo = await media.photoPicker.pickSingle({ type: 'image' });
if (!photo) {
  console.error('No photo picked.');
  process.exit(1);
}

const result = await media.scan.text({ path: photo.path });
if (!result.text) {
  console.error('No text found in the photo.');
  process.exit(1);
}

console.log(result.text);
await data.clipboard.write({ text: result.text });
await ui.toast({ text: `Copied ${result.lines.length} lines`, style: 'success' });
```

## સ્ક્રિપ્ટ ચલાવો

સ્ક્રિપ્ટના એડિટરમાં Run પર ટૅપ કરો અથવા ટર્મિનલમાં લખો.

```sh
python3 Scripts/photo_text.py
```

Coveના ફોલ્ડરમાં પહેલેથી રહેલું ચિત્ર પણ ટર્મિનલમાંથી વાંચી શકો છો.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

સંપૂર્ણ પાથ અથવા Coveના ફોલ્ડર (Files ઍપમાં On My iPhone › Cove)ને સાપેક્ષ પાથ આપી શકો છો.

## વધુ સારાં પરિણામો

- ભાષાઓ ખબર હોય તો પસંદગીના ક્રમમાં `languages=["en-US", "zh-Hans"]` આપો. ડિફૉલ્ટ રૂપે ભાષાઓ આપમેળે ઓળખાય છે.
- મોટા, સ્પષ્ટ લખાણ માટે `level="fast"` ઝડપથી કામ કરે છે. નાના અક્ષરો માટે ડિફૉલ્ટ `accurate` વધુ સારું છે.
- મોડેલને જે લાઇનો વિશે પૂરતો ભરોસો હોય એ જ રાખો. `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## ચિત્ર મેળવવાની બીજી રીતો

- એકસાથે અનેક ફોટા મેળવવા `cove.media.photo_picker.pick(limit=0)` ચલાવો. તે યાદી આપે છે (0 એટલે મર્યાદા નથી).
- નવો ફોટો લેવા `cove.media.camera.take_photo()` ચલાવો. પહેલી વાર કૅમેરાની પરવાનગી માગશે.
- દસ્તાવેજ સ્કૅન કરવા `cove.media.scan.document()` ચલાવો. તે સિસ્ટમનું સ્કૅનર ખોલે છે, દરેક પાનું સીધું કરે છે અને ચિત્રોના પાથ ક્રમમાં આપે છે. દરેક પાથ `scan.text`ને આપો.
- સૌથી તાજેતરનો સ્ક્રીનશૉટ મેળવવા `cove.media.photo_library.get_latest(limit=1)` ચલાવો. તે પિકર ખોલ્યા વિના તાજેતરના ફોટા અને સ્ક્રીનશૉટ આપે છે. આખી ફોટો લાઇબ્રેરીની ઍક્સેસ જરૂરી હોવાથી સિસ્ટમ પહેલી વાર પરવાનગી માગે છે.
- ચિત્રમાંથી QR કોડ અને બારકોડ વાંચવા `cove.media.scan.barcode_in_image(path=...)` ચલાવો.

## કઈ સમસ્યાઓ આવી શકે

- `needs-foreground` ત્યારે મળે છે જ્યારે પિકર માટે Cove સ્ક્રીન પર ખુલ્લું હોવું જરૂરી હોય. પૃષ્ઠભૂમિમાં ચાલતા શૉર્ટકટમાંથી ફાઇલ આપીને ફક્ત `scan.text` કૉલ કરો. તેને વિન્ડોની જરૂર નથી.
- `invalid-input` એટલે પાથ કોઈ ફાઇલ દર્શાવતો નથી. સંપૂર્ણ પાથ અથવા Coveના ફોલ્ડરને સાપેક્ષ પાથ આપો.
- `permission-denied` ત્યારે જ મળે છે જ્યારે કૅમેરા, દસ્તાવેજ સ્કૅનર અથવા `photo_library.get_latest` માટેની ઍક્સેસ બંધ હોય. Settings › Apps › Coveમાં ઍક્સેસ ચાલુ કરો.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## આગળ શું કરવું

- Coveનાં ઉદાહરણોના `cove-sdk` ફોલ્ડરમાં તરત ચલાવી શકાય એવી `photo_text.py` છે. ત્યાંની `camera_and_photos.py` ફોટો લે છે, Photosમાં ચિત્ર સાચવે છે અને સૌથી તાજેતરનો સ્ક્રીનશૉટ શોધે છે.
- લખાણનો સારાંશ કે અનુવાદ મેળવો. [ક્લિપબોર્ડના લખાણનો સારાંશ](summarize-clipboard.md) અને [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- પરિણામ રિમાઇન્ડર તરીકે સાચવો. [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- સ્કૅનિંગની બધી મેથડ જુઓ. [મીડિયા સંદર્ભ](../reference/media.md#media.scan.text).

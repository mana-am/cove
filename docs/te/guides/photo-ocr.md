# ఫోటో నుంచి టెక్స్ట్ కాపీ చేయండి

`media.photoPicker.pickSingle`తో ఒక ఫోటో ఎంచుకోవచ్చు. `media.scan.text` దానిలోని టెక్స్ట్‌ను పరికరంలోనే చదువుతుంది. పేజీ, బోర్డు లేదా రసీదు ఫోటో నుంచి కాపీ చేయగల టెక్స్ట్ పొందడానికి పది లైన్ల స్క్రిప్ట్ చాలు.

## మీరు తయారుచేసేది

స్క్రిప్ట్ నడిపి ఫోటో ఎంచుకోండి. అందులోని టెక్స్ట్ ముద్రితమవుతుంది, క్లిప్‌బోర్డ్‌కు కాపీ అవుతుంది.

## మీకు కావాల్సినవి

- iPhone లేదా iPadలో Cove తెరపై తెరిచి ఉండాలి. ఫోటోను ఎంచుకోవడానికి విండో తెరుచుకుంటుంది.
- ప్రత్యేక అనుమతులు అక్కర్లేదు. సిస్టమ్ మీరు ఎంచుకున్న ఫోటోను మాత్రమే పంచుకుంటుంది. టెక్స్ట్ పరికరంలోనే చదువుతుంది కాబట్టి నెట్‌వర్క్ అక్కర్లేదు.

<a id="in-python"></a>

## Python స్క్రిప్ట్

`Scripts/photo_text.py`గా సేవ్ చేయండి.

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

- `pick_single` ఫోటోను `~/Cove SDK/Photos`లోకి కాపీ చేసి `{path, type, width, height, ...}` ఇస్తుంది. రద్దు చేస్తే `None` ఇస్తుంది.
- `scan.text` ఇచ్చే ఫలితం `{text, lines}`. ప్రతి లైన్‌లో `text`, `confidence` (0 నుంచి 1), `box` ఉంటాయి. చిత్రంలో ఎడమ పై మూల నుంచి ఆ లైన్ స్థానాన్ని `box` భిన్నాల రూపంలో సూచిస్తుంది.
- ఫోటోలు తరచుగా HEICలో ఉంటాయి. `scan.text` HEIC, JPEG, PNG చదవగలదు.

<a id="in-node"></a>

## Node స్క్రిప్ట్

`Scripts/photo-text.mjs`గా సేవ్ చేయండి.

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

## స్క్రిప్ట్ నడపడం

స్క్రిప్ట్ ఎడిటర్‌లో రన్ నొక్కండి లేదా టెర్మినల్‌లో ఇలా టైప్ చేయండి.

```sh
python3 Scripts/photo_text.py
```

Cove ఫోల్డర్‌లో ఇప్పటికే ఉన్న చిత్రాన్ని కూడా టెర్మినల్ నుంచి వాడవచ్చు.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

పూర్తి పాత్ లేదా Cove ఫోల్డర్‌కు (ఫైల్స్ యాప్‌లో నా iPhoneలో › Cove) సంబంధించిన రిలేటివ్ పాత్ ఇవ్వండి.

## మెరుగైన ఫలితాల కోసం

- భాషలు తెలిస్తే ప్రాధాన్య క్రమంలో `languages=["en-US", "zh-Hans"]` లాగా ఇవ్వండి. డిఫాల్ట్‌గా అవి ఆటోమేటిక్‌గా గుర్తించబడతాయి.
- పెద్దగా, స్పష్టంగా ఉన్న అక్షరాలకు `level="fast"` వేగంగా పనిచేస్తుంది. చిన్న అక్షరాలకు డిఫాల్ట్ `accurate` మెరుగైన ఫలితం ఇస్తుంది.
- మోడల్ నమ్మకంగా గుర్తించిన లైన్లను మాత్రమే ఉంచడానికి `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]` వాడండి.

## చిత్రాన్ని పొందే ఇతర మార్గాలు

- ఒకేసారి పలు ఫోటోలు కావాలంటే `cove.media.photo_picker.pick(limit=0)` వాడండి. అది జాబితాను ఇస్తుంది. 0 అంటే పరిమితి లేదు.
- కొత్త ఫోటో తీయడానికి `cove.media.camera.take_photo()` వాడండి. మొదటిసారి కెమెరా అనుమతి అడుగుతుంది.
- డాక్యుమెంట్ స్కాన్ చేయడానికి `cove.media.scan.document()` వాడండి. అది సిస్టమ్ డాక్యుమెంట్ స్కానర్‌ను తెరిచి, ప్రతి పేజీని సరిచేసి, చిత్రాల పాత్‌లను వరుసగా ఇస్తుంది. ఒక్కో పాత్‌ను `scan.text`కు ఇవ్వండి.
- తాజా స్క్రీన్‌షాట్ కోసం `cove.media.photo_library.get_latest(limit=1)` వాడండి. అది ఎంపిక విండో తెరవకుండా తాజా ఫోటోలు, స్క్రీన్‌షాట్‌లను ఇస్తుంది. మొత్తం ఫోటో లైబ్రరీకి యాక్సెస్ కావాలి కాబట్టి సిస్టమ్ మొదటిసారి అనుమతి అడుగుతుంది.
- చిత్రంలోని QR కోడ్‌లు, బార్‌కోడ్‌లను `cove.media.scan.barcode_in_image(path=...)` చదువుతుంది.

## ఎదురయ్యే సమస్యలు

- `needs-foreground` వస్తే ఎంపిక విండో కోసం Cove తెరపై ఉండాలి. నేపథ్యంలో నడిచే షార్ట్‌కట్ నుంచి ఒక ఫైల్ ఇచ్చి `scan.text` మాత్రమే పిలవండి. దానికి విండో అక్కర్లేదు.
- `invalid-input` వస్తే పాత్ ఏ ఫైల్‌నూ సూచించడం లేదు. పూర్తి పాత్ లేదా Cove ఫోల్డర్‌కు సంబంధించిన రిలేటివ్ పాత్ ఇవ్వండి.
- కెమెరా, డాక్యుమెంట్ స్కానర్ లేదా `photo_library.get_latest`కు యాక్సెస్ ఆఫ్‌లో ఉన్నప్పుడే `permission-denied` వస్తుంది. సెట్టింగ్‌లు › యాప్‌లు › Coveలో దాన్ని ఆన్ చేయండి.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## తర్వాత ఏం చేయవచ్చు?

- వెంటనే నడిపే వెర్షన్ కోసం Cove ఉదాహరణల్లోని `cove-sdk` ఫోల్డర్‌లో `photo_text.py` చూడండి. అదే ఫోల్డర్‌లోని `camera_and_photos.py` ఫోటో తీస్తుంది, ఫోటోల యాప్‌లో చిత్రాన్ని సేవ్ చేస్తుంది, తాజా స్క్రీన్‌షాట్‌ను కనుగొంటుంది.
- టెక్స్ట్‌ను సంక్షిప్తం చేయడానికి లేదా అనువదించడానికి [క్లిప్‌బోర్డ్ సారాంశం](summarize-clipboard.md), [ai.translate.translate](../reference/ai.md#ai.translate.translate) చూడండి.
- ఫలితాన్ని రిమైండర్‌గా సేవ్ చేయడానికి [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder) చూడండి.
- అన్ని స్కానింగ్ మెథడ్‌లకు [మీడియా రిఫరెన్స్](../reference/media.md#media.scan.text) చూడండి.

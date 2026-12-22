# फ़ोटो से टेक्स्ट कॉपी करें

`media.photoPicker.pickSingle` से फ़ोटो चुनें और `media.scan.text` से उसका टेक्स्ट डिवाइस पर ही पढ़ें। दस लाइनों की स्क्रिप्ट किसी पन्ने, साइनबोर्ड या रसीद की तस्वीर से ऐसा टेक्स्ट निकाल देती है जिसे आप कॉपी कर सकते हैं।

## आप क्या बनाएँगे

स्क्रिप्ट चलाएँ और फ़ोटो चुनें। उसका टेक्स्ट आउटपुट में दिखेगा और क्लिपबोर्ड पर कॉपी हो जाएगा।

## आपको क्या चाहिए

- iPhone या iPad की स्क्रीन पर Cove खुला होना चाहिए, क्योंकि फ़ोटो चुनने के लिए एक विंडो खुलती है।
- किसी अनुमति की ज़रूरत नहीं है। सिस्टम सिर्फ़ चुनी हुई फ़ोटो शेयर करता है। नेटवर्क की भी ज़रूरत नहीं है, क्योंकि टेक्स्ट डिवाइस पर ही पढ़ा जाता है।

<a id="in-python"></a>

## Python में स्क्रिप्ट

इसे `Scripts/photo_text.py` के नाम से सेव करें।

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

- `pick_single` फ़ोटो को `~/Cove SDK/Photos` में कॉपी करता है और `{path, type, width, height, ...}` लौटाता है। रद्द करने पर `None` मिलता है।
- `scan.text` से `{text, lines}` मिलता है। हर लाइन में `text`, `confidence` (0 से 1) और `box` होता है। `box` तस्वीर के ऊपरी बाएँ कोने से लाइन की जगह अनुपात में बताता है।
- फ़ोटो अक्सर HEIC में होती हैं। `scan.text`, HEIC, JPEG और PNG तीनों पढ़ सकता है।

<a id="in-node"></a>

## Node में स्क्रिप्ट

इसे `Scripts/photo-text.mjs` के नाम से सेव करें।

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

## स्क्रिप्ट चलाएँ

स्क्रिप्ट के एडिटर में Run पर टैप करें या टर्मिनल में यह लिखें।

```sh
python3 Scripts/photo_text.py
```

अगर तस्वीर पहले से Cove के फ़ोल्डर में है, तो टर्मिनल से यह कमांड चलाएँ।

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

पूरा पाथ दें या Cove के फ़ोल्डर के सापेक्ष पाथ दें (फ़ाइल ऐप में मेरे iPhone पर › Cove)।

## बेहतर नतीजे

- अगर भाषाएँ पता हैं, तो उन्हें पसंद के क्रम में दें, जैसे `languages=["en-US", "zh-Hans"]`। डिफ़ॉल्ट रूप से भाषाएँ अपने आप पहचानी जाती हैं।
- बड़े और साफ़ टेक्स्ट के लिए `level="fast"` तेज़ है। छोटे अक्षरों के लिए डिफ़ॉल्ट `accurate` बेहतर है।
- सिर्फ़ वे लाइनें रखें जिनके बारे में मॉडल को भरोसा है। `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`

## तस्वीर पाने के दूसरे तरीके

- एक साथ कई फ़ोटो चुनें। `cove.media.photo_picker.pick(limit=0)` एक सूची लौटाता है (0 का मतलब है कोई सीमा नहीं)।
- नई फ़ोटो लें। `cove.media.camera.take_photo()` पहली बार कैमरे की अनुमति माँगता है।
- दस्तावेज़ स्कैन करें। `cove.media.scan.document()` सिस्टम का दस्तावेज़ स्कैनर खोलता है, हर पन्ने को सीधा करता है और पन्नों की तस्वीरों के पाथ क्रम से लौटाता है। हर पाथ `scan.text` को दें।
- सबसे नया स्क्रीनशॉट पाएँ। `cove.media.photo_library.get_latest(limit=1)` चुनाव की विंडो खोले बिना सबसे नई फ़ोटो और स्क्रीनशॉट लौटाता है। इसे पूरी फ़ोटो लाइब्रेरी का ऐक्सेस चाहिए, इसलिए सिस्टम पहली बार अनुमति माँगता है।
- QR कोड और बारकोड पढ़ें। `cove.media.scan.barcode_in_image(path=...)` इन्हें तस्वीर से पढ़ता है।

## क्या समस्या आ सकती है

- `needs-foreground`: फ़ोटो चुनने के लिए Cove स्क्रीन पर खुला होना चाहिए। बैकग्राउंड में चलने वाले शॉर्टकट से फ़ाइल दें और सिर्फ़ `scan.text` कॉल करें। इसके लिए विंडो की ज़रूरत नहीं है।
- `invalid-input`: पाथ किसी फ़ाइल का नहीं है। पूरा पाथ दें या Cove के फ़ोल्डर के सापेक्ष पाथ दें।
- `permission-denied`: यह सिर्फ़ कैमरे, दस्तावेज़ स्कैनर या `photo_library.get_latest` के लिए आता है, जब ऐक्सेस बंद हो। सेटिंग्ज़ › ऐप्स › Cove में ऐक्सेस चालू करें।

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## आगे क्या करें

- चलाने के लिए तैयार `photo_text.py` स्क्रिप्ट Cove के उदाहरणों के `cove-sdk` फ़ोल्डर में है। वहीं मौजूद `camera_and_photos.py` फ़ोटो लेती है, तस्वीर को फ़ोटो ऐप में सेव करती है और सबसे नया स्क्रीनशॉट ढूँढती है।
- टेक्स्ट का सारांश बनाएँ या अनुवाद करें। [क्लिपबोर्ड का सारांश बनाएँ](summarize-clipboard.md) और [ai.translate.translate](../reference/ai.md#ai.translate.translate) देखें।
- नतीजे को रिमाइंडर के रूप में सेव करें। [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder) देखें।
- स्कैन करने के सभी मेथड [मीडिया रेफ़रेंस](../reference/media.md#media.scan.text) में देखें।

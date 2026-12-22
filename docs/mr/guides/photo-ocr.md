# फोटोमधला मजकूर कॉपी करा

`media.photoPicker.pickSingle` वापरून फोटो निवडा. `media.scan.text` त्यातला मजकूर डिव्हाइसवरच वाचते. अशा प्रकारे दहा ओळींच्या स्क्रिप्टमधून एखादे पान, पाटी किंवा पावती यांच्या फोटोतील मजकूर कॉपी करता येतो.

## तुम्ही काय बनवाल

स्क्रिप्ट चालवा आणि फोटो निवडा. त्यातला मजकूर प्रिंट होतो आणि क्लिपबोर्डवर कॉपी होतो.

## काय लागेल

- iPhone किंवा iPad च्या स्क्रीनवर Cove उघडे ठेवा (फोटो निवडण्यासाठी विंडो उघडते).
- कोणतीही परवानगी लागत नाही. सिस्टमचे फोटो पिकर केवळ तुम्ही निवडलेला फोटो शेअर करते. मजकूर डिव्हाइसवरच वाचला जात असल्याने नेटवर्कचीही गरज नाही.

<a id="in-python"></a>

## Python मधली स्क्रिप्ट

ती `Scripts/photo_text.py` या नावाने सेव्ह करा.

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

- `pick_single` फोटो `~/Cove SDK/Photos` मध्ये कॉपी करते आणि `{path, type, width, height, ...}` देते. निवड रद्द केल्यास `None` मिळते.
- `scan.text` कडून `{text, lines}` मिळते. प्रत्येक ओळीत `text`, `confidence` (0 ते 1) आणि `box` असतात. `box` चित्राच्या वरच्या डाव्या कोपऱ्यापासून ओळीचे स्थान अपूर्णांकांत दाखवतो.
- फोटो अनेकदा HEIC स्वरूपात असतात. `scan.text` HEIC, JPEG आणि PNG वाचते.

<a id="in-node"></a>

## Node मधली स्क्रिप्ट

ती `Scripts/photo-text.mjs` या नावाने सेव्ह करा.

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

## स्क्रिप्ट चालवा

स्क्रिप्टच्या एडिटरमध्ये Run वर टॅप करा किंवा टर्मिनलमध्ये पुढील कमांड लिहा.

```sh
python3 Scripts/photo_text.py
```

Cove च्या फोल्डरमध्ये आधीपासून असलेले चित्रही टर्मिनलमधून वाचता येते.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

पूर्ण पथ किंवा Cove च्या फोल्डरच्या (Files अ‍ॅपमधील On My iPhone › Cove) संदर्भात सापेक्ष पथ द्या.

## चांगल्या निकालांसाठी

- भाषा माहीत असतील तर प्राधान्यक्रमाने द्या, उदा. `languages=["en-US", "zh-Hans"]`. एरवी त्या आपोआप ओळखल्या जातात.
- मोठ्या, स्पष्ट मजकुरासाठी `level="fast"` लवकर काम करते. बारीक अक्षरांसाठी डीफॉल्ट `accurate` अधिक योग्य आहे.
- मॉडेलला खात्री असलेल्या ओळीच ठेवा. `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## चित्र मिळवण्याचे इतर मार्ग

- अनेक फोटो एकाच वेळी निवडण्यासाठी `cove.media.photo_picker.pick(limit=0)` वापरा. यातून यादी मिळते (0 म्हणजे मर्यादा नाही).
- नवा फोटो घेण्यासाठी `cove.media.camera.take_photo()` वापरा. पहिल्या वेळी कॅमेऱ्याची परवानगी मागितली जाते.
- दस्तऐवज स्कॅन करण्यासाठी `cove.media.scan.document()` वापरा. ही मेथड सिस्टमचा स्कॅनर उघडते, प्रत्येक पान सरळ करते आणि पानांच्या प्रतिमांचे पथ क्रमाने देते. प्रत्येक पथ `scan.text` ला द्या.
- सर्वांत अलीकडचा स्क्रीनशॉट मिळवण्यासाठी `cove.media.photo_library.get_latest(limit=1)` वापरा. पिकरशिवाय अलीकडचे फोटो आणि स्क्रीनशॉट मिळतात. संपूर्ण फोटो लायब्ररीचा अ‍ॅक्सेस लागतो, त्यामुळे सिस्टम पहिल्यांदा परवानगी मागते.
- चित्रातील QR कोड आणि बारकोड वाचण्यासाठी `cove.media.scan.barcode_in_image(path=...)` वापरा.

## कोणत्या अडचणी येऊ शकतात

- `needs-foreground` आल्यास पिकरसाठी Cove स्क्रीनवर उघडे ठेवा. बॅकग्राउंडमध्ये चालणाऱ्या शॉर्टकटमधून फाइल द्या आणि फक्त `scan.text` कॉल करा. त्याला विंडो लागत नाही.
- `invalid-input` म्हणजे दिलेला पथ कोणत्याही फाइलकडे निर्देश करत नाही. पूर्ण पथ किंवा Cove च्या फोल्डरच्या संदर्भात सापेक्ष पथ द्या.
- `permission-denied` फक्त कॅमेरा, दस्तऐवज स्कॅनर किंवा `photo_library.get_latest` चा अ‍ॅक्सेस बंद असेल तेव्हाच येतो. Settings › Apps › Cove मध्ये तो सुरू करा.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## पुढे काय

- Cove च्या उदाहरणांमधील `cove-sdk` फोल्डरमध्ये थेट चालवता येणारी `photo_text.py` आहे. तिथली `camera_and_photos.py` फोटो घेते, चित्र Photos मध्ये सेव्ह करते आणि सर्वांत अलीकडचा स्क्रीनशॉट शोधते.
- मजकुराचा सारांश किंवा भाषांतर मिळवा. [क्लिपबोर्डमधील मजकुराचा सारांश](summarize-clipboard.md) आणि [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- निकाल रिमाइंडर म्हणून सेव्ह करा. [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- स्कॅनिंगच्या सर्व मेथड पाहा. [मीडिया संदर्भ](../reference/media.md#media.scan.text).

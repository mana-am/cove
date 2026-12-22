# फोटोबाट पाठ कपी गर्नुहोस्

`media.photoPicker.pickSingle` ले फोटो छान्न दिन्छ र `media.scan.text` ले त्यसभित्रको पाठ डिभाइसमै पढ्छ। यसरी दस लाइनको स्क्रिप्टले पाना, सूचना पाटी वा रसिदको फोटोलाई कपी गर्न मिल्ने पाठमा बदल्छ।

## के बनाउनुहुन्छ

स्क्रिप्ट चलाएर फोटो छान्नुहोस्। त्यसमा भएको पाठ देखाइन्छ र क्लिपबोर्डमा कपी हुन्छ।

## के चाहिन्छ

- iPhone वा iPad मा स्क्रिनमा खुला रहेको Cove (फोटो छान्ने प्यानल छुट्टै विन्डो हो)।
- सिस्टमको फोटो चयन प्यानलले तपाईंले छानेको फोटो मात्र सेयर गर्छ, त्यसैले अनुमति चाहिँदैन। पाठ डिभाइसमै पढिने भएकाले नेटवर्क पनि चाहिँदैन।

<a id="in-python"></a>

## Python मा स्क्रिप्ट

यसलाई `Scripts/photo_text.py` नाममा सेभ गर्नुहोस्।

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

- `pick_single` ले फोटो `~/Cove SDK/Photos` मा कपी गर्छ र `{path, type, width, height, ...}` फर्काउँछ। रद्द गर्नुभयो भने `None` फर्काउँछ।
- `scan.text` ले `{text, lines}` फर्काउँछ। हरेक लाइनमा `text`, `confidence` (० देखि १ सम्म) र `box` हुन्छ। `box` ले फोटोको माथिल्लो बायाँ कुनाबाट अनुपातमा लाइनको स्थान जनाउँछ।
- फोटोहरू प्रायः HEIC ढाँचामा हुन्छन्। `scan.text` ले HEIC, JPEG र PNG पढ्छ।

<a id="in-node"></a>

## Node मा स्क्रिप्ट

यसलाई `Scripts/photo-text.mjs` नाममा सेभ गर्नुहोस्।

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

## स्क्रिप्ट चलाउनुहोस्

स्क्रिप्टको एडिटरमा Run थिच्नुहोस् वा टर्मिनलमा यो कमान्ड लेख्नुहोस्।

```sh
python3 Scripts/photo_text.py
```

Cove को फोल्डरमा पहिल्यै भएको फोटोमा पनि टर्मिनलबाट यो चल्छ।

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

पूरा पथ वा Cove को फोल्डरबाट सुरु हुने सापेक्ष पथ दिनुहोस् (Files एपमा On My iPhone › Cove)।

## राम्रो नतिजाका लागि

- भाषा थाहा छ भने प्राथमिकताको क्रममा दिनुहोस्, जस्तै `languages=["en-US", "zh-Hans"]`। भाषा नदिए स्वतः पहिचान हुन्छ।
- ठूला र स्पष्ट अक्षरका लागि `level="fast"` छिटो हुन्छ। साना अक्षरका लागि पूर्वनिर्धारित `accurate` राम्रो हुन्छ।
- मोडेलले विश्वासका साथ चिनेका लाइन मात्र राख्नुहोस्। `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`।

## फोटो लिने अरू तरिका

- एकैपटक धेरै फोटो छान्न `cove.media.photo_picker.pick(limit=0)` प्रयोग गर्नुहोस्। यसले सूची फर्काउँछ (० भनेको सीमा छैन)।
- नयाँ फोटो खिच्न `cove.media.camera.take_photo()` प्रयोग गर्नुहोस्। यसले पहिलो पटक क्यामेराको अनुमति माग्छ।
- कागजात स्क्यान गर्न `cove.media.scan.document()` प्रयोग गर्नुहोस्। यसले सिस्टमको स्क्यानर खोल्छ, हरेक पाना सोझ्याउँछ र पानाका तस्बिरहरूको पथ क्रमअनुसार फर्काउँछ। हरेक पथ `scan.text` लाई दिनुहोस्।
- सबैभन्दा नयाँ स्क्रिनसट लिन `cove.media.photo_library.get_latest(limit=1)` प्रयोग गर्नुहोस्। यसले छनोट प्यानल नखोली सबैभन्दा नयाँ फोटो र स्क्रिनसट फर्काउँछ। पूरै फोटो लाइब्रेरीमा पहुँच चाहिने भएकाले सिस्टमले पहिलो पटक अनुमति माग्छ।
- फोटोमा भएका QR कोड र बारकोड पढ्न `cove.media.scan.barcode_in_image(path=...)` प्रयोग गर्नुहोस्।

## आउन सक्ने समस्या

- `needs-foreground` आउँदा फोटो छान्न Cove स्क्रिनमा खुला हुनुपर्छ। पृष्ठभूमिमा चल्ने सर्टकटबाट फाइलको पथ दिएर `scan.text` मात्र कल गर्नुहोस्। त्यसलाई विन्डो चाहिँदैन।
- `invalid-input` आउँदा दिएको पथले कुनै फाइल जनाउँदैन। पूरा पथ वा Cove को फोल्डरबाट सुरु हुने सापेक्ष पथ दिनुहोस्।
- क्यामेरा, कागजात स्क्यानर वा `photo_library.get_latest` को पहुँच बन्द भएमा मात्र `permission-denied` आउँछ। Settings › Apps › Cove मा गएर पहुँच खोल्नुहोस्।

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## अब के गर्ने

- चलाउन तयार स्क्रिप्टका लागि Cove को Examples भित्रको `cove-sdk` फोल्डरमा `photo_text.py` खोल्नुहोस्। त्यहीँको `camera_and_photos.py` ले फोटो खिच्छ, Photos मा तस्बिर सेभ गर्छ र सबैभन्दा नयाँ स्क्रिनसट फेला पार्छ।
- पाठको सारांश बनाउन वा अनुवाद गर्न [क्लिपबोर्डको सारांश बनाउनुहोस्](summarize-clipboard.md) र [ai.translate.translate](../reference/ai.md#ai.translate.translate) हेर्नुहोस्।
- नतिजा रिमाइन्डरका रूपमा सेभ गर्न [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder) प्रयोग गर्नुहोस्।
- स्क्यान गर्ने सबै मेथडका लागि [मिडिया सन्दर्भ](../reference/media.md#media.scan.text) हेर्नुहोस्।

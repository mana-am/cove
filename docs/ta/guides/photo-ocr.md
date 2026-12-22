# படத்திலிருந்து உரையை நகலெடுங்கள்

`media.photoPicker.pickSingle` மூலம் படத்தைத் தேர்ந்தெடுக்கலாம். `media.scan.text` படத்திலுள்ள உரையைச் சாதனத்திலேயே படிக்கும். பக்கம், அறிவிப்புப் பலகை அல்லது ரசீது ஆகியவற்றின் படத்திலிருந்து நகலெடுக்கக்கூடிய உரையைப் பெற பத்து வரி ஸ்கிரிப்ட் போதும்.

## நீங்கள் உருவாக்குவது

ஸ்கிரிப்டை இயக்கிப் படத்தைத் தேர்ந்தெடுத்தால், படத்திலுள்ள உரை வெளியீட்டில் காட்டப்பட்டு கிளிப்போர்டுக்கு நகலெடுக்கப்படும்.

## உங்களுக்குத் தேவையானவை

- iPhone அல்லது iPad திரையில் Cove திறந்திருக்க வேண்டும் (படத் தேர்வி ஒரு சாளரத்தில் திறக்கும்).
- அனுமதி தேவையில்லை. நீங்கள் தேர்ந்தெடுத்த படத்தை மட்டுமே சாதனத்தின் படத் தேர்வி பகிரும். உரை சாதனத்திலேயே படிக்கப்படுவதால் இணைய இணைப்பும் தேவையில்லை.

<a id="in-python"></a>

## Python ஸ்கிரிப்ட்

`Scripts/photo_text.py` எனச் சேமியுங்கள்.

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

- `pick_single` படத்தை `~/Cove SDK/Photos` கோப்புறைக்கு நகலெடுத்து `{path, type, width, height, ...}` என்பதைத் தரும். ரத்துசெய்தால் `None` கிடைக்கும்.
- `scan.text` தருவது `{text, lines}`. ஒவ்வொரு வரியிலும் `text`, `confidence` (0 முதல் 1 வரை), `box` ஆகியவை இருக்கும். `box` படத்தின் மேல் இடது மூலையிலிருந்து வரியின் இருப்பிடத்தைப் பின்ன மதிப்புகளாகக் குறிக்கும்.
- படங்கள் பெரும்பாலும் HEIC வடிவில் இருக்கும். `scan.text` மூலம் HEIC, JPEG, PNG ஆகிய வடிவங்களைப் படிக்கலாம்.

<a id="in-node"></a>

## Node ஸ்கிரிப்ட்

`Scripts/photo-text.mjs` எனச் சேமியுங்கள்.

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

## இயக்குவது எப்படி?

ஸ்கிரிப்ட் எடிட்டரில் Run என்பதைத் தட்டுங்கள் அல்லது டெர்மினலில் இதை உள்ளிடுங்கள்:

```sh
python3 Scripts/photo_text.py
```

Cove கோப்புறையில் ஏற்கெனவே உள்ள படத்தையும் டெர்மினலிலிருந்து பயன்படுத்தலாம்:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

முழுப் பாதையையோ, Cove கோப்புறையை (கோப்புகள் ஆப்பில் எனது iPhone-இல் › Cove) அடிப்படையாகக் கொண்ட சார்புப் பாதையையோ தரலாம்.

## சிறந்த முடிவுகளைப் பெற

- மொழிகள் தெரிந்தால் விருப்ப வரிசையில் கொடுங்கள்: `languages=["en-US", "zh-Hans"]`. இயல்பாக மொழிகள் தானாகக் கண்டறியப்படும்.
- பெரிய, தெளிவான எழுத்துகளுக்கு `level="fast"` விரைவாகச் செயல்படும். சிறிய எழுத்துகளுக்கு இயல்புநிலையான `accurate` சிறந்தது.
- மாடல் அதிக நம்பிக்கையுடன் கண்டறிந்த வரிகளை மட்டும் வைத்துக்கொள்ளுங்கள்: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## படத்தைப் பெறுவதற்கான பிற வழிகள்

- ஒரே நேரத்தில் பல படங்களைத் தேர்ந்தெடுக்க `cove.media.photo_picker.pick(limit=0)` பயன்படுத்துங்கள். இது ஒரு பட்டியலைத் தரும் (0 என்றால் வரம்பு இல்லை).
- புதிய படமெடுக்க `cove.media.camera.take_photo()` பயன்படுத்துங்கள். முதல் முறை கேமராவுக்கு அனுமதி கேட்கும்.
- ஆவணத்தை ஸ்கேன் செய்ய `cove.media.scan.document()` பயன்படுத்துங்கள். இது சாதனத்தின் ஆவண ஸ்கேனரைத் திறந்து ஒவ்வொரு பக்கத்தையும் நேராக்கி, பக்கப் படங்களின் பாதைகளை வரிசையாகத் தரும். ஒவ்வொரு பாதையையும் `scan.text`-க்குக் கொடுங்கள்.
- சமீபத்திய ஸ்கிரீன்ஷாட்டைப் பெற `cove.media.photo_library.get_latest(limit=1)` பயன்படுத்துங்கள். இது தேர்வியைத் திறக்காமலேயே சமீபத்திய படங்களையும் ஸ்கிரீன்ஷாட்களையும் தரும். முழுப் படத் தொகுப்புக்கும் அணுகல் தேவை என்பதால் முதல் முறை சாதனம் அனுமதி கேட்கும்.
- படத்திலுள்ள QR குறியீடுகளையும் பார்கோடுகளையும் படிக்க `cove.media.scan.barcode_in_image(path=...)` பயன்படுத்துங்கள்.

## என்ன சிக்கல் வரலாம்?

- `needs-foreground`: படத் தேர்வியைப் பயன்படுத்த Cove திரையில் திறந்திருக்க வேண்டும். பின்னணியில் இயங்கும் ஷார்ட்கட்டிலிருந்து கோப்பைக் கொடுத்து `scan.text`-ஐ மட்டும் அழையுங்கள். அதற்குச் சாளரம் தேவையில்லை.
- `invalid-input`: பாதை கோப்பு எதையும் சுட்டவில்லை. முழுப் பாதையையோ Cove கோப்புறையை அடிப்படையாகக் கொண்ட சார்புப் பாதையையோ கொடுங்கள்.
- `permission-denied`: கேமரா, ஆவண ஸ்கேனர் அல்லது `photo_library.get_latest` ஆகியவற்றுக்கான அணுகல் முடக்கப்பட்டிருந்தால் மட்டும் இந்தப் பிழை வரும். அமைப்புகள் › ஆப்கள் › Cove என்பதில் அணுகலை இயக்குங்கள்.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## அடுத்து என்ன செய்யலாம்?

- உடனே இயக்கக்கூடிய பதிப்பு Cove-இன் Examples பகுதியில் உள்ள `cove-sdk` கோப்புறையில் `photo_text.py` என்ற பெயரில் உள்ளது. அதே கோப்புறையில் உள்ள `camera_and_photos.py` படம் எடுக்கும், படத்தை Photos-இல் சேமிக்கும், சமீபத்திய ஸ்கிரீன்ஷாட்டைக் கண்டறியும்.
- உரையைச் சுருக்கவோ மொழிபெயர்க்கவோ [கிளிப்போர்டு உரையைச் சுருக்குங்கள்](summarize-clipboard.md), [ai.translate.translate](../reference/ai.md#ai.translate.translate) ஆகியவற்றைப் பாருங்கள்.
- முடிவை நினைவூட்டலாகச் சேமிக்க [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder) பயன்படுத்துங்கள்.
- அனைத்து ஸ்கேன் மெத்தடுகளுக்கும் [மீடியா குறிப்பு](../reference/media.md#media.scan.text) பார்க்கவும்.

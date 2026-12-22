# शुरुआत करें

आपकी पहली Cove SDK स्क्रिप्ट बनाने में बस कुछ मिनट लगते हैं: यह एक सूचना भेजती है और ज़ोर से हैलो बोलती है। इसके लिए आपको सिर्फ़ Cove चाहिए और कुछ नहीं: `cove` मॉड्यूल (Cove का वह हिस्सा जिससे आपकी स्क्रिप्ट बात करती हैं) इसमें पहले से मौजूद है, इसलिए कुछ भी इंस्टॉल करने की ज़रूरत नहीं है।

## Python

Cove में खोले गए किसी भी फ़ोल्डर में `hello.py` नाम की एक फ़ाइल बनाएँ:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

एडिटर के ऊपरी दाएँ कोने में ▶ (चलाएँ) दबाएँ, या Cove के टर्मिनल में `python3 hello.py` टाइप करें। पहली बार, iOS पूछेगा कि क्या Cove सूचनाएँ भेज सकता है: अनुमति दें पर टैप करें। इसके बाद सूचना दिखाई देगी, और आपका डिवाइस "Hello from Cove" बोलेगा।

Python में हर कॉल पूरा होने तक इंतज़ार करती है और परिणाम वापस देती है। नामों में अंडरस्कोर का उपयोग होता है, और हर पैरामीटर (वह मान जो आप कॉल को देते हैं) नामित होता है: `title="..."`।

### Cove Python और Linux Python

Cove में दो Python एनवायरनमेंट शामिल हैं, और `cove` मॉड्यूल दोनों में काम करता है:

- **Cove Python (`python3`, `pip`, ▶ चलाएँ बटन, नोटबुक्स और शॉर्टकट)**: ऐप के अंदर नेटिव रूप से चलने वाला Python 3.14। यह मिलीसेकंड में शुरू होता है, पहले से मौजूद NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` और `apple_fm_sdk` के साथ ऑफ़लाइन काम करता है, और आपको `pip install` से प्योर-Python पैकेज इंस्टॉल करने देता है।
- **Linux Python (`python3-linux`, `pip-linux`, या `COVE_PYTHON_DISABLE=1`)**: Cove के टर्मिनल एनवायरनमेंट के अंदर पूरा Linux Python। इसका उपयोग तब करें जब किसी पैकेज को नेटिव C/Rust कंपाइलेशन या Linux सिस्टम लाइब्रेरीज़ की ज़रूरत हो, या जब Cove के फ़ोल्डरों के बाहर की फ़ाइलों पर काम करना हो।

## JavaScript और TypeScript

`hello.mjs` नाम की एक फ़ाइल बनाएँ:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (चलाएँ) दबाएँ, या टर्मिनल में `node hello.mjs` टाइप करें। Node में हर कॉल एक Promise लौटाती है: JavaScript का यह कहने का तरीका कि "जवाब थोड़ी देर बाद आएगा"। उसका इंतज़ार करने के लिए कॉल के आगे `await` लिखें। पैरामीटर एक ऑब्जेक्ट होते हैं, `{ title: '...' }`। `.mjs` एक्सटेंशन आपको फ़ाइल के शीर्ष पर `await` उपयोग करने देता है। `.js` फ़ाइल में, किसी `async` फ़ंक्शन के अंदर `const { notify } = require('cove')` का उपयोग करें। TypeScript पसंद करते हैं? फ़ाइल का नाम `hello.ts` रखें: Cove इसे वैसे ही चलाता है, और एडिटर को हर मेथड के टाइप पता होते हैं।

## टर्मिनल

Cove के टर्मिनल में कोई भी प्रोग्राम `cove call` के साथ SDK का उपयोग कर सकता है, इसलिए यह Bash, PHP, Ruby और Linux प्रोग्राम से भी काम करता है:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` मेथड का पूरा नाम और उसके पैरामीटर JSON (टेक्स्ट के रूप में लिखा गया डेटा, जैसे `{"text":"Hi"}`) के रूप में लेता है, और परिणाम को JSON के रूप में प्रिंट करता है। जब कोई परिणाम नहीं होता (`null`, उदाहरण के लिए रद्द करने के बाद), तो यह कुछ भी प्रिंट नहीं करता। `cove methods` हर मेथड की सूची दिखाता है और बताता है कि क्या उसे अभी उपयोग किया जा सकता है।

## एक प्रश्न पूछें

डायलॉग भी इसी तरह काम करते हैं। यह स्क्रिप्ट आपका नाम पूछती है और आपका अभिवादन करती है:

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

जब आप रद्द करें पर टैप करते हैं, तो कॉल Python में `None` और Node में `null` लौटाती है। यह कोई त्रुटि नहीं है।

## जब कुछ गलत हो जाए

जो कॉल काम नहीं करती, वह एक कोड के साथ त्रुटि देती है जो बताती है कि ऐसा क्यों हुआ:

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

सबसे आम कोड: `permission-denied` (आपने किसी अनुमति के लिए मना कर दिया; इसे सेटिंग्ज़ › ऐप्स › Cove में बदलें) और `needs-foreground` (मेथड स्क्रीन पर कुछ दिखाता है, इसलिए Cove का खुला होना ज़रूरी है)। हर कोड, सरल शब्दों में और क्या करना है इसके साथ: [जब कुछ गलत हो जाए](troubleshooting.md)।

## चलाने के लिए तैयार उदाहरण

Cove में SDK के हर हिस्से के लिए छोटी उदाहरण स्क्रिप्ट शामिल हैं। Cove में **फ़ाइल › उदाहरण खोलें** चुनें (या Cove के आइकन को दबाकर रखें और **उदाहरण और कोर्स** चुनें), `cove-sdk` फ़ोल्डर खोलें, एक फ़ाइल खोलें और ▶ दबाएँ। [उदाहरण](examples.md) में उन सभी की सूची है, साथ ही यह भी कि हर एक क्या करता है और किस अनुमति की माँग कर सकता है।

- `hello_device.py`: ऊपर दी गई स्क्रिप्ट एक ही फ़ाइल में: डिवाइस की जानकारी, एक टैप जिसे आप महसूस कर सकते हैं, ज़ोर से बोला गया एक वाक्य।
- `dialogs.py`: टेक्स्ट फ़ील्ड, सूचियाँ, तारीख़ें, अलर्ट और बैनर।
- `notifications.py`: बटन वाली एक सूचना, जिस पर टैप करने से स्क्रिप्ट फिर से चलती है।
- `device_status.sh`: यही सब bash से, `cove call` और `jq` के साथ।

हर उदाहरण किसी ऐसे फ़ीचर को, जो डिवाइस में नहीं है (जैसे सिम्युलेटर में कैमरा नहीं होता), एक छोटे संदेश के साथ संभालता है, इसलिए आप उन सभी को चला सकते हैं।

## अगले कदम

- होम स्क्रीन विजेट बनाएँ: [वॉटर विजेट](guides/water-widget.md)।
- हर सुबह आज के ईवेंट प्राप्त करें: [सुबह का एजेंडा](guides/morning-agenda.md)।
- शॉर्टकट या Siri से स्क्रिप्ट चलाएँ: [शॉर्टकट](guides/shortcuts.md)।
- Apple के अपने Python पैकेज से Apple के ऑन-डिवाइस मॉडल से बात करें, बिल्कुल Mac जैसे कोड के साथ: [Apple का Python पैकेज (apple_fm_sdk)](apple-foundation-models.md)।
- किसी AI असिस्टेंट से अपने लिए स्क्रिप्ट लिखवाएँ: कमांड पैलेट से **Cove SDK: Add Instructions for AI to This Project** चलाएँ, या [AI असिस्टेंट के साथ उपयोग करें](ai-assistants.md) देखें।
- Cove से ये दस्तावेज़ खोलें: कमांड पैलेट या सहायता मेनू से **Cove SDK: Open Documentation** चलाएँ। यह उन्हें वेबसाइट पर आपकी भाषा में खोलता है, या ऑफ़लाइन होने पर Cove में मौजूद अंग्रेज़ी प्रति खोलता है।
- हर मेथड देखें: [संदर्भ](reference/index.md)।

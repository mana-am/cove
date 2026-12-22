# सुरुवात करा

तुमची पहिली Cove SDK स्क्रिप्ट तयार करायला काही मिनिटे लागतात: ती एक नोटिफिकेशन पाठवते आणि मोठ्याने हॅलो म्हणते. तुम्हाला फक्त Cove हवे आहे, बाकी काही नाही: `cove` मॉड्यूल (Cove चा तो भाग ज्याच्याशी तुमच्या स्क्रिप्ट्स संवाद साधतात) आधीपासूनच अंगभूत आहे, त्यामुळे काहीही इन्स्टॉल करण्याची गरज नाही.

## Python

Cove मध्ये उघडलेल्या कोणत्याही फोल्डरमध्ये `hello.py` नावाची फाइल तयार करा:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

एडिटरच्या वरच्या उजव्या कोपऱ्यातील ▶ (Run) दाबा, किंवा Cove च्या टर्मिनलमध्ये `python3 hello.py` टाइप करा. पहिल्यांदा, iOS विचारते की Cove नोटिफिकेशन्स पाठवू शकते का: Allow वर टॅप करा. त्यानंतर नोटिफिकेशन दिसते आणि तुमचे डिव्हाइस "Hello from Cove" म्हणते.

Python मध्ये प्रत्येक कॉल पूर्ण होईपर्यंत थांबतो आणि निकाल परत देतो. नावांमध्ये अंडरस्कोअर वापरले जातात आणि प्रत्येक पॅरामीटरला (तुम्ही कॉलला दिलेली किंमत) नाव असते: `title="..."`.

### Cove Python आणि Linux Python

Cove मध्ये दोन Python एन्व्हायर्नमेंट्स आहेत, आणि `cove` मॉड्यूल दोन्हीमध्ये काम करते:

- **Cove Python (`python3`, `pip`, ▶ Run बटण, नोटबुक्स आणि शॉर्टकट्स)**: अ‍ॅपमध्येच नेटिव्हली चालणारे Python 3.14. हे काही मिलीसेकंदांत सुरू होते, NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` आणि `apple_fm_sdk` आधीपासूनच अंगभूत असल्याने ऑफलाइन काम करते, आणि `pip install` ने प्युअर-Python पॅकेजेस इन्स्टॉल करू देते.
- **Linux Python (`python3-linux`, `pip-linux`, किंवा `COVE_PYTHON_DISABLE=1`)**: Cove च्या टर्मिनल एन्व्हायर्नमेंटमधील संपूर्ण Linux Python. जेव्हा एखाद्या पॅकेजला नेटिव्ह C/Rust कंपायलेशन किंवा Linux सिस्टीम लायब्ररींची गरज असते, किंवा Cove च्या फोल्डर्सबाहेरील फाइल्सवर काम करायचे असते, तेव्हा हे वापरा.

## JavaScript आणि TypeScript

`hello.mjs` नावाची फाइल तयार करा:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (Run) दाबा, किंवा टर्मिनलमध्ये `node hello.mjs` टाइप करा. Node मध्ये प्रत्येक कॉल एक Promise परत करतो: "उत्तर थोड्या वेळाने येईल" हे सांगण्याची JavaScript ची पद्धत. उत्तराची वाट पाहण्यासाठी कॉलच्या आधी `await` लिहा. पॅरामीटर्स एक ऑब्जेक्ट असतात, `{ title: '...' }`. `.mjs` एन्डमुळे तुम्ही फाइलच्या सुरुवातीला `await` वापरू शकता. `.js` फाइलमध्ये, `async` फंक्शनच्या आत `const { notify } = require('cove')` वापरा. TypeScript आवडते का? फाइलला `hello.ts` नाव द्या: Cove ती जशी आहे तशीच चालवते, आणि एडिटरला प्रत्येक मेथडचे प्रकार माहीत असतात.

## टर्मिनल

Cove च्या टर्मिनलमधील कोणताही प्रोग्राम `cove call` वापरून SDK वापरू शकतो, त्यामुळे हे Bash, PHP, Ruby आणि Linux प्रोग्राम्समधूनही काम करते:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` मेथडचे पूर्ण नाव आणि तिचे पॅरामीटर्स JSON स्वरूपात (मजकूर म्हणून लिहिलेला डेटा, जसे की `{"text":"Hi"}`) घेते आणि निकाल JSON म्हणून प्रिंट करते. जेव्हा कोणताही निकाल नसतो (`null`, उदाहरणार्थ Cancel केल्यानंतर), तेव्हा ते काहीही प्रिंट करत नाही. `cove methods` प्रत्येक मेथडची यादी देते आणि ती आत्ता वापरता येते की नाही हे दाखवते.

## प्रश्न विचारा

डायलॉग्सही त्याच प्रकारे काम करतात. ही स्क्रिप्ट तुमचे नाव विचारते आणि तुम्हाला शुभेच्छा देते:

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

जेव्हा तुम्ही Cancel वर टॅप करता, तेव्हा कॉल Python मध्ये `None` आणि Node मध्ये `null` परत करतो. ती एरर नाही.

## जेव्हा काहीतरी चुकते

काम न करणारा कॉल एका कोडसह एरर देतो जो कारण सांगतो:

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

सर्वात सामान्य कोड्स: `permission-denied` (तुम्ही एखाद्या परवानगीला नाही म्हटले; Settings › Apps › Cove मध्ये ते बदला) आणि `needs-foreground` (मेथड स्क्रीनवर काहीतरी दाखवते, त्यामुळे Cove उघडे असणे आवश्यक आहे). प्रत्येक कोड, सोप्या शब्दांत आणि काय करावे यासह: [जेव्हा काहीतरी चुकते](troubleshooting.md).

## चालवण्यासाठी तयार उदाहरणे

Cove मध्ये SDK च्या प्रत्येक भागासाठी लहान उदाहरण स्क्रिप्ट्स आहेत. Cove मध्ये **File › Open Examples** निवडा (किंवा Cove च्या आयकॉनवर टच करून धरून ठेवा आणि **Examples & Courses** निवडा), `cove-sdk` फोल्डर उघडा, एक फाइल उघडा आणि ▶ दाबा. [उदाहरणे](examples.md) मध्ये त्या सर्वांची यादी आहे, प्रत्येक उदाहरण काय करते आणि ते कोणती परवानगी मागू शकते हे दिले आहे.

- `hello_device.py`: वरील स्क्रिप्ट्स एकाच फाइलमध्ये: डिव्हाइसची माहिती, तुम्हाला जाणवेल असा टॅप, मोठ्याने बोललेले वाक्य.
- `dialogs.py`: टेक्स्ट फील्ड्स, याद्या, तारखा, अलर्ट्स आणि बॅनर्स.
- `notifications.py`: बटणांसह एक नोटिफिकेशन जे टॅप केल्यावर स्क्रिप्ट पुन्हा चालवते.
- `device_status.sh`: तेच bash मधून, `cove call` आणि `jq` सह.

डिव्हाइसमध्ये नसलेले फीचर (सिम्युलेटरमध्ये कॅमेरा नसतो) प्रत्येक उदाहरण एका लहान मेसेजसह हाताळते, त्यामुळे तुम्ही ती सर्व चालवू शकता.

## पुढील पायऱ्या

- होम स्क्रीन विजेट बनवा: [वॉटर विजेट](guides/water-widget.md).
- दररोज सकाळी आजचे इव्हेंट्स मिळवा: [सकाळचा अजेंडा](guides/morning-agenda.md).
- शॉर्टकट्स किंवा सिरीमधून स्क्रिप्ट चालवा: [शॉर्टकट्स](guides/shortcuts.md).
- Apple च्या स्वतःच्या Python पॅकेजसह Apple च्या ऑन-डिव्हाइस मॉडेलशी संवाद साधा, Mac सारखाच कोड: [Apple चे Python पॅकेज (apple_fm_sdk)](apple-foundation-models.md).
- AI असिस्टंटला तुमच्यासाठी स्क्रिप्ट्स लिहू द्या: Command Palette मधून **Cove SDK: Add Instructions for AI to This Project** चालवा, किंवा [AI असिस्टंट्ससह वापरा](ai-assistants.md) पहा.
- Cove मधून ही डॉक्स उघडा: Command Palette किंवा Help मेनूमधून **Cove SDK: Open Documentation** चालवा. ते वेबसाइटवर तुमच्या भाषेत उघडते, किंवा तुम्ही ऑफलाइन असताना Cove मध्ये अंगभूत असलेली इंग्रजी प्रत उघडते.
- प्रत्येक मेथड पहा: [संदर्भ](reference/index.md).

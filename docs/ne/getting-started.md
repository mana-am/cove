# सुरुवात गर्नुहोस्

तपाईंको पहिलो Cove SDK स्क्रिप्टले केही मिनेट मात्र लिन्छ: यसले सूचना पठाउँछ र ठूलो स्वरमा नमस्ते भन्छ। तपाईंलाई Cove बाहेक अरू केही चाहिँदैन: `cove` मोड्युल (तपाईंको स्क्रिप्टहरूले कुरा गर्ने Cove को भाग) भित्रै बनेको छ, त्यसैले केही इन्स्टल गर्नुपर्दैन।

## Python

तपाईंले Cove मा खोल्नुभएको कुनै पनि फोल्डरमा `hello.py` नामको फाइल बनाउनुहोस्:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

एडिटरको माथि दायाँपट्टि रहेको ▶ (Run) थिच्नुहोस्, वा Cove को टर्मिनलमा `python3 hello.py` टाइप गर्नुहोस्। पहिलो पटक, iOS ले Cove लाई सूचनाहरू पठाउन अनुमति दिने कि नदिने भनेर सोध्छ: Allow मा ट्याप गर्नुहोस्। त्यसपछि सूचना देखिन्छ, र तपाईंको डिभाइसले "Hello from Cove" भन्छ।

Python मा प्रत्येक कल पूरा नहुन्जेल पर्खन्छ र नतिजा फिर्ता दिन्छ। नामहरूमा अन्डरस्कोर प्रयोग गरिन्छ, र प्रत्येक प्यारामिटर (तपाईंले कललाई दिने मान) नाम दिइएको हुन्छ: `title="..."`।

### Cove Python र Linux Python

Cove मा दुईवटा Python वातावरणहरू समावेश छन्, र `cove` मोड्युल दुवैमा काम गर्छ:

- **Cove Python (`python3`, `pip`, ▶ Run बटन, नोटबुकहरू र Shortcuts)**: एप भित्रै नेटिभ रूपमा चल्ने Python 3.14। यो मिलिसेकेन्डमा सुरु हुन्छ, NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` र `apple_fm_sdk` पहिले नै भित्रै बनेका हुनाले अफलाइन काम गर्छ, र तपाईंलाई `pip install` बाट प्योर-Python प्याकेजहरू इन्स्टल गर्न दिन्छ।
- **Linux Python (`python3-linux`, `pip-linux`, वा `COVE_PYTHON_DISABLE=1`)**: Cove को टर्मिनल वातावरण भित्रको पूर्ण Linux Python। जब कुनै प्याकेजलाई नेटिभ C/Rust कम्पाइलेसन वा Linux प्रणाली लाइब्रेरीहरू चाहिन्छ, वा Cove को फोल्डरहरू बाहिरका फाइलहरूसँग काम गर्दा यो प्रयोग गर्नुहोस्।

## JavaScript र TypeScript

`hello.mjs` नामको फाइल बनाउनुहोस्:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (Run) थिच्नुहोस्, वा टर्मिनलमा `node hello.mjs` टाइप गर्नुहोस्। Node मा प्रत्येक कलले Promise फिर्ता गर्छ: "जवाफ अलि पछि आउँछ" भन्ने JavaScript को तरिका। त्यसलाई पर्खन कलको अगाडि `await` लेख्नुहोस्। प्यारामिटरहरू एउटै अब्जेक्ट हुन्, `{ title: '...' }`। `.mjs` अन्त्यले तपाईंलाई फाइलको शीर्षमा `await` प्रयोग गर्न दिन्छ। `.js` फाइलमा, `async` फङ्क्सन भित्र `const { notify } = require('cove')` प्रयोग गर्नुहोस्। TypeScript मन पर्छ? फाइललाई `hello.ts` नाम दिनुहोस्: Cove ले यसलाई जस्ताको तस्तै चलाउँछ, र एडिटरलाई प्रत्येक विधिको प्रकार थाहा हुन्छ।

## टर्मिनल

Cove को टर्मिनलमा रहेको कुनै पनि प्रोग्रामले `cove call` मार्फत SDK प्रयोग गर्न सक्छ, त्यसैले यो Bash, PHP, Ruby र Linux प्रोग्रामहरूबाट पनि काम गर्छ:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` ले विधिको पूरा नाम र यसका प्यारामिटरहरू JSON (टेक्स्टको रूपमा लेखिएको डेटा, जस्तै `{"text":"Hi"}`) को रूपमा लिन्छ, र नतिजा JSON को रूपमा प्रिन्ट गर्छ। जब कुनै नतिजा हुँदैन (`null`, उदाहरणका लागि Cancel पछि), यसले केही प्रिन्ट गर्दैन। `cove methods` ले प्रत्येक विधि र यो अहिले प्रयोग गर्न सकिन्छ कि सकिँदैन भनेर सूचीबद्ध गर्छ।

## प्रश्न सोध्नुहोस्

डायलगहरूले पनि त्यसै गरी काम गर्छन्। यो स्क्रिप्टले तपाईंको नाम सोध्छ र तपाईंलाई अभिवादन गर्छ:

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

तपाईंले Cancel मा ट्याप गर्दा, कलले Python मा `None` र Node मा `null` फिर्ता गर्छ। त्यो त्रुटि होइन।

## जब केही गल्ती हुन्छ

काम नगर्ने कलले किन भन्ने कोड सहितको त्रुटि देखाउँछ:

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

सबैभन्दा सामान्य कोडहरू: `permission-denied` (तपाईंले अनुमति दिन अस्वीकार गर्नुभयो; Settings › Apps › Cove मा गएर परिवर्तन गर्नुहोस्) र `needs-foreground` (विधिले स्क्रिनमा केही देखाउँछ, त्यसैले Cove खुला हुनुपर्छ)। प्रत्येक कोड, सरल शब्दमा र के गर्ने भन्ने सहित: [जब केही गल्ती हुन्छ](troubleshooting.md)।

## चलाउन तयार उदाहरणहरू

Cove मा SDK को प्रत्येक भागको लागि छोटो उदाहरण स्क्रिप्टहरू आउँछन्। Cove मा **File › Open Examples** छान्नुहोस् (वा Cove को आइकनमा थिचेर होल्ड गर्नुहोस् र **Examples & Courses** छान्नुहोस्), `cove-sdk` फोल्डर खोल्नुहोस्, एउटा फाइल खोल्नुहोस् र ▶ थिच्नुहोस्। [उदाहरणहरू](examples.md) ले ती सबैलाई सूचीबद्ध गर्छ, प्रत्येकले के गर्छ र यसले माग्न सक्ने अनुमति सहित।

- `hello_device.py`: माथिका स्क्रिप्टहरू एउटै फाइलमा: डिभाइस जानकारी, तपाईंले महसुस गर्न सक्ने ट्याप, ठूलो स्वरमा एउटा वाक्य।
- `dialogs.py`: टेक्स्ट फिल्डहरू, सूचीहरू, मितिहरू, अलर्टहरू र ब्यानरहरू।
- `notifications.py`: बटनहरू भएको सूचना जसले तपाईंले ट्याप गर्दा स्क्रिप्टलाई फेरि चलाउँछ।
- `device_status.sh`: bash बाट उही काम, `cove call` र `jq` सँग।

प्रत्येक उदाहरणले डिभाइसमा नभएको सुविधालाई (सिम्युलेटरमा क्यामेरा हुँदैन) छोटो सन्देशको साथ ह्यान्डल गर्छ, त्यसैले तपाईं ती सबै चलाउन सक्नुहुन्छ।

## अर्को चरणहरू

- होम स्क्रिन विजेट बनाउनुहोस्: [पानी विजेट](guides/water-widget.md)।
- हरेक बिहान आजका कार्यक्रमहरू प्राप्त गर्नुहोस्: [बिहानीको कार्यसूची](guides/morning-agenda.md)।
- Shortcuts वा Siri बाट स्क्रिप्ट चलाउनुहोस्: [Shortcuts](guides/shortcuts.md)।
- Apple को आफ्नै Python प्याकेजबाट Apple को अन-डिभाइस मोडेलसँग कुरा गर्नुहोस्, Mac मा जस्तै कोड: [Apple को Python प्याकेज (apple_fm_sdk)](apple-foundation-models.md)।
- AI सहायकलाई तपाईंको लागि स्क्रिप्टहरू लेख्न दिनुहोस्: Command Palette बाट **Cove SDK: Add Instructions for AI to This Project** चलाउनुहोस्, वा [AI सहायकहरूसँग प्रयोग गर्नुहोस्](ai-assistants.md) हेर्नुहोस्।
- Cove बाट यी डक्सहरू खोल्नुहोस्: Command Palette वा Help मेनुबाट **Cove SDK: Open Documentation** चलाउनुहोस्। यसले तिनीहरूलाई वेबसाइटमा तपाईंको भाषामा खोल्छ, वा तपाईं अफलाइन हुँदा Cove भित्रै रहेको अङ्ग्रेजी प्रतिलिपि खोल्छ।
- प्रत्येक विधि हेर्नुहोस्: [सन्दर्भ](reference/index.md)।

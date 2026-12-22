# शॉर्टकट और लिंक से स्क्रिप्ट चलाएँ

Cove के शॉर्टकट ऐक्शन आपकी Python, Node या शेल स्क्रिप्ट Cove खोले बिना चलाते हैं। `shortcuts.getInput` से टेक्स्ट लें और `shortcuts.setOutput` से लौटाएँ। `shortcuts.run` स्क्रिप्ट से शॉर्टकट चलाता है और `cove://run` लिंक से कहीं से भी स्क्रिप्ट शुरू कर सकते हैं।

## शॉर्टकट में Cove के ऐक्शन

| ऐक्शन | यह क्या करता है |
| --- | --- |
| **Python कोड चलाएँ** | आपका लिखा कोड Cove Python में चलाता है, बिना Cove खोले। आर्ग्युमेंट `sys.argv[1:]` में मिलते हैं। कोड ने जो प्रिंट किया, उसे लौटाता है। |
| **Python स्क्रिप्ट चलाएँ** | Cove के फ़ोल्डर की कोई `.py` फ़ाइल, जैसे `Scripts/report.py`, Cove खोले बिना चलाता है। आर्ग्युमेंट `sys.argv[1:]` में मिलते हैं। |
| **शेल कमांड चलाएँ** | Cove खोले बिना, उसके Linux में और उसी के फ़ोल्डर में कमांड चलाता है। इनपुट स्टैंडर्ड इनपुट के रूप में मिलता है। इसे Node (`node Scripts/tool.mjs`), Bash और दूसरी भाषाओं के लिए इस्तेमाल करें। |
| **Cove में कमांड चलाएँ** | Cove खोलता है और नई टर्मिनल विंडो में कमांड चलाता है। आउटपुट वहीं दिखता है। |

ये सभी ऐक्शन निजी ऑटोमेशन और Siri के साथ काम करते हैं। पहले तीन ऐक्शन में विफल होने पर रोकें चालू कर सकते हैं, ताकि स्क्रिप्ट त्रुटि के साथ बंद होते ही शॉर्टकट रुक जाए।

## इनपुट और आउटपुट

`shortcuts.getInput()` इस रन के लिए शॉर्टकट से मिला टेक्स्ट लौटाता है। यह **शेल कमांड चलाएँ** ऐक्शन का इनपुट है। अगर स्क्रिप्ट शॉर्टकट से शुरू नहीं हुई, तो यह `None` (Node में `null`) लौटाता है। Python ऐक्शन में टेक्स्ट आर्ग्युमेंट के तौर पर दें और उसे `sys.argv` से पढ़ें।

`shortcuts.setOutput` से तय करें कि ऐक्शन कौन-सा नतीजा लौटाए। डिफ़ॉल्ट रूप से ऐक्शन स्क्रिप्ट का पूरा प्रिंट किया हुआ टेक्स्ट लौटाता है। टेक्स्ट जैसा है वैसा ही लौटता है और सूचियाँ व ऑब्जेक्ट JSON टेक्स्ट में लौटते हैं। स्क्रिप्ट शॉर्टकट से शुरू न हुई हो तो यह false लौटाता है।

**शेल कमांड चलाएँ** में `python3 Scripts/words.py` कमांड और कोई टेक्स्ट इनपुट देकर यह Python स्क्रिप्ट चलाएँ।

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

शॉर्टकट को `{"words": 12, "characters": 64}` मिलता है। वैल्यू पढ़ने के लिए इनपुट से डिक्शनरी प्राप्त करें ऐक्शन इस्तेमाल करें।

Node में यही काम `node Scripts/words.mjs` कमांड से करें।

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bash में टर्मिनल कमांड से ऐसे करें।

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## बिना विंडो के क्या काम करता है

ऊपर दिए ऐक्शन, विजेट के बटन और x-callback-url लिंक Cove खोले बिना स्क्रिप्ट चलाते हैं।

- स्क्रीन पर कुछ दिखाए बिना काम करने वाले मेथड चल सकते हैं, जैसे सूचनाएँ, कैलेंडर, रिमाइंडर, संपर्क, फ़ाइलें, कीचेन, iCloud, `web.evaluate`, डिवाइस पर चलने वाला मॉडल और विजेट।
- जिन मेथड को स्क्रीन पर कुछ दिखाना है या Cove को खुला रखना है, वे `needs-foreground` के साथ विफल होते हैं। इनमें `ui.*`, चयन विंडो, कैमरा, शेयर शीट, क्लिपबोर्ड पढ़ना, मौजूदा लोकेशन, हैप्टिक्स और `shortcuts.run` शामिल हैं।
- अनुमति सिर्फ़ तब माँगी जाती है जब Cove खुला हो। ऑटोमेशन बनाने से पहले स्क्रिप्ट एक बार Cove में चलाएँ और अनुमति के सवालों के जवाब दें।
- बैकग्राउंड ऐप को कम मेमोरी मिलती है। सिस्टम भारी स्क्रिप्ट रोक सकता है, जैसे बड़ी NumPy ऐरे या Pandas टेबल वाली स्क्रिप्ट। उनके लिए **Cove में कमांड चलाएँ** इस्तेमाल करें।

चलाने से पहले जाँच लें। विंडो न होने पर `cove.app.capabilities.get()["methods"]["ui.alert"]` से `{"available": false, "reason": "needs-foreground"}` मिलता है।

## स्क्रिप्ट से शॉर्टकट चलाएँ

`shortcuts.run` शॉर्टकट ऐप खोलता है, दिए गए सटीक नाम वाला शॉर्टकट चलाता है, फिर Cove पर लौटकर उसका आउटपुट टेक्स्ट के रूप में देता है। Cove स्क्रीन पर खुला होना चाहिए।

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

शॉर्टकट से कोई आउटपुट न मिले या आप उसे रोक दें, तो यह `None` (`null`) लौटाता है। शॉर्टकट से वापसी न हो तो `timeout` सेकंड (डिफ़ॉल्ट 300) के बाद `timeout` त्रुटि आती है। `shortcuts.open(name="Log Water")` सिर्फ़ शॉर्टकट दिखाता है।

## लिंक से स्क्रिप्ट शुरू करें

कोई भी ऐप, वेब पेज या शॉर्टकट (URL खोलें) Cove के फ़ोल्डर में रखी स्क्रिप्ट शुरू कर सकता है।

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` में पूरा पाथ या Cove के फ़ोल्डर के सापेक्ष पाथ दें। Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby और शेल स्क्रिप्ट काम करती हैं।
- हर `arg` एक आर्ग्युमेंट बनता है (`sys.argv[1:]`, `process.argv.slice(2)`)।
- `input=` से दिया टेक्स्ट स्क्रिप्ट को `cove.context["input"]` में मिलता है।
- Cove खुलता है और स्क्रिप्ट नए टर्मिनल में चलाता है। पहली बार Cove चलाएँ, हमेशा अनुमति दें या रद्द करें में से चुनने को कहता है। कोई भी वेब पेज ऐसा लिंक खोल सकता है, इसलिए इस तरह सिर्फ़ भरोसेमंद स्क्रिप्ट चलाने की अनुमति दें।

टर्मिनल खोले बिना स्क्रिप्ट चलाकर उसका आउटपुट पाने के लिए x-callback-url वाला लिंक इस्तेमाल करें।

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

स्क्रिप्ट स्टेटस 0 के साथ पूरी होती है, तो Cove `result=<what it printed>` के साथ `x-success` खोलता है। किसी और स्टेटस पर वह `errorMessage` और `errorCode` के साथ `x-error` खोलता है।

## स्क्रिप्ट कैसे शुरू हुई

`cove.context` (Python) और `context` (Node) स्क्रिप्ट को बताते हैं कि वह कैसे शुरू हुई। जब आप स्क्रिप्ट ख़ुद चलाते हैं या उसे शॉर्टकट ऐक्शन से चलाया जाता है, तो इनमें `{}` मिलता है। शॉर्टकट ऐक्शन के लिए `shortcuts.getInput()` इस्तेमाल करें।

| `source` | किससे शुरू हुई | कॉन्टेक्स्ट के अन्य फ़ील्ड |
| --- | --- | --- |
| `link` | `cove://run` लिंक | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run` लिंक | `url`, `input` |
| `notification` | `run` के साथ भेजी गई सूचना पर टैप | `notification` में `{id, action}` (`open` या बटन की ID) |
| `widget` | विजेट का बटन या उसकी रीफ़्रेश स्क्रिप्ट | `widget` (उसकी ID), `action` (`button` या `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

कॉन्टेक्स्ट `COVE_CONTEXT` एनवायरनमेंट वेरिएबल में JSON के रूप में रहता है। इसे शेल स्क्रिप्ट और दूसरी भाषाओं से भी पढ़ सकते हैं।

## कोई दिक्कत आए तो

- ऐक्शन से कुछ न मिले तो स्क्रिप्ट ने कुछ प्रिंट नहीं किया और `setOutput` भी कॉल नहीं किया। क्या हुआ, यह देखने के लिए Cove के हाल के रन देखें। इसका एक विजेट भी है।
- `needs-foreground` का मतलब है कि स्क्रिप्ट ने ऐसा मेथड इस्तेमाल किया जिसके लिए Cove स्क्रीन पर खुला होना चाहिए। ऊपर की सूची देखें।
- `permission-denied` का मतलब है कि अनुमति नहीं दी गई। इसे सेटिंग्ज़ › ऐप्स › Cove में चालू करें।
- लिंक से कुछ न हो तो हो सकता है कि `script` का पाथ Cove के फ़ोल्डर में मौजूद न हो या आपने रद्द करें पर टैप किया हो।

## आगे क्या करें

- Cove के उदाहरणों के `cove-sdk` फ़ोल्डर में `shortcuts_io.sh` (शेल कमांड चलाएँ ऐक्शन से इनपुट और आउटपुट) और `run_from_link.py` (स्क्रिप्ट शुरू करने वाला `cove://run` लिंक और Spotlight आइटम, और `cove.context` में मिली जानकारी) चलाने के लिए तैयार हैं।
- [सुबह की एक सूचना में आज का कार्यक्रम](morning-agenda.md) हर सुबह ऑटोमेशन से चलता है।
- [वेब पेज को Markdown में सेव करें](save-web-page.md) शॉर्टकट के ज़रिए Safari के शेयर मेनू से चलता है।
- अनुमतियों, बैकग्राउंड और त्रुटियों के बारे में विस्तार से पढ़ें। [बुनियादी बातें](../concepts.md) देखें।

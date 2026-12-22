# शॉर्टकट्स आणि लिंकवरून स्क्रिप्ट चालवा

Cove च्या शॉर्टकट्समधील कृती Cove न उघडता Python, Node किंवा शेल स्क्रिप्ट चालवतात. `shortcuts.getInput` आणि `shortcuts.setOutput` मजकूर घेतात आणि परत देतात. `shortcuts.run` स्क्रिप्टमधून शॉर्टकट चालवते आणि `cove://run` लिंक कुठूनही स्क्रिप्ट सुरू करतात.

## शॉर्टकट्समधील Cove च्या कृती

| कृती | काय करते |
| --- | --- |
| **Run Python Code** | तुम्ही टाइप केलेला कोड Cove Python मध्ये Cove न उघडता चालवते. आर्ग्युमेंट `sys.argv[1:]` मध्ये मिळतात. कोडने प्रिंट केलेला मजकूर परत देते. |
| **Run Python Script** | Cove च्या फोल्डरमधील `Scripts/report.py` सारखी `.py` फाइल Cove न उघडता चालवते. आर्ग्युमेंट `sys.argv[1:]` मध्ये मिळतात. |
| **Run Shell Command** | Cove न उघडता Cove च्या Linux मध्ये, Cove च्या फोल्डरमधून कमांड चालवते. दिलेला इनपुट स्टँडर्ड इनपुट म्हणून मिळतो. Node (`node Scripts/tool.mjs`), Bash आणि इतर भाषांसाठी वापरा. |
| **Run Command in Cove** | Cove उघडते आणि नवीन टर्मिनलमध्ये कमांड चालवते. तिथे आउटपुट दिसतं. |

सर्व कृती वैयक्तिक ऑटोमेशनमध्ये आणि Siri सोबत चालतात. पहिल्या तीन कृतींसाठी Stop if It Fails सुरू करता येतं. त्यामुळे स्क्रिप्ट त्रुटीसह संपल्यास शॉर्टकट थांबतो.

## इनपुट आणि आउटपुट

`shortcuts.getInput()` चालू रनसाठी शॉर्टकटने दिलेला मजकूर देते. हा मजकूर **Run Shell Command** च्या Input मध्ये दिलेला असतो. रन शॉर्टकट्समधून सुरू झाला नसेल तर `None` (Node मध्ये `null`) मिळतं. Python कृतींसाठी मजकूर Arguments मध्ये द्या आणि `sys.argv` वाचा.

`shortcuts.setOutput` कृतीने कोणता निकाल परत द्यायचा ते ठरवते. स्क्रिप्टने प्रिंट केलेला सगळा मजकूर देण्याऐवजी ती हा निकाल देते. मजकूर जसाच्या तसा मिळतो. याद्या आणि ऑब्जेक्ट JSON मजकूर म्हणून मिळतात. रन शॉर्टकट्सने सुरू केला नसेल तर false मिळतं.

**Run Shell Command** मधून ही Python स्क्रिप्ट चालवण्यासाठी `python3 Scripts/words.py` ही कमांड द्या आणि Input मध्ये काही मजकूर द्या.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

शॉर्टकटला `{"words": 12, "characters": 64}` मिळतं. मूल्यं वाचण्यासाठी Get Dictionary from Input वापरा.

Node मध्ये तेच करण्यासाठी `node Scripts/words.mjs` ही कमांड वापरा.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bash मध्ये टर्मिनलमधून पुढील कमांड वापरा.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## विंडोशिवाय काय चालतं

वरच्या कृती, विजेटची बटणं आणि x-callback-url लिंक Cove बंद असतानाही स्क्रिप्ट चालवतात. अशा वेळी पुढील नियम लागू होतात.

- सूचना, कॅलेंडर, स्मरणपत्रं, संपर्क, फाइल्स, कीचेन, iCloud, `web.evaluate`, डिव्हाइसवरील मॉडेल आणि विजेटच्या मेथड चालतात.
- स्क्रीनवर काही दाखवणाऱ्या किंवा Cove उघडं असण्याची गरज असलेल्या मेथडना `needs-foreground` त्रुटी येते. यात `ui.*`, निवड विंडो, कॅमेरा, शेअर शीट, क्लिपबोर्ड वाचणं, सध्याचं स्थान, हॅप्टिक्स आणि `shortcuts.run` येतात.
- परवानगी फक्त Cove उघडं असताना विचारली जाते. स्क्रिप्ट Cove मध्ये एकदा चालवा, प्रश्नांची उत्तरं द्या आणि मग ऑटोमेशन सेट करा.
- बॅकग्राउंडमधील अ‍ॅप्सना कमी मेमरी मिळते. मोठे NumPy अ‍ॅरे किंवा Pandas टेबल वापरणाऱ्या स्क्रिप्ट सिस्टम थांबवू शकते. त्यांच्यासाठी **Run Command in Cove** वापरा.

आधी तपासण्यासाठी `cove.app.capabilities.get()["methods"]["ui.alert"]` वापरा. विंडो नसताना त्यातून `{"available": false, "reason": "needs-foreground"}` मिळतं.

## स्क्रिप्टमधून शॉर्टकट चालवा

`shortcuts.run` शॉर्टकट्स अ‍ॅप उघडते, तुम्ही दिलेल्या अचूक नावाचा शॉर्टकट चालवते, मग Cove मध्ये परत येते आणि आउटपुट मजकूर म्हणून देते. Cove स्क्रीनवर उघडं असणं आवश्यक आहे.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

शॉर्टकटने आउटपुट दिलं नाही किंवा तुम्ही तो थांबवला तर `None` (`null`) मिळतं. शॉर्टकट्समधून नियंत्रण परत न आल्यास `timeout` सेकंदांनंतर (डीफॉल्ट ३००) `timeout` त्रुटी येते. `shortcuts.open(name="Log Water")` फक्त शॉर्टकट दाखवते.

## लिंकवरून स्क्रिप्ट सुरू करा

कोणत्याही अ‍ॅपमधून, वेबपेजवरून किंवा शॉर्टकटमधून (Open URLs) Cove च्या फोल्डरमधली स्क्रिप्ट सुरू करता येते.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` हा Cove च्या फोल्डरच्या सापेक्ष पाथ किंवा पूर्ण पाथ आहे. Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby आणि शेल स्क्रिप्ट चालतात.
- प्रत्येक `arg` एक आर्ग्युमेंट बनतो (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` ने दिलेला मजकूर स्क्रिप्टला `cove.context["input"]` मध्ये मिळतो.
- Cove उघडून नवीन टर्मिनलमध्ये स्क्रिप्ट चालवते. पहिल्यांदा Cove Run, Always Allow किंवा Cancel यांपैकी निवडायला सांगते. कोणतंही वेबपेज अशी लिंक उघडू शकतं, त्यामुळे या प्रकारे चालवण्यासाठी फक्त विश्वासू स्क्रिप्टना परवानगी द्या.

टर्मिनल न उघडता स्क्रिप्ट चालवून आउटपुट मिळवण्यासाठी x-callback-url स्वरूप वापरा.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

स्क्रिप्टचा एक्झिट स्टेटस ० असेल तर Cove `result=<what it printed>` सोबत `x-success` उघडते. इतर वेळी `errorMessage` आणि `errorCode` सोबत `x-error` उघडते.

## स्क्रिप्ट कुठून सुरू झाली

`cove.context` (Python) आणि `context` (Node) स्क्रिप्ट कशी सुरू झाली ते सांगतात. तुम्ही स्वतः स्क्रिप्ट चालवली किंवा ती शॉर्टकट्समधील कृतीने चालवली तर `{}` मिळतं. शॉर्टकट्सच्या कृतींसाठी `shortcuts.getInput()` वापरा.

| `source` | कोणी सुरू केली | संदर्भात आणखी काय असतं |
| --- | --- | --- |
| `link` | `cove://run` लिंक | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run` लिंक | `url`, `input` |
| `notification` | `run` वापरून पाठवलेल्या सूचनेवर टॅप | `notification` मध्ये `{id, action}` (`open` किंवा बटणाचा ID) |
| `widget` | विजेटचं बटण किंवा रिफ्रेश स्क्रिप्ट | `widget` (त्याचा ID), `action` (`button` किंवा `refresh`) |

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

संदर्भ `COVE_CONTEXT` या एन्व्हायर्नमेंट व्हेरिएबलमध्ये JSON म्हणून असतो. त्यामुळे शेल स्क्रिप्ट आणि इतर भाषांमधूनही तो वाचता येतो.

## कोणत्या अडचणी येऊ शकतात

- कृतीतून काहीच मिळालं नाही. स्क्रिप्टने काही प्रिंट केलं नाही आणि `setOutput` कॉल केलं नाही. काय झालं ते पाहण्यासाठी Cove मधील Recent Runs तपासा. ते विजेट म्हणूनही उपलब्ध आहे.
- `needs-foreground` — स्क्रिप्टने Cove स्क्रीनवर उघडं असण्याची गरज असलेली मेथड वापरली. वरची यादी पाहा.
- `permission-denied` — परवानगी नाकारली गेली. सेटिंग्ज › अ‍ॅप्स › Cove मध्ये ती सुरू करा.
- लिंकवरून काही घडलं नाही. Cove च्या फोल्डरमध्ये `script` पाथवर फाइल नाही किंवा तुम्ही Cancel वर टॅप केलं.

## पुढील पावले

- Cove मधील उदाहरणांच्या `cove-sdk` फोल्डरमध्ये `shortcuts_io.sh` (Run Shell Command मधील इनपुट आणि आउटपुट) आणि `run_from_link.py` (स्क्रिप्ट सुरू करणारी `cove://run` लिंक आणि Spotlight आयटम, तसंच `cove.context` मधली माहिती) या स्क्रिप्ट थेट चालवता येतात.
- [सकाळच्या एका सूचनेत तुमच्या दिवसाचा आढावा](morning-agenda.md) या उदाहरणात ऑटोमेशन रोज सकाळी स्क्रिप्ट चालवतं.
- [वेबपेज Markdown म्हणून सेव्ह करा](save-web-page.md) या उदाहरणात Safari च्या शेअर मेनूमधून शॉर्टकट स्क्रिप्ट चालवतो.
- परवानग्या, बॅकग्राउंड आणि त्रुटींच्या तपशिलांसाठी [संकल्पना](../concepts.md) पाहा.

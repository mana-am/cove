# Shortcuts र लिङ्कबाट स्क्रिप्ट चलाउनुहोस्

Cove का Shortcuts कार्यले Cove नखोली तपाईंका Python, Node वा शेल स्क्रिप्ट चलाउँछन्। `shortcuts.getInput` र `shortcuts.setOutput` ले पाठ लिन्छन् र फर्काउँछन्। `shortcuts.run` ले स्क्रिप्टबाट सर्टकट चलाउँछ र `cove://run` लिङ्कबाट जहाँबाट पनि स्क्रिप्ट सुरु गर्न सकिन्छ।

## Shortcuts मा Cove का कार्य

| कार्य | यसले के गर्छ |
| --- | --- |
| **Run Python Code** | तपाईंले लेखेको कोड Cove नखोली Cove Python मा चलाउँछ। आर्गुमेन्ट `sys.argv[1:]` मा आउँछन्। कोडले छापेको कुरा फर्काउँछ। |
| **Run Python Script** | Cove को फोल्डरको `Scripts/report.py` जस्तो `.py` फाइल Cove नखोली चलाउँछ। आर्गुमेन्ट `sys.argv[1:]` मा आउँछन्। |
| **Run Shell Command** | Cove नखोली त्यसकै Linux मा Cove को फोल्डरबाट कमान्ड चलाउँछ। इनपुट मानक इनपुटमा जान्छ। Node (`node Scripts/tool.mjs`), Bash र अन्य भाषाका लागि प्रयोग गर्नुहोस्। |
| **Run Command in Cove** | Cove खोलेर नयाँ टर्मिनलमा कमान्ड चलाउँछ। आउटपुट त्यहीँ देखिन्छ। |

यी सबै व्यक्तिगत स्वचालन र Siri सँग चल्छन्। पहिलो तीनमा Stop if It Fails चालु गर्न सकिन्छ। त्यसो गर्दा स्क्रिप्ट त्रुटिसहित बन्द भए सर्टकट रोकिन्छ।

## इनपुट र आउटपुट

`shortcuts.getInput()` ले सर्टकटले यस पटक दिएको पाठ फर्काउँछ। त्यो **Run Shell Command** को Input हो। Shortcuts बाट नचलाइएको भए यसले `None` (Node मा `null`) फर्काउँछ। Python कार्यमा Arguments बाट पाठ पठाउनुहोस् र `sys.argv` पढ्नुहोस्।

`shortcuts.setOutput` ले कार्यबाट फर्कने नतिजा तय गर्छ। यसो गर्दा स्क्रिप्टले छापेका सबै कुरा फर्काइँदैनन्। पाठ जस्ताको तस्तै र सूची तथा अब्जेक्ट JSON पाठका रूपमा फर्किन्छन्। Shortcuts ले स्क्रिप्ट सुरु गरेको थिएन भने यसले false फर्काउँछ।

**Run Shell Command** मा `python3 Scripts/words.py` कमान्ड र Input मा केही पाठ राखेर चलाउने Python स्क्रिप्ट यस्तो छ।

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

सर्टकटले `{"words": 12, "characters": 64}` पाउँछ। मानहरू पढ्न Get Dictionary from Input प्रयोग गर्नुहोस्।

Node मा यही काम `node Scripts/words.mjs` कमान्डबाट गर्नुहोस्।

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bash मा यही काम टर्मिनलबाट गर्नुहोस्।

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## विन्डोबिना के चल्छ

माथिका कार्य, विजेटका बटन र x-callback-url लिङ्कले Cove नखोली स्क्रिप्ट चलाउँछन्। त्यस अवस्थामा यी कुरा लागू हुन्छन्।

- स्क्रिनमा केही नदेखाउने मेथड चल्छन्। यसमा सूचना, क्यालेन्डर, रिमाइन्डर, सम्पर्क, फाइल, Keychain, iCloud, `web.evaluate`, उपकरणमै चल्ने मोडेल र विजेट पर्छन्।
- स्क्रिनमा केही देखाउने वा Cove खुला चाहिने मेथड `needs-foreground` त्रुटिसहित असफल हुन्छन्। यसमा `ui.*`, वस्तु छान्ने विन्डो, क्यामेरा, सेयर सिट, क्लिपबोर्ड पढ्ने, हालको स्थान, ह्याप्टिक्स र `shortcuts.run` पर्छन्।
- Cove खुला हुँदा मात्र अनुमति मागिन्छ। स्वचालित बनाउनुअघि स्क्रिप्ट Cove मा एकपटक चलाएर अनुमति दिनुहोस्।
- पृष्ठभूमिमा चल्ने एपले कम मेमोरी पाउँछन्। ठूला NumPy एरे वा Pandas तालिका चलाउने स्क्रिप्ट सिस्टमले रोक्न सक्छ। तिनका लागि **Run Command in Cove** प्रयोग गर्नुहोस्।

चलाउनुअघि जाँच्नुहोस्। विन्डो नभए `cove.app.capabilities.get()["methods"]["ui.alert"]` ले `{"available": false, "reason": "needs-foreground"}` देखाउँछ।

## स्क्रिप्टबाट सर्टकट चलाउनुहोस्

`shortcuts.run` ले Shortcuts एप खोलेर ठ्याक्कै नाम मिल्ने सर्टकट चलाउँछ, Cove मा फर्कन्छ र सर्टकटको आउटपुट पाठका रूपमा दिन्छ। Cove स्क्रिनमा खुला हुनुपर्छ।

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

सर्टकटले आउटपुट दिएन वा तपाईंले रोक्नुभयो भने `None` (`null`) फर्किन्छ। Shortcuts बाट फर्किएन भने `timeout` सेकेन्डपछि (पूर्वनिर्धारित ३००) `timeout` त्रुटि आउँछ। `shortcuts.open(name="Log Water")` ले सर्टकट देखाउने मात्र हो।

## लिङ्कबाट स्क्रिप्ट सुरु गर्नुहोस्

कुनै पनि एप, वेब पृष्ठ वा सर्टकट (Open URLs) ले Cove को फोल्डरमा भएको स्क्रिप्ट सुरु गर्न सक्छ।

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` Cove को फोल्डरबाट सापेक्ष वा पूरा पाथ हो। Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby र शेल स्क्रिप्ट चल्छन्।
- हरेक `arg` एउटा आर्गुमेन्ट बन्छ (`sys.argv[1:]`, `process.argv.slice(2)`)।
- `input=` ले थपेको पाठ स्क्रिप्टले `cove.context["input"]` मा भेट्छ।
- Cove खुल्छ र स्क्रिप्ट नयाँ टर्मिनलमा चलाउँछ। पहिलो पटक Cove ले Run, Always Allow वा Cancel छान्न दिन्छ। कुनै पनि वेब पृष्ठले यस्तो लिङ्क खोल्न सक्ने भएकाले विश्वास लाग्ने स्क्रिप्टलाई मात्र यसरी चल्ने अनुमति दिनुहोस्।

टर्मिनल नखोली स्क्रिप्ट चलाउन र आउटपुट फिर्ता लिन x-callback-url ढाँचा प्रयोग गर्नुहोस्।

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

स्क्रिप्ट स्थिति ० मा सकिए Cove ले `result=<what it printed>` सहित `x-success` खोल्छ। अरू अवस्थामा `errorMessage` र `errorCode` सहित `x-error` खोल्छ।

## स्क्रिप्ट कहाँबाट सुरु भयो

`cove.context` (Python) र `context` (Node) ले स्क्रिप्टलाई कसरी सुरु गरिएको थियो भन्ने बताउँछन्। आफैँले चलाउँदा र Shortcuts कार्यबाट चलाउँदा मान `{}` हुन्छ। Shortcuts को इनपुटका लागि `shortcuts.getInput()` प्रयोग गर्नुहोस्।

| `source` | सुरु गर्ने माध्यम | सन्दर्भमा थप विवरण |
| --- | --- | --- |
| `link` | `cove://run` लिङ्क | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run` लिङ्क | `url`, `input` |
| `notification` | `run` बाट पठाइएको सूचना थिच्दा | `notification` मा `{id, action}` (`open` वा बटनको ID) |
| `widget` | विजेटको बटन वा रिफ्रेस स्क्रिप्ट | `widget` (त्यसको ID), `action` (`button` वा `refresh`) |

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

सन्दर्भ `COVE_CONTEXT` वातावरण भेरिएबलमा JSON का रूपमा हुन्छ। शेल स्क्रिप्ट र अरू भाषाले पनि पढ्न सक्छन्।

## समस्या आएमा

- कार्यले केही फर्काएन भने स्क्रिप्टले केही छापेन र `setOutput` पनि चलाएन। के भयो भनेर Cove को Recent Runs हेर्नुहोस्। यो विजेटका रूपमा पनि उपलब्ध छ।
- `needs-foreground` — स्क्रिप्टले Cove स्क्रिनमा खुला चाहिने मेथड प्रयोग गर्‍यो। माथिको सूची हेर्नुहोस्।
- `permission-denied` — अनुमति अस्वीकार गरिएको छ। Settings › Apps › Cove मा चालु गर्नुहोस्।
- लिङ्कले केही गरेन भने `script` को पाथ Cove को फोल्डरमा छैन वा तपाईंले Cancel थिच्नुभयो।

## अब के गर्ने

- Cove को Examples भित्रको `cove-sdk` फोल्डरमा चलाउन तयार उदाहरण छन्। `shortcuts_io.sh` ले Run Shell Command बाट इनपुट र आउटपुट देखाउँछ। `run_from_link.py` ले स्क्रिप्ट सुरु गर्ने `cove://run` लिङ्क र Spotlight आइटम तथा `cove.context` को जानकारी देखाउँछ।
- [बिहानको एउटै सूचनामा दिनको तालिका](morning-agenda.md) स्वचालनबाट हरेक बिहान चल्छ।
- [वेब पृष्ठ Markdown मा सेभ गर्नुहोस्](save-web-page.md) सर्टकटमार्फत Safari को सेयर मेनुबाट चल्छ।
- अनुमति, पृष्ठभूमि र त्रुटिको विस्तृत जानकारीका लागि [अवधारणाहरू](../concepts.md) हेर्नुहोस्।

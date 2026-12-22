# AI असिस्टेंट के साथ उपयोग

ChatGPT, Claude, Codex, Cursor और GitHub Copilot जैसे AI असिस्टेंट आपके लिए Cove स्क्रिप्ट लिख सकते हैं, बस उन्हें Cove SDK की जानकारी होनी चाहिए। Cove वह सब कुछ उपलब्ध कराता है जिसकी उन्हें ज़रूरत है: एक skill, आपके प्रोजेक्ट के लिए एक छोटा नोट, और एक ही फ़ाइल में पूरा डॉक्यूमेंटेशन।

## सबसे तेज़ तरीका: एक लिंक

किसी चैट असिस्टेंट में, अपने अनुरोध की शुरुआत पूरे डॉक्यूमेंटेशन के लिंक से करें:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

अगर असिस्टेंट लिंक नहीं खोल पाता है, तो फ़ाइल डाउनलोड करें और उसे चैट में अटैच कर दें।

## Cove में: एक कमांड

Cove में अपना प्रोजेक्ट खोलें और Help मेनू या Command Palette (Cove के सभी कमांड की खोजने योग्य सूची; कीबोर्ड पर ⇧⌘P) से **Cove SDK: Add Instructions for AI to This Project** चलाएं। यह प्रोजेक्ट की `AGENTS.md` में एक Cove SDK सेक्शन जोड़ता है, और `cove-sdk` skill को `.agents/skills/` तथा `.claude/skills/` में (लिंक के बजाय कॉपी के रूप में) जोड़ता है।

ये फ़ाइलें iCloud Drive या Git के ज़रिए प्रोजेक्ट के साथ ही रहती हैं, इसलिए आपके कंप्यूटर पर मौजूद AI टूल उन्हें ढूंढ लेता है, और वह जो स्क्रिप्ट लिखता है वे Cove में चलती हैं।

Cove AI, आपकी API कुंजी के साथ Cove की अपनी चैट, SDK को पहले से जानती है और ज़रूरत पड़ने पर सटीक मेथड पैरामीटर और उदाहरण देख सकती है। इसमें कुछ भी सेटअप करने की ज़रूरत नहीं है।

Cove के साइडबार में ओपन-सोर्स **Cline** एजेंट का एक bring-your-own-key बिल्ड भी शामिल है। अपने प्रोजेक्ट में ऊपर दिया गया कमांड चलाएं ताकि Cline भी `AGENTS.md` और `cove-sdk` skill को पढ़ सके।

## मैन्युअल रूप से: skill

Skill निर्देशों का एक फ़ोल्डर होता है जिसे कोई AI टूल तब पढ़ता है जब किसी काम में उसकी ज़रूरत होती है। Cove SDK skill में एक छोटी गाइड (`SKILL.md`), हर मेथड की सूची (`INDEX.md`) और पूरा रेफ़रेंस (`references/`) शामिल है।

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) डाउनलोड करें और इसे अनज़िप करें। आपको `cove-sdk` नाम का एक फ़ोल्डर मिलेगा।
2. उस फ़ोल्डर को वहां रखें जहां आपका टूल skills ढूंढता है। Claude Code: आपके प्रोजेक्ट में `.claude/skills/cove-sdk`, या हर प्रोजेक्ट के लिए `~/.claude/skills/cove-sdk`। Codex: आपके प्रोजेक्ट में `.agents/skills/cove-sdk`, या `~/.agents/skills/cove-sdk`।
3. जो आपको चाहिए वह मांगें, जैसे "एक Cove स्क्रिप्ट जो फ़ोटो में मौजूद टेक्स्ट पढ़े"। जब काम Cove से जुड़ा होता है, तो टूल अपने आप skill खोल लेता है।

Cursor, GitHub Copilot और अन्य टूल जो skills नहीं पढ़ते, वे नीचे दिए गए नोट का उपयोग करते हैं।

## कोई भी टूल: AGENTS.md नोट

कई AI टूल आपके प्रोजेक्ट के शीर्ष पर `AGENTS.md` नाम की फ़ाइल पढ़ते हैं। इसमें [Cove SDK नोट](https://coveide.app/docs/skill/AGENTS.md) कॉपी करें। यह छोटा है: इसमें Python, Node और टर्मिनल के नियम, एरर, अनुमतियां, फ़ाइलें, और हर मेथड कहां मिलेगा, यह सब दिया गया है।

यही टेक्स्ट `CLAUDE.md` (Claude Code) और `.github/copilot-instructions.md` (GitHub Copilot) में भी काम करता है।

## बेहतर नतीजों के लिए सुझाव

- बताएं कि स्क्रिप्ट कहां चलेगी: "iPhone पर Cove के लिए एक स्क्रिप्ट", Python, Node या टर्मिनल में।
- उससे Cancel (Python में `None`, Node में `null`) और ऐसे एरर संभालने के लिए कहें जिन्हें आप ठीक कर सकते हैं, जैसे `permission-denied`।
- नई स्क्रिप्ट को ऐप खुले रखकर Cove में एक बार चलाएं, ताकि iOS अनुमतियां मांग सके।
- अगर कोई नाम मौजूद नहीं है, तो स्क्रिप्ट एरर के साथ रुक जाती है। असिस्टेंट से `INDEX.md` में नाम जांचने के लिए कहें।

## हर फ़ाइल

| फ़ाइल | यह क्या है |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | AI टूल के लिए Cove के वेब पेजों और डॉक्स की सूची। |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | केवल डॉक्यूमेंटेशन पेजों की सूची। |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | एक ही Markdown फ़ाइल में पूरा डॉक्यूमेंटेशन। |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | अनज़िप करने के लिए फ़ोल्डर के रूप में skill। |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | skill की गाइड, [INDEX.md](https://coveide.app/docs/skill/INDEX.md) और `references/<namespace>.md` के साथ। |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | प्रोजेक्ट की `AGENTS.md` के लिए नोट। |

इन डॉक्स का हर पेज सादा Markdown में भी उपलब्ध है, इसके पते पर आखिरी स्लैश की जगह `.md` लगाकर, जैसे [docs/getting-started.md](https://coveide.app/docs/getting-started.md)। शुरुआती पेज [docs/index.md](https://coveide.app/docs/index.md) है।

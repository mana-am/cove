# AI सहाय्यकांसोबत वापरा

ChatGPT, Claude, Codex, Cursor आणि GitHub Copilot सारखे AI सहाय्यक एकदा का त्यांना Cove SDK समजले की तुमच्यासाठी Cove स्क्रिप्ट्स लिहू शकतात. त्यांना जे हवे आहे ते Cove प्रकाशित करते: एक skill, तुमच्या प्रोजेक्टसाठी एक छोटी टीप आणि संपूर्ण दस्तऐवज एकाच फाइलमध्ये.

## सर्वात जलद मार्ग: एक लिंक

चॅट सहाय्यकामध्ये, तुमची विनंती संपूर्ण दस्तऐवजाच्या लिंकने सुरू करा:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

जर सहाय्यक लिंक उघडू शकत नसेल, तर फाइल डाउनलोड करा आणि त्याऐवजी चॅटमध्ये संलग्न करा.

## Cove मध्ये: एक कमांड

Cove मध्ये तुमचा प्रोजेक्ट उघडा आणि Help मेनू किंवा Command Palette (Cove च्या सर्व कमांड्सची शोधता येणारी यादी; कीबोर्डवर ⇧⌘P) मधून **Cove SDK: Add Instructions for AI to This Project** चालवा. हे प्रोजेक्टच्या `AGENTS.md` मध्ये एक Cove SDK विभाग जोडते आणि `.agents/skills/` तसेच `.claude/skills/` मध्ये `cove-sdk` skill (लिंक्स म्हणून नव्हे, तर कॉपी म्हणून) जोडते.

या फाइल्स iCloud Drive किंवा Git द्वारे प्रोजेक्टसोबत जातात, त्यामुळे तुमच्या संगणकावरील AI टूलला त्या सापडतात आणि त्याने लिहिलेल्या स्क्रिप्ट्स Cove मध्ये चालतात.

Cove AI, तुमची स्वतःची API की वापरणारे Cove चे चॅट, आधीच SDK ओळखते आणि गरजेनुसार अचूक मेथड पॅरामीटर्स व उदाहरणे शोधू शकते. यासाठी काहीही सेट करण्याची गरज नाही.

Cove च्या साइडबारमध्ये ओपन-सोर्स **Cline** एजंटची तुमची स्वतःची की वापरणारी आवृत्ती देखील समाविष्ट आहे. तुमच्या प्रोजेक्टमध्ये वरील कमांड चालवा जेणेकरून Cline देखील `AGENTS.md` आणि `cove-sdk` skill वाचेल.

## स्वतःहून: skill

skill म्हणजे सूचनांचा एक फोल्डर असतो जो एखाद्या टास्कला गरज पडल्यास AI टूल वाचते. Cove SDK skill मध्ये एक छोटे मार्गदर्शक (`SKILL.md`), प्रत्येक मेथडची यादी (`INDEX.md`) आणि संपूर्ण संदर्भ (`references/`) आहे.

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) डाउनलोड करा आणि अनझिप करा. तुम्हाला `cove-sdk` नावाचा फोल्डर मिळेल.
2. तुमचे टूल जिथे skills शोधते तिथे हा फोल्डर ठेवा. Claude Code: तुमच्या प्रोजेक्टमध्ये `.claude/skills/cove-sdk`, किंवा प्रत्येक प्रोजेक्टसाठी `~/.claude/skills/cove-sdk`. Codex: तुमच्या प्रोजेक्टमध्ये `.agents/skills/cove-sdk`, किंवा `~/.agents/skills/cove-sdk`.
3. तुम्हाला जे हवे आहे ते विचारा, जसे की "फोटोमधील मजकूर वाचणारी Cove स्क्रिप्ट". जेव्हा काम Cove बद्दल असते तेव्हा टूल स्वतःच skill उघडते.

Cursor, GitHub Copilot आणि skills न वाचणारी इतर टूल्स खालील टीप वापरतात.

## कोणतेही टूल: AGENTS.md टीप

अनेक AI टूल्स तुमच्या प्रोजेक्टच्या सुरुवातीला असलेली `AGENTS.md` नावाची फाइल वाचतात. त्यामध्ये [Cove SDK टीप](https://coveide.app/docs/skill/AGENTS.md) कॉपी करा. ती छोटी आहे: Python, Node आणि टर्मिनलसाठीचे नियम, त्रुटी, परवानग्या, फाइल्स आणि प्रत्येक मेथड कुठे शोधायची याची माहिती.

हाच मजकूर `CLAUDE.md` (Claude Code) आणि `.github/copilot-instructions.md` (GitHub Copilot) मध्ये देखील काम करतो.

## चांगल्या परिणामांसाठी टिप्स

- स्क्रिप्ट कुठे चालते ते सांगा: Python, Node किंवा टर्मिनलमध्ये "iPhone वरील Cove साठी एक स्क्रिप्ट".
- Cancel (Python मध्ये `None`, Node मध्ये `null`) आणि तुम्ही दुरुस्त करू शकता अशा त्रुटी, जसे की `permission-denied`, हाताळण्यास सांगा.
- नवीन स्क्रिप्ट Cove मध्ये अॅप उघडे असताना एकदा चालवा, जेणेकरून iOS परवानग्या मागू शकेल.
- जर एखादे नाव अस्तित्वात नसेल, तर स्क्रिप्ट त्रुटी देऊन थांबते. सहाय्यकाला `INDEX.md` मध्ये नाव तपासण्यास सांगा.

## प्रत्येक फाइल

| फाइल | ती काय आहे |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | AI टूल्ससाठी Cove च्या वेब पेजेस आणि दस्तऐवजांची यादी. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | फक्त दस्तऐवज पेजेसची यादी. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | एकाच Markdown फाइलमध्ये संपूर्ण दस्तऐवज. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | अनझिप करण्यासाठी फोल्डर म्हणून skill. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | [INDEX.md](https://coveide.app/docs/skill/INDEX.md) आणि `references/<namespace>.md` सह skill चे मार्गदर्शक. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | प्रोजेक्टच्या `AGENTS.md` साठी टीप. |

या दस्तऐवजांचे प्रत्येक पेज साध्या Markdown मध्ये देखील उपलब्ध आहे, त्याच्या पत्त्यावर शेवटच्या स्लॅशऐवजी `.md` लावून, जसे की [docs/getting-started.md](https://coveide.app/docs/getting-started.md). सुरुवातीचे पेज [docs/index.md](https://coveide.app/docs/index.md) आहे.

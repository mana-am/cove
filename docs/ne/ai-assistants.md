# AI सहायकहरूसँग प्रयोग गर्नुहोस्

ChatGPT, Claude, Codex, Cursor र GitHub Copilot जस्ता AI सहायकहरूले Cove SDK बारे जानिसकेपछि तपाईंको लागि Cove स्क्रिप्टहरू लेख्न सक्छन्। Cove ले तिनीहरूलाई चाहिने कुराहरू प्रकाशित गर्छ: एउटा skill, तपाईंको प्रोजेक्टको लागि छोटो नोट, र पूरा डकुमेन्टेसन एउटै फाइलमा।

## सबैभन्दा छिटो तरिका: एउटा लिङ्क

च्याट सहायकमा, पूरा डकुमेन्टेसनको लिङ्कबाट आफ्नो अनुरोध सुरु गर्नुहोस्:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

यदि सहायकले लिङ्कहरू खोल्न सक्दैन भने, फाइल डाउनलोड गरेर च्याटमा संलग्न (attach) गर्नुहोस्।

## Cove भित्र: एउटा कमान्ड

Cove मा आफ्नो प्रोजेक्ट खोल्नुहोस् र Help मेनु वा Command Palette (Cove का सबै कमान्डहरूको खोज्न मिल्ने सूची; किबोर्डमा ⇧⌘P) बाट **Cove SDK: Add Instructions for AI to This Project** चलाउनुहोस्। यसले प्रोजेक्टको `AGENTS.md` मा Cove SDK खण्ड र `.agents/skills/` र `.claude/skills/` मा `cove-sdk` skill थप्छ (लिङ्कको सट्टा प्रतिलिपिको रूपमा)।

फाइलहरू iCloud Drive वा Git मार्फत प्रोजेक्टसँगै जान्छन्, त्यसैले तपाईंको कम्प्युटरमा रहेको AI टुलले तिनीहरूलाई फेला पार्छ, र यसले लेखेका स्क्रिप्टहरू Cove मा चल्छन्।

तपाईंको API key सँग चल्ने Cove को आफ्नै च्याट, Cove AI ले SDK पहिले नै चिन्दछ र आवश्यकता अनुसार ठ्याक्कै method प्यारामिटर र उदाहरणहरू खोज्न सक्छ। यसमा केही सेटअप गर्नुपर्दैन।

Cove को साइडबारमा ओपन-सोर्स **Cline** एजेन्टको bring-your-own-key बिल्ड पनि समावेश छ। Cline ले पनि `AGENTS.md` र `cove-sdk` skill पढोस् भन्नका लागि आफ्नो प्रोजेक्टमा माथिको कमान्ड चलाउनुहोस्।

## म्यानुअल तरिका: skill

Skill भनेको निर्देशनहरूको एउटा फोल्डर हो जुन काम पर्दा AI टुलले पढ्छ। Cove SDK skill मा एउटा छोटो गाइड (`SKILL.md`), हरेक method को सूची (`INDEX.md`) र पूरा सन्दर्भ (`references/`) हुन्छ।

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) डाउनलोड गर्नुहोस् र unzip गर्नुहोस्। तपाईंले `cove-sdk` नामको फोल्डर पाउनुहुनेछ।
2. तपाईंको टुलले skills खोज्ने ठाउँमा त्यो फोल्डर राख्नुहोस्। Claude Code: तपाईंको प्रोजेक्टमा `.claude/skills/cove-sdk`, वा हरेक प्रोजेक्टको लागि `~/.claude/skills/cove-sdk`। Codex: तपाईंको प्रोजेक्टमा `.agents/skills/cove-sdk`, वा `~/.agents/skills/cove-sdk`।
3. तपाईंलाई के चाहिएको हो सोध्नुहोस्, जस्तै "फोटोमा भएको टेक्स्ट पढ्ने Cove स्क्रिप्ट"। काम Cove सँग सम्बन्धित हुँदा टुलले आफैं skill खोल्छ।

Cursor, GitHub Copilot र skills नपढ्ने अन्य टुलहरूले तलको नोट प्रयोग गर्छन्।

## कुनै पनि टुल: AGENTS.md नोट

धेरै AI टुलहरूले तपाईंको प्रोजेक्टको माथि रहेको `AGENTS.md` नामको फाइल पढ्छन्। यसमा [Cove SDK नोट](https://coveide.app/docs/skill/AGENTS.md) कपी गर्नुहोस्। यो छोटो छ: Python, Node र टर्मिनलका नियमहरू, त्रुटिहरू, अनुमतिहरू, फाइलहरू, र हरेक method कहाँ फेला पार्ने भन्ने जानकारी।

यही टेक्स्ट `CLAUDE.md` (Claude Code) र `.github/copilot-instructions.md` (GitHub Copilot) मा पनि काम गर्छ।

## राम्रो नतिजाका लागि सुझावहरू

- स्क्रिप्ट कहाँ चल्छ भन्नुहोस्: "iPhone मा Cove को लागि स्क्रिप्ट", Python, Node वा टर्मिनलमा।
- Cancel (Python मा `None`, Node मा `null`) र तपाईंले सच्याउन सक्ने त्रुटिहरू, जस्तै `permission-denied` ह्यान्डल गर्न भन्नुहोस्।
- एप खुला राखेर Cove मा नयाँ स्क्रिप्ट एकपटक चलाउनुहोस्, ताकि iOS ले अनुमतिहरू माग्न सकोस्।
- यदि कुनै नाम अवस्थित छैन भने, स्क्रिप्ट त्रुटिसहित रोकिन्छ। सहायकलाई `INDEX.md` मा नाम जाँच गर्न भन्नुहोस्।

## हरेक फाइल

| फाइल | यो के हो |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | AI टुलहरूका लागि Cove का वेब पृष्ठहरू र डक्सको सूची। |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | डकुमेन्टेसन पृष्ठहरूको मात्र सूची। |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | एउटै Markdown फाइलमा पूरा डकुमेन्टेसन। |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Unzip गर्न मिल्ने फोल्डरको रूपमा skill। |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | [INDEX.md](https://coveide.app/docs/skill/INDEX.md) र `references/<namespace>.md` सहितको skill गाइड। |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | प्रोजेक्टको `AGENTS.md` का लागि नोट। |

यी डक्सको हरेक पृष्ठ सादा Markdown पनि हो, जुन यसको ठेगानाको अन्तिम स्ल्याशको सट्टा `.md` राखेर उपलब्ध छ, जस्तै [docs/getting-started.md](https://coveide.app/docs/getting-started.md)। सुरुवाती पृष्ठ [docs/index.md](https://coveide.app/docs/index.md) हो।

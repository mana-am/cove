# AI సహాయకులతో ఉపయోగించండి

ChatGPT, Claude, Codex, Cursor మరియు GitHub Copilot వంటి AI సహాయకులకు Cove SDK గురించి తెలిస్తే, అవి మీ కోసం Cove స్క్రిప్ట్‌లను రాయగలవు. వాటికి అవసరమైనవి Cove అందిస్తుంది: ఒక skill, మీ ప్రాజెక్ట్ కోసం ఒక చిన్న నోట్, మరియు మొత్తం డాక్యుమెంటేషన్ ఒకే ఫైల్‌లో.

## అత్యంత వేగవంతమైన మార్గం: ఒక లింక్

చాట్ సహాయకుడిలో, మొత్తం డాక్యుమెంటేషన్ లింక్‌తో మీ అభ్యర్థనను ప్రారంభించండి:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

సహాయకుడు లింక్‌లను తెరవలేకపోతే, బదులుగా ఫైల్‌ను డౌన్‌లోడ్ చేసి చాట్‌కు అటాచ్ చేయండి.

## Cove లో: ఒక కమాండ్

Cove లో మీ ప్రాజెక్ట్‌ను తెరిచి, Help మెను లేదా Command Palette (Cove యొక్క అన్ని కమాండ్‌ల శోధించదగిన జాబితా; కీబోర్డ్‌పై ⇧⌘P) నుండి **Cove SDK: Add Instructions for AI to This Project** ను రన్ చేయండి. ఇది ప్రాజెక్ట్ యొక్క `AGENTS.md` కి ఒక Cove SDK విభాగాన్ని, మరియు `.agents/skills/` అలాగే `.claude/skills/` లకు `cove-sdk` skill ను (లింక్‌లుగా కాకుండా కాపీలుగా) జోడిస్తుంది.

ఈ ఫైల్‌లు iCloud Drive లేదా Git ద్వారా ప్రాజెక్ట్‌తో పాటు ప్రయాణిస్తాయి, కాబట్టి మీ కంప్యూటర్‌లోని AI సాధనం వాటిని కనుగొంటుంది, మరియు అది రాసే స్క్రిప్ట్‌లు Cove లో రన్ అవుతాయి.

మీ API కీతో పనిచేసే Cove యొక్క స్వంత చాట్ అయిన Cove AI కి ఇప్పటికే SDK గురించి తెలుసు మరియు అవసరమైనప్పుడు ఖచ్చితమైన మెథడ్ పారామీటర్లు మరియు ఉదాహరణలను చూడగలదు. సెటప్ చేయాల్సిన అవసరం ఏమీ లేదు.

Cove సైడ్‌బార్‌లో ఓపెన్-సోర్స్ **Cline** ఏజెంట్ యొక్క మీ స్వంత కీని ఉపయోగించే (bring-your-own-key) బిల్డ్‌ను కూడా కలిగి ఉంటుంది. Cline కూడా `AGENTS.md` మరియు `cove-sdk` skill ను చదవడానికి మీ ప్రాజెక్ట్‌లో పై కమాండ్‌ను రన్ చేయండి.

## స్వయంగా: skill

ఒక పని కోసం అవసరమైనప్పుడు AI సాధనం చదివే సూచనల ఫోల్డర్‌ను skill అంటారు. Cove SDK skill లో ఒక చిన్న గైడ్ (`SKILL.md`), ప్రతి మెథడ్ యొక్క జాబితా (`INDEX.md`) మరియు పూర్తి రిఫరెన్స్ (`references/`) ఉంటాయి.

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) ను డౌన్‌లోడ్ చేసి unzip చేయండి. మీకు `cove-sdk` అనే ఫోల్డర్ వస్తుంది.
2. మీ సాధనం skills కోసం వెతికే చోట ఆ ఫోల్డర్‌ను ఉంచండి. Claude Code: మీ ప్రాజెక్ట్‌లో `.claude/skills/cove-sdk`, లేదా ప్రతి ప్రాజెక్ట్ కోసం `~/.claude/skills/cove-sdk`. Codex: మీ ప్రాజెక్ట్‌లో `.agents/skills/cove-sdk`, లేదా `~/.agents/skills/cove-sdk`.
3. మీకు కావలసినది అడగండి, ఉదాహరణకు "ఫోటోలోని టెక్స్ట్‌ను చదివే Cove స్క్రిప్ట్". పని Cove గురించి అయినప్పుడు సాధనం దానంతట అదే skill ను తెరుస్తుంది.

Cursor, GitHub Copilot మరియు skills ను చదవని ఇతర సాధనాలు దిగువ ఉన్న నోట్‌ను ఉపయోగిస్తాయి.

## ఏ సాధనమైనా: AGENTS.md నోట్

చాలా AI సాధనాలు మీ ప్రాజెక్ట్ పైన ఉన్న `AGENTS.md` అనే ఫైల్‌ను చదువుతాయి. దానిలోకి [Cove SDK నోట్](https://coveide.app/docs/skill/AGENTS.md) ను కాపీ చేయండి. ఇది చిన్నది: Python, Node మరియు టెర్మినల్ కోసం నియమాలు, ఎర్రర్లు, అనుమతులు, ఫైల్‌లు మరియు ప్రతి మెథడ్‌ను ఎక్కడ కనుగొనాలో ఇందులో ఉంటాయి.

ఇదే టెక్స్ట్ `CLAUDE.md` (Claude Code) మరియు `.github/copilot-instructions.md` (GitHub Copilot) లలో కూడా పనిచేస్తుంది.

## మంచి ఫలితాల కోసం చిట్కాలు

- స్క్రిప్ట్ ఎక్కడ రన్ అవుతుందో చెప్పండి: "iPhone లోని Cove కోసం స్క్రిప్ట్", Python, Node లేదా టెర్మినల్‌లో.
- Cancel (Python లో `None`, Node లో `null`) ను మరియు `permission-denied` వంటి మీరు పరిష్కరించగల ఎర్రర్లను హ్యాండిల్ చేయమని అడగండి.
- యాప్ తెరిచి ఉన్నప్పుడు కొత్త స్క్రిప్ట్‌ను Cove లో ఒకసారి రన్ చేయండి, తద్వారా iOS అనుమతులను అడగగలదు.
- ఒక పేరు లేకపోతే, స్క్రిప్ట్ ఎర్రర్‌తో ఆగిపోతుంది. `INDEX.md` లో ఆ పేరును తనిఖీ చేయమని సహాయకుడిని అడగండి.

## ప్రతి ఫైల్

| ఫైల్ | అది ఏమిటి |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | AI సాధనాల కోసం Cove వెబ్ పేజీలు మరియు డాక్స్ జాబితా. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | డాక్యుమెంటేషన్ పేజీల జాబితా మాత్రమే. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | మొత్తం డాక్యుమెంటేషన్ ఒకే Markdown ఫైల్‌లో. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | unzip చేయడానికి ఫోల్డర్‌గా skill. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | [INDEX.md](https://coveide.app/docs/skill/INDEX.md) మరియు `references/<namespace>.md` తో కూడిన skill గైడ్. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | ప్రాజెక్ట్ యొక్క `AGENTS.md` కోసం నోట్. |

ఈ డాక్స్‌లోని ప్రతి పేజీ దాని చిరునామా చివరి స్లాష్ స్థానంలో `.md` తో సాదా Markdown గా కూడా ఉంటుంది, ఉదాహరణకు [docs/getting-started.md](https://coveide.app/docs/getting-started.md). ప్రారంభ పేజీ [docs/index.md](https://coveide.app/docs/index.md).

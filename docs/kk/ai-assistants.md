# AI көмекшілерімен қолдану

ChatGPT, Claude, Codex, Cursor және GitHub Copilot сияқты AI көмекшілері Cove SDK-мен танысқаннан кейін сізге Cove скрипттерін жазып бере алады. Cove оларға қажеттінің бәрін жариялайды: skill, жобаңызға арналған қысқаша жазба және бүкіл құжаттама бір файлда.

## Ең жылдам жол: бір сілтеме

Чат-көмекшіде сұрауыңызды бүкіл құжаттамаға сілтемеден бастаңыз:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Егер көмекші сілтемелерді аша алмаса, файлды жүктеп алып, чатқа тіркеңіз.

## Cove ішінде: бір пәрмен

Жобаңызды Cove-да ашып, Help мәзірінен немесе Command Palette-тен (Cove-тың барлық пәрмендерінің ізделетін тізімі; пернетақтада ⇧⌘P) **Cove SDK: Add Instructions for AI to This Project** пәрменін іске қосыңыз. Ол жобаның `AGENTS.md` файлына Cove SDK бөлімін, ал `.agents/skills/` және `.claude/skills/` қалталарына `cove-sdk` skill-ін (сілтеме емес, көшірме ретінде) қосады.

Файлдар жобамен бірге iCloud Drive немесе Git арқылы тасымалданады, сондықтан компьютеріңіздегі AI құралы оларды табады, ал ол жазған скрипттер Cove-да жұмыс істейді.

Cove AI — сіздің API кілтіңізбен жұмыс істейтін Cove-тың өз чаты — SDK-ны бұрыннан біледі және сұраныс бойынша нақты әдіс параметрлері мен мысалдарды таба алады. Ештеңе баптаудың қажеті жоқ.

Сондай-ақ Cove бүйірлік тақтада өз кілтіңізбен жұмыс істейтін ашық бастапқы **Cline** агентін қамтиды. Cline да `AGENTS.md` пен `cove-sdk` skill-ін оқуы үшін жоғарыдағы пәрменді жобаңызда іске қосыңыз.

## Қолмен: skill

Skill — AI құралы тапсырмаға қажет болғанда оқитын нұсқаулықтар қалтасы. Cove SDK skill-інде қысқаша нұсқаулық (`SKILL.md`), барлық әдістер тізімі (`INDEX.md`) және толық анықтамалық (`references/`) бар.

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) файлын жүктеп алып, мұрағаттан шығарыңыз. Сізде `cove-sdk` деген қалта пайда болады.
2. Осы қалтаны құралыңыз skill-дерді іздейтін жерге қойыңыз. Claude Code: жобаңызда `.claude/skills/cove-sdk` немесе барлық жобалар үшін `~/.claude/skills/cove-sdk`. Codex: жобаңызда `.agents/skills/cove-sdk` немесе `~/.agents/skills/cove-sdk`.
3. Қажетті нәрсені сұраңыз, мысалы, "фотодағы мәтінді оқитын Cove скрипті". Тапсырма Cove-қа қатысты болғанда, құрал skill-ді өзі ашады.

Cursor, GitHub Copilot және skill-дерді оқымайтын басқа құралдар төмендегі жазбаны пайдаланады.

## Кез келген құрал: AGENTS.md жазбасы

Көптеген AI құралдары жобаңыздың түбірлік қалтасындағы `AGENTS.md` файлын оқиды. Оған [Cove SDK жазбасын](https://coveide.app/docs/skill/AGENTS.md) көшіріп қойыңыз. Ол қысқа: Python, Node және терминал ережелері, қателер, рұқсаттар, файлдар және әр әдісті қайдан табуға болатыны.

Дәл сол мәтін `CLAUDE.md` (Claude Code) және `.github/copilot-instructions.md` (GitHub Copilot) файлдарында да жұмыс істейді.

## Жақсы нәтиже алуға арналған кеңестер

- Скрипттің қайда орындалатынын көрсетіңіз: "iPhone-дағы Cove-қа арналған скрипт", Python, Node немесе терминалда.
- Бас тартуды (Python-да `None`, Node-та `null`) және өзіңіз түзете алатын қателерді, мысалы `permission-denied`, өңдеуді сұраңыз.
- iOS рұқсат сұрай алуы үшін жаңа скриптті алдымен Cove ашық тұрғанда бір рет іске қосыңыз.
- Егер атау жоқ болса, скрипт қатемен тоқтайды. Көмекшіден атауды `INDEX.md` файлынан тексеруді сұраңыз.

## Барлық файлдар

| Файл | Бұл не |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | AI құралдарына арналған Cove веб-беттері мен құжаттамасының тізімі. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Тек құжаттама беттерінің тізімі. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Бүкіл құжаттама бір Markdown файлында. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Мұрағаттан шығарылатын қалта түріндегі skill. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | [INDEX.md](https://coveide.app/docs/skill/INDEX.md) және `references/<namespace>.md` бар skill нұсқаулығы. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Жобаның `AGENTS.md` файлына арналған жазба. |

Осы құжаттаманың әрбір беті соңғы қиғаш сызықтың орнына `.md` қойылған мекенжайында қарапайым Markdown түрінде де қолжетімді, мысалы [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Бастапқы бет — [docs/index.md](https://coveide.app/docs/index.md).

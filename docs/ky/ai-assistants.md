# AI жардамчылары менен колдонуу

ChatGPT, Claude, Codex, Cursor жана GitHub Copilot сыяктуу AI жардамчылары Cove SDK менен таанышкандан кийин, сиз үчүн Cove скрипттерин жаза алышат. Cove аларга керектүү нерселердин баарын жарыялайт: skill, долбооруңуз үчүн кыскача эскертме жана толук документтер бир файлда.

## Эң тез жолу: бир шилтеме

Чат-жардамчыда сурооңузду толук документтердин шилтемесинен баштаңыз:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Эгер жардамчы шилтемелерди ача албаса, файлды жүктөп алып, анын ордуна чатка тиркеңиз.

## Cove ичинде: бир буйрук

Долбооруңузду Cove ичинде ачып, Жардам (Help) менюсунан же Буйруктар палитрасынан (Command Palette — Cove-дун бардык буйруктарынын издөө тизмеси; клавиатурада ⇧⌘P) **Cove SDK: Add Instructions for AI to This Project** буйругун иштетиңиз. Ал долбоордун `AGENTS.md` файлына Cove SDK бөлүмүн, ал эми `.agents/skills/` жана `.claude/skills/` папкаларына `cove-sdk` skill-ин (шилтеме эмес, көчүрмө түрүндө) кошот.

Файлдар долбоор менен бирге iCloud Drive же Git аркылуу өтөт, андыктан компьютериңиздеги AI куралы аларды табат, ал эми ал жазган скрипттер Cove ичинде иштейт.

Cove AI (өзүңүздүн API ачкычыңыз менен иштеген Cove-дун өз чаты) SDK-ны мурунтан эле билет жана талап боюнча так метод параметрлерин жана мисалдарды таба алат. Эч нерсе тууралоонун кажети жок.

Cove каптал панелинде ачык булактуу **Cline** агентинин өз ачкычыңызды колдонгон версиясын да камтыйт. Cline дагы `AGENTS.md` жана `cove-sdk` skill-ин окушу үчүн долбооруңузда жогорудагы буйрукту иштетиңиз.

## Кол менен: skill

Skill — бул тапшырмага керек болгондо AI куралы окуй турган нускамалар папкасы. Cove SDK skill-инде кыскача колдонмо (`SKILL.md`), бардык методдордун тизмеси (`INDEX.md`) жана толук маалымдама (`references/`) бар.

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) файлын жүктөп алып, архивден чыгарыңыз. Сиз `cove-sdk` деген папка аласыз.
2. Бул папканы куралыңыз skill-дерди издеген жерге коюңуз. Claude Code: долбооруңузда `.claude/skills/cove-sdk`, же бардык долбоорлор үчүн `~/.claude/skills/cove-sdk`. Codex: долбооруңузда `.agents/skills/cove-sdk`, же `~/.agents/skills/cove-sdk`.
3. Эмне керек экенин сураңыз, мисалы, "сүрөттөгү текстти окуй турган Cove скрипти". Тапшырма Cove жөнүндө болгондо, курал skill-ди өзү ачат.

Cursor, GitHub Copilot жана skill-дерди окубаган башка куралдар төмөнкү эскертмени колдонушат.

## Каалаган курал: AGENTS.md эскертмеси

Көптөгөн AI куралдар долбооруңуздун башкы папкасындагы `AGENTS.md` файлын окуйт. Ага [Cove SDK эскертмесин](https://coveide.app/docs/skill/AGENTS.md) көчүрүңүз. Ал кыска: Python, Node жана терминал үчүн эрежелер, каталар, уруксаттар, файлдар жана ар бир методду кайдан табуу керектиги жазылган.

Ушул эле текст `CLAUDE.md` (Claude Code) жана `.github/copilot-instructions.md` (GitHub Copilot) файлдарында да иштейт.

## Жакшы натыйжа алуу үчүн кеңештер

- Скрипт кайда иштей турганын көрсөтүңүз: "iPhone-догу Cove үчүн скрипт", Python, Node же терминалда.
- Жокко чыгарууну (`None` Python-до, `null` Node-до) жана сиз оңдой алган каталарды, мисалы `permission-denied`, иштетүүнү сураңыз.
- iOS уруксат сурай алышы үчүн, жаңы скриптти Cove ичинде колдонмо ачык турганда бир жолу иштетиңиз.
- Эгер аталыш жок болсо, скрипт ката менен токтойт. Жардамчыдан аталышты `INDEX.md` файлынан текшерүүнү сураңыз.

## Бардык файлдар

| Файл | Бул эмне |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | AI куралдары үчүн Cove-дун веб-баракчаларынын жана документтеринин тизмеси. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Документация баракчаларынын гана тизмеси. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Толук документация бир Markdown файлында. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skill, архивден чыгарылуучу папка түрүндө. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Skill-дин колдонмосу, [INDEX.md](https://coveide.app/docs/skill/INDEX.md) жана `references/<namespace>.md` менен. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Долбоордун `AGENTS.md` файлы үчүн эскертме. |

Бул документтердин ар бир баракчасы да жөнөкөй Markdown түрүндө, дарегинин аягындагы сызыкчанын ордуна `.md` коюлган даректе жеткиликтүү, мисалы [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Башкы баракча — [docs/index.md](https://coveide.app/docs/index.md).

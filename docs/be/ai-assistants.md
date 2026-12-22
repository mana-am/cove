# Праца з ШІ-памочнікамі

ШІ-памочнікі, такія як ChatGPT, Claude, Codex, Cursor і GitHub Copilot, могуць пісаць скрыпты для Cove, калі ведаюць Cove SDK. Cove публікуе ўсё неабходнае для гэтага: навык, кароткую нататку для вашага праекта і ўсю дакументацыю ў адным файле.

## Самы хуткі спосаб: адна спасылка

У чаце з памочнікам пачніце запыт са спасылкі на ўсю дакументацыю:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Калі памочнік не можа адкрываць спасылкі, спампуйце файл і прымацуйце яго да чата.

## У Cove: адна каманда

Адкрыйце свой праект у Cove і запусціце **Cove SDK: Add Instructions for AI to This Project** з меню «Даведка» або з палітры каманд (спіс усіх каманд Cove з пошукам; ⇧⌘P на клавіятуры). Яна дадасць раздзел Cove SDK у файл `AGENTS.md` праекта, а таксама навык `cove-sdk` у `.agents/skills/` і `.claude/skills/` (як копіі, а не спасылкі).

Гэтыя файлы перамяшчаюцца разам з праектам праз iCloud Drive або Git, таму ШІ-інструмент на вашым камп'ютары знойдзе іх, а напісаныя ім скрыпты будуць працаваць у Cove.

Cove AI — уласны чат Cove з вашым API-ключом — ужо ведае SDK і можа пры неабходнасці ўдакладняць дакладныя параметры метадаў і прыклады. Наладжваць нічога не трэба.

У Cove таксама ўбудаваны агент з адкрытым зыходным кодам **Cline** на бакавой панэлі (працуе з вашым ключом). Запусціце каманду вышэй у сваім праекце, каб Cline таксама чытаў `AGENTS.md` і навык `cove-sdk`.

## Уручную: навык (skill)

Навык — гэта папка з інструкцыямі, якую ШІ-інструмент чытае, калі гэтага патрабуе задача. Навык Cove SDK змяшчае кароткае кіраўніцтва (`SKILL.md`), спіс усіх метадаў (`INDEX.md`) і поўны даведнік (`references/`).

1. Спампуйце [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) і распакуйце архіў. Вы атрымаеце папку `cove-sdk`.
2. Пакладзіце гэту папку туды, дзе ваш інструмент шукае навыкі. Claude Code: `.claude/skills/cove-sdk` у вашым праекце або `~/.claude/skills/cove-sdk` для ўсіх праектаў. Codex: `.agents/skills/cove-sdk` у вашым праекце або `~/.agents/skills/cove-sdk`.
3. Папрасіце тое, што вам трэба, напрыклад: «скрыпт для Cove, які счытвае тэкст з фота». Інструмент сам адкрые навык, калі задача тычыцца Cove.

Cursor, GitHub Copilot і іншыя інструменты, якія не чытаюць навыкі, выкарыстоўваюць нататку ніжэй.

## Любы інструмент: нататка AGENTS.md

Многія ШІ-інструменты чытаюць файл `AGENTS.md` у корані вашага праекта. Скапіруйце туды [нататку Cove SDK](https://coveide.app/docs/skill/AGENTS.md). Яна кароткая: правілы для Python, Node і тэрмінала, памылкі, дазволы, файлы і звесткі пра тое, дзе знайсці кожны метад.

Гэты ж тэкст працуе ў `CLAUDE.md` (Claude Code) і `.github/copilot-instructions.md` (GitHub Copilot).

## Парады для добрага выніку

- Указвайце, дзе запускаецца скрыпт: «скрыпт для Cove на iPhone», на Python, Node або ў тэрмінале.
- Прасіце апрацоўваць адмену (`None` у Python, `null` у Node) і памылкі, якія вы можаце выправіць, напрыклад `permission-denied`.
- Запусціце новы скрыпт адзін раз у адкрытай праграме Cove, каб iOS магла запытаць дазволы.
- Калі імя не існуе, скрыпт спыніцца з памылкай. Папрасіце памочніка праверыць імя ў `INDEX.md`.

## Усе файлы

| Файл | Што гэта |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Спіс вэб-старонак і дакументацыі Cove для ШІ-інструментаў. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Спіс толькі старонак дакументацыі. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Уся дакументацыя ў адным файле Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Навык у выглядзе папкі для распакавання. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Кіраўніцтва навыку са спасылкамі на [INDEX.md](https://coveide.app/docs/skill/INDEX.md) і `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Нататка для файла `AGENTS.md` праекта. |

Кожная старонка гэтай дакументацыі таксама даступная ў выглядзе звычайнага Markdown па сваім адрасе з `.md` замест апошняга слэша, напрыклад [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Пачатковая старонка — [docs/index.md](https://coveide.app/docs/index.md).

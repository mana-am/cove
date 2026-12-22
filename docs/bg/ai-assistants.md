# Използване с AI асистенти

AI асистенти като ChatGPT, Claude, Codex, Cursor и GitHub Copilot могат да пишат Cove скриптове за вас, след като се запознаят с Cove SDK. Cove публикува всичко необходимо: skill, кратка бележка за вашия проект и цялата документация в един файл.

## Най-бързият начин: една връзка

В чат асистент започнете заявката си с връзката към цялата документация:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Ако асистентът не може да отваря връзки, изтеглете файла и го прикачете към чата.

## В Cove: една команда

Отворете проекта си в Cove и изпълнете **Cove SDK: Add Instructions for AI to This Project** от менюто Help или от Command Palette (списъка с всички команди на Cove с възможност за търсене; ⇧⌘P на клавиатурата). Това добавя раздел за Cove SDK към файла `AGENTS.md` на проекта, както и `cove-sdk` skill в `.agents/skills/` и `.claude/skills/` (като копия, а не връзки).

Файловете се синхронизират с проекта чрез iCloud Drive или Git, така че AI инструментът на вашия компютър ги намира, а скриптовете, които пише, работят в Cove.

Cove AI, собственият чат на Cove с вашия API ключ, вече познава SDK и може да проверява точните параметри на методите и примери при поискване. Не се изисква никаква настройка.

Cove включва и версия на агента с отворен код **Cline** в страничната лента, която използва ваш собствен API ключ. Изпълнете горната команда във вашия проект, за да може Cline също да чете `AGENTS.md` и `cove-sdk` skill.

## На ръка: skill

Skill е папка с инструкции, които AI инструментът чете, когато дадена задача го изисква. Cove SDK skill съдържа кратко ръководство (`SKILL.md`), списък на всеки метод (`INDEX.md`) и пълната справка (`references/`).

1. Изтеглете [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) и го разархивирайте. Ще получите папка с име `cove-sdk`.
2. Поставете тази папка там, където вашият инструмент търси skills. Claude Code: `.claude/skills/cove-sdk` във вашия проект или `~/.claude/skills/cove-sdk` за всеки проект. Codex: `.agents/skills/cove-sdk` във вашия проект или `~/.agents/skills/cove-sdk`.
3. Поискайте това, което ви трябва, например „Cove скрипт, който чете текста в снимка“. Инструментът сам ще отвори skill, когато задачата е свързана с Cove.

Cursor, GitHub Copilot и други инструменти, които не четат skills, използват бележката по-долу.

## За всеки инструмент: бележката AGENTS.md

Много AI инструменти четат файл с име `AGENTS.md` в основната папка на вашия проект. Копирайте [бележката за Cove SDK](https://coveide.app/docs/skill/AGENTS.md) в него. Тя е кратка: правилата за Python, Node и терминала, грешките, разрешенията, файловете и къде да намерите всеки метод.

Същият текст работи в `CLAUDE.md` (Claude Code) и `.github/copilot-instructions.md` (GitHub Copilot).

## Съвети за добри резултати

- Посочете къде се изпълнява скриптът: „скрипт за Cove на iPhone“, на Python, Node или в терминала.
- Поискайте да обработва отмяна (`None` в Python, `null` в Node) и грешки, които можете да коригирате, като например `permission-denied`.
- Изпълнете новия скрипт веднъж в Cove, докато приложението е отворено, за да може iOS да поиска разрешения.
- Ако дадено име не съществува, скриптът спира с грешка. Помолете асистента да провери името в `INDEX.md`.

## Всички файлове

| Файл | Какво представлява |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Списък на уеб страниците и документацията на Cove за AI инструменти. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Списък само на страниците с документация. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Цялата документация в един Markdown файл. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skill под формата на папка за разархивиране. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Ръководството на skill, заедно с [INDEX.md](https://coveide.app/docs/skill/INDEX.md) и `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Бележката за файла `AGENTS.md` на проекта. |

Всяка страница от тази документация е достъпна и като обикновен Markdown на същия адрес с `.md` вместо последната наклонена черта, например [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Началната страница е [docs/index.md](https://coveide.app/docs/index.md).

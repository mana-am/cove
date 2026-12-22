# Работа с ИИ-ассистентами

ИИ-ассистенты, такие как ChatGPT, Claude, Codex, Cursor и GitHub Copilot, смогут писать для вас скрипты для Cove, как только познакомятся с Cove SDK. Для этого Cove публикует всё необходимое: skill, короткую заметку для вашего проекта и всю документацию в одном файле.

## Самый быстрый способ: одна ссылка

В чате с ассистентом начните запрос со ссылки на всю документацию:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Если ассистент не умеет открывать ссылки, скачайте файл и прикрепите его к чату.

## В Cove: одна команда

Откройте проект в Cove и выполните **Cove SDK: Add Instructions for AI to This Project** из меню Help или палитры команд (список всех команд Cove с поиском; ⇧⌘P на клавиатуре). Команда добавит раздел о Cove SDK в файл `AGENTS.md` проекта, а также скопирует skill `cove-sdk` в `.agents/skills/` и `.claude/skills/` (именно как копии, а не ссылки).

Файлы передаются вместе с проектом через iCloud Drive или Git, поэтому ИИ-инструмент на вашем компьютере легко их найдёт, а написанные им скрипты будут работать в Cove.

Cove AI — встроенный чат Cove с вашим API-ключом — уже знает SDK и при необходимости может сам уточнять точные параметры методов и примеры. Настраивать ничего не нужно.

В боковой панели Cove также доступна сборка открытого агента **Cline**, работающего с вашим собственным ключом. Выполните указанную выше команду в проекте, чтобы Cline тоже читал `AGENTS.md` и skill `cove-sdk`.

## Вручную: skill

Skill — это папка с инструкциями, которую ИИ-инструмент читает, когда это нужно для задачи. В skill для Cove SDK есть краткое руководство (`SKILL.md`), список всех методов (`INDEX.md`) и полный справочник (`references/`).

1. Скачайте [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) и распакуйте архив. Вы получите папку `cove-sdk`.
2. Поместите эту папку туда, где ваш инструмент ищет skills. Claude Code: `.claude/skills/cove-sdk` в проекте или `~/.claude/skills/cove-sdk` для всех проектов. Codex: `.agents/skills/cove-sdk` в проекте или `~/.agents/skills/cove-sdk`.
3. Попросите ассистента сделать то, что вам нужно, например: «напиши скрипт для Cove, который считывает текст с фотографии». Инструмент сам откроет skill, когда задача касается Cove.

Cursor, GitHub Copilot и другие инструменты, не поддерживающие skills, используют заметку ниже.

## Любой инструмент: заметка AGENTS.md

Многие ИИ-инструменты читают файл `AGENTS.md` в корне проекта. Скопируйте в него [заметку о Cove SDK](https://coveide.app/docs/skill/AGENTS.md). Она короткая: правила для Python, Node и терминала, ошибки, разрешения, файлы и ссылки на описание всех методов.

Этот же текст подойдёт для `CLAUDE.md` (Claude Code) и `.github/copilot-instructions.md` (GitHub Copilot).

## Советы для лучшего результата

- Указывайте, где будет запускаться скрипт: «скрипт для Cove на iPhone» на Python, Node или в терминале.
- Просите обрабатывать отмену (`None` в Python, `null` в Node) и ошибки, которые можно исправить, например `permission-denied`.
- Запустите новый скрипт один раз при открытом приложении Cove, чтобы iOS могла запросить необходимые разрешения.
- Если какого-то имени не существует, скрипт остановится с ошибкой. Попросите ассистента проверить имя в `INDEX.md`.

## Все файлы

| Файл | Что это |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Список веб-страниц и документации Cove для ИИ-инструментов. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Список только страниц документации. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Вся документация в одном Markdown-файле. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skill в виде архива для распаковки. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Руководство к skill со ссылками на [INDEX.md](https://coveide.app/docs/skill/INDEX.md) и `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Заметка для файла `AGENTS.md` в проекте. |

Любую страницу этой документации можно также открыть в виде обычного Markdown-файла, заменив последний слэш в адресе на `.md`, например [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Начальная страница — [docs/index.md](https://coveide.app/docs/index.md).

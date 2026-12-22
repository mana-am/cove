# Використання з ШІ-асистентами

ШІ-асистенти, як-от ChatGPT, Claude, Codex, Cursor і GitHub Copilot, можуть писати для вас скрипти Cove, щойно ознайомляться з Cove SDK. Cove публікує все, що їм потрібно: навичку (skill), коротку нотатку для вашого проєкту та всю документацію в одному файлі.

## Найшвидший спосіб: одне посилання

У чат-асистенті почніть запит із посилання на всю документацію:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Якщо асистент не може відкривати посилання, завантажте файл і прикріпіть його до чату.

## У Cove: одна команда

Відкрийте свій проєкт у Cove та запустіть **Cove SDK: Add Instructions for AI to This Project** з меню «Довідка» або з палітри команд (список усіх команд Cove із пошуком; ⇧⌘P на клавіатурі). Це додасть розділ Cove SDK до файлу `AGENTS.md` проєкту, а також навичку `cove-sdk` до `.agents/skills/` і `.claude/skills/` (як копії, а не посилання).

Файли передаються разом із проєктом через iCloud Drive або Git, тож ШІ-інструмент на вашому комп'ютері знайде їх, а написані ним скрипти працюватимуть у Cove.

Cove AI — власний чат Cove з вашим API-ключем — уже знає SDK і за потреби може знаходити точні параметри методів та приклади. Нічого налаштовувати не потрібно.

Cove також містить збірку агента з відкритим кодом **Cline** на бічній панелі (зі своїм ключем). Запустіть зазначену вище команду у своєму проєкті, щоб Cline теж читав `AGENTS.md` і навичку `cove-sdk`.

## Уручну: навичка

Навичка (skill) — це папка з інструкціями, яку ШІ-інструмент читає, коли цього потребує завдання. Навичка Cove SDK містить короткий посібник (`SKILL.md`), список усіх методів (`INDEX.md`) і повний довідник (`references/`).

1. Завантажте [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) і розпакуйте архів. Ви отримаєте папку з назвою `cove-sdk`.
2. Помістіть цю папку туди, де ваш інструмент шукає навички. Claude Code: `.claude/skills/cove-sdk` у вашому проєкті або `~/.claude/skills/cove-sdk` для всіх проєктів. Codex: `.agents/skills/cove-sdk` у вашому проєкті або `~/.agents/skills/cove-sdk`.
3. Попросіть про те, що вам потрібно, наприклад: «скрипт Cove, який зчитує текст із фото». Інструмент сам відкриє навичку, коли завдання стосуватиметься Cove.

Cursor, GitHub Copilot та інші інструменти, які не читають навички, використовують нотатку нижче.

## Будь-який інструмент: нотатка AGENTS.md

Багато ШІ-інструментів читають файл під назвою `AGENTS.md` у корені вашого проєкту. Скопіюйте туди [нотатку Cove SDK](https://coveide.app/docs/skill/AGENTS.md). Вона коротка: правила для Python, Node і термінала, помилки, дозволи, файли та підказки, де знайти кожен метод.

Цей самий текст працює у `CLAUDE.md` (Claude Code) та `.github/copilot-instructions.md` (GitHub Copilot).

## Поради для кращого результату

- Указуйте, де запускається скрипт: «скрипт для Cove на iPhone» — на Python, Node або для термінала.
- Попросіть обробляти скасування (`None` у Python, `null` у Node) та помилки, які можна виправити, як-от `permission-denied`.
- Запустіть новий скрипт один раз у Cove з відкритим додатком, щоб iOS могла запитати дозволи.
- Якщо назва не існує, скрипт зупиниться з помилкою. Попросіть асистента перевірити назву в `INDEX.md`.

## Усі файли

| Файл | Що це |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Список вебсторінок і документації Cove для ШІ-інструментів. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Список лише сторінок документації. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Уся документація в одному файлі Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Навичка у вигляді папки для розпакування. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Посібник навички з [INDEX.md](https://coveide.app/docs/skill/INDEX.md) та `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Нотатка для файлу `AGENTS.md` проєкту. |

Кожна сторінка цієї документації також доступна як звичайний Markdown за своєю адресою, якщо замінити останній слеш на `.md`, наприклад [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Початкова сторінка — [docs/index.md](https://coveide.app/docs/index.md).

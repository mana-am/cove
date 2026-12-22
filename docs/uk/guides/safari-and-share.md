# Запуск скриптів із Safari та меню поширення

Cove постачається з двома розширеннями для iOS: **розширенням Safari** (для користувацьких скриптів, що змінюють вебсторінки, і скриптів Cove, які працюють із поточною сторінкою) та **розширенням поширення** (для надсилання тексту, посилань, фото й файлів із будь-якої програми до ваших скриптів).

## Де зберігаються скрипти

Розмістіть свої скрипти у двох папках на верхньому рівні папки Cove (На моєму iPhone/iPad › Cove у програмі «Файли»):

- `Safari Scripts`: скрипти для Safari (скрипти сторінок `*.user.js` та скрипти Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: скрипти Cove, доступні в меню поширення iOS.

Щоразу, коли ви виходите з Cove, програма копіює список скриптів і файли `*.user.js` до своїх розширень. Ви також можете синхронізувати `Safari Scripts` одразу й перевірити, що бачить розширення:

```python
import cove
print(cove.extension.safari.get_scripts())
```

```js
import { extension } from 'cove';
console.log(await extension.safari.getScripts());
```

```sh
cove call extension.safari.getScripts
```

## Користувацькі скрипти Safari (`*.user.js`)

Файл `.user.js` у папці `Safari Scripts` виконується безпосередньо в Safari зі стандартними API браузера.

- **Автоматично на відповідних сайтах**: додайте заголовок `// ==UserScript==` із `@match` або `@include` (а також необов'язкові `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **За запитом із меню**: не вказуйте `@match` і `@include`. Скрипт запускатиметься лише тоді, коли ви виберете його в меню розширення Safari, а значення, яке він поверне через `return`, відобразиться в меню.
- **Передача керування в Cove**: скрипт сторінки не може напряму використовувати API пристрою, тому викличте cove.run('script.py', data), щоб відкрити Cove і запустити скрипт Cove із `Safari Scripts` з поточною сторінкою та вашими додатковими даними `data`.

Збережіть це як `Safari Scripts/reading_mode.user.js`:

```js
// ==UserScript==
// @name        Reading mode
// @description Easier-to-read Wikipedia articles
// @match       *://*.wikipedia.org/wiki/*
// @exclude     *://*.wikipedia.org/wiki/Special:*
// @run-at      document-end
// ==/UserScript==

const style = document.createElement('style');
style.textContent = '#mw-content-text { font-size: 1.08em; line-height: 1.7; max-width: 42em; }';
document.head.append(style);

const button = document.createElement('button');
button.textContent = 'Save in Cove';
button.style.cssText = 'position:fixed;right:12px;bottom:16px;z-index:2147483647;padding:8px 12px;border-radius:10px;border:0;background:#0a84ff;color:#fff;font:14px -apple-system,sans-serif';
button.addEventListener('click', () => cove.run('save_from_safari.py', { from: 'reading mode' }));
document.body.append(button);
```

Увімкніть розширення один раз у **Параметри › Програми › Safari › Розширення › Cove** і надайте йому дозвіл для потрібних сайтів.

## Запуск скрипта Cove на поточній сторінці Safari

Будь-який скрипт `.py`, `.mjs`, `.js`, `.ts` або `.sh` у папці `Safari Scripts` з'являється в меню сторінки Safari › **Cove**. Після вибору скрипта URL-адреса, заголовок, виділений текст, звичайний текст і HTML сторінки (до 1 МБ кожного) надсилаються до Cove, і скрипт запускається.

Зчитуйте сторінку за допомогою `extension.safari.getInput` і надсилайте підсумок (а також необов'язковий JavaScript, який виконається на сторінці після повернення в Safari) за допомогою `extension.safari.setResult`:

```python
from pathlib import Path
import cove

page = cove.extension.safari.get_input()
if page is None:
    print("Pick this script from Safari's page menu › Cove.")
else:
    out = Path(__file__).resolve().parents[1] / "Web Clips" / "latest.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text(f"# {page['title']}\n\n<{page['url']}>\n\n{page['text']}\n")
    note = f"Saved {len(page['text'].split())} words to Web Clips/latest.md"
    cove.extension.safari.set_result(value=note, js="alert(result);")
```

```js
import { mkdirSync, writeFileSync } from 'node:fs';
import { extension } from 'cove';

const page = await extension.safari.getInput();
if (!page) {
  console.log("Pick this script from Safari's page menu › Cove.");
} else {
  const dir = new URL('../Web Clips/', import.meta.url);
  mkdirSync(dir, { recursive: true });
  writeFileSync(new URL('latest.md', dir), `# ${page.title}\n\n<${page.url}>\n\n${page.text}\n`);
  const note = `Saved ${page.text.split(/\s+/).length} words to Web Clips/latest.md`;
  await extension.safari.setResult({ value: note, js: 'alert(result);' });
}
```

## Обробка поширених елементів із будь-якої програми (`Share Scripts`)

Помістіть скрипт у папку `Share Scripts` на верхньому рівні папки Cove, а потім один раз вийдіть із Cove, щоб розширення поширення дізналося про нього.

1. У програмах «Фото», Safari, «Нотатки» або «Файли» натисніть **Поширити** › **Cove** (першого разу — у розділі **Ще**) і виберіть свій скрипт.
2. Меню поширення збереже елементи й запропонує відкрити Cove (розширення поширення iOS не можуть перемикати програми самостійно).
3. Відкрийте Cove: якщо минуло менше 5 хвилин, скрипт запуститься одразу; якщо від 5 хвилин до 24 годин — Cove спочатку запитає підтвердження.

Зчитуйте поширені елементи за допомогою `extension.share.getInput`. Кожен елемент має поле `type` (`"text"`, `"url"`, `"image"` або `"file"`). Зображення та файли копіюються до `~/Cove SDK/Shared`:

```python
import cove

items = cove.extension.share.get_input()
if items is None:
    print("Share text, links, photos or files to Cove and pick this script.")
else:
    for item in items:
        if item["type"] == "text":
            print("Text:", item["text"])
        elif item["type"] == "url":
            print("URL:", item["url"])
        else:
            print(item["type"], item["name"], "->", item["path"])
    cove.ui.toast(text=f"Received {len(items)} item(s)", style="success")
```

```js
import { extension, ui } from 'cove';

const items = await extension.share.getInput();
if (!items) {
  console.log('Share text, links, photos or files to Cove and pick this script.');
} else {
  for (const item of items) {
    if (item.type === 'text') console.log('Text:', item.text);
    else if (item.type === 'url') console.log('URL:', item.url);
    else console.log(item.type, item.name, '->', item.path);
  }
  await ui.toast({ text: `Received ${items.length} item(s)`, style: 'success' });
}
```

## Готові приклади

Cove містить готові приклади в розділі **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: змінює оформлення статей Вікіпедії та додає кнопку збереження.
- `Safari Scripts/word_count.user.js`: підраховує слова за запитом із меню розширення Safari.
- `Safari Scripts/page_to_markdown.py`: зберігає поточну сторінку Safari та виділений фрагмент як Markdown і показує сповіщення в Safari.
- `Share Scripts/share_inbox.py`: додає поширений текст, посилання, фото й файли до `Share Inbox/Share Inbox.md`.

Скопіюйте ці дві папки на верхній рівень папки Cove й один раз вийдіть із Cove, щоб спробувати їх. Докладніше: [extension.safari](../reference/extension.md#extension.safari.getInput) і [extension.share](../reference/extension.md#extension.share.getInput).

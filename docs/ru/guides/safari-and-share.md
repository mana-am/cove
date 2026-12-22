# Запуск скриптов из Safari и меню «Поделиться»

В Cove встроены два расширения iOS: **расширение Safari** (для пользовательских скриптов, меняющих веб-страницы, и скриптов Cove, работающих с текущей страницей) и **расширение «Поделиться»** (для отправки текста, ссылок, фото и файлов из любого приложения в ваши скрипты).

## Где хранятся скрипты

Поместите скрипты в две папки в корне папки Cove (На iPhone/iPad › Cove в приложении «Файлы»):

- `Safari Scripts`: скрипты для Safari (скрипты страниц `*.user.js` и скрипты Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: скрипты Cove, доступные в меню «Поделиться» iOS.

Каждый раз при выходе из Cove приложение копирует список скриптов и файлы `*.user.js` в свои расширения. Вы также можете сразу синхронизировать `Safari Scripts` и проверить, что видит расширение:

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

## Пользовательские скрипты Safari (`*.user.js`)

Файл `.user.js` в папке `Safari Scripts` выполняется прямо в Safari со стандартными API браузера.

- **Автоматически на подходящих сайтах**: добавьте заголовок `// ==UserScript==` с директивой `@match` или `@include` (а также необязательными `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **По запросу из меню**: не указывайте `@match` и `@include`. Скрипт запустится только при выборе в меню расширений Safari, а значение после `return` отобразится в меню.
- **Передача управления в Cove**: скрипт страницы не имеет прямого доступа к API устройства, поэтому вызовите cove.run('script.py', data), чтобы открыть Cove и запустить скрипт Cove из `Safari Scripts` с текущей страницей и вашими дополнительными данными `data`.

Сохраните этот код как `Safari Scripts/reading_mode.user.js`:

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

Один раз включите расширение в разделе **Настройки › Приложения › Safari › Расширения › Cove** и разрешите его работу на нужных сайтах.

## Запуск скрипта Cove на текущей странице Safari

Любой скрипт `.py`, `.mjs`, `.js`, `.ts` или `.sh` в папке `Safari Scripts` появляется в меню страницы Safari › **Cove**. При выборе он отправляет в Cove URL страницы, заголовок, выделенный текст, обычный текст и HTML (до 1 МБ каждый) и запускает скрипт.

Прочитайте страницу с помощью `extension.safari.getInput` и отправьте сводку (а также необязательный JavaScript, который выполнится на странице при возврате в Safari) с помощью `extension.safari.setResult`:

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

## Обработка объектов из любого приложения (`Share Scripts`)

Поместите скрипт в папку `Share Scripts` в корне папки Cove, а затем один раз выйдите из Cove, чтобы расширение «Поделиться» узнало о нём.

1. В приложениях Фото, Safari, Заметки или Файлы нажмите **Поделиться** › **Cove** (в первый раз — в разделе **Ещё**) и выберите свой скрипт.
2. Меню «Поделиться» сохранит объекты и предложит открыть Cove (расширения «Поделиться» в iOS не могут переключаться между приложениями самостоятельно).
3. Откройте Cove: если прошло меньше 5 минут, скрипт запустится сразу; если от 5 минут до 24 часов — Cove сначала спросит подтверждение.

Прочитайте переданные объекты с помощью `extension.share.getInput`. У каждого объекта есть `type` (`"text"`, `"url"`, `"image"` или `"file"`). Изображения и файлы копируются в `~/Cove SDK/Shared`:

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

## Готовые примеры

В Cove включены готовые примеры в папке **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: меняет оформление статей Википедии и добавляет кнопку сохранения.
- `Safari Scripts/word_count.user.js`: подсчитывает слова по запросу из меню расширений Safari.
- `Safari Scripts/page_to_markdown.py`: сохраняет текущую страницу Safari и выделенный фрагмент в Markdown и показывает уведомление в Safari.
- `Share Scripts/share_inbox.py`: добавляет переданный текст, ссылки, фото и файлы в `Share Inbox/Share Inbox.md`.

Скопируйте эти две папки в корень папки Cove и один раз выйдите из приложения, чтобы попробовать их в деле. Подробности: [extension.safari](../reference/extension.md#extension.safari.getInput) и [extension.share](../reference/extension.md#extension.share.getInput).

# Сохранение веб-страницы в Markdown

`web.evaluate` загружает страницу в фоне и выполняет в ней ваш JavaScript; небольшой скрипт там преобразует статью в Markdown, а ваш скрипт на Python или Node сохраняет её в файл.

## Что вы создадите

`save_page.py https://example.com/post` записывает `Clippings/<page title>.md` в папку Cove: заголовок, адрес, а также заголовки, абзацы, списки, ссылки и код из статьи.

Чтобы запускать скрипт прямо из меню расширений Safari или меню «Поделиться» в iOS без быстрой команды, см. [Запуск скриптов из Safari и меню «Поделиться»](safari-and-share.md). Ниже описан способ с быстрой командой, когда нужно, чтобы `web.evaluate` загружал ссылку в фоне.

## Что понадобится

- Cove на iPhone или iPad и подключение к сети.
- Никаких разрешений не требуется.

## Скрипт для страницы

`web.evaluate` выполняет JavaScript как тело асинхронной функции внутри загруженной страницы и возвращает то, что она передаёт в `return`. Сохраните этот код как `Scripts/page-to-markdown.js`; его используют оба скрипта — и на Python, и на Node.

```js
const root = document.querySelector('article') || document.querySelector('main') || document.body;
const skip = new Set(['SCRIPT', 'STYLE', 'NAV', 'FOOTER', 'HEADER', 'ASIDE', 'NOSCRIPT', 'FORM']);
const tick = String.fromCharCode(96);

function inline(node) {
  let out = '';
  for (const child of node.childNodes) {
    if (child.nodeType === Node.TEXT_NODE) { out += child.textContent.replace(/\s+/g, ' '); continue; }
    if (child.nodeType !== Node.ELEMENT_NODE || skip.has(child.tagName)) continue;
    const text = inline(child);
    if (child.tagName === 'A' && child.href) out += '[' + text.trim() + '](' + child.href + ')';
    else if (child.tagName === 'STRONG' || child.tagName === 'B') out += '**' + text + '**';
    else if (child.tagName === 'EM' || child.tagName === 'I') out += '*' + text + '*';
    else if (child.tagName === 'CODE') out += tick + child.textContent + tick;
    else if (child.tagName === 'BR') out += '\n';
    else out += text;
  }
  return out;
}

function block(node, lines) {
  for (const child of node.children) {
    const tag = child.tagName;
    if (skip.has(tag)) continue;
    if (/^H[1-6]$/.test(tag)) lines.push('#'.repeat(Number(tag[1])) + ' ' + inline(child).trim());
    else if (tag === 'P') lines.push(inline(child).trim());
    else if (tag === 'UL' || tag === 'OL') {
      [...child.children].forEach((li, i) => lines.push((tag === 'OL' ? (i + 1) + '. ' : '- ') + inline(li).trim()));
    } else if (tag === 'PRE') lines.push(tick.repeat(3) + '\n' + child.textContent.trimEnd() + '\n' + tick.repeat(3));
    else if (tag === 'IMG' && child.src) lines.push('![' + (child.alt || '') + '](' + child.src + ')');
    else block(child, lines);
  }
  return lines;
}

return { title: document.title, url: location.href, markdown: block(root, []).filter((l) => l.trim()).join('\n\n') };
```

Он специально сделан коротким. Для страниц, которые строятся с помощью JavaScript, может понадобиться `wait_for` (Python) или `waitFor` (Node): CSS-селектор, появления которого нужно дождаться перед запуском скрипта.

<a id="in-python"></a>

## Скрипт на Python

Сохраните его как `Scripts/save_page.py`.

```python
import re
import sys
from pathlib import Path

import cove

here = Path(__file__).parent
url = sys.argv[1] if len(sys.argv) > 1 else cove.shortcuts.get_input()
if not url:
    url = cove.ui.prompt(title="Save which page?", fields=[{"placeholder": "https://", "keyboard": "url"}])
if not url:
    sys.exit("No page given.")

page = cove.web.evaluate(url=url.strip(), script=(here / "page-to-markdown.js").read_text(), timeout=60)

name = re.sub(r"[^\w\- ]+", "", page["title"]).strip()[:80] or "page"
folder = here.parent / "Clippings"
folder.mkdir(exist_ok=True)
path = folder / f"{name}.md"
path.write_text(f"# {page['title']}\n\n<{page['url']}>\n\n{page['markdown']}\n")

print(path)
cove.shortcuts.set_output(value=str(path))
```

Адрес страницы берётся по порядку: из первого аргумента, из входных данных быстрой команды или из запроса на экране. `ui.prompt` возвращает `None`, если нажать «Отменить».

Если вам удобнее инструменты самого Python, `cove.web.get_html(url=...)` возвращает HTML страницы после выполнения её JavaScript, а разобрать его можно с помощью Beautiful Soup (уже предустановлен).

<a id="in-node"></a>

## Скрипт на Node

Сохраните его как `Scripts/save-page.mjs`.

```js
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { shortcuts, ui, web } from 'cove';

const here = new URL('./', import.meta.url);
let url = process.argv[2] ?? (await shortcuts.getInput());
if (!url) url = await ui.prompt({ title: 'Save which page?', fields: [{ placeholder: 'https://', keyboard: 'url' }] });
if (!url) {
  console.error('No page given.');
  process.exit(1);
}

const script = readFileSync(new URL('page-to-markdown.js', here), 'utf8');
const page = await web.evaluate({ url: url.trim(), script, timeout: 60 });

const name = page.title.replace(/[^\w\- ]+/g, '').trim().slice(0, 80) || 'page';
const folder = new URL('../Clippings/', here);
mkdirSync(folder, { recursive: true });
const path = new URL(encodeURIComponent(name) + '.md', folder);
writeFileSync(path, `# ${page.title}\n\n<${page.url}>\n\n${page.markdown}\n`);

console.log(decodeURIComponent(path.pathname));
await shortcuts.setOutput({ value: decodeURIComponent(path.pathname) });
```

## Запуск

В терминале Cove из папки Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Или откройте скрипт и нажмите «Запустить»: он спросит адрес.

## Из меню «Поделиться» в Safari

Быструю команду можно добавить в меню «Поделиться», чтобы она передавала страницу вашему скрипту:

1. В приложении «Команды» создайте новую команду. В её настройках включите **На экране «Поделиться»** и разрешите принимать URL-адреса.
2. Добавьте действие Cove **Run Shell Command**. Команда: `python3 Scripts/save_page.py`. Входные данные: Входные данные быстрой команды.
3. При желании добавьте действие «Показать результат», чтобы видеть путь к сохранённому файлу.

В Safari нажмите «Поделиться» и выберите команду. Команда выполнится в папке Cove, не открывая сам Cove. Скрипт считает адрес с помощью `shortcuts.getInput()` и вернёт путь через `shortcuts.set_output()`. Подробнее в [Запуск скриптов из Команд](shortcuts.md).

При запуске из меню «Поделиться» у скрипта нет окна, поэтому `ui.prompt` завершится ошибкой `needs-foreground`. До него дело доходит, только если адрес не был передан.

## Сохранение копии в другом месте

При запуске в Cove можно также предложить сохранить файл:

- `cove.data.file_export.save(path=str(path))` позволяет сохранить копию в любом месте приложения «Файлы».
- `cove.device.share_sheet.share(paths=[str(path)])` открывает меню «Поделиться» (Заметки, Почта, AirDrop).

Оба вызова требуют, чтобы Cove был открыт на экране, и возвращают `None` после закрытия.

## Что может пойти не так

- `timeout`: страница не успела загрузиться. Увеличьте `timeout` (до 290 секунд) или проверьте сеть.
- `busy`: одновременно загружается больше четырёх страниц `web.*`. Подождите и попробуйте снова.
- `invalid-input`: адрес не является ссылкой http или https.
- Markdown пустой или содержит меню: текст на странице находится вне `article` и `main`. Замените первую строку скрипта для страницы на подходящий CSS-селектор.

## Что дальше

- Более короткий пример: `web_summary.mjs` в папке `cove-sdk` в примерах Cove получает заголовок и текст страницы через `web.evaluate` и делает краткую выжимку на устройстве.
- Сделать снимок страницы вместо этого: [web.screenshot](../reference/web.md#web.screenshot).
- Сделать выжимку сохранённого текста на устройстве: [Краткая выжимка буфера обмена](summarize-clipboard.md).

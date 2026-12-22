# Збереження вебсторінки як Markdown

`web.evaluate` завантажує сторінку у фоновому режимі та виконує на ній ваш JavaScript; невеликий скрипт перетворює статтю на Markdown, а ваш скрипт на Python або Node зберігає її у файл.

## Що ви створите

`save_page.py https://example.com/post` записує файл `Clippings/<page title>.md` у папку Cove: заголовок, адресу, а також заголовки, абзаци, списки, посилання та код зі статті.

Щоб запускати скрипт безпосередньо з меню розширень Safari або панелі поширення iOS без швидкої команди, перегляньте [Запуск скриптів із Safari та панелі поширення](safari-and-share.md). Нижче описано спосіб через швидку команду, коли потрібно, щоб `web.evaluate` завантажував посилання у фоні.

## Що вам знадобиться

- Cove на iPhone або iPad і доступ до мережі.
- Жодних дозволів не потрібно.

## Скрипт для сторінки

`web.evaluate` виконує JavaScript як тіло асинхронної функції всередині завантаженої сторінки та повертає те, що повертає `return`. Збережіть цей код як `Scripts/page-to-markdown.js` — його використовуватимуть обидва скрипти (на Python і на Node).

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

Він навмисно короткий. Для сторінок, які будуються за допомогою JavaScript, може знадобитися `wait_for` (Python) або `waitFor` (Node) — CSS-селектор, появи якого слід дочекатися перед запуском скрипту.

<a id="in-python"></a>

## Скрипт на Python

Збережіть його як `Scripts/save_page.py`.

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

Адреса сторінки береться в такому порядку: перший аргумент, вхідні дані швидкої команди або запит на екрані. `ui.prompt` повертає `None`, якщо натиснути «Скасувати».

Якщо ви віддаєте перевагу стандартним інструментам Python, `cove.web.get_html(url=...)` повертає HTML сторінки після виконання її JavaScript, а розібрати його можна за допомогою Beautiful Soup (уже встановлено).

<a id="in-node"></a>

## Скрипт на Node

Збережіть його як `Scripts/save-page.mjs`.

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

У терміналі Cove, із папки Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Або відкрийте скрипт і натисніть «Запустити»: він запитає адресу.

## Із меню «Поширити» в Safari

Швидка команда може бути в меню «Поширити» та передавати сторінку вашому скрипту:

1. У програмі «Швидкі команди» створіть нову команду. У її деталях увімкніть **Показувати на аркуші поширення** та дозвольте приймати URL-адреси.
2. Додайте дію Cove **Виконати команду оболонки**. Команда: `python3 Scripts/save_page.py`. Ввід: Ввід швидкої команди.
3. За бажанням додайте «Показати результат», щоб бачити шлях до збереженого файлу.

У Safari натисніть «Поширити» та виберіть швидку команду. Команда виконається в папці Cove, не відкриваючи сам Cove. Скрипт зчитує адресу через `shortcuts.getInput()` і повертає шлях через `shortcuts.set_output()`. Докладніше — у [Запуск скриптів із Швидких команд](shortcuts.md).

Під час запуску з меню «Поширити» скрипт не має вікна, тому `ui.prompt` завершиться з помилкою `needs-foreground`. До нього доходить лише тоді, коли адреса не надійшла.

## Збереження копії в іншому місці

Коли ви запускаєте скрипт у Cove, ви також можете запропонувати файл користувачу:

- `cove.data.file_export.save(path=str(path))` дає змогу зберегти копію будь-де в програмі «Файли».
- `cove.device.share_sheet.share(paths=[str(path)])` відкриває панель поширення (Нотатки, Пошта, AirDrop).

Обидва методи потребують, щоб Cove був відкритий на екрані, і повертають `None`, коли ви їх закриваєте.

## Що може піти не так

- `timeout`: сторінка не встигла завантажитися. Збільште `timeout` (до 290 секунд) або перевірте мережу.
- `busy`: одночасно завантажується понад чотири сторінки `web.*`. Зачекайте і спробуйте ще раз.
- `invalid-input`: адреса не є посиланням http або https.
- Markdown порожній або містить меню: сторінка зберігає текст поза `article` і `main`. Змініть перший рядок скрипту для сторінки на потрібний CSS-селектор.

## Наступні кроки

- Коротший приклад: `web_summary.mjs` у папці `cove-sdk` із прикладів Cove отримує заголовок і текст сторінки через `web.evaluate` та підсумовує його на пристрої.
- Зробити знімок сторінки замість тексту: [web.screenshot](../reference/web.md#web.screenshot).
- Підсумувати збережений текст на пристрої: [Підсумування буфера обміну](summarize-clipboard.md).

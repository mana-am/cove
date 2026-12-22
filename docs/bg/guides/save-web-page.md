# Запазване на уеб страница като Markdown

`web.evaluate` зарежда страница във фонов режим и изпълнява вашия JavaScript в нея; малък скрипт там превръща статията в Markdown, а вашият скрипт на Python или Node я запазва като файл.

## Какво създавате

`save_page.py https://example.com/post` записва `Clippings/<page title>.md` в папката на Cove: заглавието, адреса и заглавията, абзаците, списъците, връзките и кода на статията.

За да стартирате скрипт директно от менюто за разширения на Safari или от листа за споделяне на iOS без бърза команда, вижте [Стартиране на скриптове от Safari и листа за споделяне](safari-and-share.md). По-долу е начинът с бърза команда, когато искате `web.evaluate` да изтегли връзка във фонов режим.

## Какво ви е необходимо

- Cove на iPhone или iPad и интернет връзка.
- Не са необходими разрешения.

## Скриптът за страницата

`web.evaluate` изпълнява JavaScript като тяло на асинхронна функция в заредената страница и връща това, което тя подаде с `return`. Запазете това като `Scripts/page-to-markdown.js`; скриптовете на Python и Node използват същия файл.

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

Скриптът е кратък умишлено. Страници, които се изграждат с JavaScript, може да се нуждаят от `wait_for` (Python) или `waitFor` (Node): CSS селектор, който да се изчака преди изпълнението на скрипта.

<a id="in-python"></a>

## Скриптът на Python

Запазете го като `Scripts/save_page.py`.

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

Страницата идва в следния ред: от първия аргумент, от входа на бърза команда или от въпрос на екрана. `ui.prompt` връща `None`, когато докоснете Отказ.

Ако предпочитате собствените инструменти на Python, `cove.web.get_html(url=...)` връща HTML кода на страницата след изпълнението на нейния JavaScript, а Beautiful Soup (предварително инсталиран) може да го обработи.

<a id="in-node"></a>

## Скриптът на Node

Запазете го като `Scripts/save-page.mjs`.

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

## Стартиране

В терминала на Cove, от папката на Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Или отворете скрипта и докоснете Изпълни: ще ви попита за адреса.

## От менюто за споделяне на Safari

Бърза команда може да стои в менюто за споделяне и да подаде страницата на вашия скрипт:

1. В Бързи команди създайте нова бърза команда. В подробностите ѝ включете **Покажи в листа за споделяне** и ѝ разрешете да получава URL адреси.
2. Добавете действието **Run Shell Command** на Cove. Команда: `python3 Scripts/save_page.py`. Вход: Вход от бърза команда.
3. По желание добавете Покажи резултата, за да видите пътя до запазения файл.

В Safari докоснете Споделяне и изберете бързата команда. Командата се изпълнява в папката на Cove, без да отваря Cove. Скриптът прочита адреса с `shortcuts.getInput()` и връща пътя с `shortcuts.set_output()`. Повече в [Стартиране на скриптове от Бързи команди](shortcuts.md).

От менюто за споделяне скриптът няма прозорец, така че `ui.prompt` ще завърши с грешка `needs-foreground`. До него се стига само когато не е подаден адрес.

## Запазване на копие другаде

Когато го стартирате в Cove, можете също да предложите файла:

- `cove.data.file_export.save(path=str(path))` ви позволява да запазите копие навсякъде в приложението Файлове.
- `cove.device.share_sheet.share(paths=[str(path)])` отваря листа за споделяне (Бележки, Поща, AirDrop).

И двете изискват Cove да е отворен на екрана и връщат `None`, когато ги затворите.

## Какво може да се обърка

- `timeout`: страницата не се е заредила навреме. Увеличете `timeout` (до 290 секунди) или проверете мрежата.
- `busy`: зареждат се повече от четири `web.*` страници едновременно. Изчакайте и опитайте отново.
- `invalid-input`: адресът не е http или https връзка.
- Markdown файлът е празен или съдържа менюта: страницата държи текста си извън `article` и `main`. Променете първия ред на скрипта за страницата на правилния CSS селектор.

## Следващи стъпки

- По-кратък пример: `web_summary.mjs` в папката `cove-sdk` на Примерите в Cove извлича заглавието и текста на страница с `web.evaluate` и ги обобщава на устройството.
- Вместо това направете снимка на страница: [web.screenshot](../reference/web.md#web.screenshot).
- Обобщете запазения текст на устройството: [Обобщаване на клипборда](summarize-clipboard.md).

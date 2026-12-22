# Зачувајте веб-страница како Markdown

`web.evaluate` вчитува страница во заднина и извршува ваш JavaScript во неа; мала скрипта таму ја претвора статијата во Markdown, а вашата скрипта на Python или Node ја зачувува како датотека.

## Што градите

`save_page.py https://example.com/post` запишува `Clippings/<page title>.md` во папката на Cove: насловот, адресата и насловите, пасусите, листите, врските и кодот од статијата.

За да извршите скрипта директно од менито за екстензии на Safari или листот за споделување на iOS без кратенка, видете [Извршување скрипти од Safari и Share Sheet](safari-and-share.md). Подолу е начинот со кратенка кога сакате `web.evaluate` да преземе врска во заднина.

## Што ви треба

- Cove на iPhone или iPad, и интернет-врска.
- Не се потребни дозволи.

## Скриптата на страницата

`web.evaluate` извршува JavaScript како тело на асинхрона функција внатре во вчитаната страница и го враќа она што таа го враќа со `return`. Зачувајте го ова како `Scripts/page-to-markdown.js`; го користат и скриптата на Python и скриптата на Node.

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

Намерно е кратка. Страниците што се градат со JavaScript можеби ќе имаат потреба од `wait_for` (Python) или `waitFor` (Node): CSS-селектор што треба да се почека пред да се изврши скриптата.

<a id="in-python"></a>

## Скриптата во Python

Зачувајте ја како `Scripts/save_page.py`.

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

Страницата доаѓа од, по редослед: првиот аргумент, влезот на кратенката или прашање на екранот. `ui.prompt` враќа `None` кога ќе допрете Cancel.

Ако ги претпочитате алатките на Python, `cove.web.get_html(url=...)` го враќа HTML-от на страницата откако ќе се изврши нејзиниот JavaScript, а Beautiful Soup (прединсталиран) може да го расчлени.

<a id="in-node"></a>

## Скриптата во Node

Зачувајте ја како `Scripts/save-page.mjs`.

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

## Извршете ја

Во терминалот на Cove, од папката на Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Или отворете ја скриптата и допрете Run: ќе ви побара адреса.

## Од менито за споделување на Safari

Кратенка може да стои во менито за споделување и да ѝ ја предаде страницата на вашата скрипта:

1. Во Shortcuts, направете нова кратенка. Во нејзините детали, вклучете **Show in Share Sheet** и дозволете ѝ да прима URL-адреси.
2. Додајте го дејството **Run Shell Command** на Cove. Команда: `python3 Scripts/save_page.py`. Влез: Shortcut Input.
3. По желба додајте Show Result, за да ја видите патеката на зачуваната датотека.

Во Safari, допрете Share и изберете ја кратенката. Командата се извршува во папката на Cove без да го отвори Cove. Скриптата ја чита адресата со `shortcuts.getInput()` и ја враќа патеката со `shortcuts.set_output()`. Повеќе во [Извршување скрипти од Shortcuts](shortcuts.md).

Од менито за споделување скриптата нема прозорец, па `ui.prompt` би паднало со `needs-foreground`. Се стигнува до него само кога не е предадена адреса.

## Зачувајте копија на друго место

Кога ја извршувате во Cove, можете да ја понудите и датотеката:

- `cove.data.file_export.save(path=str(path))` ви овозможува да зачувате копија каде било во апликацијата Files.
- `cove.device.share_sheet.share(paths=[str(path)])` го отвора листот за споделување (Notes, Mail, AirDrop).

Двете бараат Cove да биде отворен на екранот и враќаат `None` кога ќе ги затворите.

## Што може да тргне наопаку

- `timeout`: страницата не се вчита навреме. Зголемете го `timeout` (до 290 секунди) или проверете ја мрежата.
- `busy`: се вчитуваат повеќе од четири `web.*` страници одеднаш. Почекајте и обидете се повторно.
- `invalid-input`: адресата не е http или https врска.
- Markdown-от е празен или содржи менија: страницата го чува својот текст надвор од `article` и `main`. Променете го првиот ред од скриптата на страницата со точниот CSS-селектор.

## Следни чекори

- Пократок пример: `web_summary.mjs` во папката `cove-sdk` од примерите на Cove ги презема насловот и текстот на страницата со `web.evaluate` и ги резимира на уредот.
- Направете слика од страницата наместо тоа: [web.screenshot](../reference/web.md#web.screenshot).
- Резимирајте го зачуваниот текст на уредот: [Резимирање на таблата со исечоци](summarize-clipboard.md).

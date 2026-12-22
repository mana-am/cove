# Сачувајте веб-страницу као Markdown

`web.evaluate` учитава страницу у позадини и покреће ваш JavaScript у њој; мала скрипта тамо претвара чланак у Markdown, а ваша Python или Node скрипта га чува као датотеку.

## Шта правите

`save_page.py https://example.com/post` записује `Clippings/<page title>.md` у фасцикли апликације Cove: наслов, адресу и наслове, пасусе, листе, везе и кôд из чланка.

Да бисте покренули скрипту директно из менија екстензија у прегледачу Safari или са листа за дељење у iOS-у без пречице, погледајте [Покретање скрипти из Safari и са листа за дељење](safari-and-share.md). Испод је приказан начин са пречицом када желите да `web.evaluate` преузме везу у позадини.

## Шта вам је потребно

- Cove на iPhone или iPad уређају и интернет веза.
- Нису потребне дозволе.

## Скрипта странице

`web.evaluate` покреће JavaScript као тело асинхроне функције унутар учитане странице и враћа оно што она врати помоћу `return`. Сачувајте ово као `Scripts/page-to-markdown.js`; користе је и Python и Node скрипта.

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

Намерно је кратка. Страницама које се саме граде помоћу JavaScript-а може бити потребан `wait_for` (Python) или `waitFor` (Node): CSS селектор који се чека пре покретања скрипте.

<a id="in-python"></a>

## Скрипта у језику Python

Сачувајте је као `Scripts/save_page.py`.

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

Страница долази овим редоследом: први аргумент, улаз пречице или питање на екрану. `ui.prompt` враћа `None` када додирнете Откажи.

Ако више волите сопствене алате језика Python, `cove.web.get_html(url=...)` враћа HTML странице након што се њен JavaScript изврши, а Beautiful Soup (унапред инсталиран) може да га рашчлани.

<a id="in-node"></a>

## Скрипта у окружењу Node

Сачувајте је као `Scripts/save-page.mjs`.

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

## Покретање

У терминалу апликације Cove, из фасцикле апликације Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Или отворите скрипту и додирните Покрени: тражиће адресу.

## Из менија за дељење у Safari

Пречица може да стоји у менију за дељење и проследи страницу вашој скрипти:

1. У апликацији Пречице направите нову пречицу. У њеним детаљима укључите **Прикажи на листу дељења** и дозволите јој да прима URL-ове.
2. Додајте радњу **Run Shell Command** апликације Cove. Команда: `python3 Scripts/save_page.py`. Улаз: Улаз пречице.
3. По жељи додајте Прикажи резултат да бисте видели путању сачуване датотеке.

У Safari додирните Дели и изаберите пречицу. Команда се покреће у фасцикли апликације Cove без отварања апликације Cove. Скрипта чита адресу помоћу `shortcuts.getInput()` и враћа путању помоћу `shortcuts.set_output()`. Више у [Покретање скрипти из апликације Пречице](shortcuts.md).

Из менија за дељење скрипта нема прозор, па би `ui.prompt` пао са `needs-foreground`. До њега се долази само када није стигла ниједна адреса.

## Чување копије на другом месту

Када је покренете у апликацији Cove, можете и да понудите датотеку:

- `cove.data.file_export.save(path=str(path))` вам омогућава да сачувате копију било где у апликацији Датотеке.
- `cove.device.share_sheet.share(paths=[str(path)])` отвара лист за дељење (Белешке, Пошта, AirDrop).

Оба захтевају да Cove буде отворен на екрану и враћају `None` када их затворите.

## Шта може да пође по злу

- `timeout`: страница се није учитала на време. Повећајте `timeout` (до 290 секунди) или проверите мрежу.
- `busy`: више од четири `web.*` странице се учитава истовремено. Сачекајте и покушајте поново.
- `invalid-input`: адреса није http или https веза.
- Markdown је празан или садржи меније: страница држи текст ван `article` и `main`. Промените први ред скрипте странице на одговарајући CSS селектор.

## Следећи кораци

- Краћи пример: `web_summary.mjs` у фасцикли `cove-sdk` у Примерима апликације Cove преузима наслов и текст странице помоћу `web.evaluate` и сумира их на уређају.
- Уместо тога направите снимак странице: [web.screenshot](../reference/web.md#web.screenshot).
- Сумирајте сачувани текст на уређају: [Сумирање привремене меморије](summarize-clipboard.md).

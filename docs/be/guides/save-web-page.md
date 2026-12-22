# Захаванне вэб-старонкі ў Markdown

`web.evaluate` загружае старонку ў фоне і выконвае ў ёй ваш JavaScript; невялікі скрыпт пераўтварае артыкул у Markdown, а ваш скрыпт на Python або Node захоўвае яго як файл.

## Што вы створыце

`save_page.py https://example.com/post` запісвае `Clippings/<page title>.md` у папцы Cove: загаловак, адрас, а таксама загалоўкі, абзацы, спісы, спасылкі і код артыкула.

Каб запускаць скрыпт непасрэдна з меню пашырэнняў Safari або меню «Падзяліцца» iOS без каманды, глядзіце [Запуск скрыптоў з Safari і меню «Падзяліцца»](safari-and-share.md). Ніжэй апісаны спосаб праз Каманды, калі вам трэба, каб `web.evaluate` загрузіў спасылку ў фоне.

## Што вам спатрэбіцца

- Cove на iPhone або iPad і падключэнне да сеткі.
- Дазволы не патрэбныя.

## Скрыпт старонкі

`web.evaluate` выконвае JavaScript як цела асінхроннай функцыі ўнутры загружанай старонкі і вяртае тое, што яна вяртае праз `return`. Захавайце гэта як `Scripts/page-to-markdown.js`; яго выкарыстоўваюць абодва скрыпты — на Python і на Node.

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

Ён наўмысна кароткі. Старонкам, якія будуюць свой змест з дапамогай JavaScript, можа спатрэбіцца `wait_for` (Python) або `waitFor` (Node): CSS-селектар, якога трэба дачакацца перад запускам скрыпта.

<a id="in-python"></a>

## Скрыпт на Python

Захавайце яго як `Scripts/save_page.py`.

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

Старонка бярэцца ў такім парадку: першы аргумент, уваходныя даныя каманды або запыт на экране. `ui.prompt` вяртае `None`, калі націснуць «Адмяніць».

Калі вы аддаеце перавагу ўласным інструментам Python, `cove.web.get_html(url=...)` вяртае HTML старонкі пасля выканання JavaScript, а Beautiful Soup (ужо ўсталяваны) можа яго разабраць.

<a id="in-node"></a>

## Скрыпт на Node

Захавайце яго як `Scripts/save-page.mjs`.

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

У тэрмінале Cove з папкі Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Або адкрыйце скрыпт і націсніце «Запусціць»: ён запытае адрас.

## З меню «Падзяліцца» ў Safari

Каманда можа знаходзіцца ў меню «Падзяліцца» і перадаваць старонку вашаму скрыпту:

1. У праграме «Каманды» стварыце новую каманду. У яе наладах уключыце **Паказваць на аркушы «Падзяліцца»** і дазвольце прымаць URL-адрасы.
2. Дадайце дзеянне Cove **Run Shell Command**. Каманда: `python3 Scripts/save_page.py`. Уваходныя даныя: Shortcut Input.
3. Пры жаданні дадайце «Паказаць вынік», каб бачыць шлях да захаванага файла.

У Safari націсніце «Падзяліцца» і выберыце каманду. Каманда выканаецца ў папцы Cove без адкрыцця самога Cove. Скрыпт счытвае адрас праз `shortcuts.getInput()` і вяртае шлях праз `shortcuts.set_output()`. Падрабязней у [Запуск скрыптоў з Каманд](shortcuts.md).

Пры запуску з меню «Падзяліцца» ў скрыпта няма акна, таму `ui.prompt` завершыцца з памылкай `needs-foreground`. Да яго даходзіць толькі тады, калі адрас не быў перададзены.

## Захаванне копіі ў іншым месцы

Калі вы запускаеце скрыпт у Cove, вы таксама можаце прапанаваць файл:

- `cove.data.file_export.save(path=str(path))` дазваляе захаваць копію ў любым месцы ў праграме «Файлы».
- `cove.device.share_sheet.share(paths=[str(path)])` адкрывае меню «Падзяліцца» («Нататкі», «Пошта», AirDrop).

Абодва метады патрабуюць, каб праграма Cove была адкрыта на экране, і вяртаюць `None` пры закрыцці.

## Што можа пайсці не так

- `timeout`: старонка не паспела загрузіцца. Павялічце `timeout` (да 290 секунд) або праверце сетку.
- `busy`: адначасова загружаецца больш за чатыры старонкі `web.*`. Пачакайце і паспрабуйце зноў.
- `invalid-input`: адрас не з'яўляецца спасылкай http або https.
- Markdown пусты або ўтрымлівае меню: тэкст старонкі знаходзіцца па-за `article` і `main`. Змяніце першы радок скрыпта старонкі на патрэбны CSS-селектар.

## Наступныя крокі

- Карацейшы прыклад: `web_summary.mjs` у папцы `cove-sdk` у раздзеле Examples праграмы Cove атрымлівае загаловак і тэкст старонкі праз `web.evaluate` і абагульняе іх на прыладзе.
- Замест гэтага зрабіць здымак старонкі: [web.screenshot](../reference/web.md#web.screenshot).
- Абагульніць захаваны тэкст на прыладзе: [Абагульненне буфера абмену](summarize-clipboard.md).

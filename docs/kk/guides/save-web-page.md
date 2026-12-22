# Веб-бетті Markdown ретінде сақтау

`web.evaluate` бетті көрінбейтін режимде жүктеп, онда сіздің JavaScript кодыңызды орындайды; ондағы шағын скрипт мақаланы Markdown-ға айналдырады, ал сіздің Python немесе Node скриптіңіз оны файл ретінде сақтайды.

## Не жасайсыз

`save_page.py https://example.com/post` пәрмені Cove қалтасында `Clippings/<page title>.md` файлын жазады: тақырыбы, мекенжайы және мақаланың тақырыпшалары, абзацтары, тізімдері, сілтемелері мен коды.

Жылдам пәрменсіз-ақ скриптті тікелей Safari кеңейтім мәзірінен немесе iOS бөлісу парағынан іске қосу үшін [Скрипттерді Safari мен Бөлісу парағынан іске қосу](safari-and-share.md) бөлімін қараңыз. Төменде `web.evaluate` көмегімен сілтемені фонда жүктеп алуға арналған жылдам пәрмен тәсілі берілген.

## Не қажет

- iPhone немесе iPad құрылғысындағы Cove және желі.
- Ешқандай рұқсат қажет емес.

## Бет скрипті

`web.evaluate` JavaScript кодын жүктелген беттің ішіндегі асинхронды функцияның денесі ретінде орындайды және `return` қайтарған мәнді береді. Мұны `Scripts/page-to-markdown.js` ретінде сақтаңыз; Python және Node скрипттерінің екеуі де осыны пайдаланады.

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

Ол әдейі қысқа жазылған. JavaScript арқылы құрылатын беттерге скрипт орындалмас бұрын күту үшін `wait_for` (Python) немесе `waitFor` (Node) — CSS селекторы қажет болуы мүмкін.

<a id="in-python"></a>

## Python тіліндегі скрипт

Оны `Scripts/save_page.py` ретінде сақтаңыз.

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

Бет мына ретпен алынады: бірінші аргумент, жылдам пәрменнің кірісі немесе экрандағы сұрақ. Бас тарту түймесін басқанда `ui.prompt` `None` қайтарады.

Егер Python-ның өз құралдарын қаласаңыз, `cove.web.get_html(url=...)` беттің JavaScript коды орындалғаннан кейінгі HTML-ін қайтарады, ал Beautiful Soup (алдын ала орнатылған) оны талдай алады.

<a id="in-node"></a>

## Node тіліндегі скрипт

Оны `Scripts/save-page.mjs` ретінде сақтаңыз.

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

## Іске қосу

Cove терминалында, Cove қалтасынан:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Немесе скриптті ашып, Іске қосу түймесін түртіңіз: ол мекенжайды сұрайды.

## Safari-дың бөлісу мәзірінен

Жылдам пәрмен бөлісу мәзірінде тұрып, бетті скриптіңізге бере алады:

1. Пәрмендер қолданбасында жаңа жылдам пәрмен жасаңыз. Оның мәліметтерінде **Бөлісу парағында көрсету** параметрін қосып, URL мекенжайларын қабылдауға рұқсат етіңіз.
2. Cove-тың **Run Shell Command** әрекетін қосыңыз. Пәрмен: `python3 Scripts/save_page.py`. Кіріс: Shortcut Input.
3. Қалауыңызша, сақталған файлдың жолын көру үшін Show Result әрекетін қосыңыз.

Safari-да Бөлісу түймесін түртіп, жылдам пәрменді таңдаңыз. Пәрмен Cove-ты ашпай-ақ Cove қалтасында орындалады. Скрипт мекенжайды `shortcuts.getInput()` арқылы оқып, жолды `shortcuts.set_output()` арқылы қайтарады. Толығырақ [Скрипттерді Пәрмендерден іске қосу](shortcuts.md) бөлімінде.

Бөлісу мәзірінен іске қосқанда скрипттің терезесі болмайды, сондықтан `ui.prompt` `needs-foreground` қатесімен сәтсіз аяқталады. Ол тек мекенжай берілмеген кезде ғана шақырылады.

## Көшірмесін басқа жерде сақтау

Оны Cove-та іске қосқан кезде файлды сақтауды да ұсына аласыз:

- `cove.data.file_export.save(path=str(path))` көшірмесін Файлдар қолданбасының кез келген жеріне сақтауға мүмкіндік береді.
- `cove.device.share_sheet.share(paths=[str(path)])` бөлісу парағын (Жазбалар, Пошта, AirDrop) ашады.

Екеуі де экранда Cove-тың ашық болуын талап етеді және оларды жапқан кезде `None` қайтарады.

## Не дұрыс болмауы мүмкін

- `timeout`: бет уақытында жүктелмеді. `timeout` мәнін (290 секундқа дейін) көбейтіңіз немесе желіні тексеріңіз.
- `busy`: бір уақытта төрттен көп `web.*` беті жүктелуде. Күте тұрып, қайталап көріңіз.
- `invalid-input`: мекенжай http немесе https сілтемесі емес.
- Markdown бос немесе ішінде мәзірлер бар: бет мәтінін `article` және `main` сыртында сақтайды. Бет скриптінің бірінші жолын дұрыс CSS селекторына өзгертіңіз.

## Келесі қадамдар

- Қысқарақ мысал: Cove Мысалдарының `cove-sdk` қалтасындағы `web_summary.mjs` `web.evaluate` арқылы беттің тақырыбы мен мәтінін алып, оны құрылғыда қорытындылайды.
- Оның орнына беттің суретін түсіріңіз: [web.screenshot](../reference/web.md#web.screenshot).
- Сақталған мәтінді құрылғыда қорытындылаңыз: [Алмасу буферін қорытындылау](summarize-clipboard.md).

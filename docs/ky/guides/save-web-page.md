# Веб-баракчаны Markdown катары сактоо

`web.evaluate` баракчаны көмүскөдө жүктөп, анын ичинде сиздин JavaScript кодуңузду иштетет; андагы чакан скрипт макаланы Markdown форматына айландырат, ал эми Python же Node скриптиңиз аны файл катары сактайт.

## Эмне түзөсүз

`save_page.py https://example.com/post` буйругу Cove папкасына `Clippings/<page title>.md` файлын жазат: аталышын, дарегин жана макаланын баш сөздөрүн, абзацтарын, тизмелерин, шилтемелерин жана кодун.

Скриптти кыска жолсуз эле түз Safari'нин кеңейтүүлөр менюсунан же iOS'тун бөлүшүү барагынан иштетүү үчүн [Safari'ден жана Бөлүшүү барагынан скрипттерди иштетүү](safari-and-share.md) бөлүмүн караңыз. Төмөндө `web.evaluate` аркылуу шилтемени фондо жүктөө үчүн кыска жол ыкмасы берилген.

## Эмне керек

- iPhone же iPad'дагы Cove жана интернет байланышы.
- Эч кандай уруксаттар талап кылынбайт.

## Баракча скрипти

`web.evaluate` JavaScript'ти жүктөлгөн баракчанын ичиндеги асинхрондук функциянын денеси катары иштетет жана ал `return` кылган маанини кайтарат. Муну `Scripts/page-to-markdown.js` катары сактаңыз; аны Python жана Node скрипттеринин экөө тең колдонот.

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

Ал атайылап кыска жазылган. JavaScript менен түзүлүүчү баракчаларга скрипт иштегенге чейин күтө турган CSS селектору — `wait_for` (Python) же `waitFor` (Node) керек болушу мүмкүн.

<a id="in-python"></a>

## Python'догу скрипт

Аны `Scripts/save_page.py` катары сактаңыз.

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

Баракчанын дареги төмөнкү тартипте алынат: биринчи аргументтен, кыска жолдун кириш маалыматынан же экрандагы суроодон. Жокко чыгаруу басылганда `ui.prompt` `None` кайтарат.

Эгер Python'дун өз куралдарын колдонгуңуз келсе, `cove.web.get_html(url=...)` JavaScript иштегенден кийинки баракчанын HTML кодун кайтарат, ал эми Beautiful Soup (алдын ала орнотулган) аны талдап бере алат.

<a id="in-node"></a>

## Node'догу скрипт

Аны `Scripts/save-page.mjs` катары сактаңыз.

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

## Аны иштетүү

Cove'дун терминалында, Cove папкасынан:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Же скриптти ачып, Иштетүү баскычын басыңыз: ал даректи сурайт.

## Safari'нин бөлүшүү менюсунан

Кыска жол бөлүшүү менюсунда туруп, баракчаны скриптиңизге өткөрүп бере алат:

1. Командалар колдонмосунда жаңы кыска жол түзүңүз. Анын чоо-жайында **Бөлүшүү барагында көрсөтүү** параметрин күйгүзүп, URL даректерин кабыл алууга уруксат бериңиз.
2. Cove'дун **Run Shell Command** аракетин кошуңуз. Буйрук: `python3 Scripts/save_page.py`. Кириш: Shortcut Input.
3. Кааласаңыз, сакталган файлдын жолун көрүү үчүн Show Result аракетин кошуңуз.

Safari'де Бөлүшүү баскычын басып, кыска жолду тандаңыз. Буйрук Cove'ду ачпастан эле Cove папкасында иштейт. Скрипт даректи `shortcuts.getInput()` аркылуу окуп, жолду `shortcuts.set_output()` аркылуу кайтарат. Кененирээк маалымат [Командалардан скрипттерди иштетүү](shortcuts.md) бөлүмүндө.

Бөлүшүү менюсунан иштетилгенде скрипттин терезеси болбойт, ошондуктан `ui.prompt` `needs-foreground` катасы менен аяктайт. Ал эч кандай дарек келбеген учурда гана ишке кирет.

## Көчүрмөсүн башка жерге сактоо

Аны Cove'до иштеткенде, файлды башка жерге да сунуштай аласыз:

- `cove.data.file_export.save(path=str(path))` көчүрмөнү Файлдар колдонмосунун каалаган жерине сактоого мүмкүндүк берет.
- `cove.device.share_sheet.share(paths=[str(path)])` бөлүшүү барагын ачат (Эскертмелер, Почта, AirDrop).

Экөө тең экранда Cove ачык болушун талап кылат жана аларды жапканыңызда `None` кайтарат.

## Эмне туура эмес болушу мүмкүн

- `timeout`: баракча өз убагында жүктөлгөн жок. `timeout` маанисин көбөйтүңүз (290 секундга чейин) же тармакты текшериңиз.
- `busy`: бир убакта төрттөн ашык `web.*` баракчасы жүктөлүп жатат. Күтө туруп, кайра аракет кылыңыз.
- `invalid-input`: дарек http же https шилтемеси эмес.
- Markdown бош же анда менюлар бар: баракча текстин `article` жана `main` сыртында сактайт. Баракча скриптинин биринчи сабын туура CSS селекторуна өзгөртүңүз.

## Кийинки кадамдар

- Кыскараак мисал: Cove'дун Мисалдар бөлүмүндөгү `cove-sdk` папкасындагы `web_summary.mjs` баракчанын аталышын жана текстин `web.evaluate` аркылуу алып, түзмөктүн өзүндө кыскача мазмунун түзөт.
- Анын ордуна баракчаны сүрөткө тартып алыңыз: [web.screenshot](../reference/web.md#web.screenshot).
- Сакталган тексттин кыскача мазмунун түзмөктө түзүңүз: [Алмашуу буферин жыйынтыктоо](summarize-clipboard.md).

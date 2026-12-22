# Запуск скрыптаў з Safari і меню «Падзяліцца»

Cove уключае два пашырэнні iOS: **пашырэнне Safari** (для карыстальніцкіх скрыптаў, якія змяняюць вэб-старонкі, і скрыптаў Cove, што працуюць з бягучай старонкай) і **пашырэнне «Падзяліцца»** (для адпраўкі тэксту, спасылак, фота і файлаў з любой праграмы ў вашы скрыпты).

## Дзе захоўваюцца скрыпты

Змясціце свае скрыпты ў дзве папкі ў корані папкі Cove (На маім iPhone/iPad › Cove у праграме «Файлы»):

- `Safari Scripts`: скрыпты для Safari (скрыпты старонак `*.user.js` і скрыпты Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: скрыпты Cove, даступныя ў меню «Падзяліцца» iOS.

Кожны раз, калі вы выходзіце з Cove, праграма капіруе спіс скрыптаў і файлы `*.user.js` у свае пашырэнні. Вы таксама можаце сінхранізаваць `Safari Scripts` адразу і праверыць, што бачыць пашырэнне:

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

## Карыстальніцкія скрыпты Safari (`*.user.js`)

Файл `.user.js` у `Safari Scripts` выконваецца непасрэдна ў Safari са стандартнымі API браўзера.

- **Аўтаматычна на адпаведных сайтах**: дадайце загаловак `// ==UserScript==` з `@match` або `@include` (а таксама неабавязковымі `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Па запыце з меню**: не дадавайце `@match` і `@include`. Скрыпт запускаецца толькі тады, калі вы выбіраеце яго ў меню пашырэння Safari, і ўсё, што ён вяртае праз `return`, паказваецца ў меню.
- **Перадача кіравання ў Cove**: скрыпт старонкі не можа выкарыстоўваць API прылады напрамую, таму выклічце cove.run('script.py', data), каб адкрыць Cove і запусціць скрыпт Cove у `Safari Scripts` з бягучай старонкай і вашымі дадатковымі `data`.

Захавайце гэта як `Safari Scripts/reading_mode.user.js`:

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

Уключыце пашырэнне адзін раз у **Налады › Праграмы › Safari › Пашырэнні › Cove** і дазвольце яго на патрэбных сайтах.

## Запуск скрыпта Cove на бягучай старонцы Safari

Любы скрыпт `.py`, `.mjs`, `.js`, `.ts` або `.sh` у `Safari Scripts` з'яўляецца ў меню старонкі Safari › **Cove**. Пры яго выбары URL старонкі, загаловак, вылучаны тэкст, звычайны тэкст і HTML (да 1 МБ кожны) адпраўляюцца ў Cove, і скрыпт запускаецца.

Прачытайце старонку з дапамогай `extension.safari.getInput` і адпраўце зводку (а таксама неабавязковы JavaScript для выканання на старонцы пасля вяртання ў Safari) з дапамогай `extension.safari.setResult`:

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

## Апрацоўка агульных элементаў з любой праграмы (`Share Scripts`)

Змясціце скрыпт у `Share Scripts` у корані папкі Cove, затым адзін раз выйдзіце з Cove, каб пашырэнне «Падзяліцца» даведалася пра яго.

1. У «Фота», Safari, «Нататках» або «Файлах» націсніце **Падзяліцца** › **Cove** (у першы раз у раздзеле **Яшчэ**) і выберыце свой скрыпт.
2. Меню «Падзяліцца» захавае элементы і папросіць адкрыць Cove (пашырэнні «Падзяліцца» ў iOS не могуць самастойна пераключаць праграмы).
3. Адкрыйце Cove: калі прайшло менш за 5 хвілін, скрыпт запусціцца адразу; калі ад 5 хвілін да 24 гадзін — Cove спачатку спытае.

Прачытайце перададзеныя элементы з дапамогай `extension.share.getInput`. Кожны элемент мае `type` (`"text"`, `"url"`, `"image"` або `"file"`). Выявы і файлы капіруюцца ў `~/Cove SDK/Shared`:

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

## Гатовыя прыклады

У Cove ёсць поўныя прыклады ў **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: змяняе стыль артыкулаў Вікіпедыі і дадае кнопку захавання.
- `Safari Scripts/word_count.user.js`: падлічвае словы па запыце з меню пашырэння Safari.
- `Safari Scripts/page_to_markdown.py`: захоўвае бягучую старонку Safari і вылучаны тэкст у фармаце Markdown і паказвае паведамленне ў Safari.
- `Share Scripts/share_inbox.py`: дадае перададзены тэкст, спасылкі, фота і файлы ў `Share Inbox/Share Inbox.md`.

Скапіруйце гэтыя дзве папкі ў корань папкі Cove і адзін раз выйдзіце з Cove, каб паспрабаваць іх. Поўная інфармацыя: [extension.safari](../reference/extension.md#extension.safari.getInput) і [extension.share](../reference/extension.md#extension.share.getInput).

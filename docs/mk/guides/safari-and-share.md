# Извршувајте скрипти од Safari и менито за споделување

Cove вклучува две iOS екстензии: **Safari екстензија** (за кориснички скрипти што ги менуваат веб-страниците и Cove скрипти што работат на тековната страница) и **Share екстензија** (за испраќање текст, врски, фотографии и датотеки од која било апликација до вашите скрипти).

## Каде се наоѓаат скриптите

Ставете ги вашите скрипти во две папки на врвот од папката на Cove (На мојот iPhone/iPad › Cove во апликацијата Датотеки):

- `Safari Scripts`: скрипти за Safari (`*.user.js` скрипти за страници и `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove скрипти).
- `Share Scripts`: Cove скрипти што се нудат во менито за споделување на iOS.

Секогаш кога ќе излезете од Cove, Cove ги копира листата со скрипти и `*.user.js` датотеките во своите екстензии. Можете и веднаш да ја синхронизирате `Safari Scripts` и да проверите што гледа екстензијата:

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

## Кориснички скрипти за Safari (`*.user.js`)

Датотека `.user.js` во `Safari Scripts` се извршува директно во Safari со стандардни прелистувачки API-ја.

- **Автоматски на соодветни страници**: додајте заглавие `// ==UserScript==` со `@match` или `@include` (плус опционално `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **На барање од менито**: изоставете ги `@match` и `@include`. Скриптата се извршува само кога ќе ја изберете во менито за екстензии на Safari, а она што го `return`а се прикажува во менито.
- **Предавање на Cove**: скриптата за страница не може директно да користи API-ја на уредот, па повикајте cove.run('script.py', data) за да го отворите Cove и да извршите Cove скрипта во `Safari Scripts` со тековната страница и вашите дополнителни `data`.

Зачувајте го ова како `Safari Scripts/reading_mode.user.js`:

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

Вклучете ја екстензијата еднаш во **Поставки › Апликации › Safari › Екстензии › Cove** и дозволете ја на страниците што ги сакате.

## Извршете Cove скрипта на тековната страница во Safari

Секоја `.py`, `.mjs`, `.js`, `.ts` или `.sh` скрипта во `Safari Scripts` се појавува во менито на страницата во Safari › **Cove**. Со нејзино избирање се испраќаат URL-то, насловот, избраниот текст, обичниот текст и HTML-от на страницата (до 1 MB за секое) до Cove и се извршува скриптата.

Прочитајте ја страницата со `extension.safari.getInput` и испратете резиме (плус опционален JavaScript што ќе се изврши назад на страницата кога ќе се вратите во Safari) со `extension.safari.setResult`:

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

## Обработете споделени ставки од која било апликација (`Share Scripts`)

Ставете скрипта во `Share Scripts` на врвот од папката на Cove, а потоа излезете од Cove еднаш за Share екстензијата да дознае за неа.

1. Во Фотографии, Safari, Белешки или Датотеки, допрете **Сподели** › **Cove** (под **Повеќе** првиот пат) и изберете ја вашата скрипта.
2. Менито за споделување ги зачувува ставките и вели да го отворите Cove (iOS Share екстензиите не можат сами да менуваат апликации).
3. Отворете го Cove: ако поминале помалку од 5 минути, вашата скрипта се извршува веднаш; помеѓу 5 минути и 24 часа, Cove прво прашува.

Прочитајте ги споделените ставки со `extension.share.getInput`. Секоја ставка има `type` (`"text"`, `"url"`, `"image"` или `"file"`). Сликите и датотеките се копираат во `~/Cove SDK/Shared`:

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

## Готови примери

Cove вклучува целосни примери во **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: го преобликува стилот на статиите на Wikipedia и додава копче за зачувување.
- `Safari Scripts/word_count.user.js`: брои зборови на барање од менито за екстензии на Safari.
- `Safari Scripts/page_to_markdown.py`: ја зачувува тековната страница во Safari и изборот како Markdown и прикажува известување назад во Safari.
- `Share Scripts/share_inbox.py`: додава споделен текст, врски, фотографии и датотеки во `Share Inbox/Share Inbox.md`.

Копирајте ги тие две папки на врвот од папката на Cove и излезете од Cove еднаш за да ги испробате. Целосни детали: [extension.safari](../reference/extension.md#extension.safari.getInput) и [extension.share](../reference/extension.md#extension.share.getInput).

# Покрените скрипте из Safari-ја и листе дељења

Cove долази са два iOS проширења: **Safari проширењем** (за корисничке скрипте које мењају веб-странице и Cove скрипте које раде на тренутној страници) и **проширењем за дељење** (за слање текста, линкова, фотографија и датотека из било које апликације у ваше скрипте).

## Где се налазе скрипте

Ставите своје скрипте у две фасцикле на врху Cove фасцикле (На мом iPhone-у/iPad-у › Cove у апликацији Датотеке):

- `Safari Scripts`: скрипте за Safari (`*.user.js` скрипте за странице и `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove скрипте).
- `Share Scripts`: Cove скрипте доступне на iOS листи дељења.

Кад год изађете из апликације Cove, Cove копира листу скрипти и `*.user.js` датотеке у своја проширења. Такође можете одмах синхронизовати `Safari Scripts` и проверити шта проширење види:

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

## Safari корисничке скрипте (`*.user.js`)

Датотека `.user.js` у фасцикли `Safari Scripts` покреће се директно у Safari-ју помоћу стандардних API-ја прегледача.

- **Аутоматски на одговарајућим сајтовима**: додајте `// ==UserScript==` заглавље са `@match` или `@include` (уз опционе `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **На захтев из менија**: изоставите `@match` и `@include`. Скрипта се покреће само када је изаберете у менију проширења у Safari-ју, а све што врати помоћу `return` приказује се у менију.
- **Прослеђивање у Cove**: скрипта странице не може директно да користи API-је уређаја, зато позовите cove.run('script.py', data) да бисте отворили Cove и покренули Cove скрипту из `Safari Scripts` са тренутном страницом и вашим додатним `data` подацима.

Сачувајте ово као `Safari Scripts/reading_mode.user.js`:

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

Укључите проширење једном у **Подешавања › Апликације › Safari › Проширења › Cove** и дозволите га на сајтовима на којима желите.

## Покрените Cove скрипту на тренутној Safari страници

Свака `.py`, `.mjs`, `.js`, `.ts` или `.sh` скрипта у фасцикли `Safari Scripts` појављује се у менију странице у Safari-ју › **Cove**. Када је изаберете, URL странице, наслов, изабрани текст, обичан текст и HTML (до 1 MB сваки) шаљу се у Cove и скрипта се покреће.

Прочитајте страницу помоћу `extension.safari.getInput` и пошаљите резиме (уз опциони JavaScript који ће се покренути на страници када се вратите у Safari) помоћу `extension.safari.setResult`:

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

## Обрадите дељене ставке из било које апликације (`Share Scripts`)

Ставите скрипту у `Share Scripts` на врху Cove фасцикле, а затим једном изађите из апликације Cove да би је проширење за дељење препознало.

1. У апликацијама Фотографије, Safari, Белешке или Датотеке додирните **Дели** › **Cove** (први пут под **Више**) и изаберите своју скрипту.
2. Листа дељења чува ставке и тражи да отворите Cove (iOS проширења за дељење не могу сама да пребацују апликације).
3. Отворите Cove: ако је прошло мање од 5 минута, скрипта се покреће одмах; између 5 минута и 24 сата, Cove прво пита.

Прочитајте дељене ставке помоћу `extension.share.getInput`. Свака ставка има `type` (`"text"`, `"url"`, `"image"` или `"file"`). Слике и датотеке се копирају у `~/Cove SDK/Shared`:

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

Cove долази са комплетним примерима у **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: мења стил чланака на Википедији и додаје дугме за чување.
- `Safari Scripts/word_count.user.js`: броји речи на захтев из менија проширења у Safari-ју.
- `Safari Scripts/page_to_markdown.py`: чува тренутну Safari страницу и избор као Markdown и приказује обавештење у Safari-ју.
- `Share Scripts/share_inbox.py`: додаје дељени текст, линкове, фотографије и датотеке у `Share Inbox/Share Inbox.md`.

Копирајте те две фасцикле на врх Cove фасцикле и једном изађите из апликације Cove да бисте их испробали. Сви детаљи: [extension.safari](../reference/extension.md#extension.safari.getInput) и [extension.share](../reference/extension.md#extension.share.getInput).

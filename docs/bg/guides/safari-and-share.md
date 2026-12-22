# Изпълнение на скриптове от Safari и листа за споделяне

Cove включва две iOS разширения: **разширение за Safari** (за потребителски скриптове, които променят уеб страници, и Cove скриптове, които работят върху текущата страница) и **разширение за споделяне** (за изпращане на текст, връзки, снимки и файлове от всяко приложение към вашите скриптове).

## Къде се съхраняват скриптовете

Поставете скриптовете си в две папки в началото на папката на Cove („На моя iPhone/iPad“ › Cove в приложението „Файлове“):

- `Safari Scripts`: скриптове за Safari (`*.user.js` скриптове за страници и `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove скриптове).
- `Share Scripts`: Cove скриптове, предлагани в листа за споделяне на iOS.

Всеки път, когато излезете от Cove, приложението копира списъка със скриптове и файловете `*.user.js` в своите разширения. Можете също така да синхронизирате `Safari Scripts` веднага и да проверите какво вижда разширението:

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

## Потребителски скриптове за Safari (`*.user.js`)

Файл `.user.js` в `Safari Scripts` се изпълнява директно в Safari със стандартни браузърни API.

- **Автоматично на съвпадащи сайтове**: добавете заглавна част `// ==UserScript==` с `@match` или `@include` (плюс незадължителни `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **По заявка от менюто**: пропуснете `@match` и `@include`. Скриптът се изпълнява само когато го изберете от менюто на разширението в Safari, а всичко, което `return` върне, се показва в менюто.
- **Предаване към Cove**: скриптът на страницата не може да използва API на устройството директно, затова извикайте cove.run('script.py', data), за да отворите Cove и да изпълните Cove скрипт в `Safari Scripts` с текущата страница и вашите допълнителни `data`.

Запазете това като `Safari Scripts/reading_mode.user.js`:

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

Включете разширението еднократно в **Настройки › Приложения › Safari › Разширения › Cove** и го разрешете за желаните от вас сайтове.

## Изпълнение на Cove скрипт върху текущата страница в Safari

Всеки `.py`, `.mjs`, `.js`, `.ts` или `.sh` скрипт в `Safari Scripts` се появява в менюто на страницата в Safari › **Cove**. Избирането му изпраща URL адреса, заглавието, избрания текст, обикновения текст и HTML кода на страницата (до 1 MB за всяко) към Cove и изпълнява скрипта.

Прочетете страницата с `extension.safari.getInput` и изпратете обобщение (плюс незадължителен JavaScript, който да се изпълни обратно в страницата, когато се върнете в Safari) с `extension.safari.setResult`:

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

## Обработка на споделени елементи от всяко приложение (`Share Scripts`)

Поставете скрипт в `Share Scripts` в началото на папката на Cove, след което излезте от Cove веднъж, за да може разширението за споделяне да го разпознае.

1. В „Снимки“, Safari, „Бележки“ или „Файлове“ докоснете **Споделяне** › **Cove** (под **Още** при първия път) и изберете вашия скрипт.
2. Листът за споделяне запазва елементите и ви подканва да отворите Cove (iOS разширенията за споделяне не могат сами да превключват приложения).
3. Отворете Cove: ако са минали по-малко от 5 минути, скриптът ви се изпълнява веднага; между 5 минути и 24 часа Cove първо пита.

Прочетете споделените елементи с `extension.share.getInput`. Всеки елемент има `type` (`"text"`, `"url"`, `"image"` или `"file"`). Изображенията и файловете се копират в `~/Cove SDK/Shared`:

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

Cove предоставя завършени примери в **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: променя стила на статиите в Wikipedia и добавя бутон за запазване.
- `Safari Scripts/word_count.user.js`: брои думите по заявка от менюто на разширението в Safari.
- `Safari Scripts/page_to_markdown.py`: запазва текущата страница и избрания текст в Safari като Markdown и показва известие обратно в Safari.
- `Share Scripts/share_inbox.py`: добавя споделен текст, връзки, снимки и файлове в `Share Inbox/Share Inbox.md`.

Копирайте тези две папки в началото на папката на Cove и излезте от Cove веднъж, за да ги изпробвате. Пълни подробности: [extension.safari](../reference/extension.md#extension.safari.getInput) и [extension.share](../reference/extension.md#extension.share.getInput).

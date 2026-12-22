# Safari жана Бөлүшүү барагынан скрипттерди иштетүү

Cove эки iOS кеңейтүүсү менен келет: **Safari кеңейтүүсү** (веб-баракчаларды өзгөртүүчү колдонуучу скрипттери жана учурдагы баракчада иштеген Cove скрипттери үчүн) жана **Бөлүшүү кеңейтүүсү** (каалаган колдонмодон текст, шилтеме, сүрөт жана файлдарды скрипттериңизге жөнөтүү үчүн).

## Скрипттер кайда сакталат

Скрипттериңизди Cove папкасынын башындагы эки папкага салыңыз (Файлдар колдонмосунда Менин iPhone/iPad'ымда › Cove):

- `Safari Scripts`: Safari үчүн скрипттер (`*.user.js` баракча скрипттери жана `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove скрипттери).
- `Share Scripts`: iOS бөлүшүү барагында сунушталган Cove скрипттери.

Cove'дон чыккан сайын, Cove скрипттердин тизмесин жана `*.user.js` файлдарын өз кеңейтүүлөрүнө көчүрөт. Ошондой эле `Safari Scripts` папкасын дароо шайкештештирип, кеңейтүү эмнени көрүп жатканын текшере аласыз:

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

## Safari колдонуучу скрипттери (`*.user.js`)

`Safari Scripts` папкасындагы `.user.js` файлы стандарттуу браузер API'лери менен түздөн-түз Safari'нин ичинде иштейт.

- **Туура келген сайттарда автоматтык түрдө**: `@match` же `@include` (кошумча `@exclude`, `@exclude-match`, `@run-at`, `@inject-into` менен) камтыган `// ==UserScript==` баш атын кошуңуз.
- **Менюдан суроо-талап боюнча**: `@match` жана `@include` параметрин калтырып коюңуз. Скрипт аны Safari'нин кеңейтүү менюсунан тандаганыңызда гана иштейт, ал эми анын `return` кылган мааниси менюда көрсөтүлөт.
- **Cove'го өткөрүп берүү**: баракча скрипти түзмөктүн API'лерин түз колдоно албайт, андыктан Cove'ду ачып, учурдагы баракча жана кошумча `data` менен `Safari Scripts` ичиндеги Cove скриптин иштетүү үчүн cove.run('script.py', data) чакырыңыз.

Муну `Safari Scripts/reading_mode.user.js` катары сактаңыз:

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

Кеңейтүүнү **Жөндөөлөр › Колдонмолор › Safari › Кеңейтүүлөр › Cove** бөлүмүнөн бир жолу күйгүзүп, каалаган сайттарда уруксат бериңиз.

## Учурдагы Safari баракчасында Cove скриптин иштетүү

`Safari Scripts` папкасындагы каалаган `.py`, `.mjs`, `.js`, `.ts` же `.sh` скрипти Safari'нин баракча менюсунда › **Cove** бөлүмүндө пайда болот. Аны тандаганда баракчанын URL'и, аталышы, тандалган тексти, жөнөкөй тексти жана HTML'и (ар бири 1 MB чейин) Cove'го жөнөтүлүп, скрипт иштетилет.

Баракчаны `extension.safari.getInput` менен окуп, кыскача маалыматты (жана Safari'ге кайтып келгенде баракчада иштей турган кошумча JavaScript'ти) `extension.safari.setResult` аркылуу жөнөтүңүз:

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

## Каалаган колдонмодон бөлүшүлгөн элементтерди иштетүү (`Share Scripts`)

Cove папкасынын башындагы `Share Scripts` папкасына скрипт салыңыз, андан кийин бөлүшүү кеңейтүүсү аны таанышы үчүн Cove'дон бир жолу чыгыңыз.

1. Сүрөттөр, Safari, Эскертүүлөр же Файлдар колдонмосунда **Бөлүшүү** › **Cove** (биринчи жолу **Дагы** ичинде) басып, скриптиңизди тандаңыз.
2. Бөлүшүү барагы элементтерди сактап, Cove'ду ачууну сунуштайт (iOS бөлүшүү кеңейтүүлөрү башка колдонмолорго өз алдынча өтө албайт).
3. Cove'ду ачыңыз: эгер 5 мүнөттөн аз убакыт өтсө, скриптиңиз дароо иштейт; 5 мүнөттөн 24 саатка чейинки убакыт өтсө, Cove алгач сурайт.

Бөлүшүлгөн элементтерди `extension.share.getInput` аркылуу окуңуз. Ар бир элементте `type` (`"text"`, `"url"`, `"image"` же `"file"`) болот. Сүрөттөр жана файлдар `~/Cove SDK/Shared` папкасына көчүрүлөт:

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

## Даяр мисалдар

Cove **Examples › cove-sdk** ичинде толук мисалдарды сунуштайт:

- `Safari Scripts/reading_mode.user.js`: Wikipedia макалаларынын стилин өзгөртүп, Сактоо баскычын кошот.
- `Safari Scripts/word_count.user.js`: Safari'нин кеңейтүү менюсунан суроо-талап боюнча сөздөрдү санайт.
- `Safari Scripts/page_to_markdown.py`: учурдагы Safari баракчасын жана тандалган текстти Markdown катары сактап, Safari'де билдирүү көрсөтөт.
- `Share Scripts/share_inbox.py`: бөлүшүлгөн текст, шилтеме, сүрөт жана файлдарды `Share Inbox/Share Inbox.md` файлына кошот.

Аларды сынап көрүү үчүн ошол эки папканы Cove папкасынын башына көчүрүп, Cove'дон бир жолу чыгыңыз. Толук маалымат: [extension.safari](../reference/extension.md#extension.safari.getInput) жана [extension.share](../reference/extension.md#extension.share.getInput).

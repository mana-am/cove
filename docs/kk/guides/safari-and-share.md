# Safari және Бөлісу парағынан скрипттерді іске қосу

Cove екі iOS кеңейтімімен бірге жеткізіледі: **Safari кеңейтімі** (веб-беттерді өзгертетін пайдаланушы скрипттері және ағымдағы бетпен жұмыс істейтін Cove скрипттері үшін) және **Бөлісу кеңейтімі** (кез келген қолданбадан мәтін, сілтеме, фото және файлдарды скрипттеріңізге жіберу үшін).

## Скрипттер қайда сақталады

Скрипттеріңізді Cove қалтасының жоғарғы деңгейіндегі екі қалтаға салыңыз («Файлдар» қолданбасында: Менің iPhone/iPad құрылғымда › Cove):

- `Safari Scripts`: Safari-ге арналған скрипттер (`*.user.js` бет скрипттері және `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove скрипттері).
- `Share Scripts`: iOS бөлісу парағында ұсынылатын Cove скрипттері.

Cove-тан шыққан сайын, Cove скрипттер тізімін және `*.user.js` файлдарын өз кеңейтімдеріне көшіреді. Сондай-ақ `Safari Scripts` қалтасын бірден синхрондап, кеңейтімнің не көріп тұрғанын тексере аласыз:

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

## Safari пайдаланушы скрипттері (`*.user.js`)

`Safari Scripts` ішіндегі `.user.js` файлы стандартты браузер API-ларымен тікелей Safari ішінде іске қосылады.

- **Сәйкес сайттарда автоматты түрде**: `@match` немесе `@include` (және қосымша `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`) бар `// ==UserScript==` тақырыбын қосыңыз.
- **Мәзірден сұраныс бойынша**: `@match` және `@include` параметрлерін жазбаңыз. Скрипт тек Safari кеңейтімдер мәзірінен таңдағанда ғана іске қосылады және `return` еткен мәні мәзірде көрсетіледі.
- **Cove-қа тапсыру**: бет скрипті құрылғы API-ларын тікелей пайдалана алмайды, сондықтан ағымдағы бетпен және қосымша `data` деректерімен `Safari Scripts` ішіндегі Cove скриптін іске қосу үшін cove.run('script.py', data) шақырыңыз.

Мұны `Safari Scripts/reading_mode.user.js` ретінде сақтаңыз:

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

Кеңейтімді **Баптаулар › Қолданбалар › Safari › Кеңейтімдер › Cove** бөлімінде бір рет қосып, қалаған сайттарыңызға рұқсат беріңіз.

## Ағымдағы Safari бетінде Cove скриптін іске қосу

`Safari Scripts` ішіндегі кез келген `.py`, `.mjs`, `.js`, `.ts` немесе `.sh` скрипті Safari-дің бет мәзірінде › **Cove** бөлімінде көрінеді. Оны таңдау беттің URL мекенжайын, тақырыбын, таңдалған мәтінін, қарапайым мәтінін және HTML-ін (әрқайсысы 1 МБ-қа дейін) Cove-қа жіберіп, скриптті іске қосады.

Бетті `extension.safari.getInput` арқылы оқып, қысқаша мазмұнын (және Safari-ге оралғанда бетте іске қосылатын қосымша JavaScript-ті) `extension.safari.setResult` арқылы жіберіңіз:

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

## Кез келген қолданбадан бөлісілген элементтерді өңдеу (`Share Scripts`)

Cove қалтасының жоғарғы деңгейіндегі `Share Scripts` ішіне скрипт салыңыз, содан кейін бөлісу кеңейтімі оны тануы үшін Cove-тан бір рет шығыңыз.

1. Фото, Safari, Ескертпелер немесе Файлдар қолданбасында **Бөлісу** › **Cove** (бірінші рет **Тағы** астында) түймесін түртіп, скриптіңізді таңдаңыз.
2. Бөлісу парағы элементтерді сақтап, Cove-ты ашуды сұрайды (iOS бөлісу кеңейтімдері қолданбаларды өздігінен ауыстыра алмайды).
3. Cove-ты ашыңыз: егер 5 минуттан аз уақыт өтсе, скриптіңіз бірден іске қосылады; 5 минут пен 24 сағат аралығында болса, Cove алдымен сұрайды.

Бөлісілген элементтерді `extension.share.getInput` арқылы оқыңыз. Әрбір элементте `type` (`"text"`, `"url"`, `"image"` немесе `"file"`) болады. Суреттер мен файлдар `~/Cove SDK/Shared` ішіне көшіріледі:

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

## Дайын мысалдар

Cove толық мысалдарды **Examples › cove-sdk** бөлімінде жеткізеді:

- `Safari Scripts/reading_mode.user.js`: Wikipedia мақалаларының стилін өзгертіп, Сақтау түймесін қосады.
- `Safari Scripts/word_count.user.js`: Safari кеңейтімдер мәзірінен сұраныс бойынша сөздерді санайды.
- `Safari Scripts/page_to_markdown.py`: ағымдағы Safari беті мен таңдалған мәтінді Markdown ретінде сақтап, Safari-де қалқымалы хабарлама көрсетеді.
- `Share Scripts/share_inbox.py`: бөлісілген мәтінді, сілтемелерді, фотоларды және файлдарды `Share Inbox/Share Inbox.md` ішіне қосады.

Оларды қолданып көру үшін осы екі қалтаны Cove қалтасының жоғарғы деңгейіне көшіріп, Cove-тан бір рет шығыңыз. Толық мәлімет: [extension.safari](../reference/extension.md#extension.safari.getInput) және [extension.share](../reference/extension.md#extension.share.getInput).

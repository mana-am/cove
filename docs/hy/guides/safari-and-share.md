# Գործարկել սկրիպտներ Safari-ից և Share Sheet-ից

Cove-ը տրամադրում է երկու iOS ընդլայնում՝ **Safari ընդլայնում** (օգտատիրոջ սկրիպտների համար, որոնք փոփոխում են վեբ էջերը, և Cove սկրիպտների համար, որոնք աշխատում են ընթացիկ էջի հետ) և **Share ընդլայնում** (ցանկացած հավելվածից տեքստ, հղումներ, լուսանկարներ և ֆայլեր ձեր սկրիպտներին ուղարկելու համար)։

## Որտեղ են պահվում սկրիպտները

Տեղադրեք ձեր սկրիպտները Cove-ի պանակի վերին մակարդակի երկու պանակներում (Իմ iPhone/iPad-ում › Cove՝ Ֆայլեր հավելվածում)․

- `Safari Scripts`․ սկրիպտներ Safari-ի համար (`*.user.js` էջի սկրիպտներ և `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove սկրիպտներ)։
- `Share Scripts`․ Cove սկրիպտներ, որոնք հասանելի են iOS-ի share sheet-ում։

Ամեն անգամ, երբ դուրս եք գալիս Cove-ից, Cove-ը պատճենում է սկրիպտների ցանկը և `*.user.js` ֆայլերը իր ընդլայնումների մեջ։ Կարող եք նաև միանգամից համաժամացնել `Safari Scripts`-ը և ստուգել, թե ինչ է տեսնում ընդլայնումը․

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

## Safari օգտատիրոջ սկրիպտներ (`*.user.js`)

`Safari Scripts`-ում գտնվող `.user.js` ֆայլը գործարկվում է անմիջապես Safari-ի ներսում՝ ստանդարտ դիտարկչի API-ներով։

- **Ավտոմատ՝ համապատասխան կայքերում**․ ավելացրեք `// ==UserScript==` վերնագիր `@match` կամ `@include` հրահանգով (ինչպես նաև ըստ ցանկության `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`)։
- **Ըստ պահանջի՝ ընտրացանկից**․ բաց թողեք `@match`-ը և `@include`-ը։ Սկրիպտը կգործարկվի միայն այն դեպքում, երբ ընտրեք այն Safari-ի ընդլայնման ընտրացանկում, և այն ամենը, ինչ այն `return` կանի, կցուցադրվի ընտրացանկում։
- **Փոխանցում Cove-ին**․ էջի սկրիպտը չի կարող ուղղակիորեն օգտագործել սարքի API-ները, ուստի կանչեք cove.run('script.py', data)՝ Cove-ը բացելու և `Safari Scripts`-ում գտնվող Cove սկրիպտը ընթացիկ էջով ու ձեր լրացուցիչ `data`-ով գործարկելու համար։

Պահպանեք սա որպես `Safari Scripts/reading_mode.user.js`․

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

Մեկ անգամ միացրեք ընդլայնումը **Կարգավորումներ › Հավելվածներ › Safari › Ընդլայնումներ › Cove** բաժնում և թույլատրեք այն ձեր ուզած կայքերում։

## Գործարկել Cove սկրիպտ ընթացիկ Safari էջի վրա

`Safari Scripts`-ում գտնվող ցանկացած `.py`, `.mjs`, `.js`, `.ts` կամ `.sh` սկրիպտ հայտնվում է Safari-ի էջի ընտրացանկում › **Cove**։ Այն ընտրելիս էջի URL-ը, վերնագիրը, ընտրված տեքստը, սովորական տեքստը և HTML-ը (յուրաքանչյուրը մինչև 1 ՄԲ) ուղարկվում են Cove, և սկրիպտը գործարկվում է։

Կարդացեք էջը `extension.safari.getInput`-ով և ուղարկեք ամփոփում (ինչպես նաև ըստ ցանկության JavaScript, որը կգործարկվի էջում, երբ վերադառնաք Safari) `extension.safari.setResult`-ով․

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

## Մշակել կիսված տարրերը ցանկացած հավելվածից (`Share Scripts`)

Տեղադրեք սկրիպտը `Share Scripts`-ում՝ Cove-ի պանակի վերին մակարդակում, ապա մեկ անգամ դուրս եկեք Cove-ից, որպեսզի share ընդլայնումը իմանա դրա մասին։

1. Լուսանկարներ, Safari, Նշումներ կամ Ֆայլեր հավելվածում հպեք **Կիսվել** › **Cove** (առաջին անգամ՝ **Ավելին** բաժնում) և ընտրեք ձեր սկրիպտը։
2. Share sheet-ը պահպանում է տարրերը և առաջարկում բացել Cove-ը (iOS-ի share ընդլայնումները չեն կարող ինքնուրույն փոխել հավելվածը)։
3. Բացեք Cove-ը․ եթե անցել է 5 րոպեից քիչ, ձեր սկրիպտը կգործարկվի անմիջապես, իսկ 5 րոպեից 24 ժամվա ընթացքում Cove-ը նախ կհարցնի։

Կարդացեք կիսված տարրերը `extension.share.getInput`-ով։ Յուրաքանչյուր տարր ունի `type` (`"text"`, `"url"`, `"image"` կամ `"file"`)։ Լուսանկարներն ու ֆայլերը պատճենվում են `~/Cove SDK/Shared` պանակում․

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

## Պատրաստի օրինակներ

Cove-ը տրամադրում է ամբողջական օրինակներ **Examples › cove-sdk** բաժնում․

- `Safari Scripts/reading_mode.user.js`․ փոխում է Wikipedia-ի հոդվածների տեսքը և ավելացնում Պահպանել կոճակ։
- `Safari Scripts/word_count.user.js`․ հաշվում է բառերը ըստ պահանջի Safari-ի ընդլայնման ընտրացանկից։
- `Safari Scripts/page_to_markdown.py`․ պահպանում է Safari-ի ընթացիկ էջն ու ընտրված հատվածը որպես Markdown և ցուցադրում է ծանուցում Safari-ում։
- `Share Scripts/share_inbox.py`․ ավելացնում է կիսված տեքստը, հղումները, լուսանկարներն ու ֆայլերը `Share Inbox/Share Inbox.md` ֆայլում։

Պատճենեք այդ երկու պանակները Cove-ի պանակի վերին մակարդակում և մեկ անգամ դուրս եկեք Cove-ից՝ դրանք փորձարկելու համար։ Ամբողջական մանրամասները՝ [extension.safari](../reference/extension.md#extension.safari.getInput) և [extension.share](../reference/extension.md#extension.share.getInput)։

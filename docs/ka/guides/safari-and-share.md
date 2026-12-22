# გაუშვით სკრიპტები Safari-დან და გაზიარების მენიუდან

Cove-ს მოჰყვება ორი iOS გაფართოება: **Safari-ის გაფართოება** (მომხმარებლის სკრიპტებისთვის, რომლებიც ცვლის ვებგვერდებს, და Cove-ის სკრიპტებისთვის, რომლებიც მუშაობს მიმდინარე გვერდზე) და **გაზიარების გაფართოება** (ნებისმიერი აპიდან ტექსტის, ბმულების, ფოტოებისა და ფაილების თქვენს სკრიპტებში გასაგზავნად).

## სად ინახება სკრიპტები

მოათავსეთ თქვენი სკრიპტები Cove-ის საქაღალდის ზედა დონეზე მდებარე ორ საქაღალდეში (ჩემს iPhone-ზე/iPad-ზე › Cove აპში „ფაილები“):

- `Safari Scripts`: სკრიპტები Safari-სთვის (`*.user.js` გვერდის სკრიპტები და `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove-ის სკრიპტები).
- `Share Scripts`: Cove-ის სკრიპტები, რომლებიც ხელმისაწვდომია iOS-ის გაზიარების მენიუში.

ყოველთვის, როცა Cove-დან გამოდიხართ, Cove აკოპირებს სკრიპტების სიას და `*.user.js` ფაილებს თავის გაფართოებებში. ასევე შეგიძლიათ მყისიერად დაასინქრონოთ `Safari Scripts` და შეამოწმოთ, რას ხედავს გაფართოება:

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

## Safari-ის მომხმარებლის სკრიპტები (`*.user.js`)

`Safari Scripts`-ში მოთავსებული `.user.js` ფაილი ეშვება პირდაპირ Safari-ში ბრაუზერის სტანდარტული API-ებით.

- **ავტომატურად შესაბამის საიტებზე**: დაამატეთ `// ==UserScript==` სათაური `@match` ან `@include` პარამეტრებით (ასევე სურვილისამებრ `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **მოთხოვნისამებრ მენიუდან**: გამოტოვეთ `@match` და `@include`. სკრიპტი გაეშვება მხოლოდ მაშინ, როცა მას Safari-ის გაფართოების მენიუში აირჩევთ, და ის, რასაც `return` დააბრუნებს, გამოჩნდება მენიუში.
- **Cove-სთვის გადაცემა**: გვერდის სკრიპტს არ შეუძლია მოწყობილობის API-ების პირდაპირ გამოყენება, ამიტომ გამოიძახეთ cove.run('script.py', data), რათა გახსნათ Cove და გაუშვათ Cove-ის სკრიპტი `Safari Scripts`-დან მიმდინარე გვერდითა და თქვენი დამატებითი `data`-თი.

შეინახეთ ეს ფაილი როგორც `Safari Scripts/reading_mode.user.js`:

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

ჩართეთ გაფართოება ერთხელ **პარამეტრები › აპები › Safari › გაფართოებები › Cove**-ში და დაუშვით იგი სასურველ საიტებზე.

## გაუშვით Cove-ის სკრიპტი Safari-ის მიმდინარე გვერდზე

ნებისმიერი `.py`, `.mjs`, `.js`, `.ts` ან `.sh` სკრიპტი `Safari Scripts`-ში გამოჩნდება Safari-ის გვერდის მენიუში › **Cove**. მისი არჩევისას გვერდის URL, სათაური, მონიშნული ტექსტი, სუფთა ტექსტი და HTML (თითოეული 1 მბ-მდე) იგზავნება Cove-ში და სკრიპტი ეშვება.

წაიკითხეთ გვერდი `extension.safari.getInput`-ით და გაგზავნეთ შეჯამება (ასევე სურვილისამებრ JavaScript, რომელიც გაეშვება გვერდზე Safari-ში დაბრუნებისას) `extension.safari.setResult`-ით:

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

## დაამუშავეთ გაზიარებული ელემენტები ნებისმიერი აპიდან (`Share Scripts`)

მოათავსეთ სკრიპტი `Share Scripts`-ში Cove-ის საქაღალდის ზედა დონეზე, შემდეგ ერთხელ გამოდით Cove-დან, რათა გაზიარების გაფართოებამ გაიგოს მის შესახებ.

1. ფოტოებში, Safari-ში, შენიშვნებში ან ფაილებში შეეხეთ **გაზიარება** › **Cove** (პირველ ჯერზე **მეტი**-ს ქვეშ) და აირჩიეთ თქვენი სკრიპტი.
2. გაზიარების მენიუ ინახავს ელემენტებს და გეუბნებათ, გახსნათ Cove (iOS-ის გაზიარების გაფართოებებს არ შეუძლიათ აპების დამოუკიდებლად გადართვა).
3. გახსენით Cove: თუ 5 წუთზე ნაკლები გავიდა, სკრიპტი მაშინვე გაეშვება; 5 წუთიდან 24 საათამდე შუალედში Cove ჯერ გკითხავთ.

წაიკითხეთ გაზიარებული ელემენტები `extension.share.getInput`-ით. თითოეულ ელემენტს აქვს `type` (`"text"`, `"url"`, `"image"` ან `"file"`). სურათები და ფაილები კოპირდება `~/Cove SDK/Shared`-ში:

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

## მზა მაგალითები

Cove-ს მოჰყვება სრული მაგალითები საქაღალდეში **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: ცვლის Wikipedia-ს სტატიების სტილს და ამატებს ღილაკს Save.
- `Safari Scripts/word_count.user.js`: ითვლის სიტყვებს მოთხოვნისამებრ Safari-ის გაფართოების მენიუდან.
- `Safari Scripts/page_to_markdown.py`: ინახავს Safari-ის მიმდინარე გვერდსა და მონიშნულ ტექსტს Markdown-ად და აჩვენებს შეტყობინებას Safari-ში.
- `Share Scripts/share_inbox.py`: ამატებს გაზიარებულ ტექსტს, ბმულებს, ფოტოებსა და ფაილებს ფაილში `Share Inbox/Share Inbox.md`.

დააკოპირეთ ეს ორი საქაღალდე Cove-ის საქაღალდის ზედა დონეზე და ერთხელ გამოდით Cove-დან, რომ გამოსცადოთ ისინი. სრული დეტალები: [extension.safari](../reference/extension.md#extension.safari.getInput) და [extension.share](../reference/extension.md#extension.share.getInput).

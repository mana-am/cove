# Ekzekutoni skripte nga Safari dhe Fleta e ndarjes

Cove vjen me dy shtesa për iOS: një **shtesë për Safari** (për skriptet e përdoruesit që ndryshojnë faqet e uebit dhe skriptet Cove që punojnë me faqen aktuale) dhe një **shtesë për Ndarje** (për dërgimin e tekstit, lidhjeve, fotove dhe skedarëve nga çdo aplikacion te skriptet tuaja).

## Ku ruhen skriptet

Vendosni skriptet tuaja në dy dosje në krye të dosjes së Cove (Në iPhone/iPad tim › Cove në aplikacionin Skedarët):

- `Safari Scripts`: skripte për Safari (skripte faqesh `*.user.js` dhe skripte Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: skripte Cove që ofrohen në fletën e ndarjes së iOS.

Sa herë që dilni nga Cove, Cove kopjon listën e skripteve dhe skedarët `*.user.js` te shtesat e tij. Gjithashtu mund ta sinkronizoni `Safari Scripts` menjëherë dhe të kontrolloni se çfarë sheh shtesa:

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

## Skriptet e përdoruesit në Safari (`*.user.js`)

Një skedar `.user.js` në `Safari Scripts` ekzekutohet drejtpërdrejt brenda Safari me API standarde të shfletuesit.

- **Automatikisht në sajtet që përputhen**: shtoni një kokë `// ==UserScript==` me `@match` ose `@include` (plus opsionalisht `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Sipas kërkesës nga menyja**: hiqni `@match` dhe `@include`. Skripti ekzekutohet vetëm kur e zgjidhni në menynë e shtesave të Safari, dhe çdo gjë që ai `return` shfaqet në meny.
- **Kalimi te Cove**: një skript faqeje nuk mund të përdorë drejtpërdrejt API-të e pajisjes, kështu që thirrni cove.run('script.py', data) për të hapur Cove dhe për të ekzekutuar një skript Cove në `Safari Scripts` me faqen aktuale dhe `data` tuaj shtesë.

Ruajeni këtë si `Safari Scripts/reading_mode.user.js`:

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

Aktivizoni shtesën një herë te **Cilësimet › Aplikacionet › Safari › Shtesat › Cove**, dhe lejojeni në sajtet që dëshironi.

## Ekzekutoni një skript Cove në faqen aktuale të Safari

Çdo skript `.py`, `.mjs`, `.js`, `.ts` ose `.sh` në `Safari Scripts` shfaqet në menynë e faqes së Safari › **Cove**. Zgjedhja e tij dërgon URL-në e faqes, titullin, tekstin e zgjedhur, tekstin e thjeshtë dhe HTML-në (deri në 1 MB secila) te Cove dhe ekzekuton skriptin.

Lexoni faqen me `extension.safari.getInput` dhe dërgoni një përmbledhje (plus JavaScript opsional për t'u ekzekutuar përsëri në faqe kur të ktheheni në Safari) me `extension.safari.setResult`:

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

## Trajtoni artikujt e ndarë nga çdo aplikacion (`Share Scripts`)

Vendosni një skript në `Share Scripts` në krye të dosjes së Cove, pastaj dilni një herë nga Cove që shtesa e ndarjes ta njohë atë.

1. Në Fotot, Safari, Shënimet ose Skedarët, prekni **Ndaj** › **Cove** (nën **Më shumë** herën e parë) dhe zgjidhni skriptin tuaj.
2. Fleta e ndarjes ruan artikujt dhe thotë të hapni Cove (shtesat e ndarjes së iOS nuk mund t'i ndërrojnë aplikacionet vetë).
3. Hapni Cove: nëse kanë kaluar më pak se 5 minuta, skripti juaj ekzekutohet menjëherë; midis 5 minutash dhe 24 orësh, Cove pyet fillimisht.

Lexoni artikujt e ndarë me `extension.share.getInput`. Çdo artikull ka `type` (`"text"`, `"url"`, `"image"` ose `"file"`). Imazhet dhe skedarët kopjohen në `~/Cove SDK/Shared`:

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

## Shembuj të gatshëm

Cove vjen me shembuj të plotë në **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: ristilon artikujt e Wikipedia-s dhe shton një buton Ruaj.
- `Safari Scripts/word_count.user.js`: numëron fjalët sipas kërkesës nga menyja e shtesave të Safari.
- `Safari Scripts/page_to_markdown.py`: ruan faqen aktuale të Safari dhe përzgjedhjen si Markdown dhe shfaq një njoftim të shpejtë në Safari.
- `Share Scripts/share_inbox.py`: shton tekstin, lidhjet, fotot dhe skedarët e ndarë në `Share Inbox/Share Inbox.md`.

Kopjoni ato dy dosje në krye të dosjes së Cove dhe dilni një herë nga Cove për t'i provuar. Detaje të plota: [extension.safari](../reference/extension.md#extension.safari.getInput) dhe [extension.share](../reference/extension.md#extension.share.getInput).

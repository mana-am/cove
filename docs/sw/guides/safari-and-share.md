# Endesha hati kutoka Safari na Share Sheet

Cove inakuja na viendelezi viwili vya iOS: **kiendelezi cha Safari** (kwa hati za mtumiaji zinazobadilisha kurasa za wavuti na hati za Cove zinazofanya kazi kwenye ukurasa wa sasa) na **kiendelezi cha Kushiriki** (kwa kutuma maandishi, viungo, picha na faili kutoka programu yoyote kwenda kwenye hati zako).

## Mahali hati zinapokaa

Weka hati zako katika folda mbili zilizo juu ya folda ya Cove (Kwenye iPhone/iPad Yangu › Cove katika programu ya Faili):

- `Safari Scripts`: hati za Safari (hati za ukurasa za `*.user.js` na hati za Cove za `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: hati za Cove zinazotolewa kwenye laha ya kushiriki ya iOS.

Kila unapoiacha Cove, Cove hunakili orodha ya hati na faili za `*.user.js` kwenye viendelezi vyake. Unaweza pia kusawazisha `Safari Scripts` mara moja na kuangalia kile kiendelezi kinachoona:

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

## Hati za mtumiaji za Safari (`*.user.js`)

Faili ya `.user.js` katika `Safari Scripts` huendeshwa moja kwa moja ndani ya Safari kwa kutumia API za kawaida za kivinjari.

- **Kiotomatiki kwenye tovuti zinazolingana**: ongeza kichwa cha `// ==UserScript==` chenye `@match` au `@include` (pamoja na hiari `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Inapohitajika kutoka kwenye menyu**: acha `@match` na `@include`. Hati huendeshwa tu unapoiichagua kwenye menyu ya kiendelezi ya Safari, na chochote inachorudisha (`return`) huonyeshwa kwenye menyu.
- **Kukabidhi kwa Cove**: hati ya ukurasa haiwezi kutumia API za kifaa moja kwa moja, kwa hivyo ita cove.run('script.py', data) ili kufungua Cove na kuendesha hati ya Cove katika `Safari Scripts` pamoja na ukurasa wa sasa na `data` yako ya ziada.

Hifadhi hii kama `Safari Scripts/reading_mode.user.js`:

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

Washa kiendelezi mara moja katika **Mipangilio › Programu › Safari › Viendelezi › Cove**, na ukiruhusu kwenye tovuti unazotaka.

## Endesha hati ya Cove kwenye ukurasa wa sasa wa Safari

Hati yoyote ya `.py`, `.mjs`, `.js`, `.ts` au `.sh` katika `Safari Scripts` huonekana kwenye menyu ya ukurasa ya Safari › **Cove**. Kuichagua hutuma URL ya ukurasa, kichwa, maandishi yaliyochaguliwa, maandishi wazi na HTML (hadi 1 MB kila moja) kwenda Cove na kuendesha hati.

Soma ukurasa ukitumia `extension.safari.getInput`, na utume muhtasari (pamoja na JavaScript ya hiari itakayoendeshwa kwenye ukurasa unaporudi Safari) ukitumia `extension.safari.setResult`:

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

## Shughulikia vipengee vilivyoshirikiwa kutoka programu yoyote (`Share Scripts`)

Weka hati katika `Share Scripts` juu ya folda ya Cove, kisha uache Cove mara moja ili kiendelezi cha kushiriki kiitambue.

1. Katika Picha, Safari, Vidokezo au Faili, gusa **Shiriki** › **Cove** (chini ya **Zaidi** mara ya kwanza) na uchague hati yako.
2. Laha ya kushiriki huhifadhi vipengee na kusema ufungue Cove (viendelezi vya kushiriki vya iOS haviwezi kubadilisha programu vyenyewe).
3. Fungua Cove: ikiwa ni chini ya dakika 5, hati yako huendeshwa mara moja; kati ya dakika 5 na saa 24, Cove huuliza kwanza.

Soma vipengee vilivyoshirikiwa ukitumia `extension.share.getInput`. Kila kipengee kina `type` (`"text"`, `"url"`, `"image"` au `"file"`). Picha na faili hunakiliwa kwenye `~/Cove SDK/Shared`:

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

## Mifano iliyo tayari

Cove inakuja na mifano kamili katika **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: hubadilisha mwonekano wa makala za Wikipedia na kuongeza kitufe cha Hifadhi.
- `Safari Scripts/word_count.user.js`: huhesabu maneno inapohitajika kutoka kwenye menyu ya kiendelezi ya Safari.
- `Safari Scripts/page_to_markdown.py`: huhifadhi ukurasa wa sasa wa Safari na sehemu iliyochaguliwa kama Markdown na kuonyesha arifa fupi katika Safari.
- `Share Scripts/share_inbox.py`: huongeza maandishi, viungo, picha na faili zilizoshirikiwa kwenye `Share Inbox/Share Inbox.md`.

Nakili folda hizo mbili juu ya folda ya Cove na uache Cove mara moja ili kuzijaribu. Maelezo kamili: [extension.safari](../reference/extension.md#extension.safari.getInput) na [extension.share](../reference/extension.md#extension.share.getInput).

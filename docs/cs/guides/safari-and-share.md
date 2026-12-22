# Spouštění skriptů ze Safari a listu sdílení

Cove obsahuje dvě iOS rozšíření: **rozšíření pro Safari** (pro uživatelské skripty upravující webové stránky a skripty Cove pracující s aktuální stránkou) a **rozšíření pro sdílení** (pro posílání textu, odkazů, fotek a souborů z libovolné aplikace do vašich skriptů).

## Kde jsou skripty uložené

Umístěte své skripty do dvou složek v kořeni složky Cove (V mém iPhonu/iPadu › Cove v aplikaci Soubory):

- `Safari Scripts`: skripty pro Safari (stránkové skripty `*.user.js` a skripty Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: skripty Cove nabízené v iOS listu sdílení.

Kdykoli z Cove odejdete, Cove zkopíruje seznam skriptů a soubory `*.user.js` do svých rozšíření. Složku `Safari Scripts` můžete také synchronizovat hned a zkontrolovat, co rozšíření vidí:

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

## Uživatelské skripty pro Safari (`*.user.js`)

Soubor `.user.js` ve složce `Safari Scripts` běží přímo v Safari se standardními API prohlížeče.

- **Automaticky na odpovídajících webech**: přidejte hlavičku `// ==UserScript==` s `@match` nebo `@include` (a případně `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Na vyžádání z nabídky**: vynechejte `@match` a `@include`. Skript se spustí jen tehdy, když ho vyberete v nabídce rozšíření Safari, a hodnota, kterou vrátí přes `return`, se v nabídce zobrazí.
- **Předání do Cove**: stránkový skript nemůže přímo používat API zařízení, proto zavolejte cove.run('script.py', data), čímž otevřete Cove a spustíte skript Cove ve složce `Safari Scripts` s aktuální stránkou a vašimi dalšími `data`.

Uložte toto jako `Safari Scripts/reading_mode.user.js`:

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

Rozšíření jednou zapněte v **Nastavení › Aplikace › Safari › Rozšíření › Cove** a povolte ho na webech, kde ho chcete používat.

## Spuštění skriptu Cove na aktuální stránce v Safari

Jakýkoli skript `.py`, `.mjs`, `.js`, `.ts` nebo `.sh` ve složce `Safari Scripts` se objeví v nabídce stránky Safari › **Cove**. Po jeho výběru se do Cove odešle URL stránky, název, vybraný text, prostý text a HTML (každé do 1 MB) a skript se spustí.

Stránku přečtete pomocí `extension.safari.getInput` a souhrn (případně i JavaScript, který se spustí zpět na stránce po návratu do Safari) odešlete pomocí `extension.safari.setResult`:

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

## Zpracování sdílených položek z jakékoli aplikace (`Share Scripts`)

Umístěte skript do složky `Share Scripts` v kořeni složky Cove a jednou z Cove odejděte, aby se o něm rozšíření pro sdílení dozvědělo.

1. V aplikaci Fotky, Safari, Poznámky nebo Soubory klepněte na **Sdílet** › **Cove** (poprvé pod **Další**) a vyberte svůj skript.
2. List sdílení položky uloží a vyzve vás k otevření Cove (iOS rozšíření pro sdílení neumí sama přepnout aplikaci).
3. Otevřete Cove: pokud neuplynulo 5 minut, skript se spustí okamžitě; mezi 5 minutami a 24 hodinami se Cove nejprve zeptá.

Sdílené položky přečtete pomocí `extension.share.getInput`. Každá položka má `type` (`"text"`, `"url"`, `"image"` nebo `"file"`). Obrázky a soubory se zkopírují do `~/Cove SDK/Shared`:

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

## Připravené ukázky

Cove obsahuje kompletní ukázky ve složce **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: upraví vzhled článků na Wikipedii a přidá tlačítko pro uložení.
- `Safari Scripts/word_count.user.js`: na vyžádání spočítá slova z nabídky rozšíření Safari.
- `Safari Scripts/page_to_markdown.py`: uloží aktuální stránku v Safari a výběr jako Markdown a zobrazí oznámení zpět v Safari.
- `Share Scripts/share_inbox.py`: připojí sdílený text, odkazy, fotky a soubory do `Share Inbox/Share Inbox.md`.

Zkopírujte tyto dvě složky do kořene složky Cove, jednou z Cove odejděte a můžete je vyzkoušet. Podrobnosti najdete v referenci: [extension.safari](../reference/extension.md#extension.safari.getInput) a [extension.share](../reference/extension.md#extension.share.getInput).

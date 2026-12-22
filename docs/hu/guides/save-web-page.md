# Weboldal mentése Markdownként

A `web.evaluate` a háttérben betölt egy oldalt, és futtatja rajta a JavaScript-kódodat; egy kis szkript ott Markdownná alakítja a cikket, a Python vagy Node szkripted pedig fájlként elmenti.

## Amit építesz

A `save_page.py https://example.com/post` a Cove mappájában létrehozza a `Clippings/<page title>.md` fájlt: benne a címmel, a webcímmel, valamint a cikk címsoraival, bekezdéseivel, listáival, hivatkozásaival és kódjaival.

Ha parancs nélkül, közvetlenül a Safari bővítménymenüjéből vagy az iOS megosztási lapjáról szeretnél szkriptet futtatni, lásd: [Szkriptek futtatása a Safariból és a Megosztási lapról](safari-and-share.md). Alább a parancsos megoldás látható arra az esetre, amikor azt szeretnéd, hogy a `web.evaluate` a háttérben töltse le a hivatkozást.

## Amire szükséged lesz

- Cove iPhone-on vagy iPaden, és hálózati kapcsolat.
- Nincs szükség engedélyekre.

## Az oldalon futó szkript

A `web.evaluate` egy aszinkron függvény törzseként futtatja a JavaScriptet a betöltött oldalon belül, és visszaadja azt, amit az `return`-öl. Mentsd el `Scripts/page-to-markdown.js` néven; a Python és a Node szkript is ezt használja.

```js
const root = document.querySelector('article') || document.querySelector('main') || document.body;
const skip = new Set(['SCRIPT', 'STYLE', 'NAV', 'FOOTER', 'HEADER', 'ASIDE', 'NOSCRIPT', 'FORM']);
const tick = String.fromCharCode(96);

function inline(node) {
  let out = '';
  for (const child of node.childNodes) {
    if (child.nodeType === Node.TEXT_NODE) { out += child.textContent.replace(/\s+/g, ' '); continue; }
    if (child.nodeType !== Node.ELEMENT_NODE || skip.has(child.tagName)) continue;
    const text = inline(child);
    if (child.tagName === 'A' && child.href) out += '[' + text.trim() + '](' + child.href + ')';
    else if (child.tagName === 'STRONG' || child.tagName === 'B') out += '**' + text + '**';
    else if (child.tagName === 'EM' || child.tagName === 'I') out += '*' + text + '*';
    else if (child.tagName === 'CODE') out += tick + child.textContent + tick;
    else if (child.tagName === 'BR') out += '\n';
    else out += text;
  }
  return out;
}

function block(node, lines) {
  for (const child of node.children) {
    const tag = child.tagName;
    if (skip.has(tag)) continue;
    if (/^H[1-6]$/.test(tag)) lines.push('#'.repeat(Number(tag[1])) + ' ' + inline(child).trim());
    else if (tag === 'P') lines.push(inline(child).trim());
    else if (tag === 'UL' || tag === 'OL') {
      [...child.children].forEach((li, i) => lines.push((tag === 'OL' ? (i + 1) + '. ' : '- ') + inline(li).trim()));
    } else if (tag === 'PRE') lines.push(tick.repeat(3) + '\n' + child.textContent.trimEnd() + '\n' + tick.repeat(3));
    else if (tag === 'IMG' && child.src) lines.push('![' + (child.alt || '') + '](' + child.src + ')');
    else block(child, lines);
  }
  return lines;
}

return { title: document.title, url: location.href, markdown: block(root, []).filter((l) => l.trim()).join('\n\n') };
```

Szándékosan ilyen rövid. A JavaScript segítségével felépülő oldalakhoz szükség lehet a `wait_for` (Python) vagy `waitFor` (Node) használatára: egy CSS-szelektorra, amelyre a szkript futtatása előtt várni kell.

<a id="in-python"></a>

## A szkript Pythonban

Mentsd el `Scripts/save_page.py` néven.

```python
import re
import sys
from pathlib import Path

import cove

here = Path(__file__).parent
url = sys.argv[1] if len(sys.argv) > 1 else cove.shortcuts.get_input()
if not url:
    url = cove.ui.prompt(title="Save which page?", fields=[{"placeholder": "https://", "keyboard": "url"}])
if not url:
    sys.exit("No page given.")

page = cove.web.evaluate(url=url.strip(), script=(here / "page-to-markdown.js").read_text(), timeout=60)

name = re.sub(r"[^\w\- ]+", "", page["title"]).strip()[:80] or "page"
folder = here.parent / "Clippings"
folder.mkdir(exist_ok=True)
path = folder / f"{name}.md"
path.write_text(f"# {page['title']}\n\n<{page['url']}>\n\n{page['markdown']}\n")

print(path)
cove.shortcuts.set_output(value=str(path))
```

Az oldal forrása sorrendben a következő lehet: az első argumentum, egy parancs bemenete, vagy egy kérdés a képernyőn. A `ui.prompt` `None` értéket ad vissza, ha a Mégse gombra koppintasz.

Ha a Python saját eszközeit részesíted előnyben, a `cove.web.get_html(url=...)` visszaadja az oldal HTML-jét a JavaScript lefutása után, és az előre telepített Beautiful Soup segítségével feldolgozhatod.

<a id="in-node"></a>

## A szkript Node-ban

Mentsd el `Scripts/save-page.mjs` néven.

```js
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { shortcuts, ui, web } from 'cove';

const here = new URL('./', import.meta.url);
let url = process.argv[2] ?? (await shortcuts.getInput());
if (!url) url = await ui.prompt({ title: 'Save which page?', fields: [{ placeholder: 'https://', keyboard: 'url' }] });
if (!url) {
  console.error('No page given.');
  process.exit(1);
}

const script = readFileSync(new URL('page-to-markdown.js', here), 'utf8');
const page = await web.evaluate({ url: url.trim(), script, timeout: 60 });

const name = page.title.replace(/[^\w\- ]+/g, '').trim().slice(0, 80) || 'page';
const folder = new URL('../Clippings/', here);
mkdirSync(folder, { recursive: true });
const path = new URL(encodeURIComponent(name) + '.md', folder);
writeFileSync(path, `# ${page.title}\n\n<${page.url}>\n\n${page.markdown}\n`);

console.log(decodeURIComponent(path.pathname));
await shortcuts.setOutput({ value: decodeURIComponent(path.pathname) });
```

## Futtatás

A Cove termináljában, a Cove mappájából:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Vagy nyisd meg a szkriptet, és koppints a Futtatás gombra: ekkor rákérdez a webcímre.

## A Safari megosztási menüjéből

Egy parancs a megosztási menüből is átadhatja az oldalt a szkriptednek:

1. A Parancsok appban hozz létre egy új parancsot. A részleteknél kapcsold be a **Megjelenítés a Megosztási lapon** opciót, és engedélyezd, hogy URL-eket fogadjon.
2. Add hozzá a Cove **Run Shell Command** műveletét. Parancs: `python3 Scripts/save_page.py`. Bemenet: Parancsbemenet.
3. Opcionálisan add hozzá az Eredmény megjelenítése műveletet, hogy lásd a mentett fájl elérési útját.

A Safariban koppints a Megosztás gombra, és válaszd ki a parancsot. A parancs a Cove mappájában fut le anélkül, hogy megnyitná a Cove-ot. A szkript a `shortcuts.getInput()` segítségével olvassa be a címet, és a `shortcuts.set_output()` segítségével adja vissza az elérési utat. További részletek: [Szkriptek futtatása a Parancsokból](shortcuts.md).

A megosztási menüből indítva a szkriptnek nincs ablaka, így a `ui.prompt` `needs-foreground` hibával meghiúsulna. Ez csak akkor fut le, ha nem érkezett webcím.

## Másolat mentése máshová

Amikor a Cove-ban futtatod, felajánlhatod a fájlt mentésre vagy megosztásra is:

- A `cove.data.file_export.save(path=str(path))` segítségével bárhová menthetsz egy másolatot a Fájlok appban.
- A `cove.device.share_sheet.share(paths=[str(path)])` megnyitja a megosztási lapot (Jegyzetek, Mail, AirDrop).

Mindkettőhöz nyitva kell lennie a Cove-nak a képernyőn, és `None` értéket adnak vissza, amikor bezárod őket.

## Mi romolhat el

- `timeout`: az oldal nem töltődött be időben. Növeld a `timeout` értékét (legfeljebb 290 másodpercre), vagy ellenőrizd a hálózatot.
- `busy`: egyszerre több mint négy `web.*` oldal töltődik be. Várj, és próbáld újra.
- `invalid-input`: a megadott cím nem http vagy https hivatkozás.
- A Markdown üres, vagy menüket tartalmaz: az oldal az `article` és a `main` elemen kívül tárolja a szöveget. Módosítsd az oldalon futó szkript első sorát a megfelelő CSS-szelektorra.

## Következő lépések

- Egy rövidebb példa: a Cove Példák `cove-sdk` mappájában található `web_summary.mjs` a `web.evaluate` segítségével lekéri egy oldal címét és szövegét, majd összegzi azt az eszközön.
- Készíts inkább képet az oldalról: [web.screenshot](../reference/web.md#web.screenshot).
- Összegezd a mentett szöveget az eszközön: [A vágólap összegzése](summarize-clipboard.md).

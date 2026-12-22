# Hifadhi ukurasa wa wavuti kama Markdown

`web.evaluate` hupakia ukurasa kimya kimya na kuendesha JavaScript yako ndani yake; hati ndogo humo hugeuza makala kuwa Markdown, na hati yako ya Python au Node huihifadhi kama faili.

## Unachojenga

`save_page.py https://example.com/post` huandika `Clippings/<page title>.md` katika folda ya Cove: kichwa, anwani na vichwa vya habari vya makala, aya, orodha, viungo na msimbo.

Ili kuendesha hati moja kwa moja kutoka kwenye menyu ya kiendelezi ya Safari au laha ya kushiriki ya iOS bila mkato, angalia [Endesha hati kutoka Safari na Laha ya Kushiriki](safari-and-share.md). Hapo chini kuna njia ya mkato unapotaka `web.evaluate` ilete kiungo chinichini.

## Unachohitaji

- Cove kwenye iPhone au iPad, na mtandao.
- Hakuna ruhusa zinazohitajika.

## Hati ya ukurasa

`web.evaluate` huendesha JavaScript kama sehemu ya kitendakazi cha async ndani ya ukurasa uliopakiwa, na hurejesha kile inachorudisha kwa `return`. Hifadhi hii kama `Scripts/page-to-markdown.js`; hati za Python na Node zote huitumia.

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

Ni fupi kwa makusudi. Kurasa zinazojijenga zenyewe kwa JavaScript zinaweza kuhitaji `wait_for` (Python) au `waitFor` (Node): kiteuzi cha CSS cha kusubiri kabla hati haijaendeshwa.

<a id="in-python"></a>

## Hati katika Python

Ihifadhi kama `Scripts/save_page.py`.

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

Ukurasa unatoka, kwa mpangilio: hoja ya kwanza, ingizo la mkato, au swali kwenye skrini. `ui.prompt` hurejesha `None` unapogusa Ghairi.

Ukipenda zana za Python yenyewe, `cove.web.get_html(url=...)` hurejesha HTML ya ukurasa baada ya JavaScript yake kuendeshwa, na Beautiful Soup (iliyosakinishwa awali) inaweza kuichambua.

<a id="in-node"></a>

## Hati katika Node

Ihifadhi kama `Scripts/save-page.mjs`.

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

## Iendeshe

Katika terminal ya Cove, kutoka kwenye folda ya Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Au fungua hati na uguse Endesha: itauliza anwani.

## Kutoka kwenye menyu ya kushiriki ya Safari

Mkato unaweza kukaa kwenye menyu ya kushiriki na kukabidhi ukurasa kwa hati yako:

1. Katika Mikato, tengeneza mkato mpya. Kwenye maelezo yake, washa **Onyesha kwenye Laha ya Kushiriki** na uiruhusu ipokee URL.
2. Ongeza kitendo cha Cove cha **Endesha Amri ya Shell**. Amri: `python3 Scripts/save_page.py`. Ingizo: Ingizo la Mkato.
3. Kwa hiari ongeza Onyesha Matokeo, ili kuona njia ya faili iliyohifadhiwa.

Katika Safari, gusa Shiriki na uchague mkato. Amri inaendeshwa katika folda ya Cove bila kufungua Cove. Hati husoma anwani kwa `shortcuts.getInput()` na hurejesha njia kwa `shortcuts.set_output()`. Zaidi katika [Endesha hati kutoka Mikato](shortcuts.md).

Kutoka kwenye menyu ya kushiriki hati haina dirisha, kwa hivyo `ui.prompt` itashindwa na `needs-foreground`. Inafikiwa tu wakati hakuna anwani iliyoingia.

## Weka nakala mahali pengine

Unapoiendesha katika Cove, unaweza pia kutoa faili:

- `cove.data.file_export.save(path=str(path))` hukuruhusu kuhifadhi nakala popote katika programu ya Faili.
- `cove.device.share_sheet.share(paths=[str(path)])` hufungua laha ya kushiriki (Vidokezo, Barua, AirDrop).

Zote mbili zinahitaji Cove iwe wazi kwenye skrini na hurejesha `None` unapozifunga.

## Kinachoweza kwenda kombo

- `timeout`: ukurasa haukupakia kwa wakati. Ongeza `timeout` (hadi sekunde 290) au angalia mtandao.
- `busy`: zaidi ya kurasa nne za `web.*` zinapakia kwa wakati mmoja. Subiri na ujaribu tena.
- `invalid-input`: anwani si kiungo cha http au https.
- Markdown ni tupu au ina menyu ndani yake: ukurasa unaweka maandishi yake nje ya `article` na `main`. Badilisha mstari wa kwanza wa hati ya ukurasa kuwa kiteuzi sahihi cha CSS.

## Hatua zinazofuata

- Mfano mfupi zaidi: `web_summary.mjs` katika folda ya `cove-sdk` ya Mifano ya Cove hupata kichwa na maandishi ya ukurasa kwa `web.evaluate` na kuyafupisha kwenye kifaa.
- Piga picha ya ukurasa badala yake: [web.screenshot](../reference/web.md#web.screenshot).
- Fupisha maandishi yaliyohifadhiwa kwenye kifaa: [Fupisha ubao wa kunakili](summarize-clipboard.md).

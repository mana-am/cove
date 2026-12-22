# વેબ પેજને Markdown તરીકે સેવ કરો

`web.evaluate` પડદા પાછળ પેજ લોડ કરે છે અને તેમાં તમારું JavaScript ચલાવે છે; ત્યાંની એક નાની સ્ક્રિપ્ટ લેખને Markdown માં ફેરવે છે, અને તમારી Python કે Node સ્ક્રિપ્ટ તેને ફાઇલ તરીકે સેવ કરે છે.

## તમે શું બનાવશો

`save_page.py https://example.com/post` Cove ના ફોલ્ડરમાં `Clippings/<page title>.md` લખે છે: શીર્ષક, સરનામું અને લેખના હેડિંગ્સ, ફકરા, યાદીઓ, લિંક્સ અને કોડ.

શૉર્ટકટ વગર Safari ના એક્સટેન્શન મેનૂ અથવા iOS ની શેર શીટમાંથી સીધી સ્ક્રિપ્ટ ચલાવવા માટે, [Safari અને Share Sheet માંથી સ્ક્રિપ્ટ્સ ચલાવો](safari-and-share.md) જુઓ. જ્યારે તમે ઇચ્છતા હો કે `web.evaluate` બેકગ્રાઉન્ડમાં લિંક ફેચ કરે, ત્યારે નીચેનો શૉર્ટકટ રસ્તો અપનાવો.

## તમારે શું જોઈએ

- iPhone અથવા iPad પર Cove, અને નેટવર્ક.
- કોઈ પરવાનગીઓની જરૂર નથી.

## પેજ સ્ક્રિપ્ટ

`web.evaluate` લોડ થયેલા પેજની અંદર async ફંક્શનના ભાગ તરીકે JavaScript ચલાવે છે, અને તે જે `return` કરે તે પાછું આપે છે. આને `Scripts/page-to-markdown.js` તરીકે સેવ કરો; Python અને Node બંને સ્ક્રિપ્ટ્સ તેનો ઉપયોગ કરે છે.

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

આ ઇરાદાપૂર્વક ટૂંકી રાખવામાં આવી છે. જે પેજ JavaScript થી બને છે તેમને સ્ક્રિપ્ટ ચાલે તે પહેલાં રાહ જોવા માટે `wait_for` (Python) અથવા `waitFor` (Node) — એટલે કે એક CSS સિલેક્ટરની જરૂર પડી શકે છે.

<a id="in-python"></a>

## Python માં સ્ક્રિપ્ટ

તેને `Scripts/save_page.py` તરીકે સેવ કરો.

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

પેજ આ ક્રમમાં મળે છે: પહેલું આર્ગ્યુમેન્ટ, શૉર્ટકટનું ઇનપુટ, અથવા સ્ક્રીન પર પૂછાયેલો પ્રશ્ન. જ્યારે તમે Cancel પર ટૅપ કરો ત્યારે `ui.prompt` `None` પાછું આપે છે.

જો તમને Python ના પોતાના ટૂલ્સ વધુ પસંદ હોય, તો `cove.web.get_html(url=...)` JavaScript ચાલ્યા પછી પેજનું HTML પાછું આપે છે, અને Beautiful Soup (પહેલેથી ઇન્સ્ટૉલ કરેલું) તેને અલગ પાડી શકે છે.

<a id="in-node"></a>

## Node માં સ્ક્રિપ્ટ

તેને `Scripts/save-page.mjs` તરીકે સેવ કરો.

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

## તેને ચલાવો

Cove ના ટર્મિનલમાં, Cove ના ફોલ્ડરમાંથી:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

અથવા સ્ક્રિપ્ટ ખોલો અને Run પર ટૅપ કરો: તે સરનામું પૂછશે.

## Safari ના શેર મેનૂમાંથી

એક શૉર્ટકટ શેર મેનૂમાં રહી શકે છે અને તમારી સ્ક્રિપ્ટને પેજ આપી શકે છે:

1. Shortcuts માં, એક નવો શૉર્ટકટ બનાવો. તેની વિગતોમાં, **Show in Share Sheet** ચાલુ કરો અને તેને URLs પ્રાપ્ત કરવા દો.
2. Cove ની **Run Shell Command** ઍક્શન ઉમેરો. કમાન્ડ: `python3 Scripts/save_page.py`. ઇનપુટ: Shortcut Input.
3. વૈકલ્પિક રીતે, સેવ થયેલી ફાઇલનો પાથ જોવા માટે Show Result ઉમેરો.

Safari માં, Share પર ટૅપ કરો અને શૉર્ટકટ પસંદ કરો. Cove ખોલ્યા વગર Cove ના ફોલ્ડરમાં કમાન્ડ ચાલે છે. સ્ક્રિપ્ટ `shortcuts.getInput()` વડે સરનામું વાંચે છે અને `shortcuts.set_output()` વડે પાથ પાછો આપે છે. વધુ માહિતી [Shortcuts માંથી સ્ક્રિપ્ટ્સ ચલાવો](shortcuts.md) માં છે.

શેર મેનૂમાંથી સ્ક્રિપ્ટ પાસે કોઈ વિન્ડો હોતી નથી, તેથી `ui.prompt` `needs-foreground` સાથે નિષ્ફળ જશે. ત્યાં ફક્ત ત્યારે જ પહોંચાય છે જ્યારે કોઈ સરનામું આવ્યું ન હોય.

## બીજે ક્યાંક કૉપી રાખો

જ્યારે તમે તેને Cove માં ચલાવો છો, ત્યારે તમે ફાઇલ પણ ઑફર કરી શકો છો:

- `cove.data.file_export.save(path=str(path))` તમને Files ઍપમાં ગમે ત્યાં કૉપી સેવ કરવા દે છે.
- `cove.device.share_sheet.share(paths=[str(path)])` શેર શીટ (Notes, Mail, AirDrop) ખોલે છે.

બંને માટે સ્ક્રીન પર Cove ખુલ્લું હોવું જરૂરી છે અને જ્યારે તમે તેમને બંધ કરો ત્યારે `None` પાછું આપે છે.

## શું ખોટું થઈ શકે છે

- `timeout`: પેજ સમયસર લોડ થયું નહીં. `timeout` વધારો (290 સેકન્ડ સુધી) અથવા નેટવર્ક તપાસો.
- `busy`: એકસાથે ચારથી વધુ `web.*` પેજ લોડ થઈ રહ્યા છે. રાહ જુઓ અને ફરી પ્રયાસ કરો.
- `invalid-input`: સરનામું http કે https લિંક નથી.
- Markdown ખાલી છે અથવા તેમાં મેનૂ છે: પેજ તેનું લખાણ `article` અને `main` ની બહાર રાખે છે. પેજ સ્ક્રિપ્ટની પહેલી લાઇનને યોગ્ય CSS સિલેક્ટરમાં બદલો.

## આગળનાં પગલાં

- એક ટૂંકું ઉદાહરણ: Cove ના Examples ના `cove-sdk` ફોલ્ડરમાં રહેલી `web_summary.mjs` `web.evaluate` વડે પેજનું શીર્ષક અને લખાણ મેળવે છે અને ડિવાઇસ પર તેનો સારાંશ આપે છે.
- તેના બદલે પેજનો ફોટો લો: [web.screenshot](../reference/web.md#web.screenshot).
- ડિવાઇસ પર સેવ કરેલા લખાણનો સારાંશ આપો: [ક્લિપબોર્ડનો સારાંશ આપો](summarize-clipboard.md).

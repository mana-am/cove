# I-save ang web page bilang Markdown

Naglo-load ang `web.evaluate` ng page sa background at nagpapatakbo ng iyong JavaScript dito; ginagawang Markdown ng isang maliit na script doon ang artikulo, at sine-save ito ng iyong Python o Node script bilang isang file.

## Ang gagawin mo

Isinusulat ng `save_page.py https://example.com/post` ang `Clippings/<page title>.md` sa folder ng Cove: ang pamagat, ang address, at ang mga heading, talata, listahan, link, at code ng artikulo.

Para magpatakbo ng script nang direkta mula sa extension menu ng Safari o sa share sheet ng iOS nang walang shortcut, tingnan ang [Magpatakbo ng mga script mula sa Safari at Share Sheet](safari-and-share.md). Nasa ibaba ang paraan gamit ang shortcut kapag gusto mong kunin ng `web.evaluate` ang isang link sa background.

## Ang mga kailangan mo

- Cove sa iPhone o iPad, at koneksyon sa network.
- Walang kinakailangang pahintulot.

## Ang page script

Pinapatakbo ng `web.evaluate` ang JavaScript bilang body ng isang async function sa loob ng na-load na page, at ibinabalik kung ano ang `return` nito. I-save ito bilang `Scripts/page-to-markdown.js`; parehong ginagamit ito ng mga Python at Node script.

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

Sadya itong maikli. Ang mga page na binubuo gamit ang JavaScript ay maaaring mangailangan ng `wait_for` (Python) o `waitFor` (Node): isang CSS selector na hihintayin bago tumakbo ang script.

<a id="in-python"></a>

## Ang script sa Python

I-save ito bilang `Scripts/save_page.py`.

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

Kinukuha ang page mula sa, ayon sa pagkakasunod-sunod: ang unang argument, ang input ng isang shortcut, o isang tanong sa screen. Nagbabalik ang `ui.prompt` ng `None` kapag pinindot mo ang Cancel.

Kung mas gusto mo ang sariling mga tool ng Python, ibinabalik ng `cove.web.get_html(url=...)` ang HTML ng page pagkatapos tumakbo ang JavaScript nito, at kayang hati-hatiin ito ng Beautiful Soup (naka-preinstall na).

<a id="in-node"></a>

## Ang script sa Node

I-save ito bilang `Scripts/save-page.mjs`.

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

## Patakbuhin ito

Sa terminal ng Cove, mula sa folder ng Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

O buksan ang script at i-tap ang Run: hihingin nito ang address.

## Mula sa share menu ng Safari

Maaaring ilagay ang isang shortcut sa share menu at ipasa ang page sa iyong script:

1. Sa Shortcuts, gumawa ng bagong shortcut. Sa mga detalye nito, i-on ang **Show in Share Sheet** at hayaan itong tumanggap ng mga URL.
2. Idagdag ang aksyong **Run Shell Command** ng Cove. Command: `python3 Scripts/save_page.py`. Input: Shortcut Input.
3. Opsyonal na idagdag ang Show Result, para makita ang path ng na-save na file.

Sa Safari, i-tap ang Share at piliin ang shortcut. Tatakbo ang command sa folder ng Cove nang hindi binubuksan ang Cove. Binabasa ng script ang address gamit ang `shortcuts.getInput()` at ibinabalik ang path gamit ang `shortcuts.set_output()`. Higit pa sa [Magpatakbo ng mga script mula sa Shortcuts](shortcuts.md).

Mula sa share menu, walang window ang script, kaya mabibigo ang `ui.prompt` nang may `needs-foreground`. Naaabot lang ito kapag walang pumasok na address.

## Magtabi ng kopya sa ibang lugar

Kapag pinatakbo mo ito sa Cove, maaari mo ring ialok ang file:

- Hinahayaan ka ng `cove.data.file_export.save(path=str(path))` na mag-save ng kopya kahit saan sa app na Files.
- Binubuksan ng `cove.device.share_sheet.share(paths=[str(path)])` ang share sheet (Notes, Mail, AirDrop).

Parehong kailangan na nakabukas ang Cove sa screen at nagbabalik ng `None` kapag isinara mo ang mga ito.

## Ano ang maaaring magkamali

- `timeout`: hindi nag-load ang page sa tamang oras. Taasan ang `timeout` (hanggang 290 segundo) o tingnan ang network.
- `busy`: mahigit sa apat na `web.*` page ang sabay-sabay na naglo-load. Maghintay at subukan ulit.
- `invalid-input`: ang address ay hindi isang http o https link.
- Walang laman ang Markdown o may mga menu ito: pinapanatili ng page ang teksto nito sa labas ng `article` at `main`. Palitan ang unang linya ng page script ng tamang CSS selector.

## Mga susunod na hakbang

- Isang mas maikling halimbawa: kinukuha ng `web_summary.mjs` sa `cove-sdk` folder ng Mga Halimbawa ng Cove ang pamagat at teksto ng isang page gamit ang `web.evaluate` at binubuod ito sa device.
- Kumuha na lang ng larawan ng isang page: [web.screenshot](../reference/web.md#web.screenshot).
- Ibuod ang na-save na teksto sa device: [Ibuod ang clipboard](summarize-clipboard.md).

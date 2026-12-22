# შეინახეთ ვებგვერდი Markdown-ად

`web.evaluate` ფონურად ტვირთავს გვერდს და მასში თქვენს JavaScript-ს უშვებს; პატარა სკრიპტი სტატიას Markdown-ად გარდაქმნის, ხოლო თქვენი Python ან Node სკრიპტი მას ფაილად ინახავს.

## რას ქმნით

`save_page.py https://example.com/post` წერს `Clippings/<page title>.md`-ს Cove-ის საქაღალდეში: სათაურს, მისამართს და სტატიის ქვესათაურებს, აბზაცებს, სიებს, ბმულებსა და კოდს.

სკრიპტის პირდაპირ Safari-ის გაფართოების მენიუდან ან iOS-ის გაზიარების ფურცლიდან მალსახმობის გარეშე გასაშვებად იხილეთ [გაუშვით სკრიპტები Safari-დან და გაზიარების ფურცლიდან](safari-and-share.md). ქვემოთ მოცემულია მალსახმობის გზა, როცა გსურთ, რომ `web.evaluate`-მა ბმული ფონურად ჩატვირთოს.

## რა გჭირდებათ

- Cove iPhone-ზე ან iPad-ზე და ინტერნეტი.
- ნებართვები არ არის საჭირო.

## გვერდის სკრიპტი

`web.evaluate` უშვებს JavaScript-ს, როგორც ასინქრონული ფუნქციის ტანს ჩატვირთულ გვერდში, და აბრუნებს იმას, რასაც ის `return`-ით აბრუნებს. შეინახეთ ეს, როგორც `Scripts/page-to-markdown.js`; მას იყენებს როგორც Python, ისე Node სკრიპტი.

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

ის განზრახ არის მოკლე. გვერდებს, რომლებიც JavaScript-ით იწყობა, შეიძლება დასჭირდეს `wait_for` (Python) ან `waitFor` (Node): CSS სელექტორი, რომელსაც სკრიპტის გაშვებამდე უნდა დაელოდოს.

<a id="in-python"></a>

## სკრიპტი Python-ში

შეინახეთ ის, როგორც `Scripts/save_page.py`.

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

გვერდი მოდის შემდეგი თანმიმდევრობით: პირველი არგუმენტიდან, მალსახმობის შეყვანიდან ან ეკრანზე გამოსული კითხვიდან. გაუქმებაზე დაჭერისას `ui.prompt` აბრუნებს `None`-ს.

თუ Python-ის საკუთარი ხელსაწყოები გირჩევნიათ, `cove.web.get_html(url=...)` აბრუნებს გვერდის HTML-ს მისი JavaScript-ის გაშვების შემდეგ, ხოლო Beautiful Soup (წინასწარ დაყენებულია) მის დაშლას შეძლებს.

<a id="in-node"></a>

## სკრიპტი Node-ში

შეინახეთ ის, როგორც `Scripts/save-page.mjs`.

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

## გაშვება

Cove-ის ტერმინალში, Cove-ის საქაღალდიდან:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

ან გახსენით სკრიპტი და დააჭირეთ Run-ს: ის მისამართს მოგთხოვთ.

## Safari-ის გაზიარების მენიუდან

მალსახმობი შეიძლება განთავსდეს გაზიარების მენიუში და გვერდი თქვენს სკრიპტს გადასცეს:

1. მალსახმობებში შექმენით ახალი მალსახმობი. მის დეტალებში ჩართეთ **Show in Share Sheet** და მიეცით URL-ების მიღების უფლება.
2. დაამატეთ Cove-ის **Run Shell Command** მოქმედება. ბრძანება: `python3 Scripts/save_page.py`. შეყვანა: Shortcut Input.
3. სურვილისამებრ დაამატეთ Show Result, რათა შენახული ფაილის გზა იხილოთ.

Safari-ში დააჭირეთ გაზიარებას და აირჩიეთ მალსახმობი. ბრძანება გაეშვება Cove-ის საქაღალდეში Cove-ის გახსნის გარეშე. სკრიპტი მისამართს კითხულობს `shortcuts.getInput()`-ით და გზას აბრუნებს `shortcuts.set_output()`-ით. მეტი იხილეთ აქ: [გაუშვით სკრიპტები მალსახმობებიდან](shortcuts.md).

გაზიარების მენიუდან გაშვებისას სკრიპტს ფანჯარა არ აქვს, ამიტომ `ui.prompt` შეცდომით `needs-foreground` დასრულდება. ის მხოლოდ მაშინ ირთვება, როცა მისამართი არ შემოსულა.

## შეინახეთ ასლი სხვაგან

როცა მას Cove-ში უშვებთ, შეგიძლიათ ფაილიც შესთავაზოთ:

- `cove.data.file_export.save(path=str(path))` საშუალებას გაძლევთ შეინახოთ ასლი ფაილების აპში ნებისმიერ ადგილას.
- `cove.device.share_sheet.share(paths=[str(path)])` ხსნის გაზიარების ფურცელს (შენიშვნები, ფოსტა, AirDrop).

ორივეს სჭირდება ეკრანზე გახსნილი Cove და დახურვისას აბრუნებს `None`-ს.

## რა შეიძლება წავიდეს არასწორად

- `timeout`: გვერდი დროულად ვერ ჩაიტვირთა. გაზარდეთ `timeout` (290 წამამდე) ან შეამოწმეთ ქსელი.
- `busy`: ერთდროულად ოთხზე მეტი `web.*` გვერდი იტვირთება. დაელოდეთ და სცადეთ ხელახლა.
- `invalid-input`: მისამართი არ არის http ან https ბმული.
- Markdown ცარიელია ან მასში მენიუებია: გვერდი თავის ტექსტს `article`-ისა და `main`-ის გარეთ ინახავს. შეცვალეთ გვერდის სკრიპტის პირველი ხაზი შესაბამისი CSS სელექტორით.

## შემდეგი ნაბიჯები

- უფრო მოკლე მაგალითი: `web_summary.mjs` Cove-ის მაგალითების `cove-sdk` საქაღალდეში `web.evaluate`-ით იღებს გვერდის სათაურსა და ტექსტს და მოწყობილობაზე აჯამებს.
- ამის ნაცვლად გადაიღეთ გვერდის სურათი: [web.screenshot](../reference/web.md#web.screenshot).
- შეაჯამეთ შენახული ტექსტი მოწყობილობაზე: [შეაჯამეთ გაცვლის ბუფერი](summarize-clipboard.md).

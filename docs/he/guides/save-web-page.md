# שמירת דף אינטרנט כ-Markdown

`web.evaluate` טוענת דף אינטרנט ברקע ומריצה בתוכו את ה-JavaScript שלך; סקריפט קצר שם הופך את הכתבה ל-Markdown, והסקריפט שלך ב-Python או ב-Node שומר אותה כקובץ.

## מה תבנו

`save_page.py https://example.com/post` כותב את `Clippings/<page title>.md` בתיקייה של Cove: הכותרת, הכתובת והכותרות, הפסקאות, הרשימות, הקישורים והקוד של הכתבה.

כדי להריץ סקריפט ישירות מתפריט ההרחבות של Safari או מגיליון השיתוף של iOS בלי קיצור דרך, ראו [הרצת סקריפטים מ-Safari ומגיליון השיתוף](safari-and-share.md). למטה מופיעה הדרך עם קיצור דרך, כשרוצים ש-`web.evaluate` יביא קישור ברקע.

## מה צריך

- את Cove ב-iPhone או ב-iPad, וחיבור לרשת.
- בלי הרשאות מיוחדות.

## סקריפט הדף

`web.evaluate` מריצה JavaScript כגוף של פונקציית async בתוך הדף שנטען, ומחזירה את מה שהיא מחזירה עם `return`. שמרו את הקוד הזה כ-`Scripts/page-to-markdown.js`; גם סקריפט ה-Python וגם סקריפט ה-Node משתמשים בו.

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

הוא קצר בכוונה. דפים שבונים את עצמם באמצעות JavaScript עשויים להזדקק ל-`wait_for` (Python) או ל-`waitFor` (Node): בורר CSS שממתינים לו לפני שהסקריפט רץ.

<a id="in-python"></a>

## הסקריפט ב-Python

שמרו אותו כ-`Scripts/save_page.py`.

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

הדף מגיע, לפי הסדר: מהארגומנט הראשון, מהקלט של קיצור דרך, או משאלה על המסך. `ui.prompt` מחזירה `None` כשמקישים על ביטול.

אם אתם מעדיפים את הכלים של Python עצמה, `cove.web.get_html(url=...)` מחזירה את ה-HTML של הדף אחרי שה-JavaScript שלו רץ, ו-Beautiful Soup (מותקנת מראש) יודעת לפרק אותו.

<a id="in-node"></a>

## הסקריפט ב-Node

שמרו אותו כ-`Scripts/save-page.mjs`.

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

## הרצה

בטרמינל של Cove, מתוך התיקייה של Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

או פתחו את הסקריפט והקישו על Run: הוא יבקש את הכתובת.

## מתפריט השיתוף של Safari

קיצור דרך יכול לשבת בתפריט השיתוף ולהעביר את הדף לסקריפט שלכם:

1. באפליקציית קיצורים, צרו קיצור דרך חדש. בפרטים שלו, הפעילו את **הצג בגיליון השיתוף** ואפשרו לו לקבל כתובות URL.
2. הוסיפו את הפעולה **Run Shell Command** של Cove. פקודה: `python3 Scripts/save_page.py`. קלט: קלט קיצור הדרך.
3. אופציונלית, הוסיפו Show Result כדי לראות את הנתיב של הקובץ שנשמר.

ב-Safari, הקישו על שיתוף ובחרו את קיצור הדרך. הפקודה רצה בתיקייה של Cove בלי לפתוח את Cove. הסקריפט קורא את הכתובת עם `shortcuts.getInput()` ומחזיר את הנתיב עם `shortcuts.set_output()`. עוד פרטים ב-[הרצת סקריפטים מקיצורים](shortcuts.md).

מתוך תפריט השיתוף לסקריפט אין חלון, ולכן `ui.prompt` תיכשל עם `needs-foreground`. מגיעים אליה רק כשלא התקבלה שום כתובת.

## שמירת עותק במקום אחר

כשמריצים אותו מתוך Cove, אפשר גם להציע את הקובץ:

- `cove.data.file_export.save(path=str(path))` מאפשרת לשמור עותק בכל מקום באפליקציית קבצים.
- `cove.device.share_sheet.share(paths=[str(path)])` פותחת את גיליון השיתוף (פתקים, דואר, AirDrop).

שתיהן דורשות ש-Cove תהיה פתוחה על המסך ומחזירות `None` כשסוגרים אותן.

## מה עלול להשתבש

- `timeout`: הדף לא נטען בזמן. העלו את `timeout` (עד 290 שניות) או בדקו את החיבור לרשת.
- `busy`: יותר מארבעה דפי `web.*` נטענים במקביל. המתינו ונסו שוב.
- `invalid-input`: הכתובת היא לא קישור http או https.
- ה-Markdown ריק או כולל תפריטים: הדף שומר את הטקסט שלו מחוץ ל-`article` ול-`main`. שנו את השורה הראשונה של סקריפט הדף לבורר ה-CSS המתאים.

## השלבים הבאים

- דוגמה קצרה יותר: `web_summary.mjs` בתיקיית `cove-sdk` שבתוך Examples של Cove מביאה את הכותרת והטקסט של דף עם `web.evaluate` ומסכמת אותם על המכשיר.
- צילום של דף במקום זאת: [web.screenshot](../reference/web.md#web.screenshot).
- סיכום הטקסט שנשמר על המכשיר: [סיכום הלוח](summarize-clipboard.md).

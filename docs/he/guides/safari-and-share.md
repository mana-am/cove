# הפעלת סקריפטים מ-Safari ומגיליון השיתוף

Cove כולל שתי הרחבות ל-iOS: **הרחבת Safari** (לסקריפטים שמשנים דפי אינטרנט ולסקריפטים של Cove שפועלים על הדף הנוכחי) ו**הרחבת שיתוף** (לשליחת טקסט, קישורים, תמונות וקבצים מכל אפליקציה אל הסקריפטים שלכם).

## איפה הסקריפטים נמצאים

שימו את הסקריפטים בשתי תיקיות בראש התיקייה של Cove (ב-iPhone שלי/ב-iPad שלי › Cove באפליקציית קבצים):

- `Safari Scripts`: סקריפטים עבור Safari (סקריפטי דף מסוג `*.user.js` וסקריפטים של Cove מסוג `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: סקריפטים של Cove שמופיעים בגיליון השיתוף של iOS.

בכל פעם שתצאו מ-Cove, האפליקציה תעתיק את רשימת הסקריפטים ואת קובצי `*.user.js` אל ההרחבות שלה. אפשר גם לסנכרן את `Safari Scripts` מיידית ולבדוק מה ההרחבה רואה:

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

## סקריפטים של משתמשים ב-Safari (`*.user.js`)

קובץ `.user.js` בתיקייה `Safari Scripts` רץ ישירות בתוך Safari עם ממשקי API רגילים של הדפדפן.

- **באופן אוטומטי באתרים תואמים**: הוסיפו כותרת `// ==UserScript==` עם `@match` או `@include` (ובנוסף, אופציונלית, `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **לפי דרישה מהתפריט**: השמיטו את `@match` ואת `@include`. הסקריפט ירוץ רק כשתבחרו בו מתפריט ההרחבה של Safari, וכל ערך שהוא יחזיר באמצעות `return` יוצג בתפריט.
- **העברה ל-Cove**: סקריפט דף לא יכול להשתמש ישירות בממשקי API של המכשיר, ולכן קראו ל-cove.run('script.py', data) כדי לפתוח את Cove ולהריץ סקריפט של Cove מתוך `Safari Scripts` עם הדף הנוכחי והמידע הנוסף שלכם (`data`).

שמרו את הקוד הבא בתור `Safari Scripts/reading_mode.user.js`:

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

הפעילו את ההרחבה פעם אחת ב**הגדרות › אפליקציות › Safari › הרחבות › Cove**, ואפשרו אותה באתרים שתרצו.

## הרצת סקריפט של Cove על דף Safari הנוכחי

כל סקריפט `.py`, `.mjs`, `.js`, `.ts` או `.sh` בתיקייה `Safari Scripts` מופיע בתפריט הדף של Safari › **Cove**. בחירה בו שולחת אל Cove את כתובת ה-URL, הכותרת, הטקסט המסומן, הטקסט הפשוט וה-HTML של הדף (עד 1 MB לכל אחד) ומריצה את הסקריפט.

קראו את הדף באמצעות `extension.safari.getInput`, ושלחו סיכום (ובנוסף, אופציונלית, JavaScript שירוץ בחזרה בדף כשתחזרו ל-Safari) באמצעות `extension.safari.setResult`:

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

## טיפול בפריטים משותפים מכל אפליקציה (`Share Scripts`)

שימו סקריפט בתיקייה `Share Scripts` שבראש התיקייה של Cove, ואז צאו מ-Cove פעם אחת כדי שהרחבת השיתוף תכיר אותו.

1. בתמונות, Safari, פתקים או קבצים, הקישו על **שיתוף** › **Cove** (תחת **עוד** בפעם הראשונה) ובחרו את הסקריפט שלכם.
2. גיליון השיתוף שומר את הפריטים ומבקש לפתוח את Cove (הרחבות שיתוף ב-iOS אינן יכולות לעבור בין אפליקציות בעצמן).
3. פתחו את Cove: אם עברו פחות מ-5 דקות, הסקריפט ירוץ מיד; בין 5 דקות ל-24 שעות, Cove ישאל קודם.

קראו את הפריטים המשותפים באמצעות `extension.share.getInput`. לכל פריט יש `type` (`"text"`, `"url"`, `"image"` או `"file"`). תמונות וקבצים מועתקים אל `~/Cove SDK/Shared`:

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

## דוגמאות מוכנות

Cove כולל דוגמאות מלאות בתיקייה **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: מעצב מחדש מאמרים בוויקיפדיה ומוסיף כפתור שמירה.
- `Safari Scripts/word_count.user.js`: סופר מילים לפי דרישה מתפריט ההרחבה של Safari.
- `Safari Scripts/page_to_markdown.py`: שומר את דף ה-Safari הנוכחי והטקסט המסומן כ-Markdown ומציג הודעת toast בחזרה ב-Safari.
- `Share Scripts/share_inbox.py`: מוסיף טקסט, קישורים, תמונות וקבצים משותפים אל `Share Inbox/Share Inbox.md`.

העתיקו את שתי התיקיות האלה לראש התיקייה של Cove וצאו מ-Cove פעם אחת כדי לנסות אותן. פרטים מלאים: [extension.safari](../reference/extension.md#extension.safari.getInput) ו-[extension.share](../reference/extension.md#extension.share.getInput).

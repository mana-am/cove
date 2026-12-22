# הרצת סקריפטים מתוך ״קיצורים״ ומקישורים

הפעולות של Cove ב״קיצורים״ מריצות סקריפטים ב-Python, ב-Node או במעטפת בלי לפתוח את Cove. `shortcuts.getInput` ו-`shortcuts.setOutput` מעבירות טקסט אל הסקריפט וממנו. `shortcuts.run` מפעילה קיצור מתוך סקריפט, וקישורי `cove://run` מפעילים סקריפט מכל מקום.

## הפעולות של Cove ב״קיצורים״

| פעולה | מה היא עושה |
| --- | --- |
| **הרצת קוד Python** | מריצה את הקוד שהקלדתם ב-Cove Python בלי לפתוח את Cove. הארגומנטים מועברים ל-`sys.argv[1:]`. הפעולה מחזירה את מה שהקוד הדפיס. |
| **הרצת סקריפט Python** | מריצה קובץ `.py` מהתיקייה של Cove, למשל `Scripts/report.py`, בלי לפתוח את Cove. הארגומנטים מועברים ל-`sys.argv[1:]`. |
| **הרצת פקודת מעטפת** | מריצה פקודה בסביבת Linux של Cove, בתיקייה של Cove ובלי לפתוח אותה. הקלט מועבר לקלט הסטנדרטי. אפשר להשתמש בפעולה עם Node (`node Scripts/tool.mjs`), Bash ושפות נוספות. |
| **הרצת פקודה ב-Cove** | פותחת את Cove ומריצה את הפקודה במסוף חדש, שבו אפשר לראות את הפלט. |

כל הפעולות זמינות באוטומציות אישיות ועם Siri. בשלוש הפעולות הראשונות אפשר להפעיל את ״עצירה במקרה של כשל״ כדי שהקיצור ייעצר אם הסקריפט מסתיים בשגיאה.

## קלט ופלט

`shortcuts.getInput()` מחזירה את הטקסט שהקיצור העביר בהרצה הזו, מהשדה ״קלט״ של **הרצת פקודת מעטפת**. היא מחזירה `None` (ב-Node, `null`) אם ההרצה לא התחילה מ״קיצורים״. בפעולות Python העבירו טקסט בשדה ״ארגומנטים״ וקראו אותו מ-`sys.argv`.

`shortcuts.setOutput` קובעת מה הפעולה תחזיר במקום כל מה שהסקריפט הדפיס. טקסט מוחזר כפי שהוא, ורשימות ואובייקטים מוחזרים כטקסט JSON. השיטה מחזירה false אם ההרצה לא התחילה מ״קיצורים״.

בסקריפט Python הבא הפעולה **הרצת פקודת מעטפת** מקבלת את הפקודה `python3 Scripts/words.py` וטקסט בשדה ״קלט״.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

הקיצור מקבל `{"words": 12, "characters": 64}`. השתמשו בפעולה ״קבלת מילון מהקלט״ כדי לקרוא את הערכים.

אותה פעולה ב-Node, עם הפקודה `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

כך עושים זאת ב-Bash, באמצעות פקודת המסוף.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## מה עובד בלי חלון

הפעולות שלמעלה, כפתורי וידג׳טים וקישורי x-callback-url מריצים את הסקריפט בלי לפתוח את Cove. במצב הזה חלים הכללים הבאים.

- שיטות שאינן דורשות ממשק זמינות, ובהן עדכונים, לוח שנה, תזכורות, אנשי קשר, קבצים, צרור המפתחות, iCloud, ‏`web.evaluate`, המודל המקומי ווידג׳טים.
- שיטות שמציגות משהו או זקוקות ל-Cove על המסך נכשלות עם `needs-foreground`. הרשימה כוללת את `ui.*`, חלונות בחירה, המצלמה, גיליון השיתוף, קריאה מהלוח, המיקום הנוכחי, משוב תחושתי ו-`shortcuts.run`.
- בקשות הרשאה מופיעות רק כש-Cove פתוחה. הריצו את הסקריפט פעם אחת ב-Cove, ענו על הבקשות ואז הגדירו אוטומציה.
- יישומים ברקע מקבלים פחות זיכרון. המערכת עלולה לעצור סקריפטים כבדים (למשל עם מערכי NumPy או טבלאות Pandas גדולים). עבורם השתמשו ב-**הרצת פקודה ב-Cove**.

אפשר לבדוק מראש. הקריאה `cove.app.capabilities.get()["methods"]["ui.alert"]` מחזירה `{"available": false, "reason": "needs-foreground"}` כשאין חלון.

## הפעלת קיצור מתוך סקריפט

`shortcuts.run` פותחת את היישום ״קיצורים״, מריצה קיצור לפי שמו המדויק, חוזרת ל-Cove ומחזירה את הפלט כטקסט. Cove צריכה להיות פתוחה על המסך.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

השיטה מחזירה `None` (`null`) אם הקיצור לא החזיר פלט או אם עצרתם אותו. אם ״קיצורים״ לא חוזר ל-Cove, השיטה נכשלת עם `timeout` אחרי `timeout` שניות (300 כברירת מחדל). `shortcuts.open(name="Log Water")` רק מציגה את הקיצור.

## הפעלת סקריפט באמצעות קישור

כל יישום, דף אינטרנט או קיצור (דרך ״פתיחת כתובות URL״) יכול להפעיל סקריפט בתיקייה של Cove באמצעות קישור כזה.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` הוא נתיב מוחלט או נתיב יחסי לתיקייה של Cove. אפשר להריץ סקריפטים של Python, ‏Node (`.js`, `.mjs`, `.ts`), ‏PHP, ‏Ruby ומעטפת.
- כל `arg` הופך לארגומנט אחד (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` מוסיף טקסט שהסקריפט מוצא ב-`cove.context["input"]`.
- Cove נפתחת ומריצה את הסקריפט במסוף חדש. בפעם הראשונה היא מציעה ״הפעלה״, ״אפשר תמיד״ או ״ביטול״. כל דף אינטרנט יכול לפתוח קישור כזה, לכן אשרו הרצה בדרך הזו רק לסקריפטים שאתם סומכים עליהם.

כדי להריץ סקריפט בלי לפתוח מסוף ולקבל בחזרה את הפלט שלו, השתמשו בצורת x-callback-url.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

כשהסקריפט מסתיים עם קוד יציאה 0, Cove פותחת את `x-success` עם `result=<what it printed>`. בכל מקרה אחר היא פותחת את `x-error` עם `errorMessage` ו-`errorCode`.

## איך הסקריפט הופעל

`cove.context` (ב-Python) ו-`context` (ב-Node) מציינים איך הסקריפט הופעל. הערך הוא `{}` בהרצה ידנית וגם בפעולות של ״קיצורים״ (בהן השתמשו ב-`shortcuts.getInput()`).

| `source` | מה הפעיל את הסקריפט | שדות נוספים בהקשר |
| --- | --- | --- |
| `link` | קישור `cove://run` | `url`, `input` |
| `x-callback-url` | קישור `cove://x-callback-url/run` | `url`, `input` |
| `notification` | הקשה על עדכון שנשלח עם `run` | `notification` מכיל `{id, action}` (‏`open` או מזהה הכפתור) |
| `widget` | כפתור בווידג׳ט או סקריפט הרענון שלו | `widget` (המזהה שלו), `action` (‏`button` או `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

ההקשר נשמר כ-JSON במשתנה הסביבה `COVE_CONTEXT`, כך שגם סקריפטים במעטפת ובשפות אחרות יכולים לקרוא אותו.

## מה עלול להשתבש

- אם הפעולה לא מחזירה דבר, הסקריפט לא הדפיס פלט ולא קרא ל-`setOutput`. בדקו את ״הרצות אחרונות״ ב-Cove (זמין גם כווידג׳ט) כדי לראות מה קרה.
- `needs-foreground` מציינת שהסקריפט השתמש בשיטה שדורשת את Cove על המסך. ראו את הרשימה למעלה.
- `permission-denied` מציינת שבקשת הרשאה נדחתה. הפעילו את ההרשאה דרך הגדרות › יישומים › Cove.
- אם קישור לא עושה דבר, ייתכן שהנתיב `script` לא קיים בתיקייה של Cove או שהקשתם על ״ביטול״.

## לאן ממשיכים

- בתיקייה `cove-sdk` בדוגמאות של Cove תמצאו את `shortcuts_io.sh` (קלט ופלט עם ״הרצת פקודת מעטפת״) ואת `run_from_link.py` (הפעלה דרך קישור `cove://run` או פריט ב-Spotlight ובדיקת הערך של `cove.context`).
- [כל היום בעדכון בוקר אחד](morning-agenda.md) מדגים הרצה יומית מאוטומציה.
- [שמירת דף אינטרנט כ-Markdown](save-web-page.md) מדגים הרצה מתפריט השיתוף של Safari באמצעות קיצור.
- [מושגי יסוד](../concepts.md) מפרט על הרשאות, ריצה ברקע ושגיאות.

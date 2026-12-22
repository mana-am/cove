# סיכום הטקסט שבלוח באמצעות המודל המקומי

`ai.local.generate` עונה להנחיה בעזרת המודל של Apple שרץ במכשיר. כך סקריפט יכול לקרוא את מה שהעתקתם, לסכם אותו ולהחזיר את הסיכום ללוח, והכול במכשיר עצמו ובלי חיבור לרשת.

## מה בונים

מעתיקים כתבה או הודעה ארוכה ומריצים את הסקריפט. חלון התראה מציג סיכום בשלושה משפטים. הקשה על ״העתקה״ מחליפה את תוכן הלוח בסיכום.

## מה צריך

- מכשיר שתומך ב-Apple Intelligence, עם iOS או iPadOS בגרסה 26 ואילך. הפעילו את Apple Intelligence ב״הגדרות״.
- Cove פתוחה על המסך כדי לקרוא מהלוח ולהציג התראה.
- אין צורך בחיבור לרשת או במפתח API. כל המידע נשאר במכשיר.

המודל קטן ומתאים לסיכום, לניסוח מחדש ולחילוץ פרטים מתוך הטקסט. הידע שלו על עובדות שאינן בטקסט מוגבל.

## בדיקת זמינות המודל

```python
import cove

print(cove.ai.local.get_status())
```

`available` הוא true כשהמודל זמין לשימוש. אחרת `reason` מציין את הסיבה, `os` (גרסת מערכת ישנה מ-26) או `device`. השדה `detail` מוסיף פרטים, למשל `appleIntelligenceNotEnabled` או `modelNotReady` (ההורדה עדיין נמשכת). השדה `message` מכיל משפט שאפשר להציג.

<a id="in-python"></a>

## הסקריפט ב-Python

שמרו אותו בשם `Scripts/summarize.py`.

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()` ו-`cove.copy()` הן שמות מקוצרים ל-`cove.data.clipboard.read()` ול-`cove.data.clipboard.write()`.
- `ui.alert` מחזירה את האינדקס של הכפתור שנלחץ, כך ש-0 מציין ״העתקה״. אם סוגרים את ההתראה בלי לבחור, היא מחזירה `None`.
- הסקריפט משתמש רק ב-12,000 התווים הראשונים. המודל יכול לקרוא כמות מוגבלת של טקסט בכל פעם, והקריאה נכשלת כשהטקסט ארוך מדי.

<a id="in-node"></a>

## הסקריפט ב-Node

שמרו אותו בשם `Scripts/summarize.mjs`.

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## איך מריצים

העתיקו טקסט, עברו ל-Cove והקישו על ״הפעלה״, או הקלידו במסוף את הפקודה הבאה.

```sh
python3 Scripts/summarize.py
```

המערכת עשויה לבקש אישור ל-Cove להדביק תוכן מיישום אחר. הקישו על ״אפשר הדבקה״.

## תשובות מובנות

`ai.local.generate_object` (ב-Node, ‏`ai.local.generateObject`) מחזירה נתונים במבנה שמוגדר ב-JSON Schema. כך למשל אפשר לחלץ משימות מתוך הודעה ולקבל אותן כרשימה.

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

התשובה תמיד תואמת למבנה הזה. השדה `description` של כל מאפיין מנחה את המודל.

## מה עלול להשתבש

- `capability-unavailable` מציינת שהמודל אינו זמין כאן. `ai.local.getStatus()` מסבירה מדוע.
- `needs-foreground` מתקבלת כי הגישה ללוח והצגת התראות דורשות את Cove על המסך. לכן אי אפשר להריץ את הסקריפט הזה מכפתור בווידג׳ט או מקיצור ברקע. במקום זאת, העבירו את הטקסט כקלט לקיצור ושלחו את הסיכום כעדכון.
- `invalid-input` מציינת שההנחיה והתשובה ארוכות מדי למודל, או שהטקסט בשפה שאינה נתמכת (רשימת השפות הנתמכות נמצאת ב-`status["languages"]`).

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## לאן ממשיכים

- בתיקייה `cove-sdk` בדוגמאות של Cove יש קבצים מוכנים להרצה. `web_summary.mjs` מסכם דף אינטרנט או מסביר מדוע המודל אינו זמין, ו-`clipboard.mjs` מנקה את הטקסט שהועתק.
- תרגמו את הסיכום בלי חיבור לרשת בעזרת [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- להקראת הסיכום בקול, השתמשו ב-`cove.speak(text=summary)`.
- לסיכום דפי אינטרנט, ראו [שמירת דף אינטרנט כ-Markdown](save-web-page.md).

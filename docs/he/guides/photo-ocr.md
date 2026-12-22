# העתקת טקסט מתמונה

`media.photoPicker.pickSingle` מאפשרת לבחור תמונה, ו-`media.scan.text` מזהה את הטקסט שבה במכשיר עצמו. כך סקריפט בן עשר שורות הופך צילום של דף, שלט או קבלה לטקסט שאפשר להעתיק.

## מה בונים

מריצים את הסקריפט ובוחרים תמונה. הטקסט שמופיע בה מודפס ומועתק ללוח.

## מה צריך

- Cove פתוחה על המסך ב-iPhone או ב-iPad, כדי להציג את חלון בחירת התמונות.
- בורר התמונות של המערכת משתף רק את התמונה שבחרתם, כך שאין צורך בהרשאות. הזיהוי מתבצע במכשיר עצמו, בלי חיבור לרשת.

<a id="in-python"></a>

## הסקריפט ב-Python

שמרו אותו בשם `Scripts/photo_text.py`.

```python
import sys

import cove

photo = cove.media.photo_picker.pick_single(type="image")
if photo is None:
    sys.exit("No photo picked.")

result = cove.media.scan.text(path=photo["path"])
if not result["text"]:
    sys.exit("No text found in the photo.")

print(result["text"])
cove.copy(text=result["text"])
cove.ui.toast(text=f"Copied {len(result['lines'])} lines", style="success")
```

- `pick_single` מעתיקה את התמונה אל `~/Cove SDK/Photos` ומחזירה `{path, type, width, height, ...}`. בביטול הבחירה היא מחזירה `None`.
- `scan.text` מחזירה `{text, lines}`. לכל שורה יש `text`, ציון ודאות `confidence` (בין 0 ל-1) ו-`box`, שמציין את מיקומה בתמונה ביחידות יחסיות לפינה השמאלית העליונה.
- תמונות נשמרות לעיתים קרובות בפורמט HEIC. `scan.text` תומכת ב-HEIC, ב-JPEG וב-PNG.

<a id="in-node"></a>

## הסקריפט ב-Node

שמרו אותו בשם `Scripts/photo-text.mjs`.

```js
import { data, media, ui } from 'cove';

const photo = await media.photoPicker.pickSingle({ type: 'image' });
if (!photo) {
  console.error('No photo picked.');
  process.exit(1);
}

const result = await media.scan.text({ path: photo.path });
if (!result.text) {
  console.error('No text found in the photo.');
  process.exit(1);
}

console.log(result.text);
await data.clipboard.write({ text: result.text });
await ui.toast({ text: `Copied ${result.lines.length} lines`, style: 'success' });
```

## איך מריצים

הקישו על ״הפעלה״ בעורך הסקריפט או הקלידו במסוף את הפקודה הבאה.

```sh
python3 Scripts/photo_text.py
```

אפשר גם לעבוד מהמסוף עם תמונה שכבר נמצאת בתיקייה של Cove.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

אפשר לציין נתיב מוחלט או נתיב יחסי לתיקייה של Cove (ב-iPhone שלי › Cove ביישום ״קבצים״).

## איך לשפר את התוצאות

- אם ידועות לכם שפות הטקסט, ציינו אותן לפי סדר העדיפות בעזרת `languages=["en-US", "zh-Hans"]`. כברירת מחדל הן מזוהות אוטומטית.
- `level="fast"` מהיר יותר לטקסט גדול וברור. ברירת המחדל `accurate` מתאימה יותר לאותיות קטנות.
- כדי לשמור רק שורות שזוהו ברמת ודאות מספקת, השתמשו ב-`[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## דרכים נוספות לקבל תמונה

- לבחירת כמה תמונות בבת אחת, `cove.media.photo_picker.pick(limit=0)` מחזירה רשימה (0 מציין שאין מגבלה).
- לצילום תמונה חדשה, `cove.media.camera.take_photo()` מבקשת גישה למצלמה בפעם הראשונה.
- לסריקת מסמך, `cove.media.scan.document()` פותחת את סורק המסמכים של המערכת, מיישרת כל עמוד ומחזירה את נתיבי התמונות לפי סדר העמודים. העבירו כל נתיב ל-`scan.text`.
- לקבלת צילום המסך האחרון, `cove.media.photo_library.get_latest(limit=1)` מחזירה את התמונות וצילומי המסך העדכניים ביותר בלי לפתוח בורר. נדרשת גישה לכל ספריית התמונות, ולכן המערכת מבקשת הרשאה בפעם הראשונה.
- לקריאת קודי QR וברקודים מתמונה השתמשו ב-`cove.media.scan.barcode_in_image(path=...)`.

## מה עלול להשתבש

- `needs-foreground` מתקבלת כי בורר התמונות דורש ש-Cove תהיה פתוחה על המסך. בקיצור שרץ ברקע, העבירו קובץ וקראו רק ל-`scan.text`, שאינה זקוקה לחלון.
- `invalid-input` מציינת שהנתיב אינו מצביע על קובץ. השתמשו בנתיב מוחלט או בנתיב יחסי לתיקייה של Cove.
- `permission-denied` מתקבלת רק בשימוש במצלמה, בסורק המסמכים או ב-`photo_library.get_latest`, כשהגישה כבויה. הפעילו אותה דרך הגדרות › יישומים › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## לאן ממשיכים

- גרסה מוכנה להרצה נמצאת בקובץ `photo_text.py` בתיקייה `cove-sdk` בדוגמאות של Cove. באותה תיקייה, `camera_and_photos.py` מצלם תמונה, שומר תמונה ב״תמונות״ ומוצא את צילום המסך האחרון.
- לסיכום או לתרגום הטקסט, ראו [סיכום הטקסט שבלוח](summarize-clipboard.md) ו-[ai.translate.translate](../reference/ai.md#ai.translate.translate).
- לשמירת התוצאה כתזכורת, השתמשו ב-[pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- כל שיטות הסריקה מופיעות ב[תיעוד של media](../reference/media.md#media.scan.text).

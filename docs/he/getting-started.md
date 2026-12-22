# תחילת העבודה

הסקריפט הראשון שלכם ב-Cove SDK לוקח כמה דקות: הוא שולח התראה ואומר שלום בקול רם. אתם צריכים את Cove ושום דבר נוסף: המודול `cove` (החלק של Cove שאליו הסקריפטים שלכם מדברים) מובנה בתוך האפליקציה, כך שאין צורך להתקין כלום.

## Python

צרו קובץ בשם `hello.py` בכל תיקייה שפתוחה אצלכם ב-Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

לחצו על ▶ (הפעלה) בפינה הימנית העליונה של העורך, או הקלידו `python3 hello.py` בטרמינל של Cove. בפעם הראשונה, iOS תשאל אם Cove רשאית לשלוח התראות: הקישו על אפשר. לאחר מכן ההתראה תופיע, והמכשיר שלכם יאמר "Hello from Cove".

ב-Python כל קריאה ממתינה עד לסיומה ומחזירה את התוצאה. שמות משתמשים בקו תחתון, וכל פרמטר (ערך שאתם מעבירים לקריאה) מקבל שם: `title="..."`.

### Cove Python ו-Linux Python

Cove כוללת שתי סביבות Python, והמודול `cove` עובד בשתיהן:

- **Cove Python (`python3`, `pip`, כפתור ה-▶ הפעלה, מחברות וקיצורים)**: Python 3.14 שרץ באופן טבעי בתוך האפליקציה. הוא מופעל בתוך אלפיות שנייה, עובד במצב לא מקוון עם NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` ו-`apple_fm_sdk` שכבר מובנים בו, ומאפשר לכם להתקין חבילות pure-Python באמצעות `pip install`.
- **Linux Python (`python3-linux`, `pip-linux`, או `COVE_PYTHON_DISABLE=1`)**: ה-Linux Python המלא בתוך סביבת הטרמינל של Cove. השתמשו בו כאשר חבילה דורשת הידור C/Rust טבעי או ספריות מערכת של Linux, או כשאתם עובדים עם קבצים מחוץ לתיקיות של Cove.

## JavaScript ו-TypeScript

צרו קובץ בשם `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

לחצו על ▶ (הפעלה), או הקלידו `node hello.mjs` בטרמינל. ב-Node כל קריאה מחזירה Promise: הדרך של JavaScript לומר "התשובה תגיע בעוד רגע". כתבו `await` לפני הקריאה כדי להמתין לה. הפרמטרים הם אובייקט אחד, `{ title: '...' }`. הסיומת `.mjs` מאפשרת להשתמש ב-`await` ברמה העליונה של הקובץ. בקובץ `.js`, השתמשו ב-`const { notify } = require('cove')` בתוך פונקציית `async`. מעדיפים TypeScript? קראו לקובץ `hello.ts`: Cove מריצה אותו כפי שהוא, והעורך מכיר את הטיפוסים של כל מתודה.

## הטרמינל

כל תוכנית בטרמינל של Cove יכולה להשתמש ב-SDK באמצעות `cove call`, כך שזה עובד גם מתוך Bash, PHP, Ruby ותוכניות Linux:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` מקבלת את השם המלא של המתודה ואת הפרמטרים שלה כ-JSON (נתונים הכתובים כטקסט, כמו `{"text":"Hi"}`), ומדפיסה את התוצאה כ-JSON. כשאין תוצאה (`null`, למשל לאחר ביטול), היא לא מדפיסה כלום. `cove methods` מפרטת כל מתודה והאם ניתן להשתמש בה כרגע.

## שאילת שאלה

תיבות דו-שיח עובדות באותה צורה. הסקריפט הזה שואל לשמכם ומברך אתכם:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

כאשר אתם מקישים על ביטול, הקריאה מחזירה `None` ב-Python ו-`null` ב-Node. זו אינה שגיאה.

## כשמשהו משתבש

קריאה שלא מצליחה מעלה שגיאה עם קוד שמסביר מדוע:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

הקודים הנפוצים ביותר: `permission-denied` (סירבתם להרשאה; שנו זאת בהגדרות › יישומים › Cove) ו-`needs-foreground` (המתודה מציגה משהו על המסך, כך ש-Cove חייבת להיות פתוחה). כל קוד, במילים פשוטות ועם מה לעשות: [כשמשהו משתבש](troubleshooting.md).

## דוגמאות מוכנות להרצה

Cove מגיעה עם סקריפטים קצרים לדוגמה עבור כל חלק ב-SDK. בחרו **קובץ › פתיחת דוגמאות** ב-Cove (או גע והחזק את סמל Cove ובחר **דוגמאות וקורסים**), פתחו את התיקייה `cove-sdk`, פתחו קובץ ולחצו על ▶. [דוגמאות](examples.md) מפרט את כולן, כולל מה כל אחת עושה ואיזו הרשאה היא עשויה לבקש.

- `hello_device.py`: הסקריפטים שלמעלה בקובץ אחד: מידע על המכשיר, הקשה שניתן להרגיש, משפט בקול רם.
- `dialogs.py`: שדות טקסט, רשימות, תאריכים, התראות ובאנרים.
- `notifications.py`: התראה עם כפתורים שמריצה את הסקריפט שוב כשמקישים עליה.
- `device_status.sh`: אותו דבר מתוך bash, עם `cove call` ו-`jq`.

כל דוגמה מטפלת בתכונה שאין למכשיר (לסימולטור אין מצלמה) עם הודעה קצרה, כך שתוכלו להריץ את כולן.

## השלבים הבאים

- צרו ווידג'ט למסך הבית: [ווידג'ט מים](guides/water-widget.md).
- קבלו את אירועי היום בכל בוקר: [סדר יום בוקר](guides/morning-agenda.md).
- הריצו סקריפט מתוך קיצורים או Siri: [קיצורים](guides/shortcuts.md).
- דברו עם המודל המקומי של Apple באמצעות חבילת ה-Python של Apple עצמה, אותו קוד כמו ב-Mac: [חבילת ה-Python של Apple (apple_fm_sdk)](apple-foundation-models.md).
- תנו לעוזר AI לכתוב סקריפטים עבורכם: הריצו את **Cove SDK: Add Instructions for AI to This Project** מלוח הפקודות, או ראו [שימוש עם עוזרי AI](ai-assistants.md).
- פתחו את התיעוד הזה מתוך Cove: הריצו את **Cove SDK: Open Documentation** מלוח הפקודות או מתפריט העזרה. הפקודה פותחת אותו באתר בשפה שלכם, או את העותק באנגלית המובנה ב-Cove כשאתם במצב לא מקוון.
- ראו את כל המתודות: [מדריך עזר](reference/index.md).

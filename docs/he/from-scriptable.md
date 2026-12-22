# מעבר מ-Scriptable

כמעט לכל API של Scriptable יש מתודה ב-Cove SDK שעושה את אותו הדבר, כך שרוב הסקריפטים עוברים פשוט על ידי שינוי שמות הקריאות; תוכלו להמשיך עם JavaScript (Cove Node) או לעבור ל-Python, ובנוסף תקבלו טרמינל מלא, npm ו-pip.

## ההבדלים העיקריים

- **שתי שפות.** קריאות ב-Python מחכות לתשובה: `events = cove.pim.calendar.get_events()`. קריאות ב-Node מחזירות Promises, כמו ב-Scriptable: `await pim.calendar.getEvents()`.
- **פונקציות פשוטות, לא אובייקטים.** במקום `let a = new Alert(); a.title = ...; await a.presentAlert()`, קוראים למתודה אחת עם כל הערכים שלה: `cove.ui.alert(title=..., actions=[...])`.
- **ביטול אינו שגיאה.** חלונית או בורר שנסגרו מחזירים `None` (ב-Python) או `null` (ב-Node). ההתראות של Scriptable מחזירות ‎-1.
- **ווידג'טים הם פריסות.** Scriptable מריצה את הסקריפט שלכם כדי לצייר ווידג'ט. ב-Cove סקריפט שולח פריסה פעם אחת עם `extension.widget.set`, והווידג'ט מציג אותה עד ל-`set` הבא. סקריפט רענון או סקריפט של כפתור שולחים פריסה חדשה. אין `DrawContext`; צרו תמונות עם Pillow או Matplotlib והכניסו אותן לפריסה כקובצי תמונה.
- **קבצים הם קבצים רגילים.** אין `FileManager`: השתמשו ב-`open()`, `pathlib`, `fs`. התיקייה של Cove נמצאת ב-ב-iPhone שלי › Cove באפליקציית קבצים; גם iCloud Drive › Cove עובד.
- **לשגיאות יש קודים.** קריאה שנכשלה מעלה `cove.CoveError` (ב-Node: `CoveError`) עם `code`, כמו `permission-denied` או `needs-foreground`. ראו [מושגים](concepts.md).

## כל ה-APIs

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (כפתורים, גיליון פעולות) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` עם שדות טקסט, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (מצבים `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) לבחירת שורות; [ui.showWebPage](reference/ui.md#ui.showWebPage) לכל דבר עשיר יותר |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (מוצג) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (נטען ברקע, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; בקיצור `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); קבצים: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), בקיצור `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | הערך `recurrence` של `createEvent` ו-`updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), ו-`group` בתוך `getContacts` |
| `ContactsContainer` | לא זמין: אנשי הקשר מגיעים מכל החשבונות |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): צמתים `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; צבעים וגופנים הם ערכים בפריסה |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | קישורי `cove://run?script=...` ו-`cove.context` (ראו [הרצת סקריפטים מקיצורים ומקישורים](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) ו-`cove.context` (ב-Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` או `widget`; `{}` כשהרצתם אותו בעצמכם |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | הסקריפט פשוט מסתיים; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | קבצים רגילים ב-iCloud Drive › Cove, וגם [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

לא נדרש ב-Cove, כי ל-Python ול-Node כבר יש אותם: `Request` (Requests, `fetch`), `FileManager` (קבצים), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` ו-`module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` ו-`Size`: ציירו עם Pillow או Matplotlib ב-Python.

## התראות

Scriptable:

```js
const alert = new Alert();
alert.title = 'Delete the file?';
alert.addDestructiveAction('Delete');
alert.addCancelAction('Cancel');
const index = await alert.presentAlert();
if (index === 0) console.log('deleted');
```

Cove, Python:

```python
import cove

index = cove.ui.alert(title="Delete the file?", actions=[{"title": "Delete", "style": "destructive"}, {"title": "Cancel", "style": "cancel"}])
if index == 0:
    print("deleted")
```

Cove, Node:

```js
import { ui } from 'cove';

const index = await ui.alert({ title: 'Delete the file?', actions: [{ title: 'Delete', style: 'destructive' }, { title: 'Cancel', style: 'cancel' }] });
if (index === 0) console.log('deleted');
```

שדה טקסט: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` מחזיר את הטקסט, או `None` בביטול.

## לוח שנה ותזכורות

Scriptable:

```js
const events = await CalendarEvent.today([]);
for (const e of events) console.log(e.title);
const r = new Reminder();
r.title = 'Buy milk';
r.dueDate = new Date(2026, 11, 16, 18, 0);
r.save();
```

Cove, Python:

```python
import cove

for e in cove.pim.calendar.get_events():
    print(e["startDate"], e["title"])
cove.pim.reminders.create_reminder(title="Buy milk", due_date="2026-12-16T18:00")
```

Cove, Node:

```js
import { pim } from 'cove';

for (const e of await pim.calendar.getEvents()) console.log(e.startDate, e.title);
await pim.reminders.createReminder({ title: 'Buy milk', dueDate: '2026-12-16T18:00' });
```

`getEvents` ללא תאריכים מחזיר את שבעת הימים הקרובים מתחילת היום. תאריכים הם טקסט בפורמט ISO 8601, בשני הכיוונים. עדיין לא ניתן ליצור תזכורות חוזרות; אירועים חוזרים כן (`recurrence`).

## עדכונים והתראות

Scriptable:

```js
const n = new Notification();
n.title = 'Stand up';
n.body = 'Time for a walk';
n.setDailyTrigger(15, 0, true);
await n.schedule();
```

Cove, Python:

```python
import cove

cove.notify(title="Stand up", body="Time for a walk", date="2026-12-16T15:00", repeat="daily")
```

Cove, Node:

```js
import { extension } from 'cove';

await extension.notification.send({ title: 'Stand up', body: 'Time for a walk', date: '2026-12-16T15:00', repeat: 'daily' });
```

`actions` מוסיף עד ארבעה כפתורים; `run` מציין שם של סקריפט שיופעל בעת הקשה על ההתראה, והסקריפט הזה מוצא `{"source": "notification", "notification": {"id", "action"}}` בתוך `cove.context`. `url` פותח קישור במקום זאת.

## ווידג'טים

Scriptable:

```js
const w = new ListWidget();
w.backgroundColor = new Color('#E8F4FF');
const t = w.addText('5 of 8 glasses');
t.font = Font.boldSystemFont(18);
w.addSpacer(4);
const d = w.addDate(new Date(Date.now() + 3600 * 1000));
d.applyTimerStyle();
Script.setWidget(w);
```

Cove, Python:

```python
import cove
from datetime import datetime, timedelta

cove.extension.widget.set(id="water", spec={
    "background": "#E8F4FF",
    "content": {"type": "vstack", "spacing": 4, "children": [
        {"type": "text", "text": "5 of 8 glasses", "size": 18, "weight": "bold"},
        {"type": "date", "date": (datetime.now().astimezone() + timedelta(hours=1)).isoformat(), "style": "timer"},
    ]},
})
```

Cove, Node:

```js
import { extension } from 'cove';

await extension.widget.set({
  id: 'water',
  spec: {
    background: '#E8F4FF',
    content: { type: 'vstack', spacing: 4, children: [
      { type: 'text', text: '5 of 8 glasses', size: 18, weight: 'bold' },
      { type: 'date', date: new Date(Date.now() + 3600 * 1000).toISOString(), style: 'timer' },
    ] },
  },
});
```

לאחר מכן הוסיפו את הווידג'ט "Cove Script" למסך הבית, ערכו אותו ובחרו `water`. היכן ש-Scriptable מעבירה פרמטר לווידג'ט, בחרו מזהה ווידג'ט שונה לכל ווידג'ט. ב-Cove יכולים להיות לווידג'טים גם כפתורים שמריצים סקריפט בלי לפתוח את האפליקציה: ראו [ווידג'ט מים עם כפתור](guides/water-widget.md).

## קיצורים וקישורים

- הפעולה "Run Script" של Scriptable הופכת ל-**Run Python Script**, **Run Python Code** או **Run Shell Command** של Cove (עבור `node`, bash ואחרים).
- `args.shortcutParameter` הופך ל-`cove.shortcuts.get_input()`, ה-Input של **Run Shell Command**; פעולות Python מעבירות Arguments כ-`sys.argv`.
- `Script.setShortcutOutput(value)` הופך ל-`cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` הופך ל-`cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` הופך ל-`cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, שמחזיר `{status, params}`.

פרטים ב[הרצת סקריפטים מקיצורים ומקישורים](guides/shortcuts.md).

## מכשיר

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` כולל גם `isDarkMode`, `isLowPowerMode`, `batteryState`, גודל המסך ואזור הזמן. הגדרות שפה ואזור נמצאות ב-`cove.device.locale.get_all()`. השם של המכשיר עצמו אינו זמין.

## עדיין לא ב-Cove

- בחירת תיקייה עם `DocumentPicker.openFolder`: בחרו קבצים עם `data.fileImport.pick`, או פתחו את התיקייה ב-Cove.
- `ContactsContainer`, תזכורות חוזרות, הסרת תמונות מהספרייה.

## מה Cove מוסיפה

דברים שאין ל-Scriptable: סקריפטי משתמש אוטומטיים של Safari (`*.user.js`) לצד סקריפטים של גיליון השיתוף ([Safari וגיליון השיתוף](guides/safari-and-share.md)), המודל על המכשיר ותרגום אופליין (`ai.*`), פעילויות חיות, פריטי Spotlight, שעונים מעוררים וטיימרים, בריאות, מזג אוויר, מפות והוראות הגעה, Bluetooth, NFC, תנועה ומצפן, סריקת ברקודים ומסמכים, השמעת והקלטת שמע, כפתורי ווידג'ט שמריצים סקריפטים, וטרמינל מלא של Python, Node ו-Linux מסביב להכול. ה[מדריך](reference/index.md) מפרט כל מתודה.

# الانتقال من Scriptable

تحتوي كل واجهة برمجة تطبيقات في Scriptable تقريبًا على دالة في Cove SDK تؤدي الوظيفة نفسها، لذا يمكن نقل معظم النصوص البرمجية بمجرد إعادة تسمية الاستدعاءات؛ يمكنك الاستمرار في استخدام JavaScript (Cove Node) أو التحويل إلى Python، كما تحصل على طرفية كاملة وnpm وpip.

## الاختلافات الرئيسية

- **لغتان.** تنتظر استدعاءات Python إجابتها: `events = cove.pim.calendar.get_events()`. بينما تُرجع استدعاءات Node وعودًا (Promises)، كما في Scriptable: `await pim.calendar.getEvents()`.
- **دوال عادية، وليست كائنات.** بدلًا من `let a = new Alert(); a.title = ...; await a.presentAlert()`، تستدعي دالة واحدة مع جميع قيمها: `cove.ui.alert(title=..., actions=[...])`.
- **الإلغاء ليس خطأً.** يُرجع مربع الحوار أو المنتقي المغلق `None` (في Python) أو `null` (في Node). بينما تُرجع تنبيهات Scriptable القيمة -1.
- **الأدوات (Widgets) عبارة عن تخطيطات.** يُشغّل Scriptable نصك البرمجي لرسم الأداة. أما في Cove، فيُرسل النص البرمجي تخطيطًا مرة واحدة باستخدام `extension.widget.set`، وتعرضه الأداة حتى الاستدعاء التالي لـ `set`. ويُرسل نص التحديث أو نص الزر تخطيطًا جديدًا. لا يوجد `DrawContext`؛ أنشئ الصور باستخدام Pillow أو Matplotlib وضعها في التخطيط كملفات صور.
- **الملفات هي ملفات عادية.** لا يوجد `FileManager`: استخدم `open()` و`pathlib` و`fs`. مجلد Cove هو على الـ iPhone › Cove في تطبيق الملفات؛ ويعمل iCloud Drive › Cove أيضًا.
- **الأخطاء لها رموز.** يرفع الاستدعاء الفاشل `cove.CoveError` (في Node: `CoveError`) مع `code`، مثل `permission-denied` أو `needs-foreground`. راجع [المفاهيم](concepts.md).

## كل واجهات برمجة التطبيقات

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (أزرار، ورقة إجراءات) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` مع حقول نصية، `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (الأوضاع `date`، `time`، `dateAndTime`، `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) لاختيار الصفوف؛ [ui.showWebPage](reference/ui.md#ui.showWebPage) لأي شيء أكثر ثراءً |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (معروض) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (محمّل في الخلفية، `evaluateJavaScript`، `getHTML`) | [web.evaluate](reference/web.md#web.evaluate)، [web.getHTML](reference/web.md#web.getHTML)، [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`، `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`، `write`، `readImage`، `writeImage`؛ وباختصار `cove.paste`، `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`، `set`، `remove`، `has`، `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle)، [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`، `latestScreenshot`، `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen)؛ للملفات: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak)، وباختصار `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents)، `createEvent`، `updateEvent`، `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders)، `createReminder`، `updateReminder`، `deleteReminder`، `getLists` |
| `RecurrenceRule` | قيمة `recurrence` في `createEvent` و`updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts)، `getContact`، `createContact`، `updateContact`، `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups)، و`group` في `getContacts` |
| `ContactsContainer` | غير متوفرة: تأتي جهات الاتصال من جميع الحسابات |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`، `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode)، [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send)، `getPending`، `getDelivered`، `remove`، `removeAll`، `getResponses` |
| `ListWidget`، `WidgetStack`، `WidgetText`، `WidgetImage`، `WidgetDate`، `WidgetSpacer`، `SFSymbol`، `Color`، `Font`، `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): العقد `vstack`، `hstack`، `text`، `image`، `date`، `spacer`، `symbol`؛ الألوان والخطوط قيم داخل التخطيط |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo)، [device.locale.getAll](reference/device.md#device.locale.getAll)، [device.screen.getBrightness](reference/device.md#device.screen.getBrightness)، `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | روابط `cove://run?script=...` و`cove.context` (راجع [تشغيل النصوص البرمجية من الاختصارات والروابط](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`، [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) و`cove.context` (في Node: `context`) |
| `config` (`runsInWidget`، `runsWithSiri` ...) | `cove.context["source"]`: `link` أو `x-callback-url` أو `notification` أو `widget`؛ `{}` عندما تشغله بنفسك |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`، `Script.name` | ينتهي النص البرمجي ببساطة؛ `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | ملفات عادية في iCloud Drive › Cove، بالإضافة إلى [data.icloud.getFolder](reference/data.md#data.icloud.getFolder)، `download`، `isDownloaded` |

غير مطلوبة في Cove، لأن Python وNode توفرانها: `Request` (Requests، `fetch`)، `FileManager` (الملفات)، `Data`، `UUID`، `DateFormatter`، `RelativeDateTimeFormatter`، `Timer`، `console`، `XMLParser`، `importModule` و`module` (`import`، pip، npm). `DrawContext` و`Image` و`Path` و`Rect` و`Point` و`Size`: ارسم باستخدام Pillow أو Matplotlib في Python.

## التنبيهات

Scriptable:

```js
const alert = new Alert();
alert.title = 'Delete the file?';
alert.addDestructiveAction('Delete');
alert.addCancelAction('Cancel');
const index = await alert.presentAlert();
if (index === 0) console.log('deleted');
```

Cove، Python:

```python
import cove

index = cove.ui.alert(title="Delete the file?", actions=[{"title": "Delete", "style": "destructive"}, {"title": "Cancel", "style": "cancel"}])
if index == 0:
    print("deleted")
```

Cove، Node:

```js
import { ui } from 'cove';

const index = await ui.alert({ title: 'Delete the file?', actions: [{ title: 'Delete', style: 'destructive' }, { title: 'Cancel', style: 'cancel' }] });
if (index === 0) console.log('deleted');
```

حقل نصي: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` يُرجع النص، أو `None` عند الإلغاء.

## التقويم والتذكيرات

Scriptable:

```js
const events = await CalendarEvent.today([]);
for (const e of events) console.log(e.title);
const r = new Reminder();
r.title = 'Buy milk';
r.dueDate = new Date(2026, 11, 16, 18, 0);
r.save();
```

Cove، Python:

```python
import cove

for e in cove.pim.calendar.get_events():
    print(e["startDate"], e["title"])
cove.pim.reminders.create_reminder(title="Buy milk", due_date="2026-12-16T18:00")
```

Cove، Node:

```js
import { pim } from 'cove';

for (const e of await pim.calendar.getEvents()) console.log(e.startDate, e.title);
await pim.reminders.createReminder({ title: 'Buy milk', dueDate: '2026-12-16T18:00' });
```

تُرجع `getEvents` بدون تواريخ الأيام السبعة القادمة بدءًا من بداية اليوم. التواريخ عبارة عن نص ISO 8601 في كلا الاتجاهين. لا يمكن إنشاء تذكيرات متكررة بعد؛ بينما يمكن إنشاء أحداث متكررة (`recurrence`).

## الإشعارات

Scriptable:

```js
const n = new Notification();
n.title = 'Stand up';
n.body = 'Time for a walk';
n.setDailyTrigger(15, 0, true);
await n.schedule();
```

Cove، Python:

```python
import cove

cove.notify(title="Stand up", body="Time for a walk", date="2026-12-16T15:00", repeat="daily")
```

Cove، Node:

```js
import { extension } from 'cove';

await extension.notification.send({ title: 'Stand up', body: 'Time for a walk', date: '2026-12-16T15:00', repeat: 'daily' });
```

تُضيف `actions` ما يصل إلى أربعة أزرار؛ وتُسمي `run` نصًا برمجيًا لتشغيله عند النقر على الإشعار، ويجد ذلك النص البرمجي `{"source": "notification", "notification": {"id", "action"}}` في `cove.context`. وتفتح `url` رابطًا بدلًا من ذلك.

## الأدوات (Widgets)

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

Cove، Python:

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

Cove، Node:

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

بعد ذلك، أضف أداة "Cove Script" إلى الشاشة الرئيسية، وحررها واختر `water`. حيثما يمرر Scriptable معلمة للأداة، اختر معرف أداة مختلفًا لكل أداة. يمكن أن تحتوي الأدوات في Cove أيضًا على أزرار تشغل نصًا برمجيًا دون فتح التطبيق: راجع [أداة ماء مع زر](guides/water-widget.md).

## الاختصارات والروابط

- يصبح إجراء "Run Script" في Scriptable هو **Run Python Script** أو **Run Python Code** أو **Run Shell Command** (لـ `node` وbash وغيرها) في Cove.
- تصبح `args.shortcutParameter` هي `cove.shortcuts.get_input()`، وهو مُدخل **Run Shell Command**؛ وتمرر إجراءات Python الوسائط كـ `sys.argv`.
- تصبح `Script.setShortcutOutput(value)` هي `cove.shortcuts.set_output(value=value)`.
- يصبح `scriptable:///run/Name?x=1` هو `cove://run?script=Scripts/name.py&arg=1`.
- يصبح `CallbackURL` هو `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`، الذي يُرجع `{status, params}`.

التفاصيل في [تشغيل النصوص البرمجية من الاختصارات والروابط](guides/shortcuts.md).

## الجهاز

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

تحتوي `get_info` أيضًا على `isDarkMode` و`isLowPowerMode` و`batteryState` وحجم الشاشة والمنطقة الزمنية. إعدادات اللغة والمنطقة موجودة في `cove.device.locale.get_all()`. اسم الجهاز نفسه غير متوفر.

## غير متوفر في Cove بعد

- اختيار مجلد باستخدام `DocumentPicker.openFolder`: اختر ملفات باستخدام `data.fileImport.pick`، أو افتح المجلد في Cove.
- `ContactsContainer`، التذكيرات المتكررة، إزالة الصور من المكتبة.

## ما يضيفه Cove

أشياء لا يمتلكها Scriptable: نصوص مستخدم Safari التلقائية (`*.user.js`) جنبًا إلى جنب مع نصوص ورقة المشاركة ([Safari وورقة المشاركة](guides/safari-and-share.md))، والنموذج المدمج على الجهاز والترجمة دون اتصال (`ai.*`)، والأنشطة المباشرة، وعناصر Spotlight، والمنبهات والمؤقتات، وتطبيق صحتي، والطقس، والخرائط والاتجاهات، والبلوتوث، وNFC، والحركة والبوصلة، ومسح الباركود والمستندات، وتشغيل الصوت وتسجيله، وأزرار الأدوات التي تشغل النصوص البرمجية، وطرفية Python وNode وLinux كاملة تحيط بكل ذلك. يسرد [المرجع](reference/index.md) كل دالة.

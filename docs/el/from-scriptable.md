# Μετάβαση από το Scriptable

Σχεδόν κάθε API του Scriptable έχει μια μέθοδο στο Cove SDK με την ίδια λειτουργία, οπότε τα περισσότερα σενάρια μεταφέρονται απλώς μετονομάζοντας τις κλήσεις. Μπορείτε να κρατήσετε τη JavaScript (Cove Node) ή να περάσετε σε Python, ενώ έχετε επίσης ένα πλήρες τερματικό, npm και pip.

## Οι βασικές διαφορές

- **Δύο γλώσσες.** Οι κλήσεις Python περιμένουν την απάντησή τους: `events = cove.pim.calendar.get_events()`. Οι κλήσεις Node επιστρέφουν Promises, όπως στο Scriptable: `await pim.calendar.getEvents()`.
- **Απλές συναρτήσεις, όχι αντικείμενα.** Αντί για `let a = new Alert(); a.title = ...; await a.presentAlert()`, καλείτε μία μέθοδο με όλες τις τιμές της: `cove.ui.alert(title=..., actions=[...])`.
- **Η ακύρωση δεν είναι σφάλμα.** Ένα παράθυρο διαλόγου ή επιλογέας που κλείνει επιστρέφει `None` (Python) ή `null` (Node). Οι ειδοποιήσεις του Scriptable επιστρέφουν -1.
- **Τα widget είναι διατάξεις.** Το Scriptable εκτελεί το σενάριό σας για να σχεδιάσει ένα widget. Στο Cove, ένα σενάριο στέλνει μια διάταξη μία φορά με το `extension.widget.set` και το widget τη δείχνει μέχρι το επόμενο `set`. Ένα σενάριο ανανέωσης ή ένα σενάριο κουμπιού στέλνει μια νέα. Δεν υπάρχει `DrawContext`· φτιάξτε εικόνες με Pillow ή Matplotlib και βάλτε τες στη διάταξη ως αρχεία εικόνας.
- **Τα αρχεία είναι κανονικά αρχεία.** Δεν υπάρχει `FileManager`: χρησιμοποιήστε `open()`, `pathlib`, `fs`. Ο φάκελος του Cove είναι Στο iPhone μου › Cove στην εφαρμογή Αρχεία· λειτουργεί επίσης το iCloud Drive › Cove.
- **Τα σφάλματα έχουν κωδικούς.** Μια αποτυχημένη κλήση εγείρει `cove.CoveError` (Node: `CoveError`) με `code`, όπως `permission-denied` ή `needs-foreground`. Δείτε τις [Έννοιες](concepts.md).

## Κάθε API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (κουμπιά, φύλλο ενεργειών) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` με πεδία κειμένου, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (λειτουργίες `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) για επιλογή γραμμών· [ui.showWebPage](reference/ui.md#ui.showWebPage) για οτιδήποτε πιο πλούσιο |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (εμφανιζόμενο) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (φορτωμένο εκτός οθόνης, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`· συντόμευση `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen)· αρχεία: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), συντόμευση `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | η τιμή `recurrence` των `createEvent` και `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), και `group` στο `getContacts` |
| `ContactsContainer` | δεν διατίθεται: οι επαφές προέρχονται από όλους τους λογαριασμούς |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): κόμβοι `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`· τα χρώματα και οι γραμματοσειρές είναι τιμές στη διάταξη |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | σύνδεσμοι `cove://run?script=...` και `cove.context` (δείτε [Εκτέλεση σεναρίων από Συντομεύσεις και συνδέσμους](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) και `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` ή `widget`· `{}` όταν το εκτελέσατε εσείς |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | το σενάριο απλώς τερματίζεται· `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | κανονικά αρχεία στο iCloud Drive › Cove, συν [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Δεν χρειάζονται στο Cove, επειδή τα έχουν η Python και το Node: `Request` (Requests, `fetch`), `FileManager` (αρχεία), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` και `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` και `Size`: σχεδιάστε με Pillow ή Matplotlib στην Python.

## Ειδοποιήσεις διαλόγου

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

Ένα πεδίο κειμένου: το `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` επιστρέφει το κείμενο ή `None` στην Ακύρωση.

## Ημερολόγιο και υπομνήσεις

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

Η `getEvents` χωρίς ημερομηνίες επιστρέφει τις επόμενες επτά ημέρες από την αρχή της σημερινής ημέρας. Οι ημερομηνίες είναι κείμενο ISO 8601, και προς τις δύο κατευθύνσεις. Δεν μπορούν να δημιουργηθούν ακόμη επαναλαμβανόμενες υπομνήσεις· τα επαναλαμβανόμενα συμβάντα μπορούν (`recurrence`).

## Γνωστοποιήσεις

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

Το `actions` προσθέτει έως τέσσερα κουμπιά· το `run` ορίζει ένα σενάριο προς εκτέλεση όταν πατηθεί η γνωστοποίηση, και αυτό το σενάριο βρίσκει `{"source": "notification", "notification": {"id", "action"}}` στο `cove.context`. Το `url` ανοίγει έναν σύνδεσμο.

## Widget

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

Στη συνέχεια, προσθέστε το widget "Cove Script" στην οθόνη Αφετηρίας, επεξεργαστείτε το και επιλέξτε `water`. Όπου το Scriptable περνά μια παράμετρο widget, επιλέξτε διαφορετικό αναγνωριστικό widget ανά widget. Τα widget στο Cove μπορούν επίσης να έχουν κουμπιά που εκτελούν ένα σενάριο χωρίς να ανοίξουν την εφαρμογή: δείτε [Ένα widget νερού με κουμπί](guides/water-widget.md).

## Συντομεύσεις και σύνδεσμοι

- Η ενέργεια "Run Script" του Scriptable γίνεται **Run Python Script**, **Run Python Code** ή **Run Shell Command** στο Cove (για `node`, bash και άλλα).
- Το `args.shortcutParameter` γίνεται `cove.shortcuts.get_input()`, η Είσοδος της **Run Shell Command**· οι ενέργειες Python περνούν τα Ορίσματα ως `sys.argv`.
- Το `Script.setShortcutOutput(value)` γίνεται `cove.shortcuts.set_output(value=value)`.
- Το `scriptable:///run/Name?x=1` γίνεται `cove://run?script=Scripts/name.py&arg=1`.
- Το `CallbackURL` γίνεται `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, το οποίο επιστρέφει `{status, params}`.

Λεπτομέρειες στο [Εκτέλεση σεναρίων από Συντομεύσεις και συνδέσμους](guides/shortcuts.md).

## Συσκευή

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

Η `get_info` περιλαμβάνει επίσης `isDarkMode`, `isLowPowerMode`, `batteryState`, το μέγεθος οθόνης και τη ζώνη ώρας. Οι ρυθμίσεις γλώσσας και περιοχής βρίσκονται στο `cove.device.locale.get_all()`. Το όνομα της ίδιας της συσκευής δεν είναι διαθέσιμο.

## Δεν υπάρχει ακόμη στο Cove

- Επιλογή φακέλου με `DocumentPicker.openFolder`: επιλέξτε αρχεία με `data.fileImport.pick` ή ανοίξτε τον φάκελο στο Cove.
- `ContactsContainer`, επαναλαμβανόμενες υπομνήσεις, αφαίρεση φωτογραφιών από τη βιβλιοθήκη.

## Τι προσθέτει το Cove

Πράγματα που δεν έχει το Scriptable: αυτόματα σενάρια χρήστη του Safari (`*.user.js`) μαζί με σενάρια φύλλου κοινής χρήσης ([Safari και το Φύλλο κοινής χρήσης](guides/safari-and-share.md)), το μοντέλο στη συσκευή και μετάφραση εκτός σύνδεσης (`ai.*`), Ζωντανές δραστηριότητες, στοιχεία Spotlight, ξυπνητήρια και χρονοδιακόπτες, Υγεία, καιρός, χάρτες και οδηγίες, Bluetooth, NFC, κίνηση και πυξίδα, σάρωση γραμμωτών κωδίκων και εγγράφων, αναπαραγωγή και εγγραφή ήχου, κουμπιά widget που εκτελούν σενάρια, και ένα πλήρες τερματικό Python, Node και Linux γύρω από όλα αυτά. Η [αναφορά](reference/index.md) παραθέτει κάθε μέθοδο.

# Von Scriptable wechseln

Fast jede Scriptable-API hat eine Cove-SDK-Methode mit derselben Aufgabe. Die meisten Skripte lassen sich daher einfach durch Umbenennen der Aufrufe übertragen; du kannst JavaScript (Cove Node) behalten oder zu Python wechseln, und bekommst zusätzlich ein vollständiges Terminal, npm und pip.

## Die wichtigsten Unterschiede

- **Zwei Sprachen.** Python-Aufrufe warten auf ihre Antwort: `events = cove.pim.calendar.get_events()`. Node-Aufrufe geben wie in Scriptable Promises zurück: `await pim.calendar.getEvents()`.
- **Einfache Funktionen statt Objekten.** Statt `let a = new Alert(); a.title = ...; await a.presentAlert()` rufst du eine einzige Methode mit allen Werten auf: `cove.ui.alert(title=..., actions=[...])`.
- **Abbrechen ist kein Fehler.** Ein geschlossener Dialog oder Picker gibt `None` (Python) oder `null` (Node) zurück. Scriptable-Hinweise geben -1 zurück.
- **Widgets sind Layouts.** Scriptable führt dein Skript aus, um ein Widget zu zeichnen. In Cove sendet ein Skript einmalig ein Layout mit `extension.widget.set`, und das Widget zeigt es bis zum nächsten `set` an. Ein Aktualisierungs- oder Button-Skript sendet ein neues. Es gibt keinen `DrawContext`; erstelle Bilder mit Pillow oder Matplotlib und binde sie als Bilddateien ins Layout ein.
- **Dateien sind normale Dateien.** Kein `FileManager`: Nutze `open()`, `pathlib`, `fs`. Der Ordner von Cove ist „Auf meinem iPhone › Cove“ in der Dateien-App; „iCloud Drive › Cove“ funktioniert ebenfalls.
- **Fehler haben Codes.** Ein fehlgeschlagener Aufruf löst `cove.CoveError` (Node: `CoveError`) mit `code` aus, zum Beispiel `permission-denied` oder `needs-foreground`. Siehe [Konzepte](concepts.md).

## Alle APIs

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (Schaltflächen, Action Sheet) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` mit Textfeldern, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (Modi `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) zum Auswählen von Zeilen; [ui.showWebPage](reference/ui.md#ui.showWebPage) für alles Umfangreichere |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (angezeigt) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (unsichtbar geladen, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; kurz `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); Dateien: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), kurz `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | der `recurrence`-Wert von `createEvent` und `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups) und `group` in `getContacts` |
| `ContactsContainer` | nicht verfügbar: Kontakte stammen aus allen Accounts |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): Knoten `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; Farben und Schriften sind Werte im Layout |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...`-Links und `cove.context` (siehe [Skripte aus Kurzbefehlen und Links ausführen](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) und `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` oder `widget`; `{}` wenn du es selbst ausgeführt hast |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | das Skript endet einfach; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | normale Dateien in iCloud Drive › Cove, plus [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

In Cove nicht nötig, da Python und Node sie mitbringen: `Request` (Requests, `fetch`), `FileManager` (Dateien), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` und `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` und `Size`: zeichne mit Pillow oder Matplotlib in Python.

## Hinweise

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

Ein Textfeld: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` gibt den Text zurück, oder `None` bei Abbruch.

## Kalender und Erinnerungen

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

`getEvents` ohne Daten gibt die nächsten sieben Tage ab Beginn des heutigen Tages zurück. Daten sind in beiden Richtungen ISO-8601-Text. Wiederkehrende Erinnerungen können noch nicht erstellt werden; wiederkehrende Ereignisse schon (`recurrence`).

## Mitteilungen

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

`actions` fügt bis zu vier Schaltflächen hinzu; `run` benennt ein Skript, das beim Tippen auf die Mitteilung ausgeführt wird, und dieses Skript findet `{"source": "notification", "notification": {"id", "action"}}` in `cove.context`. `url` öffnet stattdessen einen Link.

## Widgets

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

Füge dann das Widget „Cove Script“ zum Home-Bildschirm hinzu, bearbeite es und wähle `water`. Wo Scriptable einen Widget-Parameter übergibt, wählst du pro Widget eine eigene Widget-ID. Widgets in Cove können außerdem Schaltflächen enthalten, die ein Skript ausführen, ohne die App zu öffnen: siehe [Ein Wasser-Widget mit Schaltfläche](guides/water-widget.md).

## Kurzbefehle und Links

- Die Scriptable-Aktion „Skript ausführen“ wird in Cove zu **Run Python Script**, **Run Python Code** oder **Run Shell Command** (für `node`, bash und andere).
- `args.shortcutParameter` wird zu `cove.shortcuts.get_input()`, der Eingabe von **Run Shell Command**; Python-Aktionen übergeben Argumente als `sys.argv`.
- `Script.setShortcutOutput(value)` wird zu `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` wird zu `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` wird zu `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, was `{status, params}` zurückgibt.

Details findest du unter [Skripte aus Kurzbefehlen und Links ausführen](guides/shortcuts.md).

## Gerät

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` liefert außerdem `isDarkMode`, `isLowPowerMode`, `batteryState`, die Bildschirmgröße und die Zeitzone. Sprach- und Regionseinstellungen stehen in `cove.device.locale.get_all()`. Der eigene Name des Geräts ist nicht verfügbar.

## Noch nicht in Cove

- Ordnerauswahl mit `DocumentPicker.openFolder`: wähle Dateien mit `data.fileImport.pick` aus oder öffne den Ordner in Cove.
- `ContactsContainer`, wiederkehrende Erinnerungen, Entfernen von Fotos aus der Mediathek.

## Was Cove zusätzlich bietet

Dinge, die Scriptable nicht hat: automatische Safari-Benutzerskripte (`*.user.js`) neben Share-Sheet-Skripten ([Safari und das Share Sheet](guides/safari-and-share.md)), das lokale Modell auf dem Gerät und Offline-Übersetzung (`ai.*`), Live-Aktivitäten, Spotlight-Einträge, Wecker und Timer, Health, Wetter, Karten und Routen, Bluetooth, NFC, Bewegung und Kompass, Barcode- und Dokumentenscannen, Audiowiedergabe und -aufnahme, Widget-Schaltflächen, die Skripte ausführen, und ein vollständiges Python-, Node- und Linux-Terminal rundherum. Die [Referenz](reference/index.md) listet jede Methode auf.

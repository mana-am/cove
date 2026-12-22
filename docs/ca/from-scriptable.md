# Venir de Scriptable

Gairebé totes les API de Scriptable tenen un mètode de Cove SDK que fa la mateixa feina, així que la majoria d'scripts es poden migrar només reanomenant les crides; pots mantenir JavaScript (Cove Node) o passar-te a Python, i a més tens un terminal complet, npm i pip.

## Les diferències principals

- **Dos llenguatges.** Les crides en Python esperen la resposta: `events = cove.pim.calendar.get_events()`. Les crides en Node retornen Promises, com a Scriptable: `await pim.calendar.getEvents()`.
- **Funcions simples, no objectes.** En lloc de `let a = new Alert(); a.title = ...; await a.presentAlert()`, crides un sol mètode amb tots els valors: `cove.ui.alert(title=..., actions=[...])`.
- **Cancel·lar no és un error.** Un diàleg o selector tancat retorna `None` (Python) o `null` (Node). Les alertes de Scriptable retornen -1.
- **Els ginys són dissenys.** Scriptable executa l'script per dibuixar un giny. A Cove, un script envia un disseny una vegada amb `extension.widget.set`, i el giny el mostra fins al següent `set`. Un script d'actualització o d'un botó n'envia un de nou. No hi ha `DrawContext`; crea imatges amb Pillow o Matplotlib i posa-les al disseny com a fitxers d'imatge.
- **Els fitxers són fitxers normals.** Sense `FileManager`: fes servir `open()`, `pathlib`, `fs`. La carpeta de Cove és Al meu iPhone › Cove a l'app Arxius; iCloud Drive › Cove també funciona.
- **Els errors tenen codis.** Una crida fallida llança `cove.CoveError` (Node: `CoveError`) amb `code`, com ara `permission-denied` o `needs-foreground`. Consulta [Conceptes](concepts.md).

## Totes les API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (botons, full d'accions) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` amb camps de text, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (modes `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) per triar files; [ui.showWebPage](reference/ui.md#ui.showWebPage) per a qualsevol cosa més rica |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (visible) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (carregada en segon pla, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; forma curta `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); fitxers: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), forma curta `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | el valor `recurrence` de `createEvent` i `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), i `group` a `getContacts` |
| `ContactsContainer` | no disponible: els contactes provenen de tots els comptes |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): nodes `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; els colors i els tipus de lletra són valors dins del disseny |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | enllaços `cove://run?script=...` i `cove.context` (consulta [Executar scripts des de Dreceres i enllaços](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) i `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` o `widget`; `{}` quan l'executes tu mateix |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | l'script simplement acaba; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | fitxers normals a iCloud Drive › Cove, més [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

No calen a Cove, perquè Python i Node ja els tenen: `Request` (Requests, `fetch`), `FileManager` (fitxers), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` i `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` i `Size`: dibuixa amb Pillow o Matplotlib en Python.

## Alertes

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

Un camp de text: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` retorna el text, o `None` en prémer Cancel·la.

## Calendari i recordatoris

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

`getEvents` sense dates retorna els propers set dies des de l'inici d'avui. Les dates són text ISO 8601, en tots dos sentits. Encara no es poden crear recordatoris repetitius; els esdeveniments repetitius sí (`recurrence`).

## Notificacions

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

`actions` afegeix fins a quatre botons; `run` indica el nom d'un script per executar en tocar la notificació, i aquest script troba `{"source": "notification", "notification": {"id", "action"}}` a `cove.context`. `url` obre un enllaç en lloc d'això.

## Ginys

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

Després afegeix el giny "Cove Script" a la pantalla d'inici, edita'l i tria `water`. On Scriptable passa un paràmetre de giny, tria un identificador de giny diferent per a cada giny. Els ginys de Cove també poden tenir botons que executen un script sense obrir l'app: consulta [Un giny d'aigua amb un botó](guides/water-widget.md).

## Dreceres i enllaços

- L'acció "Run Script" de Scriptable passa a ser **Run Python Script**, **Run Python Code** o **Run Shell Command** a Cove (per a `node`, bash i altres).
- `args.shortcutParameter` passa a ser `cove.shortcuts.get_input()`, l'entrada de **Run Shell Command**; les accions de Python passen els arguments com a `sys.argv`.
- `Script.setShortcutOutput(value)` passa a ser `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` passa a ser `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` passa a ser `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, que retorna `{status, params}`.

Més detalls a [Executar scripts des de Dreceres i enllaços](guides/shortcuts.md).

## Dispositiu

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` també inclou `isDarkMode`, `isLowPowerMode`, `batteryState`, la mida de la pantalla i la zona horària. La configuració d'idioma i regió és a `cove.device.locale.get_all()`. El nom propi del dispositiu no està disponible.

## Encara no és a Cove

- Triar una carpeta amb `DocumentPicker.openFolder`: selecciona fitxers amb `data.fileImport.pick`, o obre la carpeta a Cove.
- `ContactsContainer`, recordatoris repetitius, eliminar fotos de la fototeca.

## Què afegeix Cove

Coses que Scriptable no té: scripts d'usuari automàtics per a Safari (`*.user.js`) juntament amb scripts del full de compartició ([Safari i el full de compartició](guides/safari-and-share.md)), el model integrat al dispositiu i traducció fora de línia (`ai.*`), Activitats en directe, elements d'Spotlight, alarmes i temporitzadors, Salut, temps, mapes i indicacions, Bluetooth, NFC, moviment i brúixola, escaneig de codis de barres i documents, reproducció i enregistrament d'àudio, botons de giny que executen scripts, i un terminal complet de Python, Node i Linux al voltant de tot plegat. La [referència](reference/index.md) llista tots els mètodes.

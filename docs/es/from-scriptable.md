# Si vienes de Scriptable

Casi todas las API de Scriptable tienen un método en el SDK de Cove que hace lo mismo, así que la mayoría de los scripts se migran cambiando el nombre de las llamadas. Puedes seguir usando JavaScript (Cove Node) o pasarte a Python, y además tienes una terminal completa, npm y pip.

## Las diferencias principales

- **Dos lenguajes.** Las llamadas en Python esperan su respuesta: `events = cove.pim.calendar.get_events()`. Las llamadas en Node devuelven promesas, como en Scriptable: `await pim.calendar.getEvents()`.
- **Funciones simples, no objetos.** En lugar de `let a = new Alert(); a.title = ...; await a.presentAlert()`, llamas a un solo método con todos sus valores: `cove.ui.alert(title=..., actions=[...])`.
- **Cancelar no es un error.** Un diálogo o selector cerrado devuelve `None` (Python) o `null` (Node). Las alertas de Scriptable devuelven -1.
- **Los widgets son diseños.** Scriptable ejecuta tu script para dibujar un widget. En Cove, un script envía un diseño una vez con `extension.widget.set` y el widget lo muestra hasta el siguiente `set`. Un script de actualización o de botón envía uno nuevo. No hay `DrawContext`; crea imágenes con Pillow o Matplotlib e inclúyelas en el diseño como archivos de imagen.
- **Los archivos son archivos normales.** Sin `FileManager`: usa `open()`, `pathlib`, `fs`. La carpeta de Cove está en En mi iPhone › Cove en la app Archivos; iCloud Drive › Cove también funciona.
- **Los errores tienen códigos.** Una llamada fallida lanza `cove.CoveError` (Node: `CoveError`) con `code`, como `permission-denied` o `needs-foreground`. Consulta [Conceptos](concepts.md).

## Todas las API

| Scriptable | SDK de Cove |
| --- | --- |
| `Alert` (botones, hoja de acciones) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` con campos de texto, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (modos `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) para elegir filas; [ui.showWebPage](reference/ui.md#ui.showWebPage) para algo más completo |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (visible) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (cargado en segundo plano, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; abreviados `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); archivos: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), abreviado `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | el valor `recurrence` de `createEvent` y `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), y `group` en `getContacts` |
| `ContactsContainer` | no disponible: los contactos provienen de todas las cuentas |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): nodos `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; los colores y fuentes son valores del diseño |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | enlaces `cove://run?script=...` y `cove.context` (consulta [Ejecutar scripts desde Atajos y enlaces](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) y `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` o `widget`; `{}` cuando lo ejecutas tú mismo |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | el script simplemente termina; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | archivos normales en iCloud Drive › Cove, además de [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

No hacen falta en Cove, porque Python y Node ya los incluyen: `Request` (Requests, `fetch`), `FileManager` (archivos), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` y `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` y `Size`: dibuja con Pillow o Matplotlib en Python.

## Alertas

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

Un campo de texto: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` devuelve el texto, o `None` al cancelar.

## Calendario y recordatorios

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

`getEvents` sin fechas devuelve los próximos siete días desde el inicio de hoy. Las fechas son texto ISO 8601 en ambos sentidos. Todavía no se pueden crear recordatorios recurrentes; los eventos recurrentes sí (`recurrence`).

## Notificaciones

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

`actions` añade hasta cuatro botones; `run` indica el script que se ejecutará al tocar la notificación, y ese script encontrará `{"source": "notification", "notification": {"id", "action"}}` en `cove.context`. `url` abre un enlace en su lugar.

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

Luego añade el widget "Cove Script" a la pantalla de inicio, edítalo y elige `water`. Donde Scriptable pasa un parámetro de widget, elige un id de widget distinto para cada widget. Los widgets en Cove también pueden tener botones que ejecutan un script sin abrir la app: consulta [Un widget de agua con un botón](guides/water-widget.md).

## Atajos y enlaces

- La acción "Run Script" de Scriptable pasa a ser **Run Python Script**, **Run Python Code** o **Run Shell Command** en Cove (para `node`, bash y otros).
- `args.shortcutParameter` pasa a ser `cove.shortcuts.get_input()`, la entrada de **Run Shell Command**; las acciones de Python pasan los argumentos en `sys.argv`.
- `Script.setShortcutOutput(value)` pasa a ser `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` pasa a ser `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` pasa a ser `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, que devuelve `{status, params}`.

Tienes más detalles en [Ejecutar scripts desde Atajos y enlaces](guides/shortcuts.md).

## Dispositivo

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` también incluye `isDarkMode`, `isLowPowerMode`, `batteryState`, el tamaño de pantalla y la zona horaria. Los ajustes de idioma y región están en `cove.device.locale.get_all()`. El nombre propio del dispositivo no está disponible.

## Aún no disponible en Cove

- Elegir una carpeta con `DocumentPicker.openFolder`: selecciona archivos con `data.fileImport.pick`, o abre la carpeta en Cove.
- `ContactsContainer`, recordatorios recurrentes y eliminar fotos de la fototeca.

## Lo que añade Cove

Cosas que Scriptable no tiene: scripts de usuario automáticos en Safari (`*.user.js`) junto con scripts de la hoja de compartir ([Safari y la hoja de compartir](guides/safari-and-share.md)), el modelo en el dispositivo y traducción sin conexión (`ai.*`), Actividades en directo, elementos de Spotlight, alarmas y temporizadores, Salud, tiempo, mapas e indicaciones, Bluetooth, NFC, movimiento y brújula, escaneo de códigos de barras y documentos, reproducción y grabación de audio, botones en widgets que ejecutan scripts y una terminal completa de Python, Node y Linux alrededor de todo ello. La [referencia](reference/index.md) enumera todos los métodos.

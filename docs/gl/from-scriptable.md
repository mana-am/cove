# Se vés de Scriptable

Case todas as API de Scriptable teñen un método en Cove SDK coa mesma función, así que a maioría dos scripts pódense pasar simplemente cambiando os nomes das chamadas; podes seguir usando JavaScript (Cove Node) ou pasarte a Python, e ademais tes un terminal completo, npm e pip.

## As diferenzas principais

- **Dúas linguaxes.** As chamadas en Python agardan pola resposta: `events = cove.pim.calendar.get_events()`. As chamadas en Node devolven Promises, igual que en Scriptable: `await pim.calendar.getEvents()`.
- **Funcións simples, non obxectos.** En lugar de `let a = new Alert(); a.title = ...; await a.presentAlert()`, chamas a un só método con todos os seus valores: `cove.ui.alert(title=..., actions=[...])`.
- **Cancelar non é un erro.** Un diálogo ou selector pechado devolve `None` (Python) ou `null` (Node). As alertas de Scriptable devolven -1.
- **Os widgets son deseños.** Scriptable executa o teu script para debuxar un widget. En Cove un script envía un deseño unha vez con `extension.widget.set`, e o widget móstrao ata o seguinte `set`. Un script de actualización ou un script de botón envía un novo. Non hai `DrawContext`; crea imaxes con Pillow ou Matplotlib e inclúeas no deseño como ficheiros de imaxe.
- **Os ficheiros son ficheiros normais.** Non hai `FileManager`: usa `open()`, `pathlib`, `fs`. O cartafol de Cove é No meu iPhone › Cove na app Arquivos; iCloud Drive › Cove tamén funciona.
- **Os erros teñen códigos.** Unha chamada fallida lanza `cove.CoveError` (Node: `CoveError`) con `code`, como `permission-denied` ou `needs-foreground`. Consulta [Conceptos](concepts.md).

## Todas as API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (botóns, folla de accións) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` con campos de texto, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (modos `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) para escoller filas; [ui.showWebPage](reference/ui.md#ui.showWebPage) para algo máis completo |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (visible) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (cargado fóra da vista, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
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
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); ficheiros: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), abreviado `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | o valor `recurrence` de `createEvent` e `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), e `group` en `getContacts` |
| `ContactsContainer` | non dispoñible: os contactos veñen de todas as contas |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): nodos `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; as cores e os tipos de letra son valores no deseño |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | ligazóns `cove://run?script=...` e `cove.context` (consulta [Executar scripts desde Atallos e ligazóns](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) e `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` ou `widget`; `{}` cando o executaches ti mesmo |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | o script simplemente remata; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | ficheiros normais en iCloud Drive › Cove, ademais de [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Non fan falta en Cove, porque Python e Node xa os teñen: `Request` (Requests, `fetch`), `FileManager` (ficheiros), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` e `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` e `Size`: debuxa con Pillow ou Matplotlib en Python.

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

Un campo de texto: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` devolve o texto, ou `None` ao cancelar.

## Calendario e recordatorios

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

`getEvents` sen datas devolve os próximos sete días desde o comezo de hoxe. As datas son texto ISO 8601 nos dous sentidos. Aínda non se poden crear recordatorios periódicos; os eventos periódicos si (`recurrence`).

## Notificacións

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

`actions` engade ata catro botóns; `run` indica un script para executar ao tocar a notificación, e ese script atopa `{"source": "notification", "notification": {"id", "action"}}` en `cove.context`. `url` abre unha ligazón no seu lugar.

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

Despois engade o widget «Cove Script» á pantalla de inicio, edítao e escolle `water`. Onde Scriptable pasa un parámetro de widget, escolle un identificador de widget diferente para cada widget. Os widgets en Cove tamén poden ter botóns que executan un script sen abrir a app: consulta [Un widget de auga cun botón](guides/water-widget.md).

## Atallos e ligazóns

- A acción «Run Script» de Scriptable pasa a ser **Run Python Script**, **Run Python Code** ou **Run Shell Command** de Cove (para `node`, bash e outros).
- `args.shortcutParameter` pasa a ser `cove.shortcuts.get_input()`, a entrada de **Run Shell Command**; as accións de Python pasan os argumentos como `sys.argv`.
- `Script.setShortcutOutput(value)` pasa a ser `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` pasa a ser `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` pasa a ser `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, que devolve `{status, params}`.

Máis detalles en [Executar scripts desde Atallos e ligazóns](guides/shortcuts.md).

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

`get_info` tamén inclúe `isDarkMode`, `isLowPowerMode`, `batteryState`, o tamaño da pantalla e o fuso horario. A configuración de idioma e rexión está en `cove.device.locale.get_all()`. O nome propio do dispositivo non está dispoñible.

## Aínda non en Cove

- Escoller un cartafol con `DocumentPicker.openFolder`: escolle ficheiros con `data.fileImport.pick`, ou abre o cartafol en Cove.
- `ContactsContainer`, recordatorios periódicos, eliminar fotos da fototeca.

## O que engade Cove

Cousas que Scriptable non ten: scripts de usuario automáticos de Safari (`*.user.js`) xunto cos scripts da folla de compartir ([Safari e a folla de compartir](guides/safari-and-share.md)), o modelo no dispositivo e tradución sen conexión (`ai.*`), Actividades en directo, elementos de Spotlight, alarmas e temporizadores, Saúde, tempo, mapas e indicacións, Bluetooth, NFC, movemento e compás, escaneo de códigos de barras e documentos, reprodución e gravación de audio, botóns de widget que executan scripts e un terminal completo de Python, Node e Linux arredor de todo isto. A [referencia](reference/index.md) enumera cada método.

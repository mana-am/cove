# Passare da Scriptable

Quasi ogni API di Scriptable ha un metodo Cove SDK con la stessa funzione, quindi la maggior parte degli script si sposta semplicemente rinominando le chiamate; puoi mantenere JavaScript (Cove Node) o passare a Python, e in più hai un terminale completo, npm e pip.

## Le differenze principali

- **Due linguaggi.** Le chiamate Python attendono la risposta: `events = cove.pim.calendar.get_events()`. Le chiamate Node restituiscono Promise, come in Scriptable: `await pim.calendar.getEvents()`.
- **Funzioni semplici, non oggetti.** Invece di `let a = new Alert(); a.title = ...; await a.presentAlert()`, chiami un solo metodo con tutti i suoi valori: `cove.ui.alert(title=..., actions=[...])`.
- **Annullare non è un errore.** Una finestra di dialogo o un selettore chiuso restituisce `None` (Python) o `null` (Node). Gli avvisi di Scriptable restituiscono -1.
- **I widget sono layout.** Scriptable esegue il tuo script per disegnare un widget. In Cove uno script invia un layout una volta sola con `extension.widget.set`, e il widget lo mostra fino al `set` successivo. Uno script di aggiornamento o di un pulsante ne invia uno nuovo. Non c'è `DrawContext`; crea immagini con Pillow o Matplotlib e inseriscile nel layout come file immagine.
- **I file sono file normali.** Niente `FileManager`: usa `open()`, `pathlib`, `fs`. La cartella di Cove è Su iPhone › Cove nell'app File; funziona anche iCloud Drive › Cove.
- **Gli errori hanno dei codici.** Una chiamata non riuscita genera `cove.CoveError` (Node: `CoveError`) con `code`, come `permission-denied` o `needs-foreground`. Vedi [Concetti](concepts.md).

## Ogni API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (pulsanti, foglio azioni) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` con campi di testo, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (modalità `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) per scegliere righe; [ui.showWebPage](reference/ui.md#ui.showWebPage) per qualsiasi cosa più ricca |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (mostrata) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (caricata fuori vista, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; forma breve `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); file: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), forma breve `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | il valore `recurrence` di `createEvent` e `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), e `group` in `getContacts` |
| `ContactsContainer` | non disponibile: i contatti provengono da tutti gli account |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): nodi `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; colori e font sono valori nel layout |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | link `cove://run?script=...` e `cove.context` (vedi [Eseguire script da Comandi Rapidi e link](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) e `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` o `widget`; `{}` quando lo hai eseguito tu |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | lo script termina semplicemente; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | file normali in iCloud Drive › Cove, più [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Non necessari in Cove, perché Python e Node li hanno già: `Request` (Requests, `fetch`), `FileManager` (file), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` e `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` e `Size`: disegna con Pillow o Matplotlib in Python.

## Avvisi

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

Un campo di testo: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` restituisce il testo, oppure `None` su Annulla.

## Calendario e promemoria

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

`getEvents` senza date restituisce i prossimi sette giorni dall'inizio di oggi. Le date sono testo ISO 8601, in entrambi i sensi. I promemoria ricorrenti non possono ancora essere creati; gli eventi ricorrenti sì (`recurrence`).

## Notifiche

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

`actions` aggiunge fino a quattro pulsanti; `run` indica il nome di uno script da eseguire quando si tocca la notifica, e quello script trova `{"source": "notification", "notification": {"id", "action"}}` in `cove.context`. `url` apre invece un link.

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

Poi aggiungi il widget "Cove Script" alla schermata Home, modificalo e scegli `water`. Dove Scriptable passa un parametro del widget, scegli un id widget diverso per ciascun widget. I widget in Cove possono anche avere pulsanti che eseguono uno script senza aprire l'app: vedi [Un widget acqua con un pulsante](guides/water-widget.md).

## Comandi Rapidi e link

- L'azione "Esegui script" di Scriptable diventa **Run Python Script**, **Run Python Code** o **Run Shell Command** di Cove (per `node`, bash e altri).
- `args.shortcutParameter` diventa `cove.shortcuts.get_input()`, l'input di **Run Shell Command**; le azioni Python passano gli argomenti come `sys.argv`.
- `Script.setShortcutOutput(value)` diventa `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` diventa `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` diventa `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, che restituisce `{status, params}`.

Dettagli in [Eseguire script da Comandi Rapidi e link](guides/shortcuts.md).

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

`get_info` contiene anche `isDarkMode`, `isLowPowerMode`, `batteryState`, le dimensioni dello schermo e il fuso orario. Le impostazioni di lingua e regione sono in `cove.device.locale.get_all()`. Il nome proprio del dispositivo non è disponibile.

## Non ancora in Cove

- Scegliere una cartella con `DocumentPicker.openFolder`: seleziona i file con `data.fileImport.pick`, oppure apri la cartella in Cove.
- `ContactsContainer`, promemoria ricorrenti, rimozione di foto dalla libreria.

## Cosa aggiunge Cove

Cose che Scriptable non ha: script utente automatici per Safari (`*.user.js`) insieme agli script del foglio di condivisione ([Safari e il foglio di condivisione](guides/safari-and-share.md)), il modello sul dispositivo e la traduzione offline (`ai.*`), Attività in tempo reale, elementi Spotlight, sveglie e timer, Salute, meteo, mappe e indicazioni, Bluetooth, NFC, movimento e bussola, scansione di codici a barre e documenti, riproduzione e registrazione audio, pulsanti nei widget che eseguono script e un terminale completo Python, Node e Linux attorno a tutto questo. Il [riferimento](reference/index.md) elenca ogni metodo.

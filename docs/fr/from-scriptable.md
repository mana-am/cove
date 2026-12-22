# Passer de Scriptable à Cove

Presque chaque API Scriptable possède une méthode équivalente dans le SDK Cove. La plupart des scripts se migrent donc simplement en renommant les appels ; vous pouvez garder JavaScript (Cove Node) ou passer à Python, tout en profitant d'un terminal complet, de npm et de pip.

## Les principales différences

- **Deux langages.** Les appels Python attendent leur réponse : `events = cove.pim.calendar.get_events()`. Les appels Node retournent des Promises, comme dans Scriptable : `await pim.calendar.getEvents()`.
- **De simples fonctions, pas d'objets.** Au lieu de `let a = new Alert(); a.title = ...; await a.presentAlert()`, vous appelez une seule méthode avec toutes ses valeurs : `cove.ui.alert(title=..., actions=[...])`.
- **Annuler n'est pas une erreur.** Un dialogue ou un sélecteur fermé retourne `None` (Python) ou `null` (Node). Les alertes de Scriptable retournent -1.
- **Les widgets sont des mises en page.** Scriptable exécute votre script pour dessiner un widget. Dans Cove, un script envoie une mise en page une fois avec `extension.widget.set`, et le widget l'affiche jusqu'au prochain `set`. Un script de rafraîchissement ou un bouton envoie une nouvelle mise en page. Il n'y a pas de `DrawContext` ; générez des images avec Pillow ou Matplotlib et intégrez-les dans la mise en page sous forme de fichiers image.
- **Les fichiers sont des fichiers normaux.** Pas de `FileManager` : utilisez `open()`, `pathlib`, `fs`. Le dossier de Cove se trouve dans Sur mon iPhone › Cove dans l'app Fichiers ; iCloud Drive › Cove fonctionne également.
- **Les erreurs ont des codes.** Un appel qui échoue lève `cove.CoveError` (Node : `CoveError`) avec un `code`, tel que `permission-denied` ou `needs-foreground`. Voir [Concepts](concepts.md).

## Chaque API

| Scriptable | SDK Cove |
| --- | --- |
| `Alert` (boutons, feuille d'actions) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` avec champs de texte, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (modes `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) pour choisir des lignes ; [ui.showWebPage](reference/ui.md#ui.showWebPage) pour tout affichage plus riche |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (affichée) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (chargée en arrière-plan, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read) : `read`, `write`, `readImage`, `writeImage` ; raccourcis `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get) : `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen) ; fichiers : [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), raccourci `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | la valeur `recurrence` de `createEvent` et `updateEvent` : `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), et `group` dans `getContacts` |
| `ContactsContainer` | non disponible : les contacts proviennent de tous les comptes |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set) : nœuds `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol` ; les couleurs et polices sont des valeurs dans la mise en page |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | liens `cove://run?script=...` et `cove.context` (voir [Exécuter des scripts depuis Raccourcis et des liens](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) et `cove.context` (Node : `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]` : `link`, `x-callback-url`, `notification` ou `widget` ; `{}` lorsque vous l'avez exécuté vous-même |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | le script se termine simplement ; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | fichiers normaux dans iCloud Drive › Cove, plus [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Inutile dans Cove, car Python et Node les intègrent déjà : `Request` (Requests, `fetch`), `FileManager` (fichiers), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` et `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` et `Size` : dessinez avec Pillow ou Matplotlib en Python.

## Alertes

Scriptable :

```js
const alert = new Alert();
alert.title = 'Delete the file?';
alert.addDestructiveAction('Delete');
alert.addCancelAction('Cancel');
const index = await alert.presentAlert();
if (index === 0) console.log('deleted');
```

Cove, Python :

```python
import cove

index = cove.ui.alert(title="Delete the file?", actions=[{"title": "Delete", "style": "destructive"}, {"title": "Cancel", "style": "cancel"}])
if index == 0:
    print("deleted")
```

Cove, Node :

```js
import { ui } from 'cove';

const index = await ui.alert({ title: 'Delete the file?', actions: [{ title: 'Delete', style: 'destructive' }, { title: 'Cancel', style: 'cancel' }] });
if (index === 0) console.log('deleted');
```

Un champ de texte : `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` retourne le texte, ou `None` en cas d'annulation.

## Calendrier et rappels

Scriptable :

```js
const events = await CalendarEvent.today([]);
for (const e of events) console.log(e.title);
const r = new Reminder();
r.title = 'Buy milk';
r.dueDate = new Date(2026, 11, 16, 18, 0);
r.save();
```

Cove, Python :

```python
import cove

for e in cove.pim.calendar.get_events():
    print(e["startDate"], e["title"])
cove.pim.reminders.create_reminder(title="Buy milk", due_date="2026-12-16T18:00")
```

Cove, Node :

```js
import { pim } from 'cove';

for (const e of await pim.calendar.getEvents()) console.log(e.startDate, e.title);
await pim.reminders.createReminder({ title: 'Buy milk', dueDate: '2026-12-16T18:00' });
```

`getEvents` sans dates retourne les sept prochains jours à partir du début d'aujourd'hui. Les dates sont au format texte ISO 8601, dans les deux sens. Les rappels récurrents ne peuvent pas encore être créés ; les événements récurrents le peuvent (`recurrence`).

## Notifications

Scriptable :

```js
const n = new Notification();
n.title = 'Stand up';
n.body = 'Time for a walk';
n.setDailyTrigger(15, 0, true);
await n.schedule();
```

Cove, Python :

```python
import cove

cove.notify(title="Stand up", body="Time for a walk", date="2026-12-16T15:00", repeat="daily")
```

Cove, Node :

```js
import { extension } from 'cove';

await extension.notification.send({ title: 'Stand up', body: 'Time for a walk', date: '2026-12-16T15:00', repeat: 'daily' });
```

`actions` ajoute jusqu'à quatre boutons ; `run` indique le script à exécuter lorsque la notification est touchée, et ce script retrouve `{"source": "notification", "notification": {"id", "action"}}` dans `cove.context`. `url` ouvre un lien à la place.

## Widgets

Scriptable :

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

Cove, Python :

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

Cove, Node :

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

Ajoutez ensuite le widget « Cove Script » à l'écran d'accueil, modifiez-le et choisissez `water`. Là où Scriptable passe un paramètre de widget, choisissez un identifiant de widget différent par widget. Les widgets dans Cove peuvent également contenir des boutons qui exécutent un script sans ouvrir l'app : voir [Un widget d'hydratation avec un bouton](guides/water-widget.md).

## Raccourcis et liens

- L'action « Exécuter le script » de Scriptable devient **Run Python Script**, **Run Python Code** ou **Run Shell Command** dans Cove (pour `node`, bash et autres).
- `args.shortcutParameter` devient `cove.shortcuts.get_input()`, l'entrée de **Run Shell Command** ; les actions Python passent les arguments dans `sys.argv`.
- `Script.setShortcutOutput(value)` devient `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` devient `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` devient `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, qui retourne `{status, params}`.

Détails dans [Exécuter des scripts depuis Raccourcis et des liens](guides/shortcuts.md).

## Appareil

Scriptable :

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove :

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` contient aussi `isDarkMode`, `isLowPowerMode`, `batteryState`, la taille de l'écran et le fuseau horaire. Les réglages de langue et de région se trouvent dans `cove.device.locale.get_all()`. Le nom de l'appareil lui-même n'est pas disponible.

## Pas encore dans Cove

- Choisir un dossier avec `DocumentPicker.openFolder` : sélectionnez des fichiers avec `data.fileImport.pick`, ou ouvrez le dossier dans Cove.
- `ContactsContainer`, rappels récurrents, suppression de photos de la photothèque.

## Ce que Cove ajoute

Ce que Scriptable n'a pas : les scripts utilisateur Safari automatiques (`*.user.js`) en plus des scripts de la feuille de partage ([Safari et la feuille de partage](guides/safari-and-share.md)), le modèle sur l'appareil et la traduction hors ligne (`ai.*`), les Activités en direct, les éléments Spotlight, les alarmes et minuteurs, Santé, la météo, les cartes et itinéraires, le Bluetooth, le NFC, les capteurs de mouvement et la boussole, la lecture de codes-barres et la numérisation de documents, la lecture et l'enregistrement audio, les boutons de widgets qui exécutent des scripts, et un terminal complet Python, Node et Linux autour de tout cela. La [référence](reference/index.md) liste chaque méthode.

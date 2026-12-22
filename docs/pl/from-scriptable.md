# Przejście ze Scriptable

Prawie każdy interfejs API w Scriptable ma swój odpowiednik w Cove SDK, więc większość skryptów przeniesiesz po prostu zmieniając nazwy wywołań. Możesz zostać przy JavaScript (Cove Node) albo przejść na Pythona, a dodatkowo masz pełny terminal, npm i pip.

## Główne różnice

- **Dwa języki.** Wywołania w Pythonie czekają na wynik: `events = cove.pim.calendar.get_events()`. Wywołania w Node zwracają Promise, tak jak w Scriptable: `await pim.calendar.getEvents()`.
- **Zwykłe funkcje zamiast obiektów.** Zamiast `let a = new Alert(); a.title = ...; await a.presentAlert()` wywołujesz jedną metodę ze wszystkimi parametrami: `cove.ui.alert(title=..., actions=[...])`.
- **Anulowanie nie jest błędem.** Zamknięte okno dialogowe lub wybór zwraca `None` (Python) albo `null` (Node). Alerty w Scriptable zwracają -1.
- **Widżety to układy.** Scriptable uruchamia Twój skrypt, aby narysować widżet. W Cove skrypt wysyła układ raz za pomocą `extension.widget.set`, a widżet wyświetla go do kolejnego `set`. Skrypt odświeżający lub skrypt przycisku wysyła nowy układ. Nie ma `DrawContext`; obrazy tworzysz za pomocą Pillow lub Matplotlib i umieszczasz w układzie jako pliki graficzne.
- **Pliki to zwykłe pliki.** Bez `FileManager`: używaj `open()`, `pathlib`, `fs`. Folder Cove znajduje się w aplikacji Pliki w lokalizacji Na moim iPhonie › Cove; działa też iCloud Drive › Cove.
- **Błędy mają kody.** Nieudane wywołanie zgłasza `cove.CoveError` (Node: `CoveError`) z polem `code`, takim jak `permission-denied` lub `needs-foreground`. Zobacz [Koncepcje](concepts.md).

## Wszystkie interfejsy API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (przyciski, arkusz akcji) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` z polami tekstowymi, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (tryby `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) do wybierania wierszy; [ui.showWebPage](reference/ui.md#ui.showWebPage) do bardziej rozbudowanych widoków |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (wyświetlany) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (ładowany w tle, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; skróty `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); pliki: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), skrót `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | wartość `recurrence` w `createEvent` i `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups) oraz `group` w `getContacts` |
| `ContactsContainer` | niedostępne: kontakty pochodzą ze wszystkich kont |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): węzły `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; kolory i czcionki to wartości w układzie |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | linki `cove://run?script=...` i `cove.context` (zobacz [Uruchamianie skryptów ze Skrótów i linków](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) oraz `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` lub `widget`; `{}` gdy uruchomisz go samodzielnie |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | skrypt po prostu się kończy; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | zwykłe pliki w iCloud Drive › Cove oraz [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Niepotrzebne w Cove, ponieważ Python i Node mają je wbudowane: `Request` (Requests, `fetch`), `FileManager` (pliki), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` i `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` i `Size`: rysuj za pomocą Pillow lub Matplotlib w Pythonie.

## Alerty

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

Pole tekstowe: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` zwraca tekst albo `None` po wybraniu Anuluj.

## Kalendarz i przypomnienia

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

`getEvents` bez dat zwraca kolejne siedem dni od początku dzisiejszego dnia. Daty są w formacie tekstowym ISO 8601 w obie strony. Powtarzających się przypomnień nie można jeszcze tworzyć; powtarzające się wydarzenia można (`recurrence`).

## Powiadomienia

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

`actions` dodaje do czterech przycisków; `run` wskazuje skrypt uruchamiany po stuknięciu powiadomienia, a skrypt ten znajdzie `{"source": "notification", "notification": {"id", "action"}}` w `cove.context`. `url` zamiast tego otwiera link.

## Widżety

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

Następnie dodaj widżet "Cove Script" do ekranu początkowego, edytuj go i wybierz `water`. Tam, gdzie Scriptable przekazuje parametr widżetu, wybierz inny identyfikator widżetu dla każdego widżetu. Widżety w Cove mogą też mieć przyciski uruchamiające skrypt bez otwierania aplikacji: zobacz [Widżet wody z przyciskiem](guides/water-widget.md).

## Skróty i linki

- Akcja "Run Script" ze Scriptable staje się w Cove akcją **Run Python Script**, **Run Python Code** lub **Run Shell Command** (dla `node`, basha i innych).
- `args.shortcutParameter` staje się `cove.shortcuts.get_input()`, czyli danymi wejściowymi akcji **Run Shell Command**; akcje Pythona przekazują argumenty jako `sys.argv`.
- `Script.setShortcutOutput(value)` staje się `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` staje się `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` staje się `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, które zwraca `{status, params}`.

Szczegóły znajdziesz w [Uruchamianie skryptów ze Skrótów i linków](guides/shortcuts.md).

## Urządzenie

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` zawiera też `isDarkMode`, `isLowPowerMode`, `batteryState`, rozmiar ekranu i strefę czasową. Ustawienia języka i regionu znajdują się w `cove.device.locale.get_all()`. Nazwa własna urządzenia nie jest dostępna.

## Jeszcze nie w Cove

- Wybieranie folderu za pomocą `DocumentPicker.openFolder`: wybierz pliki przez `data.fileImport.pick` albo otwórz folder w Cove.
- `ContactsContainer`, powtarzające się przypomnienia, usuwanie zdjęć z biblioteki.

## Co dodaje Cove

Funkcje, których nie ma w Scriptable: automatyczne skrypty użytkownika w Safari (`*.user.js`) obok skryptów arkusza udostępniania ([Safari i arkusz udostępniania](guides/safari-and-share.md)), model na urządzeniu i tłumaczenie offline (`ai.*`), Wydarzenia na żywo, elementy Spotlight, alarmy i minutniki, Zdrowie, pogoda, mapy i wskazówki dojazdu, Bluetooth, NFC, ruch i kompas, skanowanie kodów kreskowych i dokumentów, odtwarzanie i nagrywanie dźwięku, przyciski widżetów uruchamiające skrypty oraz pełny terminal Pythona, Node i Linux wokół tego wszystkiego. Pełną listę metod znajdziesz w [dokumentacji API](reference/index.md).

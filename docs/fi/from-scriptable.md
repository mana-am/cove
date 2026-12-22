# Siirtyminen Scriptablesta

Lähes jokaisella Scriptable-rajapinnalla on Cove SDK:ssa samaa tehtävää hoitava metodi, joten useimmat skriptit siirtyvät pelkästään kutsuja nimeämällä uudelleen; voit jatkaa JavaScriptillä (Cove Node) tai vaihtaa Pythoniin, ja lisäksi saat täyden päätteen, npm:n ja pipin.

## Tärkeimmät erot

- **Kaksi kieltä.** Python-kutsut odottavat vastausta: `events = cove.pim.calendar.get_events()`. Node-kutsut palauttavat Promise-olioita, kuten Scriptablessa: `await pim.calendar.getEvents()`.
- **Tavallisia funktioita, ei olioita.** Sen sijaan että tekisit `let a = new Alert(); a.title = ...; await a.presentAlert()`, kutsut yhtä metodia ja annat kaikki arvot kerralla: `cove.ui.alert(title=..., actions=[...])`.
- **Peruuttaminen ei ole virhe.** Suljettu valintaikkuna tai valitsin palauttaa arvon `None` (Python) tai `null` (Node). Scriptablen hälytykset palauttavat arvon -1.
- **Widgetit ovat asetteluja.** Scriptable suorittaa skriptisi piirtääkseen widgetin. Covessa skripti lähettää asettelun kerran komennolla `extension.widget.set`, ja widget näyttää sitä seuraavaan `set`-kutsuun asti. Päivitys- tai painikeskripti lähettää uuden asettelun. `DrawContext`-luokkaa ei ole; luo kuvat Pillow'lla tai Matplotlibillä ja lisää ne asetteluun kuvatiedostoina.
- **Tiedostot ovat tavallisia tiedostoja.** Ei `FileManager`-luokkaa: käytä funktioita `open()`, `pathlib`, `fs`. Coven kansio on Tiedostot-apissa Oma iPhone › Cove; myös iCloud Drive › Cove toimii.
- **Virheillä on koodit.** Epäonnistunut kutsu nostaa poikkeuksen `cove.CoveError` (Node: `CoveError`), jolla on `code`, kuten `permission-denied` tai `needs-foreground`. Katso [Käsitteet](concepts.md).

## Jokainen rajapinta

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (painikkeet, toimintolehti) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` tekstikentillä, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (tilat `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) rivien valintaan; [ui.showWebPage](reference/ui.md#ui.showWebPage) kaikkeen monipuolisempaan |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (näytetty) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (ladattu taustalla, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; lyhyesti `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); tiedostot: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), lyhyesti `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `recurrence`-arvo metodeissa `createEvent` ja `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), ja `group` metodissa `getContacts` |
| `ContactsContainer` | ei saatavilla: yhteystiedot tulevat kaikilta tileiltä |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): solmut `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; värit ja fontit ovat asettelun arvoja |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...`-linkit ja `cove.context` (katso [Skriptien suorittaminen Pikakomennoista ja linkeistä](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) ja `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` tai `widget`; `{}` kun suoritit sen itse |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | skripti yksinkertaisesti päättyy; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | tavalliset tiedostot kansiossa iCloud Drive › Cove, sekä [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Ei tarvita Covessa, koska Python ja Node sisältävät ne valmiiksi: `Request` (Requests, `fetch`), `FileManager` (tiedostot), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` ja `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` ja `Size`: piirrä Pythonissa Pillow'lla tai Matplotlibillä.

## Hälytykset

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

Tekstikenttä: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` palauttaa tekstin tai `None`, jos käyttäjä peruu.

## Kalenteri ja muistutukset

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

`getEvents` ilman päivämääriä palauttaa seuraavat seitsemän päivää tämän päivän alusta alkaen. Päivämäärät ovat ISO 8601 -muotoista tekstiä molempiin suuntiin. Toistuvia muistutuksia ei voi vielä luoda; toistuvia tapahtumia voi (`recurrence`).

## Ilmoitukset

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

`actions` lisää enintään neljä painiketta; `run` nimeää skriptin, joka suoritetaan ilmoitusta napautettaessa, ja kyseinen skripti saa tiedot `{"source": "notification", "notification": {"id", "action"}}` muuttujasta `cove.context`. `url` avaa sen sijaan linkin.

## Widgetit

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

Lisää sitten Koti-valikkoon "Cove Script" -widgetti, muokkaa sitä ja valitse `water`. Siinä missä Scriptable välittää widget-parametrin, valitse Covessa eri widget-tunnus jokaiselle widgetille. Coven widgeteissä voi olla myös painikkeita, jotka suorittavat skriptin avaamatta appia: katso [Vesiwidgetti painikkeella](guides/water-widget.md).

## Pikakomennot ja linkit

- Scriptablen "Run Script" -toiminto vastaa Coven toimintoja **Run Python Script**, **Run Python Code** tai **Run Shell Command** (`node`, bash ja muut).
- `args.shortcutParameter` vastaa kutsua `cove.shortcuts.get_input()`, eli **Run Shell Command** -toiminnon syötettä; Python-toiminnot välittävät argumentit muodossa `sys.argv`.
- `Script.setShortcutOutput(value)` vastaa kutsua `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` vastaa muotoa `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` vastaa kutsua `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, joka palauttaa `{status, params}`.

Lisätietoja on oppaassa [Skriptien suorittaminen Pikakomennoista ja linkeistä](guides/shortcuts.md).

## Laite

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` sisältää myös arvot `isDarkMode`, `isLowPowerMode`, `batteryState`, näytön koon ja aikavyöhykkeen. Kieli- ja alueasetukset ovat metodissa `cove.device.locale.get_all()`. Laitteen oma nimi ei ole saatavilla.

## Ei vielä Covessa

- Kansion valinta toiminnolla `DocumentPicker.openFolder`: valitse tiedostot metodilla `data.fileImport.pick` tai avaa kansio Covessa.
- `ContactsContainer`, toistuvat muistutukset, kuvien poistaminen kuvakirjastosta.

## Mitä Cove tuo lisäksi

Asioita, joita Scriptablessa ei ole: automaattiset Safari-käyttäjäskriptit (`*.user.js`) jakolehden skriptien rinnalla ([Safari ja jakolehti](guides/safari-and-share.md)), laitteessa toimiva kielimalli ja offline-käännös (`ai.*`), Live-seuranta, Spotlight-kohteet, herätykset ja ajastimet, Terveys, sää, kartat ja reittiohjeet, Bluetooth, NFC, liike ja kompassi, viivakoodien ja asiakirjojen skannaus, äänen toisto ja tallennus, skriptejä suorittavat widget-painikkeet sekä kaiken tämän ympärillä täysi Python-, Node- ja Linux-pääte. [Käsikirja](reference/index.md) listaa jokaisen metodin.

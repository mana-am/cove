# Migrar do Scriptable

Quase todas as APIs do Scriptable têm um método equivalente no Cove SDK, pelo que a maioria dos scripts pode ser migrada apenas mudando os nomes das chamadas; pode manter JavaScript (Cove Node) ou mudar para Python, e ainda ganha um terminal completo, npm e pip.

## As principais diferenças

- **Duas linguagens.** As chamadas em Python aguardam a resposta: `events = cove.pim.calendar.get_events()`. As chamadas em Node devolvem Promises, tal como no Scriptable: `await pim.calendar.getEvents()`.
- **Funções simples, não objetos.** Em vez de `let a = new Alert(); a.title = ...; await a.presentAlert()`, chama um único método com todos os valores: `cove.ui.alert(title=..., actions=[...])`.
- **Cancelar não é um erro.** Uma caixa de diálogo ou seletor fechado devolve `None` (Python) ou `null` (Node). Os alertas do Scriptable devolvem -1.
- **Os widgets são layouts.** O Scriptable executa o seu script para desenhar um widget. No Cove, um script envia um layout uma vez com `extension.widget.set` e o widget mostra-o até ao `set` seguinte. Um script de atualização ou um script de botão envia um novo. Não existe `DrawContext`; crie imagens com Pillow ou Matplotlib e inclua-as no layout como ficheiros de imagem.
- **Os ficheiros são ficheiros normais.** Sem `FileManager`: use `open()`, `pathlib`, `fs`. A pasta do Cove fica em No meu iPhone › Cove na app Ficheiros; iCloud Drive › Cove também funciona.
- **Os erros têm códigos.** Uma chamada falhada lança `cove.CoveError` (Node: `CoveError`) com `code`, como `permission-denied` ou `needs-foreground`. Consulte [Conceitos](concepts.md).

## Todas as APIs

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (botões, folha de ações) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` com campos de texto, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (modos `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) para escolher linhas; [ui.showWebPage](reference/ui.md#ui.showWebPage) para algo mais rico |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (visível) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (carregada em segundo plano, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; abreviado `cove.paste`, `cove.copy` |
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
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), e `group` em `getContacts` |
| `ContactsContainer` | não disponível: os contactos vêm de todas as contas |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): nós `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; as cores e tipos de letra são valores no layout |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | ligações `cove://run?script=...` e `cove.context` (consulte [Executar scripts a partir de Atalhos e ligações](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) e `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` ou `widget`; `{}` quando o executou manualmente |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | o script simplesmente termina; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | ficheiros normais em iCloud Drive › Cove, mais [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Não é necessário no Cove, porque Python e Node já os têm: `Request` (Requests, `fetch`), `FileManager` (ficheiros), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` e `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` e `Size`: desenhe com Pillow ou Matplotlib em Python.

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

Um campo de texto: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` devolve o texto, ou `None` ao cancelar.

## Calendário e lembretes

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

`getEvents` sem datas devolve os sete dias seguintes a partir do início de hoje. As datas são texto ISO 8601, nos dois sentidos. Ainda não é possível criar lembretes recorrentes; eventos recorrentes sim (`recurrence`).

## Notificações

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

`actions` adiciona até quatro botões; `run` indica o script a executar quando a notificação é tocada, e esse script encontra `{"source": "notification", "notification": {"id", "action"}}` em `cove.context`. `url` abre uma ligação em vez disso.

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

Depois adicione o widget "Cove Script" ao ecrã principal, edite-o e escolha `water`. Onde o Scriptable passa um parâmetro de widget, escolha um id de widget diferente por widget. Os widgets no Cove também podem ter botões que executam um script sem abrir a app: consulte [Um widget de água com botão](guides/water-widget.md).

## Atalhos e ligações

- A ação "Executar Script" do Scriptable passa a ser **Run Python Script**, **Run Python Code** ou **Run Shell Command** do Cove (para `node`, bash e outros).
- `args.shortcutParameter` passa a ser `cove.shortcuts.get_input()`, o Input de **Run Shell Command**; as ações em Python passam os Argumentos como `sys.argv`.
- `Script.setShortcutOutput(value)` passa a ser `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` passa a ser `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` passa a ser `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, que devolve `{status, params}`.

Mais detalhes em [Executar scripts a partir de Atalhos e ligações](guides/shortcuts.md).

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

`get_info` também inclui `isDarkMode`, `isLowPowerMode`, `batteryState`, o tamanho do ecrã e o fuso horário. As definições de idioma e região estão em `cove.device.locale.get_all()`. O nome próprio do dispositivo não está disponível.

## Ainda não está no Cove

- Escolher uma pasta com `DocumentPicker.openFolder`: escolha ficheiros com `data.fileImport.pick`, ou abra a pasta no Cove.
- `ContactsContainer`, lembretes recorrentes, remover fotografias da biblioteca.

## O que o Cove acrescenta

Coisas que o Scriptable não tem: scripts de utilizador automáticos no Safari (`*.user.js`) juntamente com scripts da folha de partilha ([Safari e a Folha de partilha](guides/safari-and-share.md)), o modelo no dispositivo e tradução offline (`ai.*`), Atividades em direto, itens do Spotlight, alarmes e temporizadores, Saúde, meteorologia, mapas e direções, Bluetooth, NFC, movimento e bússola, leitura de códigos de barras e documentos, reprodução e gravação de áudio, botões em widgets que executam scripts e um terminal completo com Python, Node e Linux à volta de tudo isto. A [referência](reference/index.md) lista todos os métodos.

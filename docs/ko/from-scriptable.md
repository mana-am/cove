# Scriptable에서 옮겨오기

거의 모든 Scriptable API에는 동일한 역할을 하는 Cove SDK 메서드가 있으므로, 대부분의 스크립트는 호출 이름만 바꾸어 그대로 옮길 수 있습니다. JavaScript(Cove Node)를 계속 사용하거나 Python으로 전환할 수 있으며, 완전한 터미널과 npm, pip도 함께 제공됩니다.

## 주요 차이점

- **두 가지 언어.** Python 호출은 결과를 기다립니다: `events = cove.pim.calendar.get_events()`. Node 호출은 Scriptable과 마찬가지로 Promise를 반환합니다: `await pim.calendar.getEvents()`.
- **객체가 아닌 일반 함수.** `let a = new Alert(); a.title = ...; await a.presentAlert()` 대신, 모든 값을 담아 하나의 메서드를 호출합니다: `cove.ui.alert(title=..., actions=[...])`.
- **취소는 오류가 아닙니다.** 닫힌 대화 상자나 선택기는 `None`(Python) 또는 `null`(Node)을 반환합니다. Scriptable의 알림은 -1을 반환합니다.
- **위젯은 레이아웃입니다.** Scriptable은 위젯을 그리기 위해 스크립트를 실행합니다. Cove에서는 스크립트가 `extension.widget.set`으로 레이아웃을 한 번 전송하면 다음 `set`이 호출될 때까지 위젯에 표시됩니다. 새로고침 스크립트나 버튼 스크립트가 새 레이아웃을 보냅니다. `DrawContext`는 없으며, Pillow나 Matplotlib로 이미지를 만들어 이미지 파일로 레이아웃에 넣습니다.
- **파일은 일반 파일입니다.** `FileManager` 없이 `open()`, `pathlib`, `fs`를 사용합니다. Cove의 폴더는 파일 앱의 나의 iPhone › Cove이며, iCloud Drive › Cove도 사용할 수 있습니다.
- **오류에는 코드가 있습니다.** 실패한 호출은 `permission-denied` 또는 `needs-foreground` 같은 `code`를 포함한 `cove.CoveError`(Node: `CoveError`)를 발생시킵니다. [개념](concepts.md)을 참고하세요.

## 모든 API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (버튼, 액션 시트) | [ui.alert](reference/ui.md#ui.alert) |
| 텍스트 필드가 있는 `Alert`, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (모드 `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | 행을 선택할 때는 [ui.pickFromList](reference/ui.md#ui.pickFromList), 더 풍부한 화면이 필요할 때는 [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (화면에 표시) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (백그라운드 로드, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; 축약형 `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); 파일: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), 축약형 `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` 및 `updateEvent`의 `recurrence` 값: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups) 및 `getContacts`의 `group` |
| `ContactsContainer` | 지원되지 않음: 연락처는 모든 계정에서 가져옵니다 |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): 노드 `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; 색상과 글꼴은 레이아웃 내의 값입니다 |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` 링크 및 `cove.context` ([단축어 및 링크에서 스크립트 실행](guides/shortcuts.md) 참고) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) 및 `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` 또는 `widget`; 직접 실행한 경우 `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | 스크립트가 끝나면 자동 종료; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove의 일반 파일 및 [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Python과 Node에 이미 내장되어 있어 Cove에 필요하지 않은 항목: `Request`(Requests, `fetch`), `FileManager`(파일), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` 및 `module`(`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point`, `Size`: Python에서 Pillow 또는 Matplotlib로 그리세요.

## 알림 창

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

텍스트 필드: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])`는 입력한 텍스트를 반환하며, 취소 시 `None`을 반환합니다.

## 캘린더 및 미리 알림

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

날짜 없이 `getEvents`를 호출하면 오늘 시작 시점부터 향후 7일간의 일정을 반환합니다. 날짜는 양방향 모두 ISO 8601 텍스트 형식입니다. 반복 미리 알림은 아직 만들 수 없지만, 반복 일정은 만들 수 있습니다(`recurrence`).

## 알림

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

`actions`는 최대 4개의 버튼을 추가합니다. `run`은 알림을 탭했을 때 실행할 스크립트 이름을 지정하며, 해당 스크립트는 `cove.context`에서 `{"source": "notification", "notification": {"id", "action"}}`를 확인할 수 있습니다. `url`은 대신 링크를 엽니다.

## 위젯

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

그런 다음 홈 화면에 "Cove Script" 위젯을 추가하고, 위젯을 편집하여 `water`를 선택하세요. Scriptable에서 위젯 매개변수를 전달하던 곳에서는 위젯마다 다른 위젯 id를 선택하면 됩니다. Cove의 위젯에는 앱을 열지 않고 스크립트를 실행하는 버튼도 넣을 수 있습니다. [버튼이 있는 물 마시기 위젯](guides/water-widget.md)을 참고하세요.

## 단축어 및 링크

- Scriptable의 "Run Script" 동작은 Cove의 **Run Python Script**, **Run Python Code** 또는 **Run Shell Command**(`node`, bash 등)로 바뀝니다.
- `args.shortcutParameter`는 `cove.shortcuts.get_input()`으로 바뀌며, 이는 **Run Shell Command**의 입력(Input)에 해당합니다. Python 동작은 인자(Arguments)를 `sys.argv`로 전달합니다.
- `Script.setShortcutOutput(value)`는 `cove.shortcuts.set_output(value=value)`로 바뀝니다.
- `scriptable:///run/Name?x=1`은 `cove://run?script=Scripts/name.py&arg=1`로 바뀝니다.
- `CallbackURL`은 `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`로 바뀌며 `{status, params}`를 반환합니다.

자세한 내용은 [단축어 및 링크에서 스크립트 실행](guides/shortcuts.md)을 참고하세요.

## 기기

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info`에는 `isDarkMode`, `isLowPowerMode`, `batteryState`, 화면 크기 및 시간대 정보도 포함됩니다. 언어 및 지역 설정은 `cove.device.locale.get_all()`에 있습니다. 기기 자체의 이름은 가져올 수 없습니다.

## 아직 Cove에 없는 기능

- `DocumentPicker.openFolder`로 폴더 선택: `data.fileImport.pick`으로 파일을 선택하거나 Cove에서 폴더를 여세요.
- `ContactsContainer`, 반복 미리 알림, 보관함에서 사진 삭제.

## Cove에 추가된 기능

Scriptable에는 없는 기능들: 공유 시트 스크립트와 함께 사용하는 자동 Safari 사용자 스크립트(`*.user.js`)([Safari와 공유 시트](guides/safari-and-share.md)), 온디바이스 모델 및 오프라인 번역(`ai.*`), 실시간 현황, Spotlight 항목, 알람 및 타이머, 건강, 날씨, 지도 및 경로 안내, Bluetooth, NFC, 동작 및 나침반, 바코드 및 문서 스캔, 오디오 재생 및 녹음, 스크립트를 실행하는 위젯 버튼, 그리고 이 모든 것을 아우르는 완전한 Python, Node 및 Linux 터미널. [레퍼런스](reference/index.md)에서 모든 메서드를 확인할 수 있습니다.

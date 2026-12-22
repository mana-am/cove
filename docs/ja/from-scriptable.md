# Scriptableからの移行

ほとんどのScriptable APIには同じ役割を持つCove SDKメソッドがあるため、多くのスクリプトは呼び出し名を書き換えるだけで移行できます。JavaScript（Cove Node）をそのまま使い続けることも、Pythonに切り替えることもでき、さらにフル機能のターミナル、npm、pipも利用できます。

## 主な違い

- **2つの言語。** Pythonの呼び出しは結果を同期的に待ちます：`events = cove.pim.calendar.get_events()`。Nodeの呼び出しはScriptableと同様にPromiseを返します：`await pim.calendar.getEvents()`。
- **オブジェクトではなくシンプルな関数。** `let a = new Alert(); a.title = ...; await a.presentAlert()` の代わりに、すべての値を渡して1つのメソッドを呼び出します：`cove.ui.alert(title=..., actions=[...])`。
- **キャンセルはエラーではない。** 閉じられたダイアログやピッカーは `None`（Python）または `null`（Node）を返します。Scriptableのアラートは-1を返します。
- **ウィジェットはレイアウト。** Scriptableはスクリプトを実行してウィジェットを描画します。Coveでは、スクリプトが `extension.widget.set` でレイアウトを1度送信すると、次の `set` までウィジェットがそれを表示します。更新スクリプトやボタンスクリプトが新しいレイアウトを送信します。`DrawContext` はなく、PillowやMatplotlibで画像を作成し、画像ファイルとしてレイアウトに配置します。
- **ファイルは通常のファイル。** `FileManager` は不要です：`open()`、`pathlib`、`fs` を使います。Coveのフォルダは「ファイル」Appの「このiPhone内 › Cove」にあり、「iCloud Drive › Cove」も使えます。
- **エラーにはコードがある。** 失敗した呼び出しは `permission-denied` や `needs-foreground` などの `code` を持つ `cove.CoveError`（Node：`CoveError`）を送出します。[コンセプト](concepts.md)を参照してください。

## すべてのAPI

| Scriptable | Cove SDK |
| --- | --- |
| `Alert`（ボタン、アクションシート） | [ui.alert](reference/ui.md#ui.alert) |
| テキストフィールド付き `Alert`、`TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate)（モード：`date`、`time`、`dateAndTime`、`countdown`） |
| `UITable` | 行の選択には [ui.pickFromList](reference/ui.md#ui.pickFromList)、より高度な表示には [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView`（表示あり） | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView`（非表示で読み込み、`evaluateJavaScript`、`getHTML`） | [web.evaluate](reference/web.md#web.evaluate)、[web.getHTML](reference/web.md#web.getHTML)、[web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`、`openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`、`write`、`readImage`、`writeImage`、短縮形 `cove.paste`、`cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`、`set`、`remove`、`has`、`getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle)、[media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`、`latestScreenshot`、`latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen)、ファイル用：[media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak)、短縮形 `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents)、`createEvent`、`updateEvent`、`deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders)、`createReminder`、`updateReminder`、`deleteReminder`、`getLists` |
| `RecurrenceRule` | `createEvent` と `updateEvent` の `recurrence` 値：`{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts)、`getContact`、`createContact`、`updateContact`、`deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups)、および `getContacts` 内の `group` |
| `ContactsContainer` | 非対応：連絡先はすべてのアカウントから取得されます |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`、`geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode)、[pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send)、`getPending`、`getDelivered`、`remove`、`removeAll`、`getResponses` |
| `ListWidget`、`WidgetStack`、`WidgetText`、`WidgetImage`、`WidgetDate`、`WidgetSpacer`、`SFSymbol`、`Color`、`Font`、`LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): ノード `vstack`、`hstack`、`text`、`image`、`date`、`spacer`、`symbol`、色やフォントはレイアウト内の値として指定 |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo)、[device.locale.getAll](reference/device.md#device.locale.getAll)、[device.screen.getBrightness](reference/device.md#device.screen.getBrightness)、`setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` リンクと `cove.context`（[ショートカットやリンクからスクリプトを実行](guides/shortcuts.md)を参照） |
| `args` | `sys.argv` / `process.argv`、[shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput)、`cove.context`（Node：`context`） |
| `config`（`runsInWidget`、`runsWithSiri` など） | `cove.context["source"]`：`link`、`x-callback-url`、`notification`、または `widget`。自分で実行した場合は `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`、`Script.name` | スクリプトはそのまま終了します。`Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove 内の通常のファイル、および [data.icloud.getFolder](reference/data.md#data.icloud.getFolder)、`download`、`isDownloaded` |

PythonやNodeに標準で備わっているためCoveでは不要なもの：`Request`（Requests、`fetch`）、`FileManager`（ファイル）、`Data`、`UUID`、`DateFormatter`、`RelativeDateTimeFormatter`、`Timer`、`console`、`XMLParser`、`importModule`、`module`（`import`、pip、npm）。`DrawContext`、`Image`、`Path`、`Rect`、`Point`、`Size`：PythonでPillowまたはMatplotlibを使って描画します。

## アラート

Scriptable：

```js
const alert = new Alert();
alert.title = 'Delete the file?';
alert.addDestructiveAction('Delete');
alert.addCancelAction('Cancel');
const index = await alert.presentAlert();
if (index === 0) console.log('deleted');
```

Cove（Python）：

```python
import cove

index = cove.ui.alert(title="Delete the file?", actions=[{"title": "Delete", "style": "destructive"}, {"title": "Cancel", "style": "cancel"}])
if index == 0:
    print("deleted")
```

Cove（Node）：

```js
import { ui } from 'cove';

const index = await ui.alert({ title: 'Delete the file?', actions: [{ title: 'Delete', style: 'destructive' }, { title: 'Cancel', style: 'cancel' }] });
if (index === 0) console.log('deleted');
```

テキストフィールド：`cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` は入力されたテキストを返し、キャンセル時は `None` を返します。

## カレンダーとリマインダー

Scriptable：

```js
const events = await CalendarEvent.today([]);
for (const e of events) console.log(e.title);
const r = new Reminder();
r.title = 'Buy milk';
r.dueDate = new Date(2026, 11, 16, 18, 0);
r.save();
```

Cove（Python）：

```python
import cove

for e in cove.pim.calendar.get_events():
    print(e["startDate"], e["title"])
cove.pim.reminders.create_reminder(title="Buy milk", due_date="2026-12-16T18:00")
```

Cove（Node）：

```js
import { pim } from 'cove';

for (const e of await pim.calendar.getEvents()) console.log(e.startDate, e.title);
await pim.reminders.createReminder({ title: 'Buy milk', dueDate: '2026-12-16T18:00' });
```

日付を指定しない `getEvents` は、今日の始まりから7日間の予定を返します。日時は入力・出力ともにISO 8601形式のテキストです。繰り返しのリマインダーはまだ作成できませんが、繰り返しの予定は作成できます（`recurrence`）。

## 通知

Scriptable：

```js
const n = new Notification();
n.title = 'Stand up';
n.body = 'Time for a walk';
n.setDailyTrigger(15, 0, true);
await n.schedule();
```

Cove（Python）：

```python
import cove

cove.notify(title="Stand up", body="Time for a walk", date="2026-12-16T15:00", repeat="daily")
```

Cove（Node）：

```js
import { extension } from 'cove';

await extension.notification.send({ title: 'Stand up', body: 'Time for a walk', date: '2026-12-16T15:00', repeat: 'daily' });
```

`actions` で最大4つのボタンを追加できます。`run` には通知がタップされたときに実行するスクリプト名を指定し、そのスクリプトは `cove.context` 内で `{"source": "notification", "notification": {"id", "action"}}` を受け取ります。代わりに `url` でリンクを開くこともできます。

## ウィジェット

Scriptable：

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

Cove（Python）：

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

Cove（Node）：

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

次にホーム画面に「Cove Script」ウィジェットを追加して編集し、`water` を選択します。Scriptableでウィジェットパラメータを渡していた場合は、ウィジェットごとに異なるウィジェットIDを選択します。Coveのウィジェットには、アプリを開かずにスクリプトを実行するボタンも配置できます。[ボタン付きの水分補給ウィジェット](guides/water-widget.md)を参照してください。

## ショートカットとリンク

- Scriptableの「Run Script」アクションは、Coveの **Run Python Script**、**Run Python Code**、または **Run Shell Command**（`node`、bashなど用）になります。
- `args.shortcutParameter` は `cove.shortcuts.get_input()`、つまり **Run Shell Command** のInputになります。PythonアクションはArgumentsを `sys.argv` として渡します。
- `Script.setShortcutOutput(value)` は `cove.shortcuts.set_output(value=value)` になります。
- `scriptable:///run/Name?x=1` は `cove://run?script=Scripts/name.py&arg=1` になります。
- `CallbackURL` は `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` になり、`{status, params}` を返します。

詳細は[ショートカットやリンクからスクリプトを実行](guides/shortcuts.md)をご覧ください。

## デバイス

Scriptable：

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove：

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` には `isDarkMode`、`isLowPowerMode`、`batteryState`、画面サイズ、タイムゾーンも含まれます。言語と地域の設定は `cove.device.locale.get_all()` にあります。デバイス自身の名前は取得できません。

## Coveにまだない機能

- `DocumentPicker.openFolder` によるフォルダ選択：`data.fileImport.pick` でファイルを選択するか、Cove内でフォルダを開いてください。
- `ContactsContainer`、繰り返しのリマインダー、ライブラリからの写真削除。

## Coveで追加された機能

Scriptableにはない機能：共有シートスクリプトと並ぶSafariの自動ユーザースクリプト（`*.user.js`）（[Safariと共有シート](guides/safari-and-share.md)）、オンデバイスモデルとオフライン翻訳（`ai.*`）、ライブアクティビティ、Spotlight項目、アラームとタイマー、ヘルスケア、天気、マップと経路案内、Bluetooth、NFC、モーションとコンパス、バーコードと書類スキャン、オーディオの再生と録音、スクリプトを実行するウィジェットボタン、そしてこれらすべてを包み込むフル機能のPython、Node、Linuxターミナル。すべてのメソッドは[リファレンス](reference/index.md)に記載されています。

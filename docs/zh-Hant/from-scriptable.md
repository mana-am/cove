# 從 Scriptable 轉移過來

幾乎每個 Scriptable API 在 Cove SDK 中都有對應的方法，因此大多數腳本只需重新命名呼叫即可完成轉移；你可以繼續使用 JavaScript（Cove Node）或改用 Python，同時還享有完整的終端機、npm 與 pip。

## 主要差異

- **兩種語言。** Python 呼叫會等待回傳結果：`events = cove.pim.calendar.get_events()`。Node 呼叫則和 Scriptable 一樣回傳 Promise：`await pim.calendar.getEvents()`。
- **純函式，而非物件。** 不需要 `let a = new Alert(); a.title = ...; await a.presentAlert()`，只需呼叫一個方法並傳入所有值：`cove.ui.alert(title=..., actions=[...])`。
- **取消不是錯誤。** 關閉對話框或選擇器會回傳 `None`（Python）或 `null`（Node）。Scriptable 的提示框則會回傳 -1。
- **小工具採用版面配置。** Scriptable 會執行你的腳本來繪製小工具。在 Cove 中，腳本只需透過 `extension.widget.set` 傳送一次版面配置，小工具就會持續顯示該內容，直到下次呼叫 `set`。重新整理腳本或按鈕腳本會傳送新的配置。這裡沒有 `DrawContext`；請使用 Pillow 或 Matplotlib 製作圖片，並以圖片檔案的形式放入版面配置中。
- **檔案就是一般檔案。** 沒有 `FileManager`：請使用 `open()`、`pathlib`、`fs`。Cove 的資料夾位於「檔案」App 中的「我的 iPhone › Cove」；「iCloud Drive › Cove」也適用。
- **錯誤皆有代碼。** 呼叫失敗時會拋出帶有 `code` 的 `cove.CoveError`（Node：`CoveError`），例如 `permission-denied` 或 `needs-foreground`。請參閱[概念](concepts.md)。

## 每個 API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert`（按鈕、動作表單） | [ui.alert](reference/ui.md#ui.alert) |
| 含文字欄位的 `Alert`、`TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate)（模式 `date`、`time`、`dateAndTime`、`countdown`） |
| `UITable` | 選擇列時使用 [ui.pickFromList](reference/ui.md#ui.pickFromList)；需要更豐富的內容時使用 [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView`（顯示） | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView`（背景載入、`evaluateJavaScript`、`getHTML`） | [web.evaluate](reference/web.md#web.evaluate)、[web.getHTML](reference/web.md#web.getHTML)、[web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`、`openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read)：`read`、`write`、`readImage`、`writeImage`；簡寫 `cove.paste`、`cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get)：`get`、`set`、`remove`、`has`、`getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle)、[media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`、`latestScreenshot`、`latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen)；檔案：[media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak)，簡寫 `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents)、`createEvent`、`updateEvent`、`deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders)、`createReminder`、`updateReminder`、`deleteReminder`、`getLists` |
| `RecurrenceRule` | `createEvent` 與 `updateEvent` 的 `recurrence` 值：`{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts)、`getContact`、`createContact`、`updateContact`、`deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups)，以及 `getContacts` 中的 `group` |
| `ContactsContainer` | 不適用：聯絡人來自所有帳號 |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`、`geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode)、[pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send)、`getPending`、`getDelivered`、`remove`、`removeAll`、`getResponses` |
| `ListWidget`、`WidgetStack`、`WidgetText`、`WidgetImage`、`WidgetDate`、`WidgetSpacer`、`SFSymbol`、`Color`、`Font`、`LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set)：節點 `vstack`、`hstack`、`text`、`image`、`date`、`spacer`、`symbol`；顏色與字體為版面配置中的值 |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo)、[device.locale.getAll](reference/device.md#device.locale.getAll)、[device.screen.getBrightness](reference/device.md#device.screen.getBrightness)、`setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` 連結與 `cove.context`（請參閱[從捷徑與連結執行腳本](guides/shortcuts.md)） |
| `args` | `sys.argv` / `process.argv`、[shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) 與 `cove.context`（Node：`context`） |
| `config`（`runsInWidget`、`runsWithSiri` 等） | `cove.context["source"]`：`link`、`x-callback-url`、`notification` 或 `widget`；手動執行時為 `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`、`Script.name` | 腳本直接結束即可；`Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | 「iCloud Drive › Cove」中的一般檔案，加上 [data.icloud.getFolder](reference/data.md#data.icloud.getFolder)、`download`、`isDownloaded` |

在 Cove 中不需要這些，因為 Python 和 Node 已經內建：`Request`（Requests、`fetch`）、`FileManager`（檔案）、`Data`、`UUID`、`DateFormatter`、`RelativeDateTimeFormatter`、`Timer`、`console`、`XMLParser`、`importModule` 與 `module`（`import`、pip、npm）。`DrawContext`、`Image`、`Path`、`Rect`、`Point` 與 `Size`：請在 Python 中使用 Pillow 或 Matplotlib 繪製。

## 提示框

Scriptable：

```js
const alert = new Alert();
alert.title = 'Delete the file?';
alert.addDestructiveAction('Delete');
alert.addCancelAction('Cancel');
const index = await alert.presentAlert();
if (index === 0) console.log('deleted');
```

Cove，Python：

```python
import cove

index = cove.ui.alert(title="Delete the file?", actions=[{"title": "Delete", "style": "destructive"}, {"title": "Cancel", "style": "cancel"}])
if index == 0:
    print("deleted")
```

Cove，Node：

```js
import { ui } from 'cove';

const index = await ui.alert({ title: 'Delete the file?', actions: [{ title: 'Delete', style: 'destructive' }, { title: 'Cancel', style: 'cancel' }] });
if (index === 0) console.log('deleted');
```

文字欄位：`cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` 會回傳輸入的文字，若點擊取消則回傳 `None`。

## 行事曆與提醒事項

Scriptable：

```js
const events = await CalendarEvent.today([]);
for (const e of events) console.log(e.title);
const r = new Reminder();
r.title = 'Buy milk';
r.dueDate = new Date(2026, 11, 16, 18, 0);
r.save();
```

Cove，Python：

```python
import cove

for e in cove.pim.calendar.get_events():
    print(e["startDate"], e["title"])
cove.pim.reminders.create_reminder(title="Buy milk", due_date="2026-12-16T18:00")
```

Cove，Node：

```js
import { pim } from 'cove';

for (const e of await pim.calendar.getEvents()) console.log(e.startDate, e.title);
await pim.reminders.createReminder({ title: 'Buy milk', dueDate: '2026-12-16T18:00' });
```

不傳入日期呼叫 `getEvents` 時，會回傳從今天開始算起的未來七天行程。輸入與輸出的日期皆為 ISO 8601 文字格式。目前尚未支援建立重複的提醒事項；重複的事件則可以（`recurrence`）。

## 通知

Scriptable：

```js
const n = new Notification();
n.title = 'Stand up';
n.body = 'Time for a walk';
n.setDailyTrigger(15, 0, true);
await n.schedule();
```

Cove，Python：

```python
import cove

cove.notify(title="Stand up", body="Time for a walk", date="2026-12-16T15:00", repeat="daily")
```

Cove，Node：

```js
import { extension } from 'cove';

await extension.notification.send({ title: 'Stand up', body: 'Time for a walk', date: '2026-12-16T15:00', repeat: 'daily' });
```

`actions` 最多可加入四個按鈕；`run` 指定點按通知時要執行的腳本，該腳本會在 `cove.context` 中取得 `{"source": "notification", "notification": {"id", "action"}}`。若使用 `url` 則會改為開啟連結。

## 小工具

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

Cove，Python：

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

Cove，Node：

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

接著將「Cove Script」小工具加入主畫面，編輯並選擇 `water`。在 Scriptable 中需要傳入小工具參數的情況，在 Cove 中只需為每個小工具選擇不同的小工具 ID 即可。Cove 的小工具也可以包含不用開啟 App 就能執行腳本的按鈕：請參閱[含按鈕的飲水小工具](guides/water-widget.md)。

## 捷徑與連結

- Scriptable 的「Run Script」動作在 Cove 中對應為 **Run Python Script**、**Run Python Code** 或 **Run Shell Command**（適用於 `node`、bash 等）。
- `args.shortcutParameter` 對應為 `cove.shortcuts.get_input()`，即 **Run Shell Command** 的輸入；Python 動作則將引數傳入 `sys.argv`。
- `Script.setShortcutOutput(value)` 對應為 `cove.shortcuts.set_output(value=value)`。
- `scriptable:///run/Name?x=1` 對應為 `cove://run?script=Scripts/name.py&arg=1`。
- `CallbackURL` 對應為 `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`，會回傳 `{status, params}`。

詳細資訊請參閱[從捷徑與連結執行腳本](guides/shortcuts.md)。

## 裝置

Scriptable：

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove：

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` 也包含 `isDarkMode`、`isLowPowerMode`、`batteryState`、螢幕尺寸與時區。語言與地區設定位於 `cove.device.locale.get_all()`。目前無法取得裝置本身的名稱。

## Cove 尚未支援的功能

- 使用 `DocumentPicker.openFolder` 選擇資料夾：請改用 `data.fileImport.pick` 選取檔案，或在 Cove 中開啟資料夾。
- `ContactsContainer`、重複的提醒事項、從圖庫移除照片。

## Cove 新增的功能

Scriptable 沒有的功能：與分享表單腳本並行的自動 Safari 使用者腳本（`*.user.js`）（[Safari 與分享表單](guides/safari-and-share.md)）、裝置端模型與離線翻譯（`ai.*`）、即時動態、Spotlight 項目、鬧鐘與計時器、健康、天氣、地圖與導航、藍牙、NFC、動作與指南針、條碼與文件掃描、音訊播放與錄製、可執行腳本的小工具按鈕，以及涵蓋這一切的完整 Python、Node 與 Linux 終端機。[參考手冊](reference/index.md)列出了所有方法。

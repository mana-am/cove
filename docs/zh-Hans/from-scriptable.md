# 从 Scriptable 迁移

几乎每个 Scriptable API 在 Cove SDK 中都有相同功能的方法，因此大多数脚本只需重命名调用即可迁移；你可以继续使用 JavaScript（Cove Node）或切换到 Python，同时还能获得完整的终端、npm 和 pip。

## 主要区别

- **两种语言。** Python 调用会等待返回结果：`events = cove.pim.calendar.get_events()`。Node 调用与 Scriptable 一样返回 Promise：`await pim.calendar.getEvents()`。
- **使用普通函数，而非对象。** 无需像 `let a = new Alert(); a.title = ...; await a.presentAlert()` 这样操作，只需在一次方法调用中传入所有参数：`cove.ui.alert(title=..., actions=[...])`。
- **取消不是错误。** 关闭对话框或选择器会返回 `None`（Python）或 `null`（Node）。Scriptable 的弹窗则返回 -1。
- **小组件即布局。** Scriptable 通过运行脚本来绘制小组件。在 Cove 中，脚本通过 `extension.widget.set` 发送一次布局，小组件便会一直显示该布局，直到下一次调用 `set`。刷新脚本或按钮脚本可以发送新布局。这里没有 `DrawContext`；请使用 Pillow 或 Matplotlib 生成图片，再作为图片文件放入布局中。
- **文件就是普通文件。** 没有 `FileManager`：直接使用 `open()`、`pathlib` 或 `fs`。Cove 的文件夹位于“文件”App 的“我的 iPhone” › Cove；也可以使用 iCloud 云盘 › Cove。
- **错误带有错误码。** 调用失败会抛出带有 `code` 的 `cove.CoveError`（Node 为 `CoveError`），例如 `permission-denied` 或 `needs-foreground`。请参阅[概念](concepts.md)。

## 所有 API 对照

| Scriptable | Cove SDK |
| --- | --- |
| `Alert`（按钮、操作表） | [ui.alert](reference/ui.md#ui.alert) |
| 带文本框的 `Alert`、`TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate)（模式 `date`、`time`、`dateAndTime`、`countdown`） |
| `UITable` | 选择行用 [ui.pickFromList](reference/ui.md#ui.pickFromList)；更丰富的界面用 [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView`（显示） | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView`（后台加载、`evaluateJavaScript`、`getHTML`） | [web.evaluate](reference/web.md#web.evaluate)、[web.getHTML](reference/web.md#web.getHTML)、[web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`、`openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read)：`read`、`write`、`readImage`、`writeImage`；简写 `cove.paste`、`cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get)：`get`、`set`、`remove`、`has`、`getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle)、[media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`、`latestScreenshot`、`latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen)；音频文件用 [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak)，简写 `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents)、`createEvent`、`updateEvent`、`deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders)、`createReminder`、`updateReminder`、`deleteReminder`、`getLists` |
| `RecurrenceRule` | `createEvent` 和 `updateEvent` 中的 `recurrence` 值：`{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts)、`getContact`、`createContact`、`updateContact`、`deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups)，以及 `getContacts` 中的 `group` |
| `ContactsContainer` | 暂不支持：联系人来自所有账户 |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`、`geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode)、[pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send)、`getPending`、`getDelivered`、`remove`、`removeAll`、`getResponses` |
| `ListWidget`、`WidgetStack`、`WidgetText`、`WidgetImage`、`WidgetDate`、`WidgetSpacer`、`SFSymbol`、`Color`、`Font`、`LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set)：节点 `vstack`、`hstack`、`text`、`image`、`date`、`spacer`、`symbol`；颜色和字体直接作为布局中的值 |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo)、[device.locale.getAll](reference/device.md#device.locale.getAll)、[device.screen.getBrightness](reference/device.md#device.screen.getBrightness)、`setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` 链接和 `cove.context`（请参阅[从快捷指令和链接运行脚本](guides/shortcuts.md)） |
| `args` | `sys.argv` / `process.argv`、[shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) 和 `cove.context`（Node：`context`） |
| `config`（`runsInWidget`、`runsWithSiri` 等） | `cove.context["source"]`：`link`、`x-callback-url`、`notification` 或 `widget`；手动运行时为 `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`、`Script.name` | 脚本运行结束即完成；`Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud 云盘 › Cove 中的普通文件，以及 [data.icloud.getFolder](reference/data.md#data.icloud.getFolder)、`download`、`isDownloaded` |

Cove 中无需以下 API，因为 Python 和 Node 已自带：`Request`（Requests、`fetch`）、`FileManager`（文件操作）、`Data`、`UUID`、`DateFormatter`、`RelativeDateTimeFormatter`、`Timer`、`console`、`XMLParser`、`importModule` 和 `module`（`import`、pip、npm）。`DrawContext`、`Image`、`Path`、`Rect`、`Point` 和 `Size`：请在 Python 中使用 Pillow 或 Matplotlib 绘制。

## 弹窗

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

带文本框的弹窗：`cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` 会返回输入的文本，取消则返回 `None`。

## 日历与提醒事项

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

不传入日期调用 `getEvents` 会返回从今天开始算起的未来七天日程。日期的传入和返回均为 ISO 8601 格式文本。暂不支持创建重复提醒事项；重复日程则可以通过 `recurrence` 创建。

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

`actions` 最多可添加四个按钮；`run` 指定轻点通知时要运行的脚本，该脚本会在 `cove.context` 中收到 `{"source": "notification", "notification": {"id", "action"}}`。`url` 则改为打开链接。

## 小组件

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

然后在主屏幕上添加“Cove Script”小组件，编辑它并选择 `water`。在 Scriptable 中需要传递小组件参数的地方，只需为每个小组件选择不同的小组件 ID。Cove 中的小组件还可以包含按钮，无需打开 App 即可运行脚本：请参阅[带按钮的喝水小组件](guides/water-widget.md)。

## 快捷指令与链接

- Scriptable 的“运行脚本”操作对应 Cove 的 **Run Python Script**、**Run Python Code** 或 **Run Shell Command**（用于 `node`、bash 等）。
- `args.shortcutParameter` 对应 `cove.shortcuts.get_input()`，即 **Run Shell Command** 的输入；Python 操作则将参数作为 `sys.argv` 传入。
- `Script.setShortcutOutput(value)` 对应 `cove.shortcuts.set_output(value=value)`。
- `scriptable:///run/Name?x=1` 对应 `cove://run?script=Scripts/name.py&arg=1`。
- `CallbackURL` 对应 `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`，返回 `{status, params}`。

详情请参阅[从快捷指令和链接运行脚本](guides/shortcuts.md)。

## 设备信息

Scriptable：

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove：

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` 还包含 `isDarkMode`、`isLowPowerMode`、`batteryState`、屏幕尺寸和时区。语言和地区设置位于 `cove.device.locale.get_all()` 中。设备名称本身暂不可获取。

## Cove 暂不支持的功能

- 使用 `DocumentPicker.openFolder` 选择文件夹：请改用 `data.fileImport.pick` 选择文件，或在 Cove 中打开该文件夹。
- `ContactsContainer`、重复提醒事项、从照片图库中删除照片。

## Cove 新增的功能

Scriptable 没有的功能：与共享表单脚本配合使用的自动 Safari 用户脚本（`*.user.js`）（[Safari 与共享表单](guides/safari-and-share.md)）、端侧模型与离线翻译（`ai.*`）、实时活动、聚焦项目、闹钟与计时器、健康、天气、地图与路线、蓝牙、NFC、运动与指南针、条码与文档扫描、音频播放与录制、可运行脚本的小组件按钮，以及围绕这一切的完整 Python、Node 和 Linux 终端。[参考文档](reference/index.md)列出了所有方法。

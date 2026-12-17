# 一条晨间通知看完今天的日程

用大约 20 行代码读取“日历”App 中当天的日程，再汇总成一条通知。设置好快捷指令自动化后，每天早上都能运行脚本，无需打开 Cove。

## 脚本能做什么

早上 7:00，你会收到一条标题为“今天有 3 项日程”的通知，每项日程占一行，比如“09:30 站会”和“13:00 和 Sam 吃午饭”。当天没有安排时，通知也会告诉你。

## 开始之前

- 在 iPhone 或 iPad 上安装 Cove，并确认“文件”App 中有 Cove 的文件夹（“我的 iPhone” › “Cove”）。
- 允许访问日历和发送通知。首次运行时会询问这两项权限，所以设置自动化之前，请先在 Cove 中运行一次脚本。
- 准备好“快捷指令”App，用于每天运行脚本。

<a id="in-python"></a>

## Python 脚本

将脚本保存到 Cove 文件夹中的 `Scripts/agenda.py`。

```python
from datetime import date, datetime, timedelta

import cove

today = date.today()
events = cove.pim.calendar.get_events(
    start_date=today.isoformat(),
    end_date=(today + timedelta(days=1)).isoformat(),
)

lines = []
for event in events:
    if event["allDay"]:
        lines.append(f"All day  {event['title']}")
    else:
        start = datetime.fromisoformat(event["startDate"]).astimezone()
        lines.append(f"{start:%H:%M}  {event['title']}")

if lines:
    title = f"{len(lines)} event{'s' if len(lines) > 1 else ''} today"
    body = "\n".join(lines)
else:
    title, body = "Nothing planned today", "Enjoy the free day."

cove.notify(title=title, body=body, id="morning-agenda")
print(title)
print(body)
```

`get_events` 返回两个日期之间的所有日程，并按时间从早到晚排列。重复日程在每个发生的日子里显示一次。返回的日期采用 ISO 8601 文本，可用 `astimezone()` 转换为本地时间。

使用同一个 `id`，今天的通知就会替换昨天的，通知中心只保留最新的一条。

<a id="in-node"></a>

## Node 脚本

将脚本保存为 `Scripts/agenda.mjs`。

```js
import { pim, extension } from 'cove';

const today = new Date();
const day = (d) => d.toISOString().slice(0, 10);
const tomorrow = new Date(today.getTime() + 24 * 60 * 60 * 1000);

const events = await pim.calendar.getEvents({ startDate: day(today), endDate: day(tomorrow) });

const lines = events.map((e) => {
  if (e.allDay) return `All day  ${e.title}`;
  const time = new Date(e.startDate).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  return `${time}  ${e.title}`;
});

const title = lines.length ? `${lines.length} event${lines.length > 1 ? 's' : ''} today` : 'Nothing planned today';
const body = lines.length ? lines.join('\n') : 'Enjoy the free day.';

await extension.notification.send({ title, body, id: 'morning-agenda' });
console.log(title);
console.log(body);
```

`toISOString()` 返回 UTC 日期。接近午夜时，这个日期可能与当地日期不同。如果需要按当地日期查询，可以用 `getFullYear()`、`getMonth()` 和 `getDate()` 来拼出日期。

## 先在 Cove 中运行一次

打开文件并点按“运行”，或在终端输入以下命令。

```sh
python3 Scripts/agenda.py
```

Cove 会先请求访问日历，再请求发送通知，两次都点按“允许”。即使 Cove 仍在屏幕上，通知也会立即出现。

也可以在终端分别试一下查询日程和发送通知。

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

终端程序首次读取日历时，Cove 会单独询问一次是否允许终端程序访问日历。

## 每天早上自动运行

1. 打开“快捷指令”App，点按“自动化”。
2. 点按加号，选择“特定时间”，设为 7:00 和“每天”，再选“立即运行”。
3. 添加 Cove 的 **Run Python Script** 操作，将 Script 设为 `Scripts/agenda.py`。
4. 如果使用 Node 版本，改为添加 **Run Shell Command**，输入命令 `node Scripts/agenda.mjs`。

这个操作会在后台运行脚本，并返回脚本输出的内容。日历和通知调用无需显示窗口，可以在这里使用。对话框必须在前台显示，详情见[基本概念](../concepts.md)。

## 常见问题

- `permission-denied` 表示日历访问权限或通知已关闭，可以在“设置” › “App” › “Cove”中开启。
- `needs-foreground` 表示还没处理过授权提示。请先在 Cove 中运行一次脚本。
- 如果没收到通知，请检查专注模式和“设置” › “通知” › “Cove”。

也可以在脚本中自行处理错误。

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## 接下来做什么

- Cove 示例的 `cove-sdk` 文件夹中有可以直接运行的 `calendar_today.mjs`（查看当天日程）和 `notifications.py`（发送带按钮的通知以运行脚本）。
- 用 [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) 和 `due_before` 加上今天的提醒事项。
- 用 [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) 加上天气（参阅[位置和天气](location-weather.md)）。
- 也可以直接在 Cove 中用 `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` 定时发送固定内容。上面的自动化则会每天生成新内容。

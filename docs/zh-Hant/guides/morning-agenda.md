# 一則晨間通知看完今日行程

一支約 20 行的指令稿會從「行事曆」App 讀取今天的行程，並合併成一則通知。「捷徑」的自動化會每天早上執行指令稿，無須開啟 Cove。

## 你會做出什麼

早上 7:00 會收到一則通知，例如「今天有 3 個行程」，每個行程各佔一行，例如「09:30 站立會議」、「13:00 和 Sam 吃午餐」。如果當天沒有安排，通知也會告訴你。

## 開始前的準備

- 在 iPhone 或 iPad 上使用 Cove，並確認「檔案」App 裡有 Cove 的檔案夾（「我的 iPhone」›「Cove」）。
- 允許讀取行事曆和顯示通知。首次執行時會詢問這兩項權限，因此設定自動化前，請先在 Cove 裡執行一次指令稿。
- 使用「捷徑」App 設定每天執行。

<a id="in-python"></a>

## Python 指令稿

在 Cove 的檔案夾中將檔案儲存為 `Scripts/agenda.py`。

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

`get_events` 會回傳兩個日期之間的所有行程，並按時間由早到晚排列。重複行程會在每個發生的日期各出現一次。日期以 ISO 8601 文字格式回傳，`astimezone()` 會將它轉為你的當地時間。

固定使用同一個 `id`，新通知就會取代昨天的通知，讓通知中心只保留一則。

<a id="in-node"></a>

## Node 指令稿

將檔案儲存為 `Scripts/agenda.mjs`。

```js
import { pim, extension } from 'cove';

const today = new Date();
const day = (d) => d.toLocaleDateString('en-CA'); // YYYY-MM-DD, local time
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

## 在 Cove 執行一次

開啟檔案並點一下「執行」，或在終端機輸入以下命令。

```sh
python3 Scripts/agenda.py
```

Cove 會先要求存取行事曆，再要求顯示通知的權限。兩次都點一下「允許」。通知會立即顯示，即使 Cove 仍然開著也一樣。

你也可以在終端機分開測試這兩項功能。

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

終端機程式第一次讀取你的行事曆時，Cove 會詢問一次是否允許終端機程式這麼做。

## 設定每天早上執行

1. 開啟「捷徑」App，點一下「自動化」。
2. 點一下加號，選擇「特定時間」，設定為 7:00 和「每天」，然後選擇「立即執行」。
3. 加入 Cove 的 **Run Python Script** 動作，將 Script 設為 `Scripts/agenda.py`。
4. 如果使用 Node 版本，請改加 **Run Shell Command**，命令填入 `node Scripts/agenda.mjs`。

動作會直接執行指令稿並回傳印出的內容，無須開啟 Cove。讀取行事曆和傳送通知無須顯示視窗，因此可以在這裡執行。對話框需要 Cove 顯示在畫面上，詳情請見 [基本概念](../concepts.md)。

## 可能遇到的問題

- `permission-denied`：行事曆存取或通知已關閉。請到「設定」›「App」›「Cove」開啟。
- `needs-foreground`：權限提示尚未有人回覆。請在 Cove 執行一次指令稿。
- 通知未顯示：請檢查「專注模式」以及「設定」›「通知」›「Cove」。

若要在指令稿中自行處理錯誤，可以參考以下寫法。

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## 接著試試

- Cove 範例的 `cove-sdk` 檔案夾有可直接執行的 `calendar_today.mjs`（今日行程）和 `notifications.py`（透過通知按鈕執行指令稿）。
- 用 [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) 和 `due_before` 加入今天的提醒事項。
- 用 [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) 加入天氣資訊（請參閱 [位置與天氣](location-weather.md)）。
- 也可以直接在 Cove 排程通知。`cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` 會每天傳送固定文字，上面的自動化則會每天產生新內容。

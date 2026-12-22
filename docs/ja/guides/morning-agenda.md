# 今日の予定を朝の通知にまとめる

約20行のスクリプトで「カレンダー」アプリから今日の予定を読み取り、1件の通知にまとめます。「ショートカット」のオートメーションを使えば、Cove を開かずに毎朝実行できます。

## 作るもの

7:00に「今日の予定は3件」という通知が届き、「09:30 朝会」「13:00 サムとランチ」のように、予定が1行ずつ表示されます。予定がない日には、そのことを知らせます。

## 用意するもの

- iPhone または iPad の Cove と、「ファイル」アプリ内の Cove フォルダ（このiPhone内 › Cove）。
- カレンダーへのアクセスと通知の許可。どちらも初回に確認されるので、自動化する前に Cove でスクリプトを一度実行します。
- 毎日の実行に使う「ショートカット」アプリ。

<a id="in-python"></a>

## Python のスクリプト

Cove フォルダに `Scripts/agenda.py` として保存します。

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

`get_events` は指定した2つの日付の間にあるすべての予定を、開始が早い順に返します。繰り返しの予定は、予定がある日ごとに1件ずつ返ります。日時は ISO 8601 形式の文字列で返り、`astimezone()` で現地時刻に変換できます。

同じ `id` を指定すると、新しい通知が前日の通知を置き換えるので、通知センターには1件だけ残ります。

<a id="in-node"></a>

## Node のスクリプト

`Scripts/agenda.mjs` として保存します。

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

## Cove で一度実行する

ファイルを開いて「実行」をタップするか、ターミナルで次のように入力します。

```sh
python3 Scripts/agenda.py
```

最初にカレンダーへのアクセス、次に通知の許可を求められます。どちらも「許可」をタップします。Cove を開いている間も、通知はすぐに表示されます。

個々の処理はターミナルからも試せます。

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

ターミナルのプログラムが初めてカレンダーを読み取るときは、そのアクセスを許可するか Cove が一度確認します。

## 毎朝実行する

1. 「ショートカット」アプリを開き、「オートメーション」をタップします。
2. プラスボタンをタップして「時刻」を選び、7:00と「毎日」を設定して「すぐに実行」を選びます。
3. Cove の **Python スクリプトを実行** アクションを追加します。「スクリプト」には `Scripts/agenda.py` を指定します。
4. Node 版では **シェルコマンドを実行** を追加し、コマンドに `node Scripts/agenda.mjs` を指定します。

このアクションは Cove を開かずにスクリプトを実行し、出力を返します。カレンダーと通知の呼び出しにはウインドウが不要です。ダイアログの表示にはウインドウが必要です。詳しくは[基本概念](../concepts.md)を参照してください。

## うまくいかないとき

- `permission-denied`：カレンダーへのアクセスまたは通知がオフになっています。「設定」›「アプリ」›「Cove」でオンにしてください。
- `needs-foreground`：許可の確認にまだ回答していません。Cove でスクリプトを一度実行してください。
- 通知が表示されない場合は、集中モードと「設定」›「通知」›「Cove」を確認してください。

スクリプト内でエラーを処理するには、次のようにします。

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## 次に試すこと

- Cove のサンプルにある `cove-sdk` フォルダには、そのまま実行できる `calendar_today.mjs`（今日の予定）と `notifications.py`（ボタン付きの通知からスクリプトを実行）があります。
- [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) と `due_before` で、今日のリマインダーを追加できます。
- [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) で天気を追加できます。[位置情報と天気](location-weather.md)も参照してください。
- Cove から通知を予約するには、`cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` を使います。この方法では同じ文面が毎日届き、上のオートメーションではその日の予定から文面を作ります。

# 아침 알림 하나로 오늘 일정 확인하기

20줄 정도의 스크립트가 캘린더 앱에서 오늘 일정을 읽어 알림 하나로 보냅니다. 단축어 자동화를 설정하면 Cove를 열지 않고도 매일 아침 실행됩니다.

## 만들 결과

오전 7시에 “오늘 일정 3개”라는 알림이 뜨고, “09:30 스탠드업 회의”, “13:00 샘과 점심”처럼 일정이 한 줄씩 표시됩니다. 예정된 일정이 없는 날에도 알려 줍니다.

## 준비물

- iPhone 또는 iPad의 Cove와 파일 앱의 Cove 폴더(나의 iPhone › Cove).
- 캘린더 접근 권한과 알림 권한. 처음 실행할 때 두 권한을 모두 요청하므로 자동화하기 전에 Cove에서 스크립트를 한 번 실행하세요.
- 매일 실행하는 데 사용할 단축어 앱.

<a id="in-python"></a>

## Python 스크립트

Cove 폴더에 `Scripts/agenda.py`로 저장하세요.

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

`get_events`는 두 날짜 사이의 모든 일정을 이른 순서대로 반환합니다. 반복 일정은 해당 일정이 있는 날마다 한 번씩 표시됩니다. 날짜는 ISO 8601 형식의 문자열로 반환되며, `astimezone()`으로 현지 시간으로 바꿀 수 있습니다.

같은 `id`를 쓰면 새 알림이 어제 알림을 대체하므로 알림 센터에는 하나만 남습니다.

<a id="in-node"></a>

## Node 스크립트

`Scripts/agenda.mjs`로 저장하세요.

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

## Cove에서 한 번 실행하기

파일을 열고 실행을 탭하거나 터미널에서 다음 명령을 입력하세요.

```sh
python3 Scripts/agenda.py
```

Cove가 캘린더 접근 권한을 요청한 뒤 알림 권한을 요청합니다. 두 번 모두 허용을 탭하세요. Cove가 열려 있어도 알림은 바로 표시됩니다.

터미널에서 각 기능을 따로 시험해 볼 수도 있습니다.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

터미널 프로그램이 처음으로 캘린더를 읽을 때 Cove는 터미널 프로그램에 캘린더 접근을 허용할지 한 번 묻습니다.

## 매일 아침 실행하기

1. 단축어 앱을 열고 자동화를 탭하세요.
2. 더하기 버튼을 탭하고 특정 시간을 선택하세요. 오전 7시와 매일을 설정한 다음 즉시 실행을 선택하세요.
3. Cove의 **Python 스크립트 실행** 동작을 추가하세요. 스크립트를 `Scripts/agenda.py`로 설정하세요.
4. Node 버전은 **셸 명령 실행** 동작을 추가하고 명령에 `node Scripts/agenda.mjs`를 입력하세요.

이 동작은 Cove를 열지 않고 스크립트를 실행한 뒤 출력 내용을 반환합니다. 캘린더와 알림은 창 없이 사용할 수 있습니다. 대화상자를 표시하려면 Cove가 열려 있어야 합니다. 자세한 내용은 [기본 개념](../concepts.md)을 참고하세요.

## 문제 해결

- `permission-denied`: 캘린더 접근 또는 알림이 꺼져 있습니다. 설정 › 앱 › Cove에서 켜세요.
- `needs-foreground`: 아직 권한 요청에 응답하지 않았습니다. Cove에서 스크립트를 한 번 실행하세요.
- 알림이 표시되지 않으면 집중 모드와 설정 › 알림 › Cove를 확인하세요.

오류를 직접 처리할 수도 있습니다.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## 다음 단계

- 바로 실행할 수 있는 예제는 Cove 예제의 `cove-sdk` 폴더에 있습니다. `calendar_today.mjs`는 오늘 일정을 읽고, `notifications.py`는 버튼을 누르면 스크립트가 실행되는 알림을 보여 줍니다.
- [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders)와 `due_before`로 오늘의 미리 알림도 추가해 보세요.
- [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent)로 날씨를 추가하세요. 자세한 내용은 [위치와 날씨](location-weather.md)를 참고하세요.
- Cove에서 직접 알림을 예약하려면 `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")`를 사용하세요. 이 코드는 같은 문구를 매일 보내며, 위의 자동화는 매일 새 문구를 만듭니다.

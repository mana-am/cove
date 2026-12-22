# Lịch trong ngày gói gọn trong một thông báo buổi sáng

Một script khoảng 20 dòng đọc các sự kiện hôm nay từ ứng dụng Lịch và gửi chúng trong một thông báo. Tính năng tự động hóa của Phím tắt chạy script mỗi sáng mà không cần mở Cove.

## Bạn sẽ tạo gì

Lúc 7:00, thông báo “Hôm nay có 3 sự kiện” hiện lên, mỗi sự kiện một dòng (“09:30 Họp nhanh”, “13:00 Ăn trưa với Sam”). Nếu lịch trống, thông báo cũng cho bạn biết.

## Bạn cần gì

- Cove trên iPhone hoặc iPad, có thư mục Cove trong ứng dụng Tệp (Trên iPhone của tôi › Cove).
- Quyền truy cập lịch và gửi thông báo. Cove sẽ hỏi cả hai ở lần đầu, nên hãy chạy script một lần trong Cove trước khi tự động hóa.
- Ứng dụng Phím tắt để chạy script hằng ngày.

<a id="in-python"></a>

## Script bằng Python

Lưu script thành `Scripts/agenda.py` trong thư mục Cove.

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

`get_events` trả về các sự kiện giữa hai ngày, theo thứ tự từ sớm đến muộn. Sự kiện lặp lại xuất hiện một lần vào mỗi ngày diễn ra. Ngày giờ được trả về dưới dạng văn bản ISO 8601. `astimezone()` chuyển chúng sang giờ địa phương.

Nhờ `id`, thông báo mới thay cho thông báo hôm qua, nên Trung tâm thông báo chỉ giữ một thông báo.

<a id="in-node"></a>

## Script bằng Node

Lưu script thành `Scripts/agenda.mjs`.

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

## Chạy một lần trong Cove

Mở tệp và chạm vào Chạy hoặc nhập lệnh sau trong terminal.

```sh
python3 Scripts/agenda.py
```

Cove xin quyền truy cập lịch, rồi xin quyền hiển thị thông báo. Chạm vào Cho phép ở cả hai lần. Thông báo hiện ngay, kể cả khi Cove đang mở.

Bạn cũng có thể thử từng phần trong terminal.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Lần đầu một chương trình terminal đọc lịch, Cove hỏi một lần xem bạn có cho phép các chương trình terminal làm việc đó hay không.

## Chạy mỗi sáng

1. Mở ứng dụng Phím tắt và chạm vào Tự động hóa.
2. Chạm vào nút dấu cộng, chọn Thời gian trong ngày, đặt 7:00, chọn Hàng ngày rồi chọn Chạy ngay lập tức.
3. Thêm tác vụ **Chạy script Python** của Cove. Đặt mục Script thành `Scripts/agenda.py`.
4. Với bản Node, dùng tác vụ **Chạy lệnh shell** với lệnh `node Scripts/agenda.mjs`.

Tác vụ chạy script mà không cần mở Cove và trả về nội dung script đã in. Các lệnh lịch và thông báo chạy được khi không có cửa sổ. Hộp thoại cần cửa sổ. Xem [Khái niệm](../concepts.md).

## Lỗi thường gặp

- `permission-denied` xuất hiện khi quyền truy cập lịch hoặc gửi thông báo bị tắt. Bật lại trong Cài đặt › Ứng dụng › Cove.
- `needs-foreground` xuất hiện khi bạn chưa trả lời yêu cầu cấp quyền. Chạy script một lần trong Cove.
- Nếu thông báo không xuất hiện, hãy kiểm tra chế độ Tập trung và Cài đặt › Thông báo › Cove.

Bạn có thể tự xử lý lỗi như sau.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Bước tiếp theo

- Thử các ví dụ chạy được ngay trong thư mục `cove-sdk` ở mục Ví dụ của Cove. `calendar_today.mjs` lấy sự kiện hôm nay, còn `notifications.py` gửi thông báo có nút chạy script.
- Thêm lời nhắc hôm nay bằng [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) và `due_before`.
- Thêm thời tiết bằng [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (xem [Vị trí và thời tiết](location-weather.md)).
- Bạn cũng có thể đặt lịch thông báo ngay trong Cove. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` lặp lại một nội dung cố định. Tự động hóa ở trên tạo nội dung mới mỗi ngày.

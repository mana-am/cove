# Chuyển từ Pythonista sang Cove

Cove có các mô-đun mang tên và chức năng giống như của Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` và `keychain`. Nhiều script Pythonista chạy nguyên vẹn trong Cove mà không cần sửa.

Các mô-đun này được xây dựng trên Cove SDK (`import cove`), nên chúng hoạt động ở bất cứ đâu `import cove` hoạt động. Khi Pythonista làm được điều gì đó mà Cove không thể, hàm sẽ báo lỗi `NotImplementedError` và cho biết nên dùng gì thay thế. Nó không bao giờ giả vờ như đang hoạt động.

## Bật các mô-đun này

Chạy lệnh sau một lần trong terminal của Cove:

```sh
python3 -m cove.pythonista
```

Từ đó trở đi, mọi script Python đều có thể `import console`, `import dialogs` và các mô-đun còn lại. Sao chép một script Pythonista vào thư mục của Cove rồi chạy.

Lệnh này thêm một tệp nhỏ, `cove_pythonista.pth`, vào thư mục gói của Python. Trong môi trường ảo, hãy chạy lệnh đó bên trong môi trường. Để tắt lại các mô-đun, chạy `python3 -m cove.pythonista --remove`.

Đối với một script riêng lẻ, hai dòng ở đầu tệp cũng làm được điều tương tự:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Những khác biệt chính

- **Python thực thụ.** Python của Cove là CPython có pip và terminal. Script của bạn có thể dùng bất kỳ gói nào cùng với các mô-đun của Pythonista.
- **Không có `ui` và không có `scene` của Pythonista.** Mô-đun `ui` của Pythonista và API `scene` của nó không có trong Cove. Hãy dùng `dialogs` và `console` cho hộp thoại, hoặc hiển thị trang web của riêng bạn bằng [ui.showWebPage](reference/ui.md#ui.showWebPage). Việc import `ui` hoặc `scene` sẽ báo lỗi `ImportError` kèm một gợi ý ngắn.
- **Nút Hủy hoạt động như trong Pythonista.** Nút Hủy của cảnh báo (`console.alert`, `input_alert` ...) sẽ báo lỗi `KeyboardInterrupt`. Hộp thoại bị hủy (`list_dialog`, `form_dialog`, `date_dialog` ...) trả về `None`.
- **Hình ảnh là ảnh PIL.** Các hàm trả về hình ảnh sẽ trả về ảnh PIL, giống như trong Pythonista, bất cứ khi nào có Pillow (Cove Python tích hợp sẵn Pillow; trong môi trường không có Pillow, chúng trả về byte của tệp).
- **Mỗi lần một âm thanh.** Cove chỉ có một trình phát. Âm thanh mới sẽ thay thế âm thanh đang phát.
- **Mô-đun của bạn được ưu tiên trước.** Python tìm các tên của Pythonista sau cùng, sau tất cả những thứ khác. Nếu bạn cài một gói bằng pip có cùng tên (ví dụ `keyboard` hoặc `sound`), hoặc giữ một tệp như `sound.py` cạnh script của bạn, Python sẽ dùng mô-đun của bạn.

## Từng mô-đun

| Pythonista | Hoạt động trong Cove | Không hoạt động |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` với chỉ số lớn hơn 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` không làm gì cả | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, và các cảnh báo từ `console` | `tint_color` và `icon` của các trường biểu mẫu (bị bỏ qua) |
| `notification` | `schedule` với độ trễ, trình kích hoạt ngày, lặp lại (hàng giờ, hàng ngày, hàng tuần, hàng tháng), liên kết, nút bấm và một hình ảnh; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | trình kích hoạt vị trí, nút có trường văn bản, mỗi nút một liên kết khác nhau, âm thanh tùy chỉnh (phát âm thanh mặc định) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | các album khác, chỉnh sửa, ẩn, yêu thích hoặc xóa ảnh, `get_ui_image`, siêu dữ liệu. `get_assets` và các album giữ 100 ảnh mới nhất |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` và `stop_updates` được chấp nhận | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` và `stop_updates` được chấp nhận | mỗi lần đọc mất khoảng một phần mười giây |
| `sound` | `play_effect` với tệp âm thanh, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` có độ dài | âm thanh tích hợp của Pythonista (`'arcade:Coin_1'`), `pitch` và `pan` (bị bỏ qua), dừng ghi âm sớm, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; tên, tổ chức, công việc, điện thoại, email, địa chỉ web và sinh nhật | ghi chú, hình ảnh, thay đổi địa chỉ (có thể đọc được), tên phiên âm, tiền tố và hậu tố, tên liên quan, hồ sơ mạng xã hội, tạo hoặc thay đổi nhóm |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` với `save()`, `delete_reminder`, một `Alarm` có ngày | tạo, đổi tên hoặc xóa danh sách, báo thức theo vị trí, nhiều hơn một báo thức |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` mở Safari | trình duyệt tích hợp của Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | khi import sẽ cho biết nên dùng gì thay thế |

## Cảnh báo và hộp thoại

Script Pythonista này chạy nguyên vẹn trong Cove:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Chạm Hủy trong `input_alert` sẽ báo lỗi `KeyboardInterrupt` và dừng script. Đóng `list_dialog` trả về `None`.

Tương tự với Cove SDK, nơi nút Hủy không bao giờ dừng script:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` và `edit_list_dialog` hiển thị một trang web nhỏ trong trang tính. Nút Xong của nó trả về các giá trị, và đóng trang tính trả về `None`.

## Ảnh và camera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` và `photos.pick_image()` dùng trình chọn ảnh hệ thống, không cần cấp quyền. `get_assets()` và `get_screenshots_album()` hỏi quyền truy cập thư viện ảnh ở lần đầu tiên. Tài nguyên của chúng là bản sao trong `~/Cove SDK/Photos`, nên bạn có thể đọc chúng, nhưng không thể sửa hoặc xóa chúng trong thư viện.

Những ảnh mới nhất trong thư viện thường có định dạng HEIC, và Pillow không mở được HEIC. Khi đó `Asset.get_image()` sẽ báo như vậy. Ảnh từ `pick_image()`, `pick_asset()` và `capture_image()` có định dạng JPEG.

## Âm thanh và giọng nói

```python
import sound
import speech
import time

speech.say("Recording for five seconds", "en-US")
while speech.is_speaking():
    time.sleep(0.1)
recorder = sound.Recorder("memo.m4a")
recorder.record(5)
recorder.wait()
print(speech.recognize("memo.m4a")[0][0])
sound.Player("memo.m4a").play()
```

`Recorder.record()` cần độ dài tính bằng giây trong Cove, và bản ghi sẽ chạy đúng khoảng thời gian đó: gọi `stop()` trước khi kết thúc sẽ báo lỗi `NotImplementedError`. `recorder.wait()` là một bổ sung của Cove: nó đợi cho đến khi tệp được lưu.

`play_effect()` phát một tệp âm thanh, chẳng hạn như `.wav`, `.mp3` hoặc `.m4a` bạn đặt cạnh script. Âm thanh tích hợp của Pythonista không có trong Cove.

## Thông báo

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Một liên kết như `pythonista3://Scripts/log.py?action=run&args=morning` trở thành thông báo chạy `Scripts/log.py` trong Cove khi được chạm vào. Đường dẫn được lấy từ thư mục của Cove. Mọi liên kết khác được mở nguyên trạng.

## Chuỗi khóa, danh bạ và lời nhắc

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Mô-đun keychain giữ mật khẩu của nó ngay cạnh những mật khẩu mà script của bạn lưu bằng [data.keychain.set](reference/data.md#data.keychain.set). `contacts` và `reminders` hỏi quyền truy cập ở lần đầu tiên, giống như trong Pythonista. Trong Cove, ID danh bạ là văn bản, không phải số.

## Dữ liệu cá nhân từ terminal

Lần đầu tiên một chương trình trong terminal đọc bảng nhớ tạm, chuỗi khóa hoặc dữ liệu cá nhân khác, Cove sẽ hỏi bạn một lần xem các chương trình terminal có được phép làm điều đó không (xem [Khái niệm](concepts.md)).

## Chuyển sang dùng Cove SDK

Các mô-đun của Pythonista là cách nhanh chóng để mang các script cũ sang. Đối với script mới, mô-đun `cove` làm được nhiều hơn thế: lịch, tiện ích, Hoạt động trực tiếp, Phím tắt, mô hình trên thiết bị, thời tiết, bản đồ, Sức khỏe, NFC và nhiều hơn nữa. Bắt đầu với [Bắt đầu](getting-started.md), hoặc tìm bất kỳ phương thức nào trong [tài liệu tham khảo](reference/index.md).

# ย้ายมาจาก Pythonista

Cove มีโมดูลที่มีชื่อและฟังก์ชันเหมือนกับของ Pythonista ได้แก่ `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` และ `keychain` สคริปต์ Pythonista จำนวนมากสามารถรันใน Cove ได้ทันทีโดยไม่ต้องแก้ไข

โมดูลเหล่านี้สร้างขึ้นบน Cove SDK (`import cove`) จึงใช้งานได้ทุกที่ที่ `import cove` ทำงานได้ เมื่อ Pythonista ทำสิ่งที่ Cove ทำไม่ได้ ฟังก์ชันจะโยน `NotImplementedError` และบอกว่าควรใช้อะไรแทน โดยจะไม่แกล้งทำเป็นทำงานได้

## เปิดใช้งาน

รันคำสั่งนี้หนึ่งครั้งในเทอร์มินัลของ Cove:

```sh
python3 -m cove.pythonista
```

จากนั้นเป็นต้นไป สคริปต์ Python ทุกตัวจะสามารถ `import console`, `import dialogs` และโมดูลอื่นๆ ได้ เพียงคัดลอกสคริปต์ Pythonista มาไว้ในโฟลเดอร์ของ Cove แล้วรัน

คำสั่งนี้จะเพิ่มไฟล์ขนาดเล็กชื่อ `cove_pythonista.pth` ลงในโฟลเดอร์แพ็กเกจของ Python หากใช้ virtual environment ให้รันคำสั่งนี้ภายใน environment นั้น หากต้องการปิดใช้งานโมดูลอีกครั้ง ให้รัน `python3 -m cove.pythonista --remove`

สำหรับสคริปต์เดียว สามารถใส่สองบรรทัดนี้ไว้ด้านบนสุดแทนได้:

```python
import cove.pythonista
cove.pythonista.activate()
```

## ความแตกต่างหลัก

- **Python จริง** Python ของ Cove คือ CPython พร้อม pip และเทอร์มินัล สคริปต์ของคุณสามารถใช้แพ็กเกจใดก็ได้ควบคู่ไปกับโมดูลของ Pythonista
- **ไม่มี `ui` และไม่มี `scene` ของ Pythonista** โมดูล `ui` และ API `scene` ของ Pythonista ไม่มีใน Cove ให้ใช้ `dialogs` และ `console` สำหรับกล่องโต้ตอบ หรือแสดงหน้าเว็บของคุณเองด้วย [ui.showWebPage](reference/ui.md#ui.showWebPage) การอิมพอร์ต `ui` หรือ `scene` จะโยน `ImportError` พร้อมคำแนะนำสั้นๆ
- **การยกเลิกทำงานเหมือนใน Pythonista** ปุ่มยกเลิกของการแจ้งเตือน (`console.alert`, `input_alert` ...) จะโยน `KeyboardInterrupt` ส่วนกล่องโต้ตอบที่ถูกยกเลิก (`list_dialog`, `form_dialog`, `date_dialog` ...) จะคืนค่า `None`
- **รูปภาพเป็นภาพ PIL** ฟังก์ชันที่คืนค่ารูปภาพจะให้ภาพ PIL เหมือนใน Pythonista เมื่อมี Pillow ให้ใช้งาน (Cove Python มี Pillow มาให้ในตัว ส่วนใน environment ที่ไม่มี Pillow จะคืนค่าเป็นไบต์ของไฟล์)
- **เล่นเสียงได้ทีละเสียง** Cove มีตัวเล่นเสียงเพียงตัวเดียว เสียงใหม่จะแทนที่เสียงที่กำลังเล่นอยู่
- **โมดูลของคุณมาก่อน** Python จะค้นหาชื่อของ Pythonista เป็นลำดับสุดท้ายหลังจากทุกอย่าง หากคุณติดตั้งแพ็กเกจด้วย pip ที่มีชื่อเดียวกัน (เช่น `keyboard` หรือ `sound`) หรือมีไฟล์อย่าง `sound.py` อยู่ข้างๆ สคริปต์ของคุณ Python จะใช้ของคุณก่อน

## โมดูลทั้งหมด

| Pythonista | ใช้งานได้ใน Cove | ใช้งานไม่ได้ |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` ที่มีดัชนีมากกว่า 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` จะไม่ทำอะไร | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` และการแจ้งเตือนจาก `console` | `tint_color` และ `icon` ของฟิลด์ฟอร์ม (ถูกข้าม) |
| `notification` | `schedule` แบบหน่วงเวลา, ทริกเกอร์วันที่, การทำซ้ำ (รายชั่วโมง, รายวัน, รายสัปดาห์, รายเดือน), ลิงก์, ปุ่ม และรูปภาพหนึ่งรูป; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | ทริกเกอร์ตำแหน่ง, ปุ่มที่มีช่องข้อความ, ลิงก์ที่ต่างกันในแต่ละปุ่ม, เสียงกำหนดเอง (จะเล่นเสียงเริ่มต้น) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | อัลบั้มอื่นๆ, การแก้ไข, การซ่อน, การตั้งเป็นรายการโปรด หรือการลบรูปภาพ, `get_ui_image`, เมตาดาต้า `get_assets` และอัลบั้มจะเก็บภาพใหม่ล่าสุด 100 ภาพ |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` และ `stop_updates` เป็นที่ยอมรับ | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` และ `stop_updates` เป็นที่ยอมรับ | การอ่านค่าแต่ละครั้งใช้เวลาประมาณหนึ่งในสิบวินาที |
| `sound` | `play_effect` ด้วยไฟล์เสียง, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` แบบกำหนดความยาว | เสียงในตัวของ Pythonista (`'arcade:Coin_1'`), `pitch` และ `pan` (ถูกข้าม), การหยุดบันทึกก่อนกำหนด, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; ชื่อ, องค์กร, ตำแหน่งงาน, โทรศัพท์, อีเมล, ที่อยู่เว็บ และวันเกิด | โน้ต, รูปภาพ, การแก้ไขที่อยู่ (อ่านได้เท่านั้น), ชื่อออกเสียง, คำนำหน้าและคำลงท้าย, ชื่อผู้เกี่ยวข้อง, โปรไฟล์โซเชียล, การสร้างหรือแก้ไขกลุ่ม |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` พร้อม `save()`, `delete_reminder`, `Alarm` หนึ่งรายการพร้อมวันที่ | การสร้าง, เปลี่ยนชื่อ หรือลบรายการ, การเตือนตามตำแหน่ง, การเตือนมากกว่าหนึ่งรายการ |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` เปิด Safari | เบราว์เซอร์ในตัวของ Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | การอิมพอร์ตจะบอกว่าควรใช้อะไรแทน |

## การแจ้งเตือนและกล่องโต้ตอบ

สคริปต์ Pythonista นี้รันใน Cove ได้ทันทีโดยไม่ต้องแก้ไข:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

การแตะยกเลิกใน `input_alert` จะโยน `KeyboardInterrupt` และหยุดสคริปต์ ส่วนการปิด `list_dialog` จะคืนค่า `None`

แบบเดียวกันด้วย Cove SDK ซึ่งการยกเลิกจะไม่หยุดสคริปต์:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` และ `edit_list_dialog` จะแสดงหน้าเว็บขนาดเล็กในแผ่นงาน ปุ่มเสร็จสิ้นจะคืนค่าต่างๆ และการปิดแผ่นงานจะคืนค่า `None`

## รูปภาพและกล้อง

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` และ `photos.pick_image()` ใช้ตัวเลือกรูปภาพของระบบ ซึ่งไม่จำเป็นต้องขอสิทธิ์ ส่วน `get_assets()` และ `get_screenshots_album()` จะขอสิทธิ์เข้าถึงคลังรูปภาพในครั้งแรก แอสเซตเหล่านี้เป็นสำเนาใน `~/Cove SDK/Photos` คุณจึงอ่านได้ แต่ไม่สามารถแก้ไขหรือลบในคลังรูปภาพได้

รูปภาพใหม่ล่าสุดในคลังมักเป็น HEIC และ Pillow ไม่สามารถเปิด HEIC ได้ `Asset.get_image()` จึงจะแจ้งให้ทราบ รูปภาพจาก `pick_image()`, `pick_asset()` และ `capture_image()` จะเป็น JPEG

## เสียงและการพูด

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

`Recorder.record()` ต้องระบุความยาวเป็นวินาทีใน Cove และการบันทึกจะดำเนินไปตามเวลาที่กำหนด: การเรียก `stop()` ก่อนจบจะโยน `NotImplementedError` ส่วน `recorder.wait()` เป็นส่วนเสริมของ Cove โดยจะรอจนกว่าไฟล์จะถูกบันทึก

`play_effect()` จะเล่นไฟล์เสียง เช่น `.wav`, `.mp3` หรือ `.m4a` ที่คุณวางไว้ข้างๆ สคริปต์ เสียงในตัวของ Pythonista ไม่มีใน Cove

## การแจ้งเตือน

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

ลิงก์อย่าง `pythonista3://Scripts/log.py?action=run&args=morning` จะกลายเป็นการแจ้งเตือนที่รัน `Scripts/log.py` ใน Cove เมื่อถูกแตะ โดยใช้พาธจากโฟลเดอร์ของ Cove ส่วนลิงก์อื่นๆ จะเปิดตามปกติ

## พวงกุญแจ รายชื่อ และเตือนความจำ

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

โมดูล `keychain` จะเก็บรหัสผ่านไว้ข้างๆ รหัสผ่านที่สคริปต์ของคุณบันทึกด้วย [data.keychain.set](reference/data.md#data.keychain.set) โมดูล `contacts` และ `reminders` จะขอสิทธิ์เข้าถึงในครั้งแรกเหมือนใน Pythonista ใน Cove ID ของรายชื่อจะเป็นข้อความ ไม่ใช่ตัวเลข

## ข้อมูลส่วนบุคคลจากเทอร์มินัล

ครั้งแรกที่โปรแกรมในเทอร์มินัลอ่านคลิปบอร์ด พวงกุญแจ หรือข้อมูลส่วนบุคคลอื่นๆ Cove จะถามคุณหนึ่งครั้งว่าอนุญาตให้โปรแกรมในเทอร์มินัลทำเช่นนั้นได้หรือไม่ (ดู [แนวคิด](concepts.md))

## ก้าวต่อไปสู่ Cove SDK

โมดูลของ Pythonista เป็นวิธีที่รวดเร็วในการนำสคริปต์เก่ามาใช้งาน สำหรับสคริปต์ใหม่ โมดูล `cove` ทำได้มากกว่านั้น ทั้งปฏิทิน วิดเจ็ต กิจกรรมสด คำสั่งลัด โมเดลบนอุปกรณ์ สภาพอากาศ แผนที่ สุขภาพ NFC และอื่นๆ อีกมากมาย เริ่มต้นได้ที่ [เริ่มต้นใช้งาน](getting-started.md) หรือค้นหาเมธอดใดก็ได้ใน [เอกสารอ้างอิง](reference/index.md)

# Pythonista-аас шилжих

Cove нь Pythonista-н `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` болон `keychain` модулиудтай ижил нэр, функцтэй модулиудыг агуулдаг. Олон Pythonista скрипт Cove дээр ямар ч өөрчлөлтгүйгээр ажилладаг.

Эдгээр модуль нь Cove SDK (`import cove`) дээр суурилсан тул `import cove` ажилладаг бүх газарт ажиллана. Хэрэв Pythonista-н хийж чадах зүйлийг Cove хийж чадахгүй бол тухайн функц `NotImplementedError` алдаа гаргаж, оронд нь юу ашиглахыг зааж өгнө. Энэ нь хэзээ ч хуурамчаар ажиллаж байгаа мэт дүр эсгэхгүй.

## Идэвхжүүлэх

Cove-н терминал дээр дараах командыг нэг удаа ажиллуулна уу:

```sh
python3 -m cove.pythonista
```

Түүнээс хойш бүх Python скрипт `import console`, `import dialogs` болон бусад модулийг импортлох боломжтой болно. Pythonista скриптийг Cove-н хавтас руу хуулаад ажиллуулаарай.

Энэ команд нь таны Python-ы багцын хавтсанд `cove_pythonista.pth` нэртэй жижиг файл нэмдэг. Виртуал орчинд (virtual environment) бол тухайн орчин дотроо ажиллуулна уу. Модулиудыг буцааж унтраахын тулд `python3 -m cove.pythonista --remove` командыг ажиллуулна уу.

Ганцхан скриптийг ажиллуулах бол эхэнд нь дараах хоёр мөрийг бичихэд л хангалттай:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Гол ялгаанууд

- **Жинхэнэ Python.** Cove-н Python нь pip болон терминалтай CPython юм. Таны скрипт Pythonista-н модулиудын хажуугаар ямар ч багцыг ашиглаж чадна.
- **`ui` болон Pythonista-н `scene` байхгүй.** Pythonista-н `ui` модуль болон түүний `scene` API нь Cove-д байхгүй. Харилцах цонхонд `dialogs` болон `console`-г ашиглах эсвэл [ui.showWebPage](reference/ui.md#ui.showWebPage)-р өөрийн вэб хуудсыг харуулна уу. `ui` эсвэл `scene`-г импортлоход богино зөвлөмж бүхий `ImportError` гарна.
- **Цуцлах (Cancel) нь Pythonista шиг ажиллана.** Сэрэмжлүүлгийн Cancel товч (`console.alert`, `input_alert` ...) нь `KeyboardInterrupt` үүсгэнэ. Цуцлагдсан харилцах цонх (`list_dialog`, `form_dialog`, `date_dialog` ...) нь `None` буцаана.
- **Зургууд нь PIL зураг байна.** Зураг буцаадаг функцүүд нь Pillow байгаа үед Pythonista-н адил PIL зураг өгнө (Cove Python нь Pillow-г анхнаасаа агуулдаг; Pillow-гүй орчинд файлын байтыг өгнө).
- **Нэг удаад ганц дуу.** Cove ганц тоглуулагчтай. Шинэ дуу тоглож буй дууг орлоно.
- **Таны өөрийн модулиуд эхэнд орно.** Python нь Pythonista-н нэрсийг бусад бүх зүйлийн дараа, хамгийн сүүлд хайдаг. Хэрэв та ижил нэртэй багцыг pip-ээр суулгасан бол (жишээ нь `keyboard` эсвэл `sound`), эсвэл скриптийхээ хажууд `sound.py` гэх мэт файл хадгалсан бол Python таныхыг ашиглана.

## Модуль бүрээр

| Pythonista | Cove дээр ажилладаг | Ажиллахгүй |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | 0-ээс их индекстэй `get_image(idx)` |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` юу ч хийхгүй | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, мөн `console`-н сэрэмжлүүлгүүд | маягтын талбаруудын `tint_color` болон `icon` (үл хэрэгсээнэ) |
| `notification` | хоцролт, огнооны триггер, давталт (цаг бүр, өдөр бүр, долоо хоног бүр, сар бүр), холбоос, товчлуур болон нэг зурагтай `schedule`; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | байршлын триггер, текст талбартай товчлуур, товчлуур бүрт өөр холбоос, тусгай дуу (үндсэн дуу тоглоно) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | бусад цомог, засах, нуух, дуртай болгох эсвэл зураг устгах, `get_ui_image`, мета өгөгдөл. `get_assets` болон цомгууд нь хамгийн сүүлийн 100 зургийг агуулна |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` болон `stop_updates`-г хүлээн авна | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` болон `stop_updates`-г хүлээн авна | уншилт бүр секундийн аравны нэг орчим хугацаа зарцуулна |
| `sound` | дууны файлтай `play_effect`, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, урттай `Recorder` | Pythonista-н суурилуулсан дуунууд (`'arcade:Coin_1'`), `pitch` болон `pan` (үл хэрэгсээнэ), бичлэгийг эрт зогсоох, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; нэр, байгууллага, албан тушаал, утас, имэйл, вэб хаяг болон төрсөн өдөр | тэмдэглэл, зураг, хаяг өөрчлөх (уншиж болно), авиа зүйн нэр, угтвар ба дагавар, холбоотой нэрс, сошиал профайл, бүлэг үүсгэх эсвэл өөрчлөх |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `save()`-тай `Reminder`, `delete_reminder`, огноотой нэг `Alarm` | жагсаалт үүсгэх, нэр өөрчлөх эсвэл устгах, байршлын сэрүүлэг, нэгээс олон сэрүүлэг |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` нь Safari-г нээнэ | Pythonista-н суурилуулсан хөтөч |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | тэдгээрийг импортлоход оронд нь юу ашиглахыг хэлнэ |

## Сэрэмжлүүлэг ба харилцах цонх

Энэ Pythonista скрипт Cove дээр ямар ч өөрчлөлтгүйгээр ажиллана:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert` дээр Cancel дарахад `KeyboardInterrupt` үүсч скриптийг зогсооно. `list_dialog`-г хаахад `None` буцаана.

Cove SDK дээр яг ижил зүйлийг хийхэд Cancel нь скриптийг хэзээ ч зогсоохгүй:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` болон `edit_list_dialog` нь жижиг вэб хуудсыг хуудсан (sheet) дээр харуулна. Түүний Done товч нь утгуудыг буцааж, хуудсыг хаахад `None` буцаана.

## Зураг ба камер

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` болон `photos.pick_image()` нь зөвшөөрөл шаарддаггүй системийн зураг сонгогчийг ашигладаг. `get_assets()` болон `get_screenshots_album()` нь анх удаа ажиллахдаа зургийн сан руу хандах эрх асууна. Тэдгээрийн файлууд нь `~/Cove SDK/Photos` доторх хуулбар тул та тэдгээрийг уншиж чадах ч сан дотор нь засах эсвэл устгах боломжгүй.

Сан дахь хамгийн шинэ зургууд ихэвчлэн HEIC форматтай байдаг бөгөөд Pillow нь HEIC-г нээж чадахгүй. Тиймээс `Asset.get_image()` энэ тухай мэдэгдэнэ. `pick_image()`, `pick_asset()` болон `capture_image()`-с авсан зургууд нь JPEG байна.

## Дуу ба яриа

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

Cove дээр `Recorder.record()` нь секундээр хэмжигдэх урт шаарддаг бөгөөд бичлэг тэр хугацаанд үргэлжилнэ: дуусахаас нь өмнө `stop()` дуудахад `NotImplementedError` гарна. `recorder.wait()` нь Cove-н нэмэлт бөгөөд файл хадгалагдах хүртэл хүлээдэг.

`play_effect()` нь таны скриптийг дагалдсан `.wav`, `.mp3` эсвэл `.m4a` гэх мэт дууны файлыг тоглуулна. Pythonista-н суурилуулсан дуунууд Cove-д байхгүй.

## Мэдэгдэл

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning` гэх мэт холбоос нь дарагдах үед Cove дээр `Scripts/log.py`-г ажиллуулдаг мэдэгдэл болно. Замыг Cove-н хавтаснаас авна. Бусад бүх холбоос хэвээрээ нээгдэнэ.

## Keychain, харилцагчид болон сануулгууд

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Keychain модуль нь нууц үгсээ таны скриптүүдийн [data.keychain.set](reference/data.md#data.keychain.set)-ээр хадгалдаг нууц үгсийн хажууд хадгалдаг. `contacts` болон `reminders` нь Pythonista-н адил анх удаа ажиллахдаа хандах эрх асууна. Cove дээр харилцагчийн ID нь тоо биш, текст байна.

## Терминалаас хувийн өгөгдөлд хандах

Терминал дахь програм анх удаа санах ой (clipboard), keychain эсвэл бусад хувийн өгөгдлийг унших үед Cove танаас терминалын програмууд үүнийг хийж болох эсэхийг нэг удаа асууна ([Үндсэн ойлголтууд](concepts.md)-г үзнэ үү).

## Cove SDK рүү шилжих

Pythonista-н модулиуд нь хуучин скриптүүдийг хурдан шилжүүлэх арга юм. Шинэ скриптүүдийн хувьд `cove` модуль нь илүү ихийг хийж чадна: хуанли, виджетүүд, Live Activities, Shortcuts, төхөөрөмж дээрх загвар, цаг агаар, газрын зураг, Эрүүл мэнд, NFC болон бусад. [Эхлэх](getting-started.md) хэсгээс эхлэх эсвэл [лавлах](reference/index.md) хэсгээс дурын аргыг олно уу.

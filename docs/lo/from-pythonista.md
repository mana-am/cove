# ການຍ້າຍມາຈາກ Pythonista

Cove ມີໂມດູນທີ່ມີຊື່ ແລະ ຟັງຊັນຄືກັນກັບຂອງ Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` ແລະ `keychain`. ສະຄຣິບ Pythonista ຫຼາຍອັນສາມາດແລ່ນໃນ Cove ໄດ້ໂດຍບໍ່ຕ້ອງແກ້ໄຂຫຍັງ.

ໂມດູນເຫຼົ່ານີ້ຖືກສ້າງຂຶ້ນບົນ Cove SDK (`import cove`), ສະນັ້ນພວກມັນຈຶ່ງໃຊ້ໄດ້ທຸກບ່ອນທີ່ `import cove` ໃຊ້ໄດ້. ເມື່ອ Pythonista ສາມາດເຮັດສິ່ງທີ່ Cove ເຮັດບໍ່ໄດ້, ຟັງຊັນຈະສົ່ງ `NotImplementedError` ພ້ອມບອກວ່າຄວນໃຊ້ອັນໃດແທນ. ມັນຈະບໍ່ທຳທ່າວ່າໃຊ້ໄດ້.

## ເປີດໃຊ້ງານ

ແລ່ນຄຳສັ່ງນີ້ຄັ້ງດຽວໃນ terminal ຂອງ Cove:

```sh
python3 -m cove.pythonista
```

ນັບແຕ່ນັ້ນມາ, ທຸກສະຄຣິບ Python ສາມາດ `import console`, `import dialogs` ແລະ ອື່ນໆໄດ້ເລີຍ. ສຳເນົາສະຄຣິບ Pythonista ໃສ່ໃນໂຟນເດີຂອງ Cove ແລ້ວແລ່ນມັນ.

ຄຳສັ່ງນີ້ຈະເພີ່ມໄຟລ໌ນ້ອຍໆ, `cove_pythonista.pth`, ໃສ່ໃນໂຟນເດີແພັກເກັດຂອງ Python ຂອງທ່ານ. ໃນ virtual environment, ໃຫ້ແລ່ນຄຳສັ່ງນີ້ພາຍໃນ environment ນັ້ນ. ເພື່ອປິດໂມດູນຄືນ, ໃຫ້ແລ່ນ `python3 -m cove.pythonista --remove`.

ສຳລັບສະຄຣິບດຽວ, ສອງແຖວຢູ່ດ້ານເທິງກໍເຮັດວຽກຄືກັນ:

```python
import cove.pythonista
cove.pythonista.activate()
```

## ຄວາມແຕກຕ່າງຫຼັກ

- **Python ແທ້ໆ.** Python ຂອງ Cove ແມ່ນ CPython ທີ່ມີ pip ແລະ terminal. ສະຄຣິບຂອງທ່ານສາມາດໃຊ້ແພັກເກັດໃດກໍໄດ້ຄຽງຄູ່ກັບໂມດູນຂອງ Pythonista.
- **ບໍ່ມີ `ui` ແລະ ບໍ່ມີ `scene` ຂອງ Pythonista.** ໂມດູນ `ui` ແລະ `scene` API ຂອງ Pythonista ບໍ່ມີໃນ Cove. ໃຫ້ໃຊ້ `dialogs` ແລະ `console` ສຳລັບກ່ອງໂຕ້ຕອບ, ຫຼື ສະແດງໜ້າເວັບຂອງທ່ານເອງດ້ວຍ [ui.showWebPage](reference/ui.md#ui.showWebPage). ການນຳເຂົ້າ `ui` ຫຼື `scene` ຈະສົ່ງ `ImportError` ພ້ອມຄຳແນະນຳສັ້ນໆ.
- **ການຍົກເລີກເຮັດວຽກຄືໃນ Pythonista.** ປຸ່ມຍົກເລີກຂອງການແຈ້ງເຕືອນ (`console.alert`, `input_alert` ...) ຈະສົ່ງ `KeyboardInterrupt`. ກ່ອງໂຕ້ຕອບທີ່ຖືກຍົກເລີກ (`list_dialog`, `form_dialog`, `date_dialog` ...) ຈະສົ່ງຄ່າ `None`.
- **ຮູບພາບແມ່ນຮູບ PIL.** ຟັງຊັນທີ່ສົ່ງຄືນຮູບພາບຈະໃຫ້ຮູບ PIL, ຄືກັບໃນ Pythonista, ທຸກຄັ້ງທີ່ມີ Pillow (Cove Python ມີ Pillow ມາໃຫ້ພ້ອມ; ໃນສະພາບແວດລ້ອມທີ່ບໍ່ມີ Pillow ພວກມັນຈະໃຫ້ bytes ຂອງໄຟລ໌).
- **ສຽງດຽວຕໍ່ຄັ້ງ.** Cove ມີຕົວຫຼິ້ນສຽງດຽວ. ສຽງໃໝ່ຈະແທນທີ່ສຽງທີ່ກຳລັງຫຼິ້ນຢູ່.
- **ໂມດູນຂອງທ່ານເອງມາກ່ອນ.** Python ຈະຊອກຫາຊື່ຂອງ Pythonista ເປັນອັນດັບສຸດທ້າຍ, ຫຼັງຈາກທຸກຢ່າງ. ຖ້າທ່ານຕິດຕັ້ງແພັກເກັດດ້ວຍ pip ທີ່ມີຊື່ດຽວກັນ (ເຊັ່ນ `keyboard` ຫຼື `sound`), ຫຼື ເກັບໄຟລ໌ເຊັ່ນ `sound.py` ໄວ້ຂ້າງສະຄຣິບຂອງທ່ານ, Python ຈະໃຊ້ຂອງທ່ານ.

## ທຸກໂມດູນ

| Pythonista | ໃຊ້ໄດ້ໃນ Cove | ໃຊ້ບໍ່ໄດ້ |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` ທີ່ມີ index ຫຼາຍກວ່າ 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` ບໍ່ເຮັດຫຍັງ | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, ແລະ ການແຈ້ງເຕືອນຈາກ `console` | `tint_color` ແລະ `icon` ຂອງຊ່ອງຟອມ (ຖືກຂ້າມ) |
| `notification` | `schedule` ແບບໜ່ວງເວລາ, ຕັ້ງເວລາວັນທີ, ເຮັດຊ້ຳ (ທຸກຊົ່ວໂມງ, ທຸກມື້, ທຸກອາທິດ, ທຸກເດືອນ), ລິ້ງ, ປຸ່ມ ແລະ ຮູບພາບໜຶ່ງຮູບ; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | ການແຈ້ງເຕືອນຕາມສະຖານທີ່, ປຸ່ມທີ່ມີຊ່ອງຂໍ້ຄວາມ, ລິ້ງທີ່ຕ່າງກັນໃນແຕ່ລະປຸ່ມ, ສຽງກຳນົດເອງ (ຈະຫຼິ້ນສຽງເລີ່ມຕົ້ນ) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | ອັນລະບັ້ມອື່ນໆ, ການແກ້ໄຂ, ການເຊື່ອງ, ການກົດຖືກໃຈ ຫຼື ການລຶບຮູບ, `get_ui_image`, metadata. `get_assets` ແລະ ອັນລະບັ້ມຈະເກັບຮູບໃໝ່ລ່າສຸດ 100 ຮູບ |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` ແລະ `stop_updates` ຖືກຍອມຮັບ | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` ແລະ `stop_updates` ຖືກຍອມຮັບ | ການອ່ານແຕ່ລະຄັ້ງໃຊ້ເວລາປະມານໜຶ່ງສ່ວນສິບວິນາທີ |
| `sound` | `play_effect` ກັບໄຟລ໌ສຽງ, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` ແບບກຳນົດຄວາມຍາວ | ສຽງໃນຕົວຂອງ Pythonista (`'arcade:Coin_1'`), `pitch` ແລະ `pan` (ຖືກຂ້າມ), ການຢຸດບັນທຶກກ່ອນກຳນົດ, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; ຊື່, ອົງກອນ, ໜ້າທີ່ວຽກ, ເບີໂທ, ອີເມວ, ທີ່ຢູ່ເວັບ ແລະ ວັນເກີດ | ບັນທຶກ, ຮູບພາບ, ການແກ້ໄຂທີ່ຢູ່ (ອ່ານໄດ້ຢ່າງດຽວ), ຊື່ອ່ານອອກສຽງ, ຄຳນຳໜ້າ ແລະ ຄຳຕໍ່ທ້າຍ, ຊື່ທີ່ກ່ຽວຂ້ອງ, ໂປຣໄຟລ໌ໂຊຊຽວ, ການສ້າງ ຫຼື ແກ້ໄຂກຸ່ມ |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` ພ້ອມ `save()`, `delete_reminder`, `Alarm` ໜຶ່ງອັນພ້ອມວັນທີ | ການສ້າງ, ປ່ຽນຊື່ ຫຼື ລຶບລາຍການ, ການແຈ້ງເຕືອນຕາມສະຖານທີ່, ການແຈ້ງເຕືອນຫຼາຍກວ່າໜຶ່ງອັນ |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` ເປີດ Safari | ບຣາວເຊີໃນຕົວຂອງ Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | ການນຳເຂົ້າຈະບອກວ່າຄວນໃຊ້ອັນໃດແທນ |

## ການແຈ້ງເຕືອນ ແລະ ກ່ອງໂຕ້ຕອບ

ສະຄຣິບ Pythonista ນີ້ແລ່ນໃນ Cove ໄດ້ໂດຍບໍ່ຕ້ອງແກ້ໄຂ:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

ການແຕະຍົກເລີກໃນ `input_alert` ຈະສົ່ງ `KeyboardInterrupt` ແລະ ຢຸດສະຄຣິບ. ການປິດ `list_dialog` ຈະສົ່ງຄ່າ `None`.

ແບບດຽວກັນກັບ Cove SDK, ເຊິ່ງການຍົກເລີກຈະບໍ່ຢຸດສະຄຣິບ:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` ແລະ `edit_list_dialog` ຈະສະແດງໜ້າເວັບນ້ອຍໆໃນ sheet. ປຸ່ມສຳເລັດຂອງມັນຈະສົ່ງຄ່າຄືນ, ແລະ ການປິດ sheet ຈະສົ່ງຄ່າ `None`.

## ຮູບພາບ ແລະ ກ້ອງຖ່າຍຮູບ

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` ແລະ `photos.pick_image()` ໃຊ້ຕົວເລືອກຮູບພາບຂອງລະບົບ, ເຊິ່ງບໍ່ຕ້ອງການການອະນຸຍາດ. `get_assets()` ແລະ `get_screenshots_album()` ຈະຂໍສິດເຂົ້າເຖິງຄັງຮູບພາບໃນຄັ້ງທຳອິດ. ໄຟລ໌ຂອງພວກມັນແມ່ນສຳເນົາໃນ `~/Cove SDK/Photos`, ສະນັ້ນທ່ານສາມາດອ່ານໄດ້, ແຕ່ບໍ່ສາມາດແກ້ໄຂ ຫຼື ລຶບໃນຄັງຮູບພາບໄດ້.

ຮູບໃໝ່ລ່າສຸດໃນຄັງຮູບພາບມັກຈະເປັນ HEIC, ແລະ Pillow ບໍ່ສາມາດເປີດ HEIC ໄດ້. `Asset.get_image()` ຈະແຈ້ງໃຫ້ຮູ້. ຮູບພາບຈາກ `pick_image()`, `pick_asset()` ແລະ `capture_image()` ແມ່ນ JPEG.

## ສຽງ ແລະ ການເວົ້າ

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

`Recorder.record()` ຕ້ອງການຄວາມຍາວເປັນວິນາທີໃນ Cove, ແລະ ການບັນທຶກຈະດຳເນີນໄປຕາມເວລານັ້ນ: `stop()` ກ່ອນໝົດເວລາຈະສົ່ງ `NotImplementedError`. `recorder.wait()` ແມ່ນສ່ວນເພີ່ມຂອງ Cove: ມັນຈະລໍຖ້າຈົນກວ່າໄຟລ໌ຈະຖືກບັນທຶກ.

`play_effect()` ຫຼິ້ນໄຟລ໌ສຽງ, ເຊັ່ນ `.wav`, `.mp3` ຫຼື `.m4a` ທີ່ທ່ານວາງໄວ້ຂ້າງສະຄຣິບຂອງທ່ານ. ສຽງໃນຕົວຂອງ Pythonista ບໍ່ມີໃນ Cove.

## ການແຈ້ງເຕືອນ

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

ລິ້ງເຊັ່ນ `pythonista3://Scripts/log.py?action=run&args=morning` ຈະກາຍເປັນການແຈ້ງເຕືອນທີ່ແລ່ນ `Scripts/log.py` ໃນ Cove ເມື່ອຖືກແຕະ. ເສັ້ນທາງແມ່ນນຳມາຈາກໂຟນເດີຂອງ Cove. ລິ້ງອື່ນໆຈະເປີດຕາມປົກກະຕິ.

## Keychain, ລາຍຊື່ຜູ້ຕິດຕໍ່ ແລະ ການເຕືອນຄວາມຈຳ

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

ໂມດູນ keychain ຈະເກັບລະຫັດຜ່ານໄວ້ຄຽງຄູ່ກັບອັນທີ່ສະຄຣິບຂອງທ່ານບັນທຶກດ້ວຍ [data.keychain.set](reference/data.md#data.keychain.set). `contacts` ແລະ `reminders` ຈະຂໍສິດເຂົ້າເຖິງໃນຄັ້ງທຳອິດ, ຄືກັບໃນ Pythonista. ໃນ Cove, ID ຂອງລາຍຊື່ຜູ້ຕິດຕໍ່ແມ່ນຂໍ້ຄວາມ, ບໍ່ແມ່ນຕົວເລກ.

## ຂໍ້ມູນສ່ວນຕົວຈາກ terminal

ຄັ້ງທຳອິດທີ່ໂປຣແກຣມໃນ terminal ອ່ານ clipboard, keychain ຫຼື ຂໍ້ມູນສ່ວນຕົວອື່ນໆ, Cove ຈະຖາມທ່ານຄັ້ງດຽວວ່າໂປຣແກຣມໃນ terminal ສາມາດເຮັດແນວນັ້ນໄດ້ຫຼືບໍ່ (ເບິ່ງ [ແນວຄວາມຄິດ](concepts.md)).

## ການກ້າວໄປສູ່ Cove SDK

ໂມດູນຂອງ Pythonista ແມ່ນວິທີທີ່ວ່ອງໄວໃນການນຳສະຄຣິບເກົ່າມາໃຊ້. ສຳລັບສະຄຣິບໃໝ່, ໂມດູນ `cove` ສາມາດເຮັດໄດ້ຫຼາຍກວ່າ: ປະຕິທິນ, ວິດເຈັດ, ກິດຈະກຳສົດ, ຄຳສັ່ງລັດ, ໂມເດວໃນອຸປະກອນ, ສະພາບອາກາດ, ແຜນທີ່, Health, NFC ແລະ ອື່ນໆ. ເລີ່ມຕົ້ນດ້ວຍ [ການເລີ່ມຕົ້ນໃຊ້ງານ](getting-started.md), ຫຼື ຊອກຫາເມທອດໃດກໍໄດ້ໃນ [ເອກະສານອ້າງອີງ](reference/index.md).

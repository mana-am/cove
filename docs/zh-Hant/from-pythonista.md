# 從 Pythonista 轉移

Cove 內建了與 Pythonista 同名且功能相同的模組：`clipboard`、`console`、`dialogs`、`notification`、`photos`、`location`、`motion`、`sound`、`speech`、`contacts`、`reminders` 與 `keychain`。許多 Pythonista 腳本無需修改即可在 Cove 中執行。

這些模組建置於 Cove SDK（`import cove`）之上，因此只要 `import cove` 能運作的地方，它們都能運作。當 Pythonista 支援某項功能而 Cove 不支援時，該函式會引發 `NotImplementedError`，並說明可改用什麼方法，絕不會假裝運作。

## 啟用模組

在 Cove 的終端機中執行一次以下指令：

```sh
python3 -m cove.pythonista
```

從此之後，每個 Python 腳本都可以執行 `import console`、`import dialogs` 等匯入陳述。將 Pythonista 腳本複製到 Cove 的資料夾即可執行。

此指令會在你的 Python 套件資料夾中新增一個小檔案 `cove_pythonista.pth`。若使用虛擬環境，請在該環境內執行此指令。若要再次關閉這些模組，請執行 `python3 -m cove.pythonista --remove`。

若只想在單一腳本中啟用，在開頭加上這兩行即可達到相同效果：

```python
import cove.pythonista
cove.pythonista.activate()
```

## 主要差異

- **真正的 Python。** Cove 的 Python 是包含 pip 與終端機的 CPython。你的腳本可以在使用 Pythonista 模組的同時，搭配任何第三方套件。
- **沒有 `ui` 與 Pythonista 的 `scene`。** Cove 不包含 Pythonista 的 `ui` 模組及其 `scene` API。請改用 `dialogs` 與 `console` 顯示對話框，或透過 [ui.showWebPage](reference/ui.md#ui.showWebPage) 顯示你自己的網頁。匯入 `ui` 或 `scene` 會引發 `ImportError` 並附上簡短提示。
- **取消按鈕的行為與 Pythonista 相同。** 提示框的「取消」按鈕（`console.alert`、`input_alert` 等）會引發 `KeyboardInterrupt`。已取消的對話框（`list_dialog`、`form_dialog`、`date_dialog` 等）則會回傳 `None`。
- **圖片皆為 PIL 圖片。** 只要環境中有 Pillow，回傳圖片的函式就會像在 Pythonista 中一樣回傳 PIL 圖片（Cove Python 預設即包含 Pillow；在沒有 Pillow 的環境中則會回傳檔案的位元組）。
- **一次只能播放一個音效。** Cove 只有一個播放器，播放新音效時會取代正在播放的音效。
- **你自己的模組優先。** Python 會在最後才尋找 Pythonista 的模組名稱。如果你用 pip 安裝了同名套件（例如 `keyboard` 或 `sound`），或在腳本旁放了 `sound.py` 等檔案，Python 會優先使用你的版本。

## 各模組支援一覽

| Pythonista | 在 Cove 中可用 | 不支援的功能 |
| --- | --- | --- |
| `clipboard` | `get`、`set`、`get_image`、`set_image` | 索引大於 0 的 `get_image(idx)` |
| `console` | `alert`、`input_alert`、`password_alert`、`login_alert`、`hud_alert`、`clear`、`quicklook`、`open_in`、`show_image`、`secure_input`、`set_idle_timer_disabled`、`write_link`；`set_color`、`set_font`、`hide_output`、`show_activity`、`hide_activity` 不會執行任何動作 | `is_in_background` |
| `dialogs` | `list_dialog`、`form_dialog`、`text_dialog`、`edit_list_dialog`、`date_dialog`、`time_dialog`、`datetime_dialog`、`duration_dialog`、`share_text`、`share_url`、`share_image`、`pick_document`，以及來自 `console` 的提示框 | 表單欄位的 `tint_color` 與 `icon`（會被忽略） |
| `notification` | 支援延遲、日期觸發、重複（每小時、每日、每週、每月）、連結、按鈕與單張圖片的 `schedule`；`get_scheduled`、`cancel`、`cancel_all`、`remove_delivered`、`remove_all_delivered` | 位置觸發、含文字欄位的按鈕、每個按鈕各自對應不同連結、自訂音效（會播放預設音效） |
| `photos` | `pick_asset`、`pick_image`、`capture_image`、`save_image`、`get_assets`、`get_screenshots_album`、`get_recently_added_album`、`create_image_asset`、`get_image`；`Asset.get_image`、`get_image_data` | 其他相簿、編輯、隱藏、加入最愛或刪除照片、`get_ui_image`、中繼資料。`get_assets` 與相簿僅包含最新的 100 張照片 |
| `location` | `get_location`、`geocode`、`reverse_geocode`、`is_authorized`；支援 `start_updates` 與 `stop_updates` | `render_map_snapshot` |
| `motion` | `get_gravity`、`get_user_acceleration`、`get_attitude`、`get_magnetic_field`；支援 `start_updates` 與 `stop_updates` | 每次讀取約需十分之一秒 |
| `sound` | 搭配音效檔使用的 `play_effect`、`stop_effect`、`stop_all_effects`、`set_volume`、`Player`、指定長度的 `Recorder` | Pythonista 內建音效（`'arcade:Coin_1'`）、`pitch` 與 `pan`（會被忽略）、提早停止錄音、`Recorder.pause`、`meters`、`MIDIPlayer` |
| `speech` | `say`、`stop`、`is_speaking`、`recognize`、`get_synthesis_languages`、`get_recognition_languages` | |
| `contacts` | `get_all_people`、`find`、`get_person`、`add_person`、`remove_person`、`save`、`revert`、`get_all_groups`、`get_group`、`Group.get_members`；姓名、組織、職稱、電話、電子郵件、網址與生日 | 備忘錄、圖片、修改地址（可讀取）、姓名發音、稱謂與後綴、相關聯絡人姓名、社群檔案、建立或修改群組 |
| `reminders` | `get_reminders`、`get_all_calendars`、`get_default_calendar`、`get_calendar`、含 `save()` 的 `Reminder`、`delete_reminder`、單一含日期的 `Alarm` | 建立、重新命名或刪除列表、位置提醒、多個鬧鐘 |
| `keychain` | `get_password`、`set_password`、`delete_password`、`get_services`、`reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` 會開啟 Safari | Pythonista 內建瀏覽器 |
| `ui`、`scene`、`objc_util`、`appex`、`editor`、`keyboard`、`canvas`、`cb` | | 匯入時會提示可改用什麼方法 |

## 提示框與對話框

這段 Pythonista 腳本無需修改即可在 Cove 中執行：

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

在 `input_alert` 中點選「取消」會引發 `KeyboardInterrupt` 並停止腳本。關閉 `list_dialog` 則會回傳 `None`。

改用 Cove SDK 寫法時，「取消」永遠不會停止腳本：

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`、`text_dialog` 與 `edit_list_dialog` 會在工作表中顯示一個小型網頁。點選「完成」按鈕會回傳輸入的值，關閉工作表則會回傳 `None`。

## 照片與相機

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` 與 `photos.pick_image()` 使用系統照片選擇器，不需要權限。`get_assets()` 與 `get_screenshots_album()` 會在首次使用時請求照片圖庫存取權限。它們的資源是位於 `~/Cove SDK/Photos` 中的複本，因此你可以讀取，但無法編輯或刪除圖庫中的原始項目。

圖庫中最新的照片通常是 HEIC 格式，而 Pillow 無法開啟 HEIC。此時 `Asset.get_image()` 會提示這一點。來自 `pick_image()`、`pick_asset()` 與 `capture_image()` 的圖片則是 JPEG 格式。

## 音效與語音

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

在 Cove 中，`Recorder.record()` 需要指定秒數，且錄音會持續該長度：在結束前呼叫 `stop()` 會引發 `NotImplementedError`。`recorder.wait()` 是 Cove 新增的方法，會等待直到檔案儲存完成。

`play_effect()` 會播放你放在腳本旁的音效檔，例如 `.wav`、`.mp3` 或 `.m4a`。Cove 不包含 Pythonista 的內建音效。

## 通知

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

像 `pythonista3://Scripts/log.py?action=run&args=morning` 這樣的連結會成為一則通知，點選後會在 Cove 中執行 `Scripts/log.py`。該路徑是相對於 Cove 資料夾的路徑。其他連結則會依原樣開啟。

## 鑰匙圈、聯絡人與提醒事項

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

`keychain` 模組會將密碼儲存在與你的腳本透過 [data.keychain.set](reference/data.md#data.keychain.set) 儲存的密碼相同的位置。`contacts` 與 `reminders` 會在首次使用時請求存取權限，與 Pythonista 相同。在 Cove 中，聯絡人 ID 是文字而非數字。

## 從終端機存取個人資料

當終端機中的程式首次讀取剪貼簿、鑰匙圈或其他個人資料時，Cove 會詢問你一次是否允許終端機程式這麼做（請參閱[核心概念](concepts.md)）。

## 進階使用 Cove SDK

Pythonista 模組是將舊腳本快速移轉過來的捷徑。若要撰寫新腳本，`cove` 模組能做到更多事：行事曆、小工具、即時動態、捷徑、裝置端模型、天氣、地圖、健康、NFC 等。請從[快速入門](getting-started.md)開始，或在[參考文件](reference/index.md)中尋找任何方法。

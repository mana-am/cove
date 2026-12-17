# 从 Pythonista 迁移

Cove 内置了与 Pythonista 同名且功能一致的模块：`clipboard`、`console`、`dialogs`、`notification`、`photos`、`location`、`motion`、`sound`、`speech`、`contacts`、`reminders` 和 `keychain`。许多 Pythonista 脚本无需修改即可在 Cove 中直接运行。

这些模块基于 Cove SDK（`import cove`）构建，因此只要能运行 `import cove` 的地方都能使用它们。当遇到 Pythonista 支持但 Cove 暂不支持的功能时，对应函数会抛出 `NotImplementedError` 并提示替代方案，绝不会假装运行成功。

## 启用模块

在 Cove 的终端中运行一次以下命令：

```sh
python3 -m cove.pythonista
```

之后，所有 Python 脚本都可以直接 `import console`、`import dialogs` 等。只需将 Pythonista 脚本复制到 Cove 的文件夹中即可运行。

该命令会在你的 Python 包目录中添加一个名为 `cove_pythonista.pth` 的小文件。如果你使用的是虚拟环境，请在对应环境内运行该命令。如需重新关闭这些模块，请运行 `python3 -m cove.pythonista --remove`。

如果只想在单个脚本中使用，在脚本开头添加这两行代码即可：

```python
import cove.pythonista
cove.pythonista.activate()
```

## 主要差异

- **真正的 Python。** Cove 中的 Python 是带有 pip 和终端的 CPython。你的脚本可以与 Pythonista 模块一起使用任何第三方包。
- **没有 `ui` 和 Pythonista 的 `scene`。** Cove 中不包含 Pythonista 的 `ui` 模块及其 `scene` API。弹窗请使用 `dialogs` 和 `console`，或者通过 [ui.showWebPage](reference/ui.md#ui.showWebPage) 显示你自己的网页。导入 `ui` 或 `scene` 会抛出带有简短提示的 `ImportError`。
- **取消操作的行为与 Pythonista 一致。** 点击警告框的取消按钮（`console.alert`、`input_alert` 等）会抛出 `KeyboardInterrupt`。取消对话框（`list_dialog`、`form_dialog`、`date_dialog` 等）则会返回 `None`。
- **图像均为 PIL 图像。** 只要 Pillow 可用，返回图片的函数都会像 Pythonista 一样返回 PIL 图像（Cove Python 默认自带 Pillow；在没有 Pillow 的环境中，则会返回文件字节数据）。
- **同时只能播放一个声音。** Cove 只有一个播放器，新播放的声音会替换正在播放的声音。
- **优先加载你自己的模块。** Python 会最后查找 Pythonista 的模块名。如果你通过 pip 安装了同名包（例如 `keyboard` 或 `sound`），或者在脚本同级目录下放置了如 `sound.py` 的文件，Python 会优先使用你的模块。

## 模块支持详情

| Pythonista | Cove 中支持的功能 | 不支持的功能 |
| --- | --- | --- |
| `clipboard` | `get`、`set`、`get_image`、`set_image` | 索引大于 0 的 `get_image(idx)` |
| `console` | `alert`、`input_alert`、`password_alert`、`login_alert`、`hud_alert`、`clear`、`quicklook`、`open_in`、`show_image`、`secure_input`、`set_idle_timer_disabled`、`write_link`；`set_color`、`set_font`、`hide_output`、`show_activity`、`hide_activity` 不执行任何操作 | `is_in_background` |
| `dialogs` | `list_dialog`、`form_dialog`、`text_dialog`、`edit_list_dialog`、`date_dialog`、`time_dialog`、`datetime_dialog`、`duration_dialog`、`share_text`、`share_url`、`share_image`、`pick_document`，以及来自 `console` 的各类警告框 | 表单字段的 `tint_color` 和 `icon`（会被忽略） |
| `notification` | 支持延迟、日期触发器、重复（每小时、每天、每周、每月）、链接、按钮和单张图片的 `schedule`；`get_scheduled`、`cancel`、`cancel_all`、`remove_delivered`、`remove_all_delivered` | 位置触发器、带文本框的按钮、为每个按钮设置不同链接、自定义铃声（将播放默认铃声） |
| `photos` | `pick_asset`、`pick_image`、`capture_image`、`save_image`、`get_assets`、`get_screenshots_album`、`get_recently_added_album`、`create_image_asset`、`get_image`；`Asset.get_image`、`get_image_data` | 其他相簿，编辑、隐藏、收藏或删除照片，`get_ui_image`，元数据。`get_assets` 和相簿仅包含最新的 100 张照片 |
| `location` | `get_location`、`geocode`、`reverse_geocode`、`is_authorized`；支持调用 `start_updates` 和 `stop_updates` | `render_map_snapshot` |
| `motion` | `get_gravity`、`get_user_acceleration`、`get_attitude`、`get_magnetic_field`；支持调用 `start_updates` 和 `stop_updates` | 每次读取耗时约十分之一秒 |
| `sound` | 使用声音文件的 `play_effect`、`stop_effect`、`stop_all_effects`、`set_volume`、`Player`、指定时长的 `Recorder` | Pythonista 内置音效（`'arcade:Coin_1'`）、`pitch` 和 `pan`（会被忽略）、提前停止录音、`Recorder.pause`、`meters`、`MIDIPlayer` |
| `speech` | `say`、`stop`、`is_speaking`、`recognize`、`get_synthesis_languages`、`get_recognition_languages` | |
| `contacts` | `get_all_people`、`find`、`get_person`、`add_person`、`remove_person`、`save`、`revert`、`get_all_groups`、`get_group`、`Group.get_members`；姓名、公司、职位、电话、电子邮件、网址和生日 | 备注、照片、修改地址（支持读取）、拼音姓名、前缀和后缀、关联人、社交资料、创建或修改群组 |
| `reminders` | `get_reminders`、`get_all_calendars`、`get_default_calendar`、`get_calendar`、带 `save()` 的 `Reminder`、`delete_reminder`、单个带日期的 `Alarm` | 创建、重命名或删除列表，位置提醒，多个闹钟 |
| `keychain` | `get_password`、`set_password`、`delete_password`、`get_services`、`reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` 会打开 Safari | Pythonista 内置浏览器 |
| `ui`、`scene`、`objc_util`、`appex`、`editor`、`keyboard`、`canvas`、`cb` | | 导入时会提示替代方案 |

## 警告框与对话框

这段 Pythonista 脚本无需修改即可在 Cove 中运行：

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

在 `input_alert` 中轻点取消会抛出 `KeyboardInterrupt` 并停止脚本。关闭 `list_dialog` 则会返回 `None`。

使用 Cove SDK 实现相同功能时，取消操作绝不会中断脚本：

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`、`text_dialog` 和 `edit_list_dialog` 会在弹窗中显示一个小网页。点击完成按钮会返回输入的值，关闭弹窗则返回 `None`。

## 照片与相机

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` 和 `photos.pick_image()` 使用系统照片选择器，无需额外权限。`get_assets()` 和 `get_screenshots_album()` 会在首次调用时请求访问照片图库。它们返回的资源是存放在 `~/Cove SDK/Photos` 中的副本，因此你可以读取它们，但无法在图库中编辑或删除原图。

图库中最新的照片通常是 HEIC 格式，而 Pillow 无法打开 HEIC。此时 `Asset.get_image()` 会给出相应提示。通过 `pick_image()`、`pick_asset()` 和 `capture_image()` 获取的图片均为 JPEG 格式。

## 声音与语音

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

在 Cove 中，`Recorder.record()` 需要指定录音时长（秒），录音会持续该时长：在结束前调用 `stop()` 会抛出 `NotImplementedError`。`recorder.wait()` 是 Cove 新增的方法，用于等待文件保存完成。

`play_effect()` 用于播放声音文件，例如放在脚本同级目录下的 `.wav`、`.mp3` 或 `.m4a` 文件。Cove 不包含 Pythonista 的内置音效。

## 通知

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

类似 `pythonista3://Scripts/log.py?action=run&args=morning` 的链接会变成一条通知，轻点即可在 Cove 中运行 `Scripts/log.py`。路径基于 Cove 的文件夹。其他链接则会按原样打开。

## 钥匙串、通讯录与提醒事项

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

`keychain` 模块将密码保存在与脚本通过 [data.keychain.set](reference/data.md#data.keychain.set) 保存的数据相同的位置。`contacts` 和 `reminders` 会在首次使用时请求权限，与 Pythonista 一致。在 Cove 中，联系人 ID 是文本而不是数字。

## 在终端中访问个人数据

当终端中的程序首次读取剪贴板、钥匙串或其他个人数据时，Cove 会询问你一次是否允许终端程序执行该操作（参见[核心概念](concepts.md)）。

## 进阶使用 Cove SDK

Pythonista 模块是快速迁移旧脚本的捷径。对于新脚本，`cove` 模块能实现更多功能：日历、小组件、实时活动、快捷指令、设备端模型、天气、地图、健康、NFC 等。你可以从[快速入门](getting-started.md)开始，或在[参考文档](reference/index.md)中查找任何方法。

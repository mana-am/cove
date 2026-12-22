# Pythonista에서 넘어오기

Cove에는 Pythonista와 같은 이름과 함수를 가진 모듈인 `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders`, `keychain`이 있습니다. 많은 Pythonista 스크립트가 Cove에서 수정 없이 그대로 실행됩니다.

이 모듈들은 Cove SDK(`import cove`)를 기반으로 만들어졌으므로 `import cove`가 동작하는 곳이라면 어디서나 작동합니다. Pythonista에서는 되지만 Cove에서 할 수 없는 기능의 경우, 함수가 `NotImplementedError`를 발생시키고 대신 무엇을 써야 하는지 알려줍니다. 되는 척하며 그냥 넘어가지 않습니다.

## 활성화하기

Cove의 터미널에서 다음 명령어를 한 번 실행하세요:

```sh
python3 -m cove.pythonista
```

그때부터 모든 Python 스크립트에서 `import console`, `import dialogs` 등을 사용할 수 있습니다. Pythonista 스크립트를 Cove 폴더에 복사해서 실행해 보세요.

이 명령어는 Python의 packages 폴더에 `cove_pythonista.pth`라는 작은 파일을 추가합니다. 가상 환경에서는 해당 환경 안에서 실행하세요. 모듈을 다시 끄려면 `python3 -m cove.pythonista --remove`를 실행하면 됩니다.

단일 스크립트에서만 사용하려면 맨 위에 다음 두 줄을 추가해도 똑같이 동작합니다:

```python
import cove.pythonista
cove.pythonista.activate()
```

## 주요 차이점

- **진짜 Python.** Cove의 Python은 pip와 터미널을 갖춘 CPython입니다. 스크립트에서 Pythonista 모듈과 함께 어떤 패키지든 사용할 수 있습니다.
- **`ui`와 Pythonista `scene` 미지원.** Pythonista의 `ui` 모듈과 `scene` API는 Cove에 없습니다. 대화 상자에는 `dialogs`와 `console`을 사용하거나, [ui.showWebPage](reference/ui.md#ui.showWebPage)로 직접 웹 페이지를 띄우세요. `ui`나 `scene`을 import하면 짧은 안내와 함께 `ImportError`가 발생합니다.
- **취소는 Pythonista와 동일하게 동작합니다.** 알림의 취소 버튼(`console.alert`, `input_alert` 등)은 `KeyboardInterrupt`를 발생시킵니다. 취소된 대화 상자(`list_dialog`, `form_dialog`, `date_dialog` 등)는 `None`을 반환합니다.
- **이미지는 PIL 이미지입니다.** 사진을 반환하는 함수는 Pillow를 사용할 수 있는 경우 Pythonista와 마찬가지로 PIL 이미지를 반환합니다(Cove Python에는 Pillow가 기본 포함되어 있으며, Pillow가 없는 환경에서는 파일의 바이트를 반환합니다).
- **한 번에 하나의 사운드만 재생됩니다.** Cove에는 플레이어가 하나뿐입니다. 새 사운드를 재생하면 현재 재생 중인 사운드가 대체됩니다.
- **사용자 모듈이 우선합니다.** Python은 다른 모든 경로를 찾은 뒤 마지막에 Pythonista의 이름을 찾습니다. pip로 같은 이름의 패키지(예: `keyboard` 또는 `sound`)를 설치하거나 스크립트 옆에 `sound.py` 같은 파일을 두면 Python은 사용자 모듈을 사용합니다.

## 전체 모듈 목록

| Pythonista | Cove에서 지원 | 지원하지 않는 기능 |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | 0보다 큰 인덱스를 사용하는 `get_image(idx)` |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity`는 아무 동작도 하지 않음 | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, 그리고 `console`의 알림들 | 폼 필드의 `tint_color`와 `icon` (무시됨) |
| `notification` | 지연 시간, 날짜 트리거, 반복(매시간, 매일, 매주, 매월), 링크, 버튼, 사진 1장을 포함한 `schedule`; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | 위치 트리거, 텍스트 필드가 있는 버튼, 버튼별 다른 링크, 사용자 지정 사운드(기본 사운드가 재생됨) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | 기타 앨범, 사진 편집/가리기/즐겨찾기/삭제, `get_ui_image`, 메타데이터. `get_assets`와 앨범은 최신 사진 100장을 보관함 |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates`와 `stop_updates`는 허용됨 | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates`와 `stop_updates`는 허용됨 | 각 측정에 약 0.1초가 걸림 |
| `sound` | 사운드 파일을 사용하는 `play_effect`, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, 길이를 지정하는 `Recorder` | Pythonista 기본 내장 사운드(`'arcade:Coin_1'`), `pitch`와 `pan` (무시됨), 녹음 조기 중지, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; 이름, 조직, 직책, 전화번호, 이메일, 웹 주소, 생일 | 메모, 사진, 주소 수정(읽기는 가능), 발음 이름, 접두사 및 접미사, 관련 이름, 소셜 프로필, 그룹 생성 또는 수정 |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `save()`가 있는 `Reminder`, `delete_reminder`, 날짜가 있는 `Alarm` 1개 | 목록 생성/이름 변경/삭제, 위치 알람, 2개 이상의 알람 |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)`은 Safari를 엽니다 | Pythonista 내장 브라우저 |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | import 시 대신 사용할 기능을 안내함 |

## 알림 및 대화 상자

이 Pythonista 스크립트는 Cove에서 수정 없이 실행됩니다:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert`에서 취소를 누르면 `KeyboardInterrupt`가 발생해 스크립트가 중지됩니다. `list_dialog`를 닫으면 `None`을 반환합니다.

Cove SDK로 똑같이 구현하면 취소를 눌러도 스크립트가 중지되지 않습니다:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog`, `edit_list_dialog`는 시트 안에 작은 웹 페이지를 띄웁니다. 완료 버튼을 누르면 값을 반환하고, 시트를 닫으면 `None`을 반환합니다.

## 사진 및 카메라

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()`과 `photos.pick_image()`는 권한이 필요 없는 시스템 사진 선택기를 사용합니다. `get_assets()`와 `get_screenshots_album()`은 처음 호출할 때 사진 보관함 접근 권한을 요청합니다. 이 에셋들은 `~/Cove SDK/Photos`에 복사본으로 저장되므로 읽을 수는 있지만, 보관함에서 직접 편집하거나 삭제할 수는 없습니다.

보관함의 최신 사진은 HEIC 형식인 경우가 많으며 Pillow는 HEIC를 열 수 없습니다. 이 경우 `Asset.get_image()`가 해당 내용을 안내합니다. `pick_image()`, `pick_asset()`, `capture_image()`로 가져온 사진은 JPEG입니다.

## 사운드 및 음성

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

Cove에서 `Recorder.record()`는 초 단위의 길이를 지정해야 하며, 그 시간 동안 녹음이 진행됩니다. 끝나기 전에 `stop()`을 호출하면 `NotImplementedError`가 발생합니다. `recorder.wait()`는 Cove에서 추가된 메서드로, 파일이 저장될 때까지 기다립니다.

`play_effect()`는 스크립트 옆에 둔 `.wav`, `.mp3`, `.m4a` 같은 사운드 파일을 재생합니다. Pythonista의 기본 내장 사운드는 Cove에 없습니다.

## 알림

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning`과 같은 링크는 알림을 탭했을 때 Cove에서 `Scripts/log.py`를 실행하도록 변환됩니다. 경로는 Cove 폴더를 기준으로 합니다. 그 외의 링크는 그대로 열립니다.

## 키체인, 연락처 및 미리 알림

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

keychain 모듈은 [data.keychain.set](reference/data.md#data.keychain.set)으로 저장한 비밀번호와 같은 곳에 비밀번호를 보관합니다. `contacts`와 `reminders`는 Pythonista와 마찬가지로 처음 사용할 때 접근 권한을 요청합니다. Cove에서 연락처 ID는 숫자가 아니라 텍스트입니다.

## 터미널에서 개인 데이터 접근

터미널의 프로그램이 클립보드, 키체인 또는 기타 개인 데이터에 처음 접근할 때, Cove는 터미널 프로그램의 접근을 허용할지 한 번 물어봅니다([개념](concepts.md) 참고).

## Cove SDK로 넘어가기

Pythonista 모듈은 기존 스크립트를 빠르게 옮겨오는 좋은 방법입니다. 새 스크립트에서는 `cove` 모듈로 캘린더, 위젯, 실시간 현황, 단축어, 온디바이스 모델, 날씨, 지도, 건강, NFC 등 더 많은 기능을 사용할 수 있습니다. [시작하기](getting-started.md)부터 살펴보거나 [레퍼런스](reference/index.md)에서 원하는 메서드를 찾아보세요.

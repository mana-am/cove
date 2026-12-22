# Переход с Pythonista

В Cove есть модули с такими же именами и функциями, как в Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` и `keychain`. Многие скрипты для Pythonista работают в Cove без изменений.

Эти модули построены на базе Cove SDK (`import cove`), поэтому они работают везде, где работает `import cove`. Если Pythonista умеет что-то, чего не умеет Cove, функция выбрасывает `NotImplementedError` и подсказывает, что использовать вместо неё. Она никогда не делает вид, что работает.

## Как включить

Выполните эту команду один раз в терминале Cove:

```sh
python3 -m cove.pythonista
```

После этого любой Python-скрипт сможет выполнять `import console`, `import dialogs` и так далее. Скопируйте скрипт из Pythonista в папку Cove и запустите его.

Команда добавляет небольшой файл `cove_pythonista.pth` в папку с пакетами Python. В виртуальном окружении запускайте её внутри этого окружения. Чтобы снова отключить модули, выполните `python3 -m cove.pythonista --remove`.

Для одного скрипта то же самое делают две строки в начале файла:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Основные отличия

- **Настоящий Python.** Python в Cove — это CPython с pip и терминалом. Ваш скрипт может использовать любые пакеты наряду с модулями Pythonista.
- **Нет `ui` и `scene` из Pythonista.** Модуль `ui` и API `scene` из Pythonista в Cove отсутствуют. Для диалогов используйте `dialogs` и `console`, либо покажите собственную веб-страницу с помощью [ui.showWebPage](reference/ui.md#ui.showWebPage). Импорт `ui` или `scene` выбрасывает `ImportError` с короткой подсказкой.
- **Отмена работает так же, как в Pythonista.** Кнопка отмены в окне предупреждения (`console.alert`, `input_alert` ...) выбрасывает `KeyboardInterrupt`. Отменённый диалог (`list_dialog`, `form_dialog`, `date_dialog` ...) возвращает `None`.
- **Изображения — это объекты PIL.** Функции, возвращающие картинку, отдают изображение PIL, как в Pythonista, если доступна библиотека Pillow (в Cove Python она включена по умолчанию; в окружении без Pillow возвращаются байты файла).
- **Один звук за раз.** В Cove один плеер. Новый звук заменяет тот, который играет сейчас.
- **Ваши собственные модули в приоритете.** Python ищет имена Pythonista в последнюю очередь, после всего остального. Если вы установите через pip пакет с таким же именем (например, `keyboard` или `sound`) или положите рядом со скриптом файл вроде `sound.py`, Python использует ваш вариант.

## Все модули

| Pythonista | Работает в Cove | Не работает |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` с индексом больше 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` ничего не делают | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, а также предупреждения из `console` | `tint_color` и `icon` у полей формы (игнорируются) |
| `notification` | `schedule` с задержкой, триггером по дате, повторами (каждый час, день, неделю, месяц), ссылкой, кнопками и одной картинкой; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | триггеры по геопозиции, кнопки с текстовым полем, разные ссылки для разных кнопок, свои звуки (играет звук по умолчанию) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | другие альбомы, редактирование, скрытие, добавление в избранное или удаление фото, `get_ui_image`, метаданные. `get_assets` и альбомы содержат 100 новейших фото |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` и `stop_updates` принимаются | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` и `stop_updates` принимаются | каждое считывание занимает около десятой доли секунды |
| `sound` | `play_effect` со звуковым файлом, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` с длительностью | встроенные звуки Pythonista (`'arcade:Coin_1'`), `pitch` и `pan` (игнорируются), досрочная остановка записи, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; имена, организация, должность, телефоны, email, веб-адреса и дни рождения | заметки, фотографии, изменение адресов (их можно только читать), фонетические имена, префиксы и суффиксы, связанные имена, профили соцсетей, создание или изменение групп |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` с `save()`, `delete_reminder`, одно напоминание `Alarm` с датой | создание, переименование или удаление списков, напоминания по геопозиции, больше одного `Alarm` |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` открывает Safari | встроенный браузер Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | при импорте подсказывают, что использовать вместо них |

## Предупреждения и диалоги

Этот скрипт для Pythonista работает в Cove без изменений:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Нажатие «Отменить» в `input_alert` выбрасывает `KeyboardInterrupt` и останавливает скрипт. Закрытие `list_dialog` возвращает `None`.

То же самое с Cove SDK, где отмена никогда не останавливает скрипт:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` и `edit_list_dialog` открывают небольшую веб-страницу во всплывающем листе. Кнопка «Готово» возвращает значения, а закрытие листа возвращает `None`.

## Фото и камера

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` и `photos.pick_image()` используют системный выбор фото, который не требует разрешений. `get_assets()` и `get_screenshots_album()` при первом вызове запрашивают доступ к медиатеке. Их объекты — это копии в `~/Cove SDK/Photos`, поэтому их можно читать, но нельзя редактировать или удалять в самой медиатеке.

Новейшие фото в медиатеке часто имеют формат HEIC, а Pillow не умеет открывать HEIC. В этом случае `Asset.get_image()` сообщит об этом. Снимки из `pick_image()`, `pick_asset()` и `capture_image()` имеют формат JPEG.

## Звук и речь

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

В Cove методу `Recorder.record()` нужна длительность в секундах, и запись длится ровно столько времени: вызов `stop()` до конца записи выбрасывает `NotImplementedError`. `recorder.wait()` — это дополнение Cove: метод ждёт, пока файл сохранится.

`play_effect()` воспроизводит звуковой файл, например `.wav`, `.mp3` или `.m4a`, который вы положили рядом со скриптом. Встроенных звуков Pythonista в Cove нет.

## Уведомления

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Ссылка вроде `pythonista3://Scripts/log.py?action=run&args=morning` превращается в уведомление, которое при нажатии запускает `Scripts/log.py` в Cove. Путь берётся из папки Cove. Любая другая ссылка открывается как есть.

## Связка ключей, контакты и напоминания

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Модуль `keychain` хранит пароли рядом с теми, которые ваши скрипты сохраняют через [data.keychain.set](reference/data.md#data.keychain.set). `contacts` и `reminders` запрашивают доступ при первом обращении, как в Pythonista. В Cove идентификаторы контактов — это текст, а не числа.

## Личные данные из терминала

Когда программа в терминале впервые читает буфер обмена, Связку ключей или другие личные данные, Cove один раз спрашивает, разрешить ли терминальным программам это делать (см. [Основные понятия](concepts.md)).

## Переход на Cove SDK

Модули Pythonista — быстрый способ перенести старые скрипты. Для новых скриптов модуль `cove` умеет больше: календари, виджеты, Эфир активности, Команды, встроенная модель, погода, карты, Здоровье, NFC и многое другое. Начните с раздела [Начало работы](getting-started.md) или найдите нужный метод в [справочнике](reference/index.md).

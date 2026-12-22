# Перехід із Pythonista

У Cove є модулі з назвами та функціями Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` і `keychain`. Багато скриптів Pythonista працюють у Cove без змін.

Ці модулі побудовані на базі Cove SDK (`import cove`), тож вони працюють скрізь, де працює `import cove`. Якщо Pythonista вміє те, чого не може Cove, функція викликає `NotImplementedError` і підказує, що використати натомість. Вона ніколи не вдає, що працює.

## Увімкнення модулів

Виконайте один раз у терміналі Cove:

```sh
python3 -m cove.pythonista
```

Після цього кожен скрипт Python зможе виконувати `import console`, `import dialogs` тощо. Скопіюйте скрипт Pythonista до папки Cove і запустіть його.

Команда додає невеликий файл `cove_pythonista.pth` до папки пакетів вашого Python. У віртуальному середовищі виконайте її всередині цього середовища. Щоб знову вимкнути модулі, виконайте `python3 -m cove.pythonista --remove`.

Для окремого скрипта те саме зроблять два рядки на початку:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Основні відмінності

- **Справжній Python.** Python у Cove — це CPython із pip та терміналом. Ваш скрипт може використовувати будь-які пакети поруч із модулями Pythonista.
- **Без `ui` та `scene` із Pythonista.** Модуль `ui` та його API `scene` із Pythonista відсутні в Cove. Використовуйте `dialogs` і `console` для діалогів або показуйте власну вебсторінку через [ui.showWebPage](reference/ui.md#ui.showWebPage). Імпорт `ui` або `scene` викликає `ImportError` із короткою підказкою.
- **Скасування працює як у Pythonista.** Кнопка «Скасувати» у сповіщенні (`console.alert`, `input_alert` ...) викликає `KeyboardInterrupt`. Скасований діалог (`list_dialog`, `form_dialog`, `date_dialog` ...) повертає `None`.
- **Зображення є зображеннями PIL.** Функції, які повертають картинку, видають зображення PIL, як у Pythonista, якщо доступний Pillow (Cove Python містить Pillow одразу; у середовищі без Pillow вони повертають байти файлу).
- **Один звук одночасно.** У Cove один плеєр. Новий звук замінює той, що відтворюється зараз.
- **Ваші власні модулі мають пріоритет.** Python шукає назви Pythonista в останню чергу, після всього іншого. Якщо ви встановите через pip пакет із такою самою назвою (наприклад, `keyboard` чи `sound`) або покладете файл на кшталт `sound.py` поруч зі скриптом, Python використає ваш.

## Усі модулі

| Pythonista | Працює в Cove | Не працює |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` з індексом більше 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` нічого не роблять | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` і сповіщення з `console` | `tint_color` та `icon` полів форми (ігноруються) |
| `notification` | `schedule` із затримкою, тригером дати, повторами (щогодини, щодня, щотижня, щомісяця), посиланням, кнопками й одним зображенням; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | тригери геопозиції, кнопки з текстовим полем, різні посилання для кнопок, власні звуки (грає стандартний звук) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | інші альбоми, редагування, приховування, додавання до улюблених чи видалення фото, `get_ui_image`, метадані. `get_assets` та альбоми містять 100 найновіших фото |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` і `stop_updates` приймаються | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` і `stop_updates` приймаються | кожне зчитування триває близько десятої частки секунди |
| `sound` | `play_effect` зі звуковим файлом, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` із тривалістю | вбудовані звуки Pythonista (`'arcade:Coin_1'`), `pitch` і `pan` (ігноруються), дострокова зупинка запису, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; імена, організація, посада, телефони, е-пошта, вебадреси та дні народження | нотатки, фото, зміна адрес (їх можна читати), фонетичні імена, префікси та суфікси, пов’язані імена, профілі соцмереж, створення чи зміна груп |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` із `save()`, `delete_reminder`, один `Alarm` із датою | створення, перейменування чи видалення списків, нагадування за геопозицією, більше одного сигналу |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` відкриває Safari | вбудований браузер Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | імпорт підказує, що використати натомість |

## Сповіщення та діалоги

Цей скрипт Pythonista працює в Cove без змін:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Натискання «Скасувати» в `input_alert` викликає `KeyboardInterrupt` і зупиняє скрипт. Закриття `list_dialog` повертає `None`.

Те саме з Cove SDK, де скасування ніколи не зупиняє скрипт:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` і `edit_list_dialog` показують невелику вебсторінку на аркуші. Кнопка «Готово» повертає значення, а закриття аркуша повертає `None`.

## Фото та камера

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` і `photos.pick_image()` використовують системний засіб вибору фото, якому не потрібен дозвіл. `get_assets()` і `get_screenshots_album()` уперше запитують доступ до медіатеки. Їхні ресурси — це копії в `~/Cove SDK/Photos`, тож ви можете їх читати, але не редагувати чи видаляти в медіатеці.

Найновіші фото в медіатеці часто мають формат HEIC, а Pillow не може відкривати HEIC. Тоді `Asset.get_image()` повідомляє про це. Зображення з `pick_image()`, `pick_asset()` і `capture_image()` мають формат JPEG.

## Звук і мовлення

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

`Recorder.record()` у Cove потребує тривалості в секундах, і запис триває саме стільки часу: `stop()` до завершення викликає `NotImplementedError`. `recorder.wait()` — це доповнення Cove: воно чекає, доки файл буде збережено.

`play_effect()` відтворює звуковий файл, як-от `.wav`, `.mp3` або `.m4a`, який ви поклали поруч зі скриптом. Вбудованих звуків Pythonista в Cove немає.

## Сповіщення

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Посилання на кшталт `pythonista3://Scripts/log.py?action=run&args=morning` стає сповіщенням, яке після натискання запускає `Scripts/log.py` у Cove. Шлях береться з папки Cove. Будь-яке інше посилання відкривається як є.

## В’язка ключів, контакти та нагадування

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Модуль `keychain` зберігає свої паролі поруч із тими, які ваші скрипти зберігають через [data.keychain.set](reference/data.md#data.keychain.set). `contacts` і `reminders` уперше запитують доступ, як у Pythonista. У Cove ідентифікатори контактів текстові, а не числові.

## Особисті дані з термінала

Коли програма в терміналі вперше читає буфер обміну, В’язку ключів або інші особисті дані, Cove один раз запитує вас, чи дозволено програмам термінала це робити (див. [Концепції](concepts.md)).

## Перехід на Cove SDK

Модулі Pythonista — це швидкий спосіб перенести старі скрипти. Для нових скриптів модуль `cove` уміє більше: календарі, віджети, Інтерактивні дії, Швидкі команди, модель на пристрої, погода, карти, Здоров’я, NFC тощо. Почніть із розділу [Початок роботи](getting-started.md) або знайдіть будь-який метод у [довіднику](reference/index.md).

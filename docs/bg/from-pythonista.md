# Преминаване от Pythonista

Cove има модули с имената и функциите на тези в Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` и `keychain`. Много скриптове от Pythonista работят в Cove без промяна.

Тези модули са изградени върху Cove SDK (`import cove`), така че работят навсякъде, където работи `import cove`. Когато Pythonista може да направи нещо, което Cove не може, функцията извежда `NotImplementedError` и казва какво да използвате вместо това. Никога не се преструва, че работи.

## Включете ги

Изпълнете това веднъж в терминала на Cove:

```sh
python3 -m cove.pythonista
```

От този момент нататък всеки Python скрипт може да използва `import console`, `import dialogs` и останалите. Копирайте скрипт от Pythonista в папката на Cove и го стартирайте.

Командата добавя малък файл, `cove_pythonista.pth`, към папката с пакети на вашия Python. Във виртуална среда я изпълнете вътре в самата среда. За да изключите модулите отново, изпълнете `python3 -m cove.pythonista --remove`.

За отделен скрипт два реда в началото правят същото:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Основните разлики

- **Истински Python.** Python в Cove е CPython с pip и терминал. Скриптът ви може да използва всеки пакет редом с модулите на Pythonista.
- **Няма `ui` и няма `scene` на Pythonista.** Модулът `ui` на Pythonista и неговият `scene` API не са налични в Cove. Използвайте `dialogs` и `console` за диалогови прозорци или покажете своя собствена уеб страница с [ui.showWebPage](reference/ui.md#ui.showWebPage). Импортирането на `ui` или `scene` извежда `ImportError` с кратка подсказка.
- **Отказът работи както в Pythonista.** Бутонът за отказ на предупреждение (`console.alert`, `input_alert` ...) извежда `KeyboardInterrupt`. Отменен диалогов прозорец (`list_dialog`, `form_dialog`, `date_dialog` ...) връща `None`.
- **Изображенията са PIL изображения.** Функциите, които връщат снимка, дават PIL изображение, както в Pythonista, винаги когато Pillow е наличен (Cove Python включва Pillow по подразбиране; в среда без Pillow те дават байтовете на файла).
- **Един звук наведнъж.** Cove има един плейър. Новият звук замества този, който се възпроизвежда в момента.
- **Вашите собствени модули са с предимство.** Python търси имената на Pythonista последни, след всичко останало. Ако инсталирате пакет с pip, който има същото име (например `keyboard` или `sound`), или държите файл като `sound.py` до скрипта си, Python използва вашия.

## Всеки модул

| Pythonista | Работи в Cove | Не работи |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` с индекс над 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` не правят нищо | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` и предупрежденията от `console` | `tint_color` и `icon` на полетата във форми (игнорират се) |
| `notification` | `schedule` със закъснение, тригер по дата, повторения (на час, дневно, седмично, месечно), връзка, бутони и една снимка; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | тригери за местоположение, бутони с текстово поле, различна връзка за всеки бутон, персонализирани звуци (възпроизвежда се звукът по подразбиране) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | други албуми, редактиране, скриване, добавяне в любими или изтриване на снимки, `get_ui_image`, метаданни. `get_assets` и албумите съдържат най-новите 100 снимки |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` и `stop_updates` се приемат | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` и `stop_updates` се приемат | всяко отчитане отнема около десета от секундата |
| `sound` | `play_effect` със звуков файл, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` с продължителност | вградените звуци на Pythonista (`'arcade:Coin_1'`), `pitch` и `pan` (игнорират се), ранно спиране на запис, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; имена, организация, длъжност, телефони, имейли, уеб адреси и рождени дни | бележки, снимки, промяна на адреси (могат да се четат), фонетични имена, представки и наставки, свързани имена, социални профили, създаване или промяна на групи |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` със `save()`, `delete_reminder`, един `Alarm` с дата | създаване, преименуване или изтриване на списъци, аларми за местоположение, повече от една аларма |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` отваря Safari | вграденият браузър на Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | импортирането им казва какво да използвате вместо това |

## Предупреждения и диалогови прозорци

Този скрипт от Pythonista работи в Cove без промяна:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Докосването на Cancel в `input_alert` извежда `KeyboardInterrupt` и спира скрипта. Затварянето на `list_dialog` връща `None`.

Същото с Cove SDK, където отказът никога не спира скрипта:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` и `edit_list_dialog` показват малка уеб страница в лист. Бутонът Done връща стойностите, а затварянето на листа връща `None`.

## Снимки и камера

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` и `photos.pick_image()` използват системния инструмент за избор на снимки, който не изисква разрешение. `get_assets()` и `get_screenshots_album()` искат достъп до фотобиблиотеката при първото извикване. Техните ресурси са копия в `~/Cove SDK/Photos`, така че можете да ги четете, но не и да ги редактирате или изтривате в библиотеката.

Най-новите снимки в библиотеката често са HEIC, а Pillow не може да отваря HEIC. Тогава `Asset.get_image()` съобщава за това. Снимките от `pick_image()`, `pick_asset()` и `capture_image()` са JPEG.

## Звук и реч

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

`Recorder.record()` изисква продължителност в секунди в Cove и записът продължава толкова дълго: `stop()` преди края извежда `NotImplementedError`. `recorder.wait()` е добавка в Cove: изчаква, докато файлът бъде запазен.

`play_effect()` възпроизвежда звуков файл, като например `.wav`, `.mp3` или `.m4a`, който сте поставили до скрипта си. Вградените звуци на Pythonista ги няма в Cove.

## Известия

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Връзка като `pythonista3://Scripts/log.py?action=run&args=morning` се превръща в известие, което стартира `Scripts/log.py` в Cove при докосване. Пътят се взема от папката на Cove. Всяка друга връзка се отваря така, както е.

## Ключодържател, контакти и напомняния

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Модулът keychain пази паролите си до тези, които скриптовете ви запазват с [data.keychain.set](reference/data.md#data.keychain.set). `contacts` и `reminders` искат достъп при първото извикване, както в Pythonista. В Cove идентификаторите на контактите са текст, а не числа.

## Лични данни от терминала

Първия път, когато програма в терминала чете клипборда, ключодържателя или други лични данни, Cove ви пита еднократно дали програмите в терминала могат да правят това (вижте [Концепции](concepts.md)).

## Преминаване към Cove SDK

Модулите на Pythonista са бърз начин да пренесете стари скриптове. За нови скриптове модулът `cove` може да прави повече: календари, уиджети, Активности на живо, Преки пътища, модела на устройството, времето, карти, Health, NFC и др. Започнете с [Първи стъпки](getting-started.md) или намерете всеки метод в [справочника](reference/index.md).

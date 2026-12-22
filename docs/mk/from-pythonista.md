# Преминување од Pythonista

Cove има модули со имињата и функциите од Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` и `keychain`. Многу Pythonista скрипти работат во Cove без никакви промени.

Овие модули се изградени врз Cove SDK (`import cove`), па работат секаде каде што работи `import cove`. Кога Pythonista може да направи нешто што Cove не може, функцијата подигнува `NotImplementedError` и кажува што да употребите наместо тоа. Никогаш не се преправа дека работи.

## Вклучете ги

Извршете го ова еднаш во терминалот на Cove:

```sh
python3 -m cove.pythonista
```

Оттогаш, секоја Python скрипта може да прави `import console`, `import dialogs` и останатото. Копирајте Pythonista скрипта во папката на Cove и извршете ја.

Наредбата додава мала датотека, `cove_pythonista.pth`, во папката со пакети на вашиот Python. Во виртуелна околина, извршете ја внатре во околината. За повторно да ги исклучите модулите, извршете `python3 -m cove.pythonista --remove`.

За една скрипта, две линии на почетокот го прават истото:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Главните разлики

- **Вистински Python.** Python во Cove е CPython со pip и терминал. Вашата скрипта може да користи кој било пакет заедно со модулите на Pythonista.
- **Нема `ui` и нема Pythonista `scene`.** Модулот `ui` на Pythonista и неговиот `scene` API не се во Cove. Користете `dialogs` и `console` за дијалози или прикажете своја веб-страница со [ui.showWebPage](reference/ui.md#ui.showWebPage). Увезувањето на `ui` или `scene` подигнува `ImportError` со краток совет.
- **Откажувањето работи како во Pythonista.** Копчето Cancel на предупредување (`console.alert`, `input_alert` ...) подигнува `KeyboardInterrupt`. Откажан дијалог (`list_dialog`, `form_dialog`, `date_dialog` ...) враќа `None`.
- **Сликите се PIL слики.** Функциите што враќаат слика даваат PIL слика, како во Pythonista, секогаш кога е достапен Pillow (Cove Python го вклучува Pillow веднаш; во околина без Pillow тие ги даваат бајтите на датотеката).
- **Еден звук истовремено.** Cove има еден плеер. Нов звук го заменува оној што моментално свири.
- **Вашите модули се на прво место.** Python ги бара имињата на Pythonista последни, по сè друго. Ако инсталирате пакет со pip што го има истото име (на пример `keyboard` или `sound`), или чувате датотека како `sound.py` до вашата скрипта, Python го користи вашиот.

## Секој модул

| Pythonista | Работи во Cove | Не работи |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` со индекс поголем од 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` не прават ништо | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, и предупредувањата од `console` | `tint_color` и `icon` на полињата во форма (се игнорираат) |
| `notification` | `schedule` со доцнење, активирач на датум, повторувања (на час, дневно, неделно, месечно), врска, копчиња и една слика; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | активирачи за локација, копчиња со поле за текст, различна врска по копче, сопствени звуци (свири стандардниот звук) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | други албуми, уредување, криење, додавање во омилени или бришење фотографии, `get_ui_image`, метаподатоци. `get_assets` и албумите ги чуваат најновите 100 фотографии |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` и `stop_updates` се прифатени | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` и `stop_updates` се прифатени | секое читање трае околу една десетинка од секундата |
| `sound` | `play_effect` со звучна датотека, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` со времетраење | вградените звуци на Pythonista (`'arcade:Coin_1'`), `pitch` и `pan` (се игнорираат), рано запирање на снимање, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; имиња, организација, работно место, телефони, е-пошта, веб-адреси и родендени | белешки, слики, менување адреси (можат да се читаат), фонетски имиња, префикси и суфикси, поврзани имиња, социјални профили, правење или менување групи |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` со `save()`, `delete_reminder`, еден `Alarm` со датум | правење, преименување или бришење списоци, аларми за локација, повеќе од еден аларм |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` го отвора Safari | вградениот прелистувач на Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | нивното увезување кажува што да употребите наместо тоа |

## Предупредувања и дијалози

Оваа Pythonista скрипта работи во Cove без промена:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Допирањето на Cancel во `input_alert` подигнува `KeyboardInterrupt` и ја запира скриптата. Затворањето на `list_dialog` враќа `None`.

Истото со Cove SDK, каде што Cancel никогаш не ја запира скриптата:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` и `edit_list_dialog` прикажуваат мала веб-страница во лист. Неговото копче Done ги враќа вредностите, а затворањето на листот враќа `None`.

## Фотографии и камера

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` и `photos.pick_image()` го користат системскиот избирач на фотографии, за кој не е потребна дозвола. `get_assets()` и `get_screenshots_album()` првиот пат бараат пристап до библиотеката со фотографии. Нивните ресурси се копии во `~/Cove SDK/Photos`, па можете да ги читате, но не и да ги уредувате или бришете во библиотеката.

Најновите фотографии во библиотеката често се HEIC, а Pillow не може да отвори HEIC. `Asset.get_image()` тогаш го кажува тоа. Сликите од `pick_image()`, `pick_asset()` и `capture_image()` се JPEG.

## Звук и говор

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

На `Recorder.record()` му треба времетраење во секунди во Cove, и снимањето трае толку долго: `stop()` пред крајот подигнува `NotImplementedError`. `recorder.wait()` е додаток на Cove: чека додека датотеката не се зачува.

`play_effect()` пушта звучна датотека, како `.wav`, `.mp3` или `.m4a` што сте ја ставиле до вашата скрипта. Вградените звуци на Pythonista не се во Cove.

## Известувања

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Врска како `pythonista3://Scripts/log.py?action=run&args=morning` станува известување што ја извршува `Scripts/log.py` во Cove кога ќе се допре. Патеката се зема од папката на Cove. Секоја друга врска се отвора каква што е.

## Keychain, контакти и потсетници

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Модулот keychain ги чува своите лозинки веднаш до оние што вашите скрипти ги зачувуваат со [data.keychain.set](reference/data.md#data.keychain.set). `contacts` и `reminders` првиот пат бараат пристап, исто како во Pythonista. Во Cove, идентификаторите на контактите се текст, а не броеви.

## Лични податоци од терминалот

Првиот пат кога програма во терминалот ќе ја прочита таблата со исечоци, приврзокот за клучеви или други лични податоци, Cove еднаш ве прашува дали програмите во терминалот смеат да го прават тоа (видете [Концепти](concepts.md)).

## Преминување на Cove SDK

Модулите на Pythonista се брз начин да ги пренесете старите скрипти. За нови скрипти, модулот `cove` може повеќе: календари, виџети, Активности во живо, Кратенки, моделот на уредот, време, мапи, Health, NFC и повеќе. Започнете со [Први чекори](getting-started.md), или најдете кој било метод во [референцата](reference/index.md).

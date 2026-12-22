# Прелазак са Pythonista-е

Cove има модуле са називима и функцијама из Pythonista-е: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` и `keychain`. Многе Pythonista скрипте раде у Cove-у без икаквих измена.

Ови модули су изграђени на Cove SDK-у (`import cove`), па раде свуда где ради `import cove`. Када Pythonista може нешто што Cove не може, функција подиже `NotImplementedError` и каже шта да користите уместо тога. Никада се не претвара да ради.

## Како да их укључите

Покрените ово једном у Cove терминалу:

```sh
python3 -m cove.pythonista
```

Од тог тренутка, свака Python скрипта може да користи `import console`, `import dialogs` и остале модуле. Копирајте Pythonista скрипту у Cove фасциклу и покрените је.

Ова наредба додаје малу датотеку, `cove_pythonista.pth`, у фасциклу са пакетима вашег Python-а. У виртуелном окружењу, покрените је унутар тог окружења. Да бисте поново искључили модуле, покрените `python3 -m cove.pythonista --remove`.

За појединачну скрипту, две линије на врху раде исто:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Главне разлике

- **Прави Python.** Cove-ов Python је CPython са pip-ом и терминалом. Ваша скрипта може да користи било који пакет поред Pythonista модула.
- **Нема `ui` и нема Pythonista `scene`.** Pythonista-ин `ui` модул и њен `scene` API нису у Cove-у. Користите `dialogs` и `console` за дијалоге, или прикажите сопствену веб-страницу помоћу [ui.showWebPage](reference/ui.md#ui.showWebPage). Увоз `ui` или `scene` подиже `ImportError` са кратким саветом.
- **Отказивање ради као у Pythonista-и.** Дугме за отказивање у обавештењу (`console.alert`, `input_alert` ...) подиже `KeyboardInterrupt`. Отказани дијалог (`list_dialog`, `form_dialog`, `date_dialog` ...) враћа `None`.
- **Слике су PIL слике.** Функције које враћају слику дају PIL слику, као у Pythonista-и, кад год је Pillow доступан (Cove Python подразумевано садржи Pillow; у окружењу без Pillow-а враћају бајтове датотеке).
- **Један звук у исто време.** Cove има један плејер. Нови звук замењује онај који се тренутно репродукује.
- **Ваши модули имају предност.** Python тражи Pythonista називе на крају, после свега осталог. Ако помоћу pip-а инсталирате пакет са истим називом (на пример `keyboard` или `sound`), или држите датотеку као што је `sound.py` поред своје скрипте, Python ће користити вашу.

## Сваки модул

| Pythonista | Ради у Cove-у | Не ради |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` са индексом већим од 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` не раде ништа | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, и обавештења из `console` | `tint_color` и `icon` поља форме (игноришу се) |
| `notification` | `schedule` са одлагањем, датумским окидачем, понављањима (на сат, дневно, недељно, месечно), линком, дугмадима и једном сликом; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | локацијски окидачи, дугмад са текстуалним пољем, различит линк по дугмету, прилагођени звукови (репродукује се подразумевани звук) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | остали албуми, уређивање, скривање, додавање у омиљене или брисање фотографија, `get_ui_image`, метаподаци. `get_assets` и албуми чувају најновијих 100 фотографија |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` и `stop_updates` су прихваћени | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` и `stop_updates` су прихваћени | свако очитавање траје око десети део секунде |
| `sound` | `play_effect` са звучном датотеком, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` са дужином трајања | Pythonista уграђени звукови (`'arcade:Coin_1'`), `pitch` и `pan` (игноришу се), рано заустављање снимања, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; имена, организација, посао, телефони, имејлови, веб-адресе и рођендани | белешке, слике, измена адреса (могу се читати), фонетска имена, префикси и суфикси, повезана имена, друштвени профили, прављење или измена група |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` са `save()`, `delete_reminder`, један `Alarm` са датумом | прављење, преименовање или брисање листа, локацијски аларми, више од једног аларма |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` отвара Safari | Pythonista уграђени прегледач |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | њихов увоз говори шта да користите уместо њих |

## Обавештења и дијалози

Ова Pythonista скрипта ради у Cove-у без измена:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Додир на Откажи у `input_alert` подиже `KeyboardInterrupt` и зауставља скрипту. Затварање `list_dialog` враћа `None`.

Исто то са Cove SDK-ом, где отказивање никада не зауставља скрипту:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` и `edit_list_dialog` приказују малу веб-страницу у листу. Њено дугме Готово враћа вредности, а затварање листа враћа `None`.

## Фотографије и камера

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` и `photos.pick_image()` користе системски бирач фотографија, за који није потребна дозвола. `get_assets()` и `get_screenshots_album()` први пут траже приступ библиотеци фотографија. Њихови ресурси су копије у `~/Cove SDK/Photos`, тако да можете да их читате, али не и да их уређујете или бришете у библиотеци.

Најновије фотографије у библиотеци су често у HEIC формату, а Pillow не може да отвори HEIC. `Asset.get_image()` ће тада то и саопштити. Слике из `pick_image()`, `pick_asset()` и `capture_image()` су у JPEG формату.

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

`Recorder.record()` у Cove-у захтева дужину трајања у секундама, а снимање траје толико дуго: `stop()` пре краја подиже `NotImplementedError`. `recorder.wait()` је додатак у Cove-у: чека док се датотека не сачува.

`play_effect()` репродукује звучну датотеку, као што је `.wav`, `.mp3` или `.m4a` коју ставите поред своје скрипте. Pythonista уграђени звукови нису у Cove-у.

## Обавештења

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Линк као што је `pythonista3://Scripts/log.py?action=run&args=morning` постаје обавештење које покреће `Scripts/log.py` у Cove-у када га додирнете. Путања се узима из Cove фасцикле. Сваки други линк се отвара онакав какав јесте.

## Привезак за кључеве, контакти и подсетници

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Модул `keychain` чува своје лозинке поред оних које ваше скрипте чувају помоћу [data.keychain.set](reference/data.md#data.keychain.set). `contacts` и `reminders` траже приступ при првом коришћењу, као у Pythonista-и. У Cove-у су идентификатори контаката текст, а не бројеви.

## Лични подаци из терминала

Први пут када програм у терминалу прочита привремену меморију, привезак за кључеве или друге личне податке, Cove вас једном пита да ли програми у терминалу смеју то да раде (погледајте [Концепти](concepts.md)).

## Прелазак на Cove SDK

Pythonista модули су брз начин да пренесете старе скрипте. За нове скрипте, модул `cove` може више: календари, виџети, Активности уживо, Пречице, модел на уређају, временска прогноза, мапе, Здравље, NFC и још много тога. Почните од [Први кораци](getting-started.md), или пронађите било коју методу у [референци](reference/index.md).

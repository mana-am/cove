# Пераход з Pythonista

У Cove ёсць модулі з назвамі і функцыямі з Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` і `keychain`. Многія скрыпты з Pythonista працуюць у Cove без змяненняў.

Гэтыя модулі пабудаваны на аснове Cove SDK (`import cove`), таму яны працуюць усюды, дзе працуе `import cove`. Калі Pythonista ўмее тое, чаго не можа Cove, функцыя выклікае `NotImplementedError` і падказвае, што выкарыстаць замест гэтага. Яна ніколі не робіць выгляд, што працуе.

## Як іх уключыць

Выканайце гэтую каманду адзін раз у тэрмінале Cove:

```sh
python3 -m cove.pythonista
```

Пасля гэтага кожны скрыпт Python зможа рабіць `import console`, `import dialogs` і гэтак далей. Проста скапіруйце скрыпт з Pythonista ў папку Cove і запусціце яго.

Каманда дадае невялікі файл `cove_pythonista.pth` у папку пакетаў вашага Python. У віртуальным асяроддзі запускайце яе ўнутры гэтага асяроддзя. Каб зноў выключыць модулі, выканайце `python3 -m cove.pythonista --remove`.

Для аднаго асобнага скрыпта тое ж самае робяць два радкі ў самым пачатку:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Галоўныя адрозненні

- **Сапраўдны Python.** Python у Cove — гэта CPython з pip і тэрміналам. Ваш скрыпт можа выкарыстоўваць любыя пакеты побач з модулямі Pythonista.
- **Без `ui` і без `scene` з Pythonista.** Модуля `ui` і API `scene` з Pythonista ў Cove няма. Для дыялогаў выкарыстоўвайце `dialogs` і `console` або паказвайце ўласную вэб-старонку праз [ui.showWebPage](reference/ui.md#ui.showWebPage). Імпарт `ui` або `scene` выклікае `ImportError` з кароткай падказкай.
- **Адмена працуе як у Pythonista.** Кнопка адмены ў паведамленні (`console.alert`, `input_alert` ...) выклікае `KeyboardInterrupt`. Адменены дыялог (`list_dialog`, `form_dialog`, `date_dialog` ...) вяртае `None`.
- **Выявы — гэта выявы PIL.** Функцыі, якія вяртаюць карцінку, аддаюць выяву PIL, як у Pythonista, калі даступны Pillow (Cove Python уключае Pillow адразу з скрынкі; у асяроддзі без Pillow яны вяртаюць байты файла).
- **Адзін гук адначасова.** У Cove адзін прайгравальнік. Новы гук замяняе той, што грае зараз.
- **Вашы ўласныя модулі маюць прыярытэт.** Python шукае назвы з Pythonista ў апошнюю чаргу, пасля ўсяго астатняга. Калі вы ўсталюеце праз pip пакет з такой жа назвай (напрыклад, `keyboard` або `sound`) або пакладзяце файл накшталт `sound.py` побач са сваім скрыптам, Python выкарыстае ваш варыянт.

## Кожны модуль

| Pythonista | Працуе ў Cove | Не працуе |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` з індэксам большым за 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` нічога не робяць | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, а таксама паведамленні з `console` | `tint_color` і `icon` у палёў формы (ігнаруюцца) |
| `notification` | `schedule` з затрымкай, трыгерам па даце, паўторамі (штогадзіны, штодня, штотыдзень, штомесяц), спасылкай, кнопкамі і адной карцінкай; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | трыгеры па геалакацыі, кнопкі з тэкставым полем, розныя спасылкі для кожнай кнопкі, уласныя гукі (грае стандартны гук) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | іншыя альбомы, рэдагаванне, утойванне, даданне ў абранае або выдаленне фота, `get_ui_image`, метаданыя. `get_assets` і альбомы змяшчаюць 100 найноўшых фота |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` і `stop_updates` прымаюцца | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` і `stop_updates` прымаюцца | кожнае счытванне займае каля дзясятай долі секунды |
| `sound` | `play_effect` з гукавым файлам, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` з зададзенай працягласцю | убудаваныя гукі Pythonista (`'arcade:Coin_1'`), `pitch` і `pan` (ігнаруюцца), датэрміновае спыненне запісу, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; імёны, арганізацыя, пасада, тэлефоны, электронная пошта, вэб-адрасы і дні нараджэння | нататкі, фота, змена адрасоў (іх можна чытаць), фанетычныя імёны, прэфіксы і суфіксы, звязаныя імёны, профілі ў сацсетках, стварэнне або змена груп |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` з `save()`, `delete_reminder`, адзін `Alarm` з датай | стварэнне, перайменаванне або выдаленне спісаў, напаміны па геалакацыі, больш за адзін будзільнік |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` адкрывае Safari | убудаваны браўзер Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | пры імпарце падказваюць, што выкарыстаць замест іх |

## Паведамленні і дыялогі

Гэты скрыпт з Pythonista працуе ў Cove без змяненняў:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Націск на кнопку адмены ў `input_alert` выклікае `KeyboardInterrupt` і спыняе скрыпт. Закрыццё `list_dialog` вяртае `None`.

Тое ж самае з Cove SDK, дзе адмена ніколі не спыняе скрыпт:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` і `edit_list_dialog` паказваюць невялікую вэб-старонку на ўсплывальным аркушы. Кнопка гатова вяртае значэнні, а закрыццё аркуша вяртае `None`.

## Фота і камера

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` і `photos.pick_image()` выкарыстоўваюць сістэмны выбар фота, якому не патрэбны дазволы. `get_assets()` і `get_screenshots_album()` запытваюць доступ да медыятэкі пры першым выкліку. Іх аб'екты — гэта копіі ў `~/Cove SDK/Photos`, таму вы можаце іх чытаць, але не можаце рэдагаваць або выдаляць у медыятэцы.

Найноўшыя фота ў медыятэцы часта маюць фармат HEIC, а Pillow не можа адкрываць HEIC. Тады `Asset.get_image()` паведамляе пра гэта. Карцінкі з `pick_image()`, `pick_asset()` і `capture_image()` маюць фармат JPEG.

## Гук і маўленне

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

У Cove для `Recorder.record()` патрэбна працягласць у секундах, і запіс доўжыцца менавіта столькі часу: выклік `stop()` да заканчэння выклікае `NotImplementedError`. `recorder.wait()` — гэта дапаўненне Cove: яно чакае, пакуль файл захаваецца.

`play_effect()` прайгравае гукавы файл, напрыклад `.wav`, `.mp3` або `.m4a`, які вы паклалі побач са скрыптам. Убудаваных гукаў Pythonista ў Cove няма.

## Апавяшчэнні

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Спасылка накшталт `pythonista3://Scripts/log.py?action=run&args=morning` ператвараецца ў апавяшчэнне, якое пры націску запускае `Scripts/log.py` у Cove. Шлях бярэцца ад папкі Cove. Любая іншая спасылка адкрываецца як ёсць.

## Звязка ключоў, кантакты і напаміны

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Модуль keychain захоўвае свае паролі побач з тымі, што вашы скрыпты захоўваюць праз [data.keychain.set](reference/data.md#data.keychain.set). `contacts` і `reminders` запытваюць доступ пры першым выкарыстанні, як у Pythonista. У Cove ідэнтыфікатары кантактаў — гэта тэкст, а не лікі.

## Асабістыя даныя з тэрмінала

У першы раз, калі праграма ў тэрмінале чытае буфер абмену, звязку ключоў або іншыя асабістыя даныя, Cove адзін раз пытаецца ў вас, ці могуць праграмы ў тэрмінале гэта рабіць (гл. [Канцэпцыі](concepts.md)).

## Пераход на Cove SDK

Модулі Pythonista — гэта хуткі спосаб перанесці старыя скрыпты. Для новых скрыптоў модуль `cove` умее больш: календары, віджэты, Жывыя дзеянні, Хуткія каманды, мадэль на прыладзе, надвор'е, карты, здароўе, NFC і многае іншае. Пачніце з [Пачатку працы](getting-started.md) або знайдзіце любы метад у [даведніку](reference/index.md).

# Pythonista-дан көшу

Cove құрамында Pythonista модульдерінің атаулары мен функцияларына сәйкес модульдер бар: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` және `keychain`. Көптеген Pythonista скрипттері Cove-та өзгеріссіз іске қосылады.

Бұл модульдер Cove SDK (`import cove`) негізінде жасалған, сондықтан `import cove` жұмыс істейтін барлық жерде олар да жұмыс істейді. Егер Pythonista істей алатын нәрсені Cove істей алмаса, функция `NotImplementedError` қатесін шығарып, орнына не қолдану керектігін айтады. Ол ешқашан жұмыс істеп тұрғандай кейіп танытпайды.

## Модульдерді қосу

Cove терминалында мына пәрменді бір рет орындаңыз:

```sh
python3 -m cove.pythonista
```

Осыдан кейін кез келген Python скрипті `import console`, `import dialogs` және басқа модульдерді импорттай алады. Pythonista скриптін Cove қалтасына көшіріп, іске қосыңыз.

Бұл пәрмен Python бумалары қалтасына шағын `cove_pythonista.pth` файлын қосады. Виртуалды ортада оны осы ортаның ішінде орындаңыз. Модульдерді қайта өшіру үшін `python3 -m cove.pythonista --remove` пәрменін орындаңыз.

Бір ғана скрипт үшін басына екі жол қосу жеткілікті:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Негізгі айырмашылықтар

- **Нағыз Python.** Cove-тағы Python — pip және терминалы бар CPython. Скриптіңіз Pythonista модульдерімен қатар кез келген буманы қолдана алады.
- **`ui` және Pythonista `scene` жоқ.** Pythonista-ның `ui` модулі мен `scene` API-і Cove-та жоқ. Диалогтар үшін `dialogs` және `console` қолданыңыз немесе [ui.showWebPage](reference/ui.md#ui.showWebPage) арқылы өз веб-бетіңізді көрсетіңіз. `ui` немесе `scene` импорттау қысқа кеңесі бар `ImportError` қатесін шығарады.
- **Бас тарту Pythonista-дағыдай жұмыс істейді.** Ескертудегі «Бас тарту» түймесі (`console.alert`, `input_alert` ...) `KeyboardInterrupt` қатесін тудырады. Тоқтатылған диалог (`list_dialog`, `form_dialog`, `date_dialog` ...) `None` қайтарады.
- **Суреттер — PIL суреттері.** Сурет қайтаратын функциялар, Pillow қолжетімді болған жағдайда, Pythonista-дағыдай PIL суретін береді (Cove Python құрамында Pillow әдепкі бойынша бар; Pillow жоқ ортада олар файл байттарын қайтарады).
- **Бір уақытта бір дыбыс.** Cove-та бір ғана ойнатқыш бар. Жаңа дыбыс ойнап тұрған дыбысты алмастырады.
- **Өз модульдеріңіз бірінші кезекте.** Python Pythonista атауларын ең соңында, басқаларынан кейін іздейді. Егер pip арқылы дәл сондай атаумен бума орнатсаңыз (мысалы, `keyboard` немесе `sound`) не скриптіңіздің жанында `sound.py` сияқты файл сақтасаңыз, Python сіздікін қолданады.

## Әрбір модуль

| Pythonista | Cove-та жұмыс істейді | Жұмыс істемейді |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | Индексі 0-ден үлкен `get_image(idx)` |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` ештеңе істемейді | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` және `console` ескертулері | пішін өрістерінің `tint_color` және `icon` мәндері (еленбейді) |
| `notification` | кідірісі бар `schedule`, күн триггері, қайталану (сағат сайын, күн сайын, апта сайын, ай сайын), сілтеме, түймелер және бір сурет; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | орын триггерлері, мәтін өрісі бар түймелер, әр түймеге бөлек сілтеме, арнайы дыбыстар (әдепкі дыбыс ойнайды) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | басқа альбомдар, фотосуреттерді өңдеу, жасыру, таңдаулыларға қосу немесе жою, `get_ui_image`, метадеректер. `get_assets` пен альбомдарда ең жаңа 100 фотосурет сақталады |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` және `stop_updates` қабылданады | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` және `stop_updates` қабылданады | әр өлшем шамамен секундтың оннан бір бөлігін алады |
| `sound` | дыбыс файлы бар `play_effect`, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, ұзақтығы бар `Recorder` | Pythonista-ның кірістірілген дыбыстары (`'arcade:Coin_1'`), `pitch` және `pan` (еленбейді), жазбаны мерзімінен бұрын тоқтату, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; есімдер, ұйым, лауазым, телефондар, эл. пошталар, веб-мекенжайлар және туған күндер | жазбалар, суреттер, мекенжайларды өзгерту (оқуға болады), фонетикалық есімдер, префикстер мен суффикстер, байланысты есімдер, әлеуметтік профильдер, топтар құру немесе өзгерту |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `save()` әдісі бар `Reminder`, `delete_reminder`, күні бар бір `Alarm` | тізімдерді құру, атын өзгерту немесе жою, орын дабылдары, бірнеше дабыл |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` Safari-ді ашады | Pythonista-ның кірістірілген браузері |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | оларды импорттау орнына не қолдану керектігін көрсетеді |

## Ескертулер мен диалогтар

Мына Pythonista скрипті Cove-та өзгеріссіз орындалады:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert` ішінде «Бас тарту» түймесін басу `KeyboardInterrupt` қатесін тудырып, скриптті тоқтатады. `list_dialog` терезесін жабу `None` қайтарады.

Cove SDK арқылы да дәл солай, бірақ мұнда бас тарту скриптті ешқашан тоқтатпайды:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` және `edit_list_dialog` қалқымалы парақта шағын веб-бетті көрсетеді. Ондағы «Дайын» түймесі мәндерді қайтарады, ал парақты жабу `None` қайтарады.

## Фотосуреттер және камера

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` және `photos.pick_image()` жүйелік фото таңдаушыны қолданады, ол рұқсат сұрамайды. `get_assets()` және `get_screenshots_album()` бірінші рет фотосуреттер жинағына рұқсат сұрайды. Олардың активтері `~/Cove SDK/Photos` қалтасындағы көшірмелер болып табылады, сондықтан оларды оқуға болады, бірақ жинақта өңдеуге немесе жоюға болмайды.

Жинақтағы ең жаңа фотосуреттер көбінесе HEIC пішімінде болады, ал Pillow HEIC-ті аша алмайды. Мұндайда `Asset.get_image()` бұл туралы хабарлайды. `pick_image()`, `pick_asset()` және `capture_image()` функцияларынан алынған суреттер JPEG пішімінде болады.

## Дыбыс және сөйлеу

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

Cove-та `Recorder.record()` секундпен берілген ұзақтықты қажет етеді және жазба дәл сол уақыт бойы жалғасады: соңына дейін `stop()` шақыру `NotImplementedError` тудырады. `recorder.wait()` — Cove қосымшасы: ол файл сақталғанша күтеді.

`play_effect()` скриптіңіздің жанына қойған `.wav`, `.mp3` немесе `.m4a` сияқты дыбыс файлын ойнатады. Pythonista-ның кірістірілген дыбыстары Cove-та жоқ.

## Хабарландырулар

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning` сияқты сілтеме түртілген кезде Cove-та `Scripts/log.py` скриптін іске қосатын хабарландыруға айналады. Жол Cove қалтасынан алынады. Кез келген басқа сілтеме сол күйінде ашылады.

## Keychain, контактілер және еске салғыштар

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Keychain модулі өз құпиясөздерін скрипттеріңіз [data.keychain.set](reference/data.md#data.keychain.set) арқылы сақтайтын құпиясөздердің жанында сақтайды. `contacts` және `reminders` Pythonista-дағыдай бірінші рет рұқсат сұрайды. Cove-та контакт идентификаторлары сан емес, мәтін болып табылады.

## Терминалдан жеке деректерге қол жеткізу

Терминалдағы бағдарлама алмасу буферін, Кілттер жинағын немесе басқа жеке деректерді бірінші рет оқығанда, Cove сізден терминал бағдарламаларына мұны істеуге рұқсат беру-бермеуді бір рет сұрайды ([Тұжырымдамалар](concepts.md) бөлімін қараңыз).

## Cove SDK-ға көшу

Pythonista модульдері ескі скрипттерді тез көшіруге өте ыңғайлы. Жаңа скрипттер үшін `cove` модулі көбірек мүмкіндік береді: күнтізбелер, виджеттер, Жанды әрекеттер, Жылдам пәрмендер, құрылғыдағы модель, ауа райы, карталар, Денсаулық, NFC және т.б. [Бастау](getting-started.md) бөлімінен бастаңыз немесе кез келген әдісті [анықтамалықтан](reference/index.md) табыңыз.

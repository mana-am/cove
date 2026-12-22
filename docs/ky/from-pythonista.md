# Pythonista'дан өтүү

Cove'до Pythonista'нын модулдарынын аталыштары жана функциялары бар: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` жана `keychain`. Көптөгөн Pythonista скрипттери Cove'до өзгөртүүсүз иштейт.

Бул модулдар Cove SDK (`import cove`) негизинде курулган, андыктан `import cove` иштеген бардык жерде иштейт. Pythonista жасай алган нерсени Cove жасай албаса, функция `NotImplementedError` катасын чыгарып, анын ордуна эмнени колдонуу керектигин айтат. Ал эч качан иштеп жаткандай түр көрсөтпөйт.

## Аларды күйгүзүү

Муну Cove терминалында бир жолу иштетиңиз:

```sh
python3 -m cove.pythonista
```

Ошондон баштап ар бир Python скрипти `import console`, `import dialogs` жана башкаларды импорттой алат. Pythonista скриптин Cove папкасына көчүрүп, иштетиңиз.

Бул буйрук Python'дун пакеттер папкасына `cove_pythonista.pth` деген кичинекей файлды кошот. Виртуалдык чөйрөдө аны ошол чөйрөнүн ичинде иштетиңиз. Модулдарды кайра өчүрүү үчүн `python3 -m cove.pythonista --remove` буйругун иштетиңиз.

Бир гана скрипт үчүн башындагы эки сап ошол эле нерсени кылат:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Негизги айырмачылыктар

- **Чыныгы Python.** Cove'дун Python'у — бул pip жана терминалы бар CPython. Скриптиңиз Pythonista модулдары менен катар каалаган пакетти колдоно алат.
- **`ui` жана Pythonista'нын `scene` модулу жок.** Pythonista'нын `ui` модулу жана анын `scene` API'си Cove'до жок. Диалогдор үчүн `dialogs` жана `console` колдонуңуз, же [ui.showWebPage](reference/ui.md#ui.showWebPage) аркылуу өз веб-баракчаңызды көрсөтүңүз. `ui` же `scene` импорттоо кыскача кеңеш менен `ImportError` катасын чыгарат.
- **Жокко чыгаруу Pythonista'дагыдай иштейт.** Эскертүүнүн Жокко чыгаруу баскычы (`console.alert`, `input_alert` ...) `KeyboardInterrupt` катасын чыгарат. Жокко чыгарылган диалог (`list_dialog`, `form_dialog`, `date_dialog` ...) `None` кайтарат.
- **Сүрөттөр — PIL сүрөттөрү.** Сүрөт кайтарган функциялар, Pythonista'дагыдай эле, Pillow жеткиликтүү болгондо PIL сүрөтүн берет (Cove Python'до Pillow башынан эле камтылган; Pillow жок чөйрөдө алар файлдын байттарын берет).
- **Бир убакта бир үн.** Cove'до бир гана ойноткуч бар. Жаңы үн ойноп жаткан үндү алмаштырат.
- **Өз модулдарыңыз биринчи орунда турат.** Python Pythonista'нын аталыштарын башка баарынан кийин, эң аягында издейт. Эгер pip аркылуу ошол эле аталыштагы пакетти орнотсоңуз (мисалы, `keyboard` же `sound`), же скриптиңиздин жанына `sound.py` сыяктуу файлды сактасаңыз, Python сиздикин колдонот.

## Ар бир модул

| Pythonista | Cove'до иштейт | Иштебейт |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | 0дөн чоң индекси бар `get_image(idx)` |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` эч нерсе кылбайт | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, жана `console` модулундагы эскертүүлөр | форма талааларынын `tint_color` жана `icon` касиеттери (эске алынбайт) |
| `notification` | кечиктирүү, дата триггери, кайталоолор (саат сайын, күн сайын, жума сайын, ай сайын), шилтеме, баскычтар жана бир сүрөт менен `schedule`; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | жайгашкан жер триггерлери, текст талаасы бар баскычтар, ар бир баскыч үчүн башка шилтеме, ыңгайлаштырылган үндөр (демейки үн ойнойт) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | башка альбомдор, сүрөттөрдү түзөтүү, жашыруу, тандалмаларга кошуу же өчүрүү, `get_ui_image`, метадайындар. `get_assets` жана альбомдор эң жаңы 100 сүрөттү камтыйт |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` жана `stop_updates` кабыл алынат | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` жана `stop_updates` кабыл алынат | ар бир өлчөө болжол менен секунддун ондон бир бөлүгүн алат |
| `sound` | үн файлы менен `play_effect`, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, узундугу менен `Recorder` | Pythonista'нын камтылган үндөрү (`'arcade:Coin_1'`), `pitch` жана `pan` (эске алынбайт), жаздырууну мөөнөтүнөн мурда токтотуу, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; ысымдар, уюм, кызмат, телефондор, электрондук почталар, веб-даректер жана туулган күндөр | эскертүүлөр, сүрөттөр, даректерди өзгөртүү (аларды окуса болот), фонетикалык ысымдар, префикстер жана суффикстер, байланыштуу ысымдар, социалдык профилдер, топторду түзүү же өзгөртүү |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `save()` менен `Reminder`, `delete_reminder`, датасы бар бир `Alarm` | тизмелерди түзүү, атын өзгөртүү же өчүрүү, жайгашкан жер ойготкучтары, бирден ашык ойготкуч |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` Safari'ни ачат | Pythonista'нын камтылган браузери |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | аларды импорттоо ордуна эмнени колдонуу керектигин айтат |

## Эскертүүлөр жана диалогдор

Бул Pythonista скрипти Cove'до өзгөртүүсүз иштейт:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert` ичинде Жокко чыгарууну басуу `KeyboardInterrupt` катасын чыгарып, скриптти токтотот. `list_dialog` терезесин жабуу `None` кайтарат.

Ошол эле нерсе Cove SDK'да, мында Жокко чыгаруу скриптти эч качан токтотпойт:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` жана `edit_list_dialog` баракчада кичинекей веб-баракчаны көрсөтөт. Анын Дайын баскычы маанилерди кайтарат, ал эми баракчаны жабуу `None` кайтарат.

## Сүрөттөр жана камера

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` жана `photos.pick_image()` уруксатты талап кылбаган тутумдук сүрөт тандагычты колдонот. `get_assets()` жана `get_screenshots_album()` биринчи жолу сүрөт китепканасына кирүү уруксатын сурайт. Алардын активдери `~/Cove SDK/Photos` папкасындагы көчүрмөлөр, андыктан аларды окуй аласыз, бирок китепканада түзөтө же өчүрө албайсыз.

Китепканадагы эң жаңы сүрөттөр көбүнчө HEIC форматында болот, ал эми Pillow HEIC'ти ача албайт. Анда `Asset.get_image()` ушуну айтат. `pick_image()`, `pick_asset()` жана `capture_image()` аркылуу алынган сүрөттөр JPEG форматында болот.

## Үн жана сүйлөө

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

Cove'до `Recorder.record()` секунд менен узундукту талап кылат жана жаздыруу ошол убакыт бою жүрөт: аягына чейин `stop()` чакыруу `NotImplementedError` катасын чыгарат. `recorder.wait()` — бул Cove кошумчасы: ал файл сакталганга чейин күтөт.

`play_effect()` скриптиңиздин жанына койгон `.wav`, `.mp3` же `.m4a` сыяктуу үн файлын ойнотот. Pythonista'нын камтылган үндөрү Cove'до жок.

## Билдирмелер

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning` сыяктуу шилтеме басылганда Cove'до `Scripts/log.py` скриптин иштетүүчү билдирмеге айланат. Жол Cove папкасынан алынат. Башка каалаган шилтеме ошол бойдон ачылат.

## Ачкычтар байламы, байланыштар жана эскертүүлөр

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

`keychain` модулу сырсөздөрдү скрипттериңиз [data.keychain.set](reference/data.md#data.keychain.set) аркылуу сактаган сырсөздөрдүн жанында сактайт. `contacts` жана `reminders` Pythonista'дагыдай эле биринчи жолу кирүү уруксатын сурайт. Cove'до байланыш ID'лери сан эмес, текст түрүндө болот.

## Терминалдан жеке маалыматтар

Терминалдагы программа биринчи жолу алмашуу буферин, ачкычтар байламын же башка жеке маалыматтарды окуганда, Cove сизден терминал программаларына муну жасоого уруксат берилеби же жокпу бир жолу сурайт ([Түшүнүктөрдү](concepts.md) караңыз).

## Cove SDK'га өтүү

Pythonista модулдары эски скрипттерди алып келүүнүн тез жолу болуп саналат. Жаңы скрипттер үчүн `cove` модулу көбүрөөк нерсени жасай алат: календарлар, виджеттер, Түз аракеттер, Жарлыктар, түзмөктөгү модель, аба ырайы, карталар, Ден соолук, NFC жана башкалар. [Баштоодон](getting-started.md) баштаңыз же каалаган ыкманы [маалымдамадан](reference/index.md) табыңыз.

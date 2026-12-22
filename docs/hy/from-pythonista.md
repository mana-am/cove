# Անցում Pythonista-ից

Cove-ն ունի մոդուլներ Pythonista-ի անուններով և ֆունկցիաներով՝ `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` և `keychain`։ Pythonista-ի շատ սկրիպտներ Cove-ում աշխատում են առանց փոփոխության։

Այս մոդուլները կառուցված են Cove SDK-ի հիման վրա (`import cove`), ուստի դրանք աշխատում են ամենուր, որտեղ աշխատում է `import cove`-ը։ Երբ Pythonista-ն կարողանում է անել մի բան, որը Cove-ը չի կարող, ֆունկցիան առաջացնում է `NotImplementedError` և նշում, թե ինչ օգտագործել փոխարենը։ Այն երբեք չի ձևացնում, թե աշխատում է։

## Միացնել դրանք

Գործարկեք սա մեկ անգամ Cove-ի տերմինալում.

```sh
python3 -m cove.pythonista
```

Այդ պահից սկսած՝ ցանկացած Python սկրիպտ կարող է կատարել `import console`, `import dialogs` և մնացածը։ Պատճենեք Pythonista-ի սկրիպտը Cove-ի պանակի մեջ և գործարկեք այն։

Հրամանն ավելացնում է փոքրիկ ֆայլ՝ `cove_pythonista.pth`, ձեր Python-ի փաթեթների պանակում։ Վիրտուալ միջավայրում գործարկեք այն միջավայրի ներսում։ Մոդուլները կրկին անջատելու համար գործարկեք `python3 -m cove.pythonista --remove`։

Մեկ սկրիպտի համար վերևում գրված երկու տողը նույնն են անում.

```python
import cove.pythonista
cove.pythonista.activate()
```

## Հիմնական տարբերությունները

- **Իրական Python։** Cove-ի Python-ը CPython է՝ pip-ով և տերմինալով։ Ձեր սկրիպտը կարող է օգտագործել ցանկացած փաթեթ Pythonista-ի մոդուլների կողքին։
- **Չկա `ui` և չկա Pythonista-ի `scene`։** Pythonista-ի `ui` մոդուլը և նրա `scene` API-ը չկան Cove-ում։ Երկխոսության պատուհանների համար օգտագործեք `dialogs` և `console`, կամ ցուցադրեք ձեր սեփական վեբ էջը [ui.showWebPage](reference/ui.md#ui.showWebPage)-ի միջոցով։ `ui` կամ `scene` ներմուծելիս առաջանում է `ImportError`՝ կարճ հուշումով։
- **Չեղարկումը (Cancel) աշխատում է ինչպես Pythonista-ում։** Նախազգուշացման Cancel կոճակը (`console.alert`, `input_alert` ...) առաջացնում է `KeyboardInterrupt`։ Չեղարկված երկխոսության պատուհանը (`list_dialog`, `form_dialog`, `date_dialog` ...) վերադարձնում է `None`։
- **Պատկերները PIL պատկերներ են։** Նկար վերադարձնող ֆունկցիաները տալիս են PIL պատկեր, ինչպես Pythonista-ում, երբ Pillow-ն հասանելի է (Cove Python-ը ներառում է Pillow-ն սկզբից, իսկ առանց Pillow միջավայրում դրանք վերադարձնում են ֆայլի բայթերը)։
- **Միաժամանակ մեկ ձայն։** Cove-ն ունի մեկ նվագարկիչ։ Նոր ձայնը փոխարինում է նվագող ձայնին։
- **Ձեր սեփական մոդուլներն առաջնային են։** Python-ը Pythonista-ի անունները փնտրում է վերջում՝ ամեն ինչից հետո։ Եթե pip-ով տեղադրեք նույն անունով փաթեթ (օրինակ՝ `keyboard` կամ `sound`), կամ պահեք `sound.py`-ի նման ֆայլ ձեր սկրիպտի կողքին, Python-ը կօգտագործի ձերը։

## Յուրաքանչյուր մոդուլ

| Pythonista | Աշխատում է Cove-ում | Չի աշխատում |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)`՝ 0-ից մեծ ինդեքսով |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` ոչինչ չեն անում | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, և նախազգուշացումները `console`-ից | ձևի դաշտերի `tint_color`-ը և `icon`-ը (անտեսվում են) |
| `notification` | `schedule`՝ ուշացումով, ամսաթվի տրիգերով, կրկնություններով (ժամային, օրական, շաբաթական, ամսական), հղումով, կոճակներով և մեկ նկարով; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | տեղադրության տրիգերներ, տեքստային դաշտով կոճակներ, տարբեր հղումներ յուրաքանչյուր կոճակի համար, հատուկ ձայներ (նվագում է լռելյայն ձայնը) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | այլ ալբոմներ, խմբագրում, թաքցնել, ընտրյալ դարձնել կամ ջնջել լուսանկարներ, `get_ui_image`, մետատվյալներ։ `get_assets`-ը և ալբոմները պահում են ամենանոր 100 լուսանկարները |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates`-ը և `stop_updates`-ն ընդունվում են | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates`-ը և `stop_updates`-ն ընդունվում են | յուրաքանչյուր ընթերցում տևում է մոտ տասներորդական վայրկյան |
| `sound` | `play_effect`՝ ձայնային ֆայլով, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder`՝ տևողությամբ | Pythonista-ի ներկառուցված ձայները (`'arcade:Coin_1'`), `pitch` և `pan` (անտեսվում են), ձայնագրությունը վաղ դադարեցնելը, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; անուններ, կազմակերպություն, պաշտոն, հեռախոսներ, էլ. փոստեր, վեբ հասցեներ և ծննդյան օրեր | նշումներ, նկարներ, հասցեների փոփոխում (դրանք կարելի է կարդալ), հնչյունային անուններ, նախածանցներ և վերջածանցներ, կապակցված անուններ, սոցիալական պրոֆիլներ, խմբերի ստեղծում կամ փոփոխում |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder`՝ `save()`-ով, `delete_reminder`, մեկ `Alarm`՝ ամսաթվով | ցուցակների ստեղծում, վերանվանում կամ ջնջում, տեղադրության ազդանշաններ, մեկից ավելի ազդանշան |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)`-ը բացում է Safari-ն | Pythonista-ի ներկառուցված դիտարկիչը |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | դրանք ներմուծելիս նշվում է, թե ինչ օգտագործել փոխարենը |

## Նախազգուշացումներ և երկխոսության պատուհաններ

Pythonista-ի այս սկրիպտը Cove-ում աշխատում է առանց փոփոխության.

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert`-ում Cancel սեղմելը առաջացնում է `KeyboardInterrupt` և դադարեցնում սկրիպտը։ `list_dialog`-ը փակելը վերադարձնում է `None`։

Նույնը Cove SDK-ով, որտեղ չեղարկումը երբեք չի դադարեցնում սկրիպտը.

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` և `edit_list_dialog` ֆունկցիաները ցուցադրում են փոքրիկ վեբ էջ թերթիկի (sheet) մեջ։ Դրա Done կոճակը վերադարձնում է արժեքները, իսկ թերթիկը փակելը վերադարձնում է `None`։

## Լուսանկարներ և տեսախցիկ

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()`-ը և `photos.pick_image()`-ը օգտագործում են համակարգային լուսանկարների ընտրիչը, որը թույլտվություն չի պահանջում։ `get_assets()`-ը և `get_screenshots_album()`-ը առաջին անգամ խնդրում են լուսանկարների գրադարանին հասանելիություն։ Դրանց ակտիվները պատճեններ են `~/Cove SDK/Photos`-ում, ուստի կարող եք կարդալ դրանք, բայց չեք կարող խմբագրել կամ ջնջել գրադարանում։

Գրադարանի ամենանոր լուսանկարները հաճախ HEIC են, իսկ Pillow-ն չի կարող բացել HEIC։ `Asset.get_image()`-ն այդ դեպքում հայտնում է այդ մասին։ `pick_image()`, `pick_asset()` և `capture_image()` ֆունկցիաներից ստացված նկարները JPEG են։

## Ձայն և խոսք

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

Cove-ում `Recorder.record()`-ին անհրաժեշտ է տևողություն վայրկյաններով, և ձայնագրությունը տևում է այդքան ժամանակ. մինչև ավարտը `stop()` կանչելը առաջացնում է `NotImplementedError`։ `recorder.wait()`-ը Cove-ի հավելում է. այն սպասում է, մինչև ֆայլը պահպանվի։

`play_effect()`-ը նվագարկում է ձայնային ֆայլ, օրինակ՝ `.wav`, `.mp3` կամ `.m4a`, որը դրել եք ձեր սկրիպտի կողքին։ Pythonista-ի ներկառուցված ձայները Cove-ում չկան։

## Ծանուցումներ

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning`-ի նման հղումը դառնում է ծանուցում, որը սեղմելիս Cove-ում գործարկում է `Scripts/log.py`-ը։ Ուղին վերցվում է Cove-ի պանակից։ Ցանկացած այլ հղում բացվում է ինչպես կա։

## Keychain, կոնտակտներ և հիշեցումներ

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

`keychain` մոդուլն իր գաղտնաբառերը պահում է այն գաղտնաբառերի կողքին, որոնք ձեր սկրիպտները պահպանում են [data.keychain.set](reference/data.md#data.keychain.set)-ով։ `contacts`-ը և `reminders`-ը առաջին անգամ խնդրում են հասանելիություն, ինչպես Pythonista-ում։ Cove-ում կոնտակտների ID-ները տեքստ են, ոչ թե թվեր։

## Անձնական տվյալներ տերմինալից

Առաջին անգամ, երբ տերմինալի ծրագիրը կարդում է clipboard-ը, keychain-ը կամ այլ անձնական տվյալներ, Cove-ը մեկ անգամ հարցնում է ձեզ՝ արդյոք տերմինալի ծրագրերը կարող են անել դա (տես [Հասկացություններ](concepts.md))։

## Անցում Cove SDK-ին

Pythonista-ի մոդուլները հին սկրիպտները տեղափոխելու արագ միջոց են։ Նոր սկրիպտների համար `cove` մոդուլը կարող է անել ավելին՝ օրացույցներ, վիջեթներ, Live Activities, Shortcuts, սարքի ներսում աշխատող մոդել, եղանակ, քարտեզներ, Առողջություն (Health), NFC և ավելին։ Սկսեք [Աշխատանքի սկիզբ](getting-started.md) բաժնից կամ գտեք ցանկացած մեթոդ [տեղեկատուում](reference/index.md)։

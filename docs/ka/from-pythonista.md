# გადმოსვლა Pythonista-დან

Cove-ს აქვს მოდულები Pythonista-ს სახელებითა და ფუნქციებით: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` და `keychain`. Pythonista-ს ბევრი სკრიპტი Cove-ში უცვლელად ეშვება.

ეს მოდულები აგებულია Cove SDK-ზე (`import cove`), ამიტომ მუშაობს ყველგან, სადაც `import cove` მუშაობს. როდესაც Pythonista-ს შეუძლია ისეთი რამის გაკეთება, რაც Cove-ს არ შეუძლია, ფუნქცია ისვრის `NotImplementedError`-ს და მიუთითებს, რა გამოიყენოთ სანაცვლოდ. ის არასოდეს იტყუება, რომ მუშაობს.

## ჩართვა

გაუშვით ეს ერთხელ Cove-ს ტერმინალში:

```sh
python3 -m cove.pythonista
```

ამის შემდეგ, ნებისმიერ Python სკრიპტს შეეძლება `import console`, `import dialogs` და დანარჩენების გამოყენება. დააკოპირეთ Pythonista-ს სკრიპტი Cove-ს საქაღალდეში და გაუშვით.

ბრძანება ამატებს პატარა ფაილს, `cove_pythonista.pth`, თქვენი Python-ის პაკეტების საქაღალდეში. ვირტუალურ გარემოში გაუშვით ის გარემოს შიგნით. მოდულების ისევ გამოსართავად გაუშვით `python3 -m cove.pythonista --remove`.

მხოლოდ ერთი სკრიპტისთვის, დასაწყისში ეს ორი ხაზიც იგივეს აკეთებს:

```python
import cove.pythonista
cove.pythonista.activate()
```

## ძირითადი განსხვავებები

- **ნამდვილი Python.** Cove-ს Python არის CPython, pip-ითა და ტერმინალით. თქვენს სკრიპტს შეუძლია გამოიყენოს ნებისმიერი პაკეტი Pythonista-ს მოდულებთან ერთად.
- **არ არის `ui` და არ არის Pythonista-ს `scene`.** Pythonista-ს `ui` მოდული და მისი `scene` API არ არის Cove-ში. დიალოგებისთვის გამოიყენეთ `dialogs` და `console`, ან აჩვენეთ საკუთარი ვებგვერდი [ui.showWebPage](reference/ui.md#ui.showWebPage)-ით. `ui`-ს ან `scene`-ის იმპორტი ისვრის `ImportError`-ს მოკლე მინიშნებით.
- **გაუქმება მუშაობს ისევე, როგორც Pythonista-ში.** შეტყობინების გაუქმების ღილაკი (`console.alert`, `input_alert` ...) ისვრის `KeyboardInterrupt`-ს. გაუქმებული დიალოგი (`list_dialog`, `form_dialog`, `date_dialog` ...) აბრუნებს `None`-ს.
- **სურათები არის PIL სურათები.** ფუნქციები, რომლებიც სურათს აბრუნებენ, გაძლევენ PIL სურათს, როგორც Pythonista-ში, როცა Pillow ხელმისაწვდომია (Cove Python მოიცავს Pillow-ს თავიდანვე; გარემოში Pillow-ს გარეშე ისინი აბრუნებენ ფაილის ბაიტებს).
- **ერთდროულად ერთი ხმა.** Cove-ს აქვს ერთი დამკვრელი. ახალი ხმა ცვლის მიმდინარეს.
- **თქვენი მოდულები პირველია.** Python ეძებს Pythonista-ს სახელებს ბოლოს, ყველაფრის შემდეგ. თუ pip-ით დააინსტალირებთ იგივე სახელის მქონე პაკეტს (მაგალითად `keyboard` ან `sound`), ან შეინახავთ ფაილს, როგორიცაა `sound.py`, თქვენი სკრიპტის გვერდით, Python გამოიყენებს თქვენსას.

## ყველა მოდული

| Pythonista | მუშაობს Cove-ში | არ მუშაობს |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` 0-ზე მეტი ინდექსით |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` არაფერს აკეთებს | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, და შეტყობინებები `console`-დან | ფორმის ველების `tint_color` და `icon` (იგნორირებულია) |
| `notification` | `schedule` დაყოვნებით, თარიღის ტრიგერით, გამეორებით (საათობრივი, ყოველდღიური, ყოველკვირეული, ყოველთვიური), ბმულით, ღილაკებით და ერთი სურათით; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | მდებარეობის ტრიგერები, ღილაკები ტექსტური ველით, განსხვავებული ბმული თითოეულ ღილაკზე, მორგებული ხმები (უკრავს ნაგულისხმევი ხმა) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | სხვა ალბომები, რედაქტირება, დამალვა, რჩეულებში დამატება ან ფოტოების წაშლა, `get_ui_image`, მეტამონაცემები. `get_assets` და ალბომები ინახავს უახლეს 100 ფოტოს |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` და `stop_updates` მიიღება | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` და `stop_updates` მიიღება | თითოეულ წაკითხვას სჭირდება დაახლოებით წამის მეათედი |
| `sound` | `play_effect` ხმოვანი ფაილით, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` ხანგრძლივობით | Pythonista-ს ჩაშენებული ხმები (`'arcade:Coin_1'`), `pitch` და `pan` (იგნორირებულია), ჩაწერის ნაადრევად შეწყვეტა, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; სახელები, ორგანიზაცია, თანამდებობა, ტელეფონები, ელფოსტები, ვებ-მისამართები და დაბადების დღეები | შენიშვნები, სურათები, მისამართების შეცვლა (წაკითხვა შესაძლებელია), ფონეტიკური სახელები, პრეფიქსები და სუფიქსები, დაკავშირებული სახელები, სოციალური პროფილები, ჯგუფების შექმნა ან შეცვლა |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` `save()`-ით, `delete_reminder`, ერთი `Alarm` თარიღით | სიების შექმნა, გადარქმევა ან წაშლა, მდებარეობის მაღვიძარები, ერთზე მეტი მაღვიძარა |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` ხსნის Safari-ს | Pythonista-ს ჩაშენებული ბრაუზერი |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | მათი იმპორტი გეუბნებათ, რა გამოიყენოთ სანაცვლოდ |

## შეტყობინებები და დიალოგები

Pythonista-ს ეს სკრიპტი Cove-ში უცვლელად ეშვება:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert`-ში გაუქმებაზე დაჭერა ისვრის `KeyboardInterrupt`-ს და აჩერებს სკრიპტს. `list_dialog`-ის დახურვა აბრუნებს `None`-ს.

იგივე Cove SDK-ით, სადაც გაუქმება არასოდეს აჩერებს სკრიპტს:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` და `edit_list_dialog` აჩვენებს პატარა ვებგვერდს ფურცელზე. მისი მზადაა ღილაკი აბრუნებს მნიშვნელობებს, ხოლო ფურცლის დახურვა აბრუნებს `None`-ს.

## ფოტოები და კამერა

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` და `photos.pick_image()` იყენებს სისტემურ ფოტო ამომრჩეველს, რომელსაც ნებართვა არ სჭირდება. `get_assets()` და `get_screenshots_album()` პირველ ჯერზე ითხოვს წვდომას ფოტო ბიბლიოთეკაზე. მათი ობიექტები არის ასლები `~/Cove SDK/Photos`-ში, ასე რომ შეგიძლიათ მათი წაკითხვა, მაგრამ არა ბიბლიოთეკაში რედაქტირება ან წაშლა.

ბიბლიოთეკაში უახლესი ფოტოები ხშირად HEIC ფორმატშია, და Pillow ვერ ხსნის HEIC-ს. `Asset.get_image()` ამის შესახებ შეგატყობინებთ. სურათები `pick_image()`, `pick_asset()` და `capture_image()`-დან არის JPEG.

## ხმა და მეტყველება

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

`Recorder.record()`-ს Cove-ში სჭირდება ხანგრძლივობა წამებში, და ჩაწერა გრძელდება ამ დროის განმავლობაში: `stop()` დასრულებამდე ისვრის `NotImplementedError`-ს. `recorder.wait()` არის Cove-ს დამატება: ის ელოდება ფაილის შენახვას.

`play_effect()` უკრავს ხმოვან ფაილს, როგორიცაა `.wav`, `.mp3` ან `.m4a`, რომელსაც სკრიპტის გვერდით მოათავსებთ. Pythonista-ს ჩაშენებული ხმები არ არის Cove-ში.

## შეტყობინებები

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

ბმული, როგორიცაა `pythonista3://Scripts/log.py?action=run&args=morning`, ხდება შეტყობინება, რომელიც შეხებისას უშვებს `Scripts/log.py`-ს Cove-ში. გზა აღებულია Cove-ს საქაღალდიდან. ნებისმიერი სხვა ბმული იხსნება ისე, როგორც არის.

## Keychain, კონტაქტები და შეხსენებები

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

keychain მოდული ინახავს პაროლებს იმ პაროლების გვერდით, რომლებსაც თქვენი სკრიპტები ინახავენ [data.keychain.set](reference/data.md#data.keychain.set)-ით. `contacts` და `reminders` პირველ ჯერზე ითხოვს წვდომას, როგორც Pythonista-ში. Cove-ში კონტაქტების ID-ები ტექსტია და არა რიცხვები.

## პირადი მონაცემები ტერმინალიდან

პირველ ჯერზე, როდესაც ტერმინალში პროგრამა კითხულობს გაცვლის ბუფერს, Keychain-ს ან სხვა პირად მონაცემებს, Cove ერთხელ გეკითხებათ, შეუძლიათ თუ არა ტერმინალის პროგრამებს ამის გაკეთება (იხილეთ [კონცეფციები](concepts.md)).

## გადასვლა Cove SDK-ზე

Pythonista-ს მოდულები სწრაფი გზაა ძველი სკრიპტების გადმოსატანად. ახალი სკრიპტებისთვის `cove` მოდულს მეტი შეუძლია: კალენდრები, ვიჯეტები, Live Activities, Shortcuts, მოწყობილობაზე არსებული მოდელი, ამინდი, რუკები, Health, NFC და სხვა. დაიწყეთ [დაწყებით](getting-started.md), ან იპოვეთ ნებისმიერი მეთოდი [ცნობარში](reference/index.md).

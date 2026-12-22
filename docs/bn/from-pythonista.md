# Pythonista থেকে আসা

Cove-এ Pythonista-এর নাম ও ফাংশনসহ মডিউলগুলো রয়েছে: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` এবং `keychain`। অনেক Pythonista স্ক্রিপ্ট কোনো পরিবর্তন ছাড়াই Cove-এ চলে।

এই মডিউলগুলো Cove SDK (`import cove`)-এর ওপর ভিত্তি করে তৈরি, তাই যেখানে `import cove` কাজ করে, সেখানেই এগুলো কাজ করে। Pythonista যা করতে পারে কিন্তু Cove পারে না, তেমন ক্ষেত্রে ফাংশনটি `NotImplementedError` দেখায় এবং তার বদলে কী ব্যবহার করতে হবে তা বলে দেয়। এটি কখনোই কাজ করার ভান করে না।

## এগুলো চালু করুন

Cove-এর টার্মিনালে একবার এটি চালান:

```sh
python3 -m cove.pythonista
```

এরপর থেকে প্রতিটি Python স্ক্রিপ্ট `import console`, `import dialogs` এবং বাকিগুলো ব্যবহার করতে পারবে। Cove-এর ফোল্ডারে একটি Pythonista স্ক্রিপ্ট কপি করে সেটি চালান।

কমান্ডটি আপনার Python-এর packages ফোল্ডারে `cove_pythonista.pth` নামে একটি ছোট ফাইল যোগ করে। ভার্চুয়াল এনভায়রনমেন্টে থাকলে, এনভায়রনমেন্টের ভেতর থেকে এটি চালান। মডিউলগুলো আবার বন্ধ করতে `python3 -m cove.pythonista --remove` চালান।

শুধুমাত্র একটি স্ক্রিপ্টের জন্য, শুরুতে দুটি লাইন লিখলেই একই কাজ হয়:

```python
import cove.pythonista
cove.pythonista.activate()
```

## মূল পার্থক্যগুলো

- **আসল Python।** Cove-এর Python হলো pip ও টার্মিনালসহ CPython। আপনার স্ক্রিপ্ট Pythonista-এর মডিউলগুলোর পাশাপাশি যেকোনো প্যাকেজ ব্যবহার করতে পারে।
- **কোনো `ui` এবং Pythonista `scene` নেই।** Pythonista-এর `ui` মডিউল এবং এর `scene` API Cove-এ নেই। ডায়ালগের জন্য `dialogs` ও `console` ব্যবহার করুন, অথবা [ui.showWebPage](reference/ui.md#ui.showWebPage) দিয়ে আপনার নিজের ওয়েব পেজ দেখান। `ui` বা `scene` ইমপোর্ট করলে সংক্ষিপ্ত ইঙ্গিতসহ `ImportError` দেখায়।
- **Cancel ঠিক Pythonista-এর মতোই কাজ করে।** অ্যালার্টের Cancel বোতাম (`console.alert`, `input_alert` ...) `KeyboardInterrupt` তৈরি করে। বাতিল করা ডায়ালগ (`list_dialog`, `form_dialog`, `date_dialog` ...) `None` রিটার্ন করে।
- **ছবিগুলো PIL ইমেজ।** যেসব ফাংশন ছবি রিটার্ন করে, সেগুলো Pillow পাওয়া গেলে Pythonista-এর মতোই একটি PIL ইমেজ দেয় (Cove Python-এ শুরু থেকেই Pillow থাকে; Pillow-হীন এনভায়রনমেন্টে সেগুলো ফাইলের বাইট দেয়)।
- **একবারে একটিই সাউন্ড।** Cove-এ একটিই প্লেয়ার আছে। নতুন সাউন্ড চালু হলে আগে থেকে চলতে থাকা সাউন্ডটি বদলে যায়।
- **আপনার নিজের মডিউল সবার আগে।** Python সবকিছুর পরে, একদম শেষে Pythonista-এর নামগুলো খোঁজে। আপনি যদি pip দিয়ে একই নামের কোনো প্যাকেজ ইনস্টল করেন (যেমন `keyboard` বা `sound`), অথবা আপনার স্ক্রিপ্টের পাশে `sound.py`-এর মতো কোনো ফাইল রাখেন, তবে Python আপনারটিই ব্যবহার করবে।

## প্রতিটি মডিউল

| Pythonista | Cove-এ যা কাজ করে | যা কাজ করে না |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | 0-এর বেশি ইনডেক্সসহ `get_image(idx)` |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` কোনো কাজ করে না | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, এবং `console`-এর অ্যালার্টগুলো | ফর্ম ফিল্ডের `tint_color` ও `icon` (উপেক্ষিত হয়) |
| `notification` | বিলম্ব, তারিখ ট্রিগার, পুনরাবৃত্তি (প্রতি ঘণ্টা, দৈনিক, সাপ্তাহিক, মাসিক), লিংক, বোতাম ও একটি ছবিসহ `schedule`; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | লোকেশন ট্রিগার, টেক্সট ফিল্ডসহ বোতাম, প্রতি বোতামের জন্য আলাদা লিংক, কাস্টম সাউন্ড (ডিফল্ট সাউন্ড বাজে) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | অন্যান্য অ্যালবাম, এডিটিং, লুকানো, ফেভারিট করা বা ছবি মুছে ফেলা, `get_ui_image`, মেটাডাটা। `get_assets` এবং অ্যালবামগুলোতে সর্বশেষ ১০০টি ছবি থাকে |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` এবং `stop_updates` গৃহীত হয় | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` এবং `stop_updates` গৃহীত হয় | প্রতিটি রিডিং নিতে প্রায় এক-দশমাংশ সেকেন্ড সময় লাগে |
| `sound` | সাউন্ড ফাইলসহ `play_effect`, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, দৈর্ঘ্যসহ `Recorder` | Pythonista-এর বিল্ট-ইন সাউন্ড (`'arcade:Coin_1'`), `pitch` ও `pan` (উপেক্ষিত), সময়ের আগে রেকর্ডিং থামানো, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; নাম, প্রতিষ্ঠান, পদবি, ফোন, ইমেইল, ওয়েব ঠিকানা ও জন্মদিন | নোট, ছবি, ঠিকানা পরিবর্তন করা (পড়া যায়), ফোনেটিক নাম, প্রিফিক্স ও সাফিক্স, সম্পর্কিত নাম, সোশ্যাল প্রোফাইল, গ্রুপ তৈরি বা পরিবর্তন করা |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `save()`-সহ `Reminder`, `delete_reminder`, তারিখসহ একটি `Alarm` | তালিকা তৈরি, নাম পরিবর্তন বা মুছে ফেলা, লোকেশন অ্যালার্ম, একাধিক অ্যালার্ম |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` Safari খোলে | Pythonista-এর বিল্ট-ইন ব্রাউজার |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | এগুলো ইমপোর্ট করলে তার বদলে কী ব্যবহার করতে হবে তা বলে দেয় |

## অ্যালার্ট ও ডায়ালগ

এই Pythonista স্ক্রিপ্টটি কোনো পরিবর্তন ছাড়াই Cove-এ চলে:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert`-এ Cancel ট্যাপ করলে `KeyboardInterrupt` তৈরি হয় এবং স্ক্রিপ্টটি থেমে যায়। `list_dialog` বন্ধ করলে `None` রিটার্ন করে।

Cove SDK-তেও একই কাজ করা যায়, যেখানে Cancel কখনোই স্ক্রিপ্ট থামায় না:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` এবং `edit_list_dialog` একটি শিট-এ ছোট ওয়েব পেজ দেখায়। এর Done বোতাম মানগুলো রিটার্ন করে, আর শিটটি বন্ধ করলে `None` রিটার্ন করে।

## ছবি এবং ক্যামেরা

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` এবং `photos.pick_image()` সিস্টেমের ফটো পিকার ব্যবহার করে, যার জন্য কোনো অনুমতির প্রয়োজন হয় না। `get_assets()` এবং `get_screenshots_album()` প্রথমবার ফটো লাইব্রেরিতে অ্যাক্সেসের অনুমতি চায়। এগুলোর অ্যাসেটগুলো `~/Cove SDK/Photos`-এ কপি হিসেবে থাকে, তাই আপনি সেগুলো পড়তে পারবেন, কিন্তু লাইব্রেরিতে এডিট বা ডিলিট করতে পারবেন না।

লাইব্রেরির একদম নতুন ছবিগুলো প্রায়ই HEIC ফরম্যাটের হয়, এবং Pillow HEIC খুলতে পারে না। তখন `Asset.get_image()` সেটি জানিয়ে দেয়। `pick_image()`, `pick_asset()` এবং `capture_image()` থেকে পাওয়া ছবিগুলো JPEG ফরম্যাটের হয়।

## সাউন্ড ও স্পিচ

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

Cove-এ `Recorder.record()`-এর জন্য সেকেন্ডে একটি দৈর্ঘ্য দেওয়া প্রয়োজন, এবং রেকর্ডিং ততক্ষণই চলে: শেষ হওয়ার আগে `stop()` কল করলে `NotImplementedError` দেখায়। `recorder.wait()` হলো Cove-এর একটি বাড়তি সুবিধা: এটি ফাইল সেভ হওয়া পর্যন্ত অপেক্ষা করে।

`play_effect()` একটি সাউন্ড ফাইল বাজায়, যেমন আপনার স্ক্রিপ্টের পাশে রাখা `.wav`, `.mp3` বা `.m4a` ফাইল। Pythonista-এর বিল্ট-ইন সাউন্ডগুলো Cove-এ নেই।

## নোটিফিকেশন

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning`-এর মতো একটি লিংক এমন একটি নোটিফিকেশনে পরিণত হয়, যা ট্যাপ করলে Cove-এ `Scripts/log.py` চালায়। পাথটি Cove-এর ফোল্ডার থেকে নেওয়া হয়। অন্য যেকোনো লিংক যেমন আছে তেমনই খোলে।

## কীচেইন, কন্টাক্টস ও রিমাইন্ডার

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

keychain মডিউলটি আপনার স্ক্রিপ্টের [data.keychain.set](reference/data.md#data.keychain.set) দিয়ে সেভ করা পাসওয়ার্ডগুলোর পাশেই নিজের পাসওয়ার্ডগুলো রাখে। `contacts` ও `reminders` প্রথমবার অ্যাক্সেসের অনুমতি চায়, ঠিক Pythonista-এর মতোই। Cove-এ কন্টাক্ট আইডিগুলো সংখ্যা নয়, বরং টেক্সট।

## টার্মিনাল থেকে ব্যক্তিগত ডেটা

টার্মিনালে কোনো প্রোগ্রাম প্রথমবার ক্লিপবোর্ড, কীচেইন বা অন্যান্য ব্যক্তিগত ডেটা পড়তে চাইলে, Cove আপনাকে একবার জিজ্ঞাসা করে যে টার্মিনাল প্রোগ্রামগুলো এটি করতে পারবে কি না (দেখুন [ধারণাগুলো](concepts.md))।

## Cove SDK-তে এগিয়ে যাওয়া

পুরোনো স্ক্রিপ্টগুলো নিয়ে আসার জন্য Pythonista-এর মডিউলগুলো একটি দ্রুত উপায়। নতুন স্ক্রিপ্টের জন্য `cove` মডিউল আরও অনেক কিছু করতে পারে: ক্যালেন্ডার, উইজেট, লাইভ অ্যাক্টিভিটি, শর্টকাট, অন-ডিভাইস মডেল, আবহাওয়া, ম্যাপ, হেলথ, NFC এবং আরও অনেক কিছু। [শুরু করুন](getting-started.md) দিয়ে যাত্রা শুরু করুন, অথবা [রেফারেন্স](reference/index.md)-এ যেকোনো মেথড খুঁজে নিন।

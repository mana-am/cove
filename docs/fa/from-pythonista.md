# مهاجرت از Pythonista

Cove دارای ماژول‌هایی با نام و توابع مشابه Pythonista است: `clipboard`، `console`، `dialogs`، `notification`، `photos`، `location`، `motion`، `sound`، `speech`، `contacts`، `reminders` و `keychain`. بسیاری از اسکریپت‌های Pythonista بدون تغییر در Cove اجرا می‌شوند.

این ماژول‌ها بر پایه Cove SDK (`import cove`) ساخته شده‌اند، بنابراین هر جا `import cove` کار کند، این‌ها هم کار می‌کنند. وقتی Pythonista کاری را انجام می‌دهد که Cove نمی‌تواند، تابع خطای `NotImplementedError` را صادر می‌کند و می‌گوید به جای آن از چه چیزی استفاده کنید. هرگز تظاهر به کار کردن نمی‌کند.

## فعال‌سازی آن‌ها

این دستور را یک بار در ترمینال Cove اجرا کنید:

```sh
python3 -m cove.pythonista
```

از آن به بعد، هر اسکریپت Python می‌تواند `import console`، `import dialogs` و بقیه را انجام دهد. یک اسکریپت Pythonista را در پوشه Cove کپی و اجرا کنید.

این دستور یک فایل کوچک به نام `cove_pythonista.pth` به پوشه بسته‌های Python شما اضافه می‌کند. در محیط مجازی، آن را داخل همان محیط اجرا کنید. برای غیرفعال کردن دوباره ماژول‌ها، `python3 -m cove.pythonista --remove` را اجرا کنید.

برای یک اسکریپت تکی، دو خط در بالای فایل همین کار را انجام می‌دهد:

```python
import cove.pythonista
cove.pythonista.activate()
```

## تفاوت‌های اصلی

- **Python واقعی.** Python در Cove همان CPython همراه با pip و یک ترمینال است. اسکریپت شما می‌تواند در کنار ماژول‌های Pythonista از هر بسته‌ای استفاده کند.
- **بدون `ui` و بدون `scene` مخصوص Pythonista.** ماژول `ui` و API مربوط به `scene` در Pythonista داخل Cove وجود ندارند. برای پنجره‌های محاوره‌ای از `dialogs` و `console` استفاده کنید، یا صفحه وب خودتان را با [ui.showWebPage](reference/ui.md#ui.showWebPage) نمایش دهید. وارد کردن `ui` یا `scene` خطای `ImportError` همراه با یک راهنمای کوتاه صادر می‌کند.
- **دکمه لغو مانند Pythonista عمل می‌کند.** دکمه لغو در هشدارها (`console.alert`، `input_alert` ...) خطای `KeyboardInterrupt` صادر می‌کند. یک پنجره لغوشده (`list_dialog`، `form_dialog`، `date_dialog` ...) مقدار `None` برمی‌گرداند.
- **تصاویر از نوع PIL هستند.** توابعی که تصویر برمی‌گردانند، مانند Pythonista، هر زمان که Pillow در دسترس باشد یک تصویر PIL می‌دهند (Cove Python به‌صورت پیش‌فرض Pillow را دارد؛ در محیطی بدون Pillow، بایت‌های فایل را می‌دهند).
- **هر بار یک صدا.** Cove یک پخش‌کننده دارد. صدای جدید جایگزین صدایی می‌شود که در حال پخش است.
- **ماژول‌های خودتان در اولویت هستند.** Python نام‌های Pythonista را در آخر، پس از همه چیزهای دیگر جستجو می‌کند. اگر با pip بسته‌ای با همان نام نصب کنید (برای مثال `keyboard` یا `sound`)، یا فایلی مانند `sound.py` کنار اسکریپت خود نگه دارید، Python از مال شما استفاده می‌کند.

## همه ماژول‌ها

| Pythonista | در Cove کار می‌کند | کار نمی‌کند |
| --- | --- | --- |
| `clipboard` | `get`، `set`، `get_image`، `set_image` | `get_image(idx)` با اندیس بزرگ‌تر از 0 |
| `console` | `alert`، `input_alert`، `password_alert`، `login_alert`، `hud_alert`، `clear`، `quicklook`، `open_in`، `show_image`، `secure_input`، `set_idle_timer_disabled`، `write_link`؛ توابع `set_color`، `set_font`، `hide_output`، `show_activity` و `hide_activity` کاری انجام نمی‌دهند | `is_in_background` |
| `dialogs` | `list_dialog`، `form_dialog`، `text_dialog`، `edit_list_dialog`، `date_dialog`، `time_dialog`، `datetime_dialog`، `duration_dialog`، `share_text`، `share_url`، `share_image`، `pick_document` و هشدارهای `console` | `tint_color` و `icon` فیلدهای فرم (نادیده گرفته می‌شوند) |
| `notification` | `schedule` با تأخیر، محرک تاریخ، تکرار (ساعتی، روزانه، هفتگی، ماهانه)، لینک، دکمه‌ها و یک تصویر؛ `get_scheduled`، `cancel`، `cancel_all`، `remove_delivered`، `remove_all_delivered` | محرک‌های مکانی، دکمه‌های دارای فیلد متنی، لینک متفاوت برای هر دکمه، صداهای سفارشی (صدای پیش‌فرض پخش می‌شود) |
| `photos` | `pick_asset`، `pick_image`، `capture_image`، `save_image`، `get_assets`، `get_screenshots_album`، `get_recently_added_album`، `create_image_asset`، `get_image`؛ `Asset.get_image`، `get_image_data` | سایر آلبوم‌ها، ویرایش، پنهان کردن، برگزیدن یا حذف عکس‌ها، `get_ui_image`، فراداده. `get_assets` و آلبوم‌ها جدیدترین 100 عکس را نگه می‌دارند |
| `location` | `get_location`، `geocode`، `reverse_geocode`، `is_authorized`؛ `start_updates` و `stop_updates` پذیرفته می‌شوند | `render_map_snapshot` |
| `motion` | `get_gravity`، `get_user_acceleration`، `get_attitude`، `get_magnetic_field`؛ `start_updates` و `stop_updates` پذیرفته می‌شوند | هر خواندن حدود یک‌دهم ثانیه طول می‌کشد |
| `sound` | `play_effect` با یک فایل صوتی، `stop_effect`، `stop_all_effects`، `set_volume`، `Player`، `Recorder` با مدت زمان مشخص | صداهای داخلی Pythonista (`'arcade:Coin_1'`)، `pitch` و `pan` (نادیده گرفته می‌شوند)، توقف زودهنگام ضبط، `Recorder.pause`، `meters`، `MIDIPlayer` |
| `speech` | `say`، `stop`، `is_speaking`، `recognize`، `get_synthesis_languages`، `get_recognition_languages` | |
| `contacts` | `get_all_people`، `find`، `get_person`، `add_person`، `remove_person`، `save`، `revert`، `get_all_groups`، `get_group`، `Group.get_members`؛ نام‌ها، سازمان، شغل، تلفن‌ها، ایمیل‌ها، نشانی‌های وب و تاریخ تولدها | یادداشت‌ها، تصاویر، تغییر نشانی‌ها (قابل خواندن هستند)، نام‌های آوایی، پیشوندها و پسوندها، نام‌های مرتبط، نمایه‌های اجتماعی، ساخت یا تغییر گروه‌ها |
| `reminders` | `get_reminders`، `get_all_calendars`، `get_default_calendar`، `get_calendar`، `Reminder` با `save()`، `delete_reminder`، یک `Alarm` با تاریخ | ساخت، تغییر نام یا حذف فهرست‌ها، هشدارهای مکانی، بیش از یک هشدار |
| `keychain` | `get_password`، `set_password`، `delete_password`، `get_services`، `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` مرورگر Safari را باز می‌کند | مرورگر داخلی Pythonista |
| `ui`، `scene`، `objc_util`، `appex`، `editor`، `keyboard`، `canvas`، `cb` | | وارد کردن آن‌ها می‌گوید به جای آن از چه چیزی استفاده کنید |

## هشدارها و پنجره‌های محاوره‌ای

این اسکریپت Pythonista بدون تغییر در Cove اجرا می‌شود:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

ضربه زدن روی لغو در `input_alert` خطای `KeyboardInterrupt` صادر می‌کند و اسکریپت را متوقف می‌کند. بستن `list_dialog` مقدار `None` برمی‌گرداند.

همین کار با Cove SDK، که در آن لغو هرگز اسکریپت را متوقف نمی‌کند:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

توابع `form_dialog`، `text_dialog` و `edit_list_dialog` یک صفحه وب کوچک را در یک برگه نمایش می‌دهند. دکمه انجام آن مقادیر را برمی‌گرداند و بستن برگه مقدار `None` برمی‌گرداند.

## عکس‌ها و دوربین

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

توابع `photos.pick_asset()` و `photos.pick_image()` از انتخاب‌گر عکس سیستم استفاده می‌کنند که نیازی به مجوز ندارد. `get_assets()` و `get_screenshots_album()` برای اولین بار درخواست دسترسی به کتابخانه عکس را می‌دهند. فایل‌های آن‌ها کپی‌هایی در `~/Cove SDK/Photos` هستند، بنابراین می‌توانید آن‌ها را بخوانید، اما نمی‌توانید در کتابخانه ویرایش یا حذفشان کنید.

جدیدترین عکس‌های کتابخانه اغلب HEIC هستند و Pillow نمی‌تواند HEIC را باز کند. در این صورت `Asset.get_image()` این موضوع را اعلام می‌کند. تصاویر حاصل از `pick_image()`، `pick_asset()` و `capture_image()` با فرمت JPEG هستند.

## صدا و گفتار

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

تابع `Recorder.record()` در Cove به مدت زمان بر حسب ثانیه نیاز دارد و ضبط به همان اندازه طول می‌کشد: فراخوانی `stop()` پیش از پایان خطای `NotImplementedError` صادر می‌کند. `recorder.wait()` یکی از افزودنی‌های Cove است: صبر می‌کند تا فایل ذخیره شود.

`play_effect()` یک فایل صوتی مانند `.wav`، `.mp3` یا `.m4a` را که کنار اسکریپت خود قرار داده‌اید پخش می‌کند. صداهای داخلی Pythonista در Cove وجود ندارند.

## اعلان‌ها

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

لینکی مانند `pythonista3://Scripts/log.py?action=run&args=morning` به اعلانی تبدیل می‌شود که با ضربه زدن روی آن، `Scripts/log.py` در Cove اجرا می‌شود. مسیر از پوشه Cove گرفته می‌شود. هر لینک دیگری همان‌طور که هست باز می‌شود.

## دسته‌کلید، مخاطبین و یادآورها

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

ماژول keychain رمزهای عبور خود را کنار رمزهایی نگه می‌دارد که اسکریپت‌های شما با [data.keychain.set](reference/data.md#data.keychain.set) ذخیره می‌کنند. `contacts` و `reminders` مانند Pythonista در اولین بار درخواست دسترسی می‌کنند. در Cove، شناسه‌های مخاطبین متن هستند، نه عدد.

## داده‌های شخصی از ترمینال

اولین باری که برنامه‌ای در ترمینال کلیپ‌بورد، دسته‌کلید یا سایر داده‌های شخصی را می‌خواند، Cove یک بار از شما می‌پرسد که آیا برنامه‌های ترمینال اجازه این کار را دارند یا نه (ببینید: [مفاهیم](concepts.md)).

## رفتن به سراغ Cove SDK

ماژول‌های Pythonista راه سریعی برای آوردن اسکریپت‌های قدیمی هستند. برای اسکریپت‌های جدید، ماژول `cove` کارهای بیشتری انجام می‌دهد: تقویم‌ها، ویجت‌ها، فعالیت‌های زنده، میان‌برها، مدل روی دستگاه، آب‌وهوا، نقشه‌ها، سلامت، NFC و موارد دیگر. با [شروع کار](getting-started.md) آغاز کنید، یا هر متدی را در [مرجع](reference/index.md) پیدا کنید.

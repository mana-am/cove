# Pythonista سے منتقلی

Cove میں Pythonista کے ناموں اور فنکشنز والے ماڈیولز موجود ہیں: `clipboard`، `console`، `dialogs`، `notification`، `photos`، `location`، `motion`، `sound`، `speech`، `contacts`، `reminders` اور `keychain`۔ بہت سے Pythonista اسکرپٹس Cove میں بغیر کسی تبدیلی کے چلتے ہیں۔

یہ ماڈیولز Cove SDK (`import cove`) پر بنے ہیں، اس لیے یہ ہر اس جگہ کام کرتے ہیں جہاں `import cove` کام کرتا ہے۔ جب Pythonista کوئی ایسا کام کر سکتا ہو جو Cove نہیں کر سکتا، تو فنکشن `NotImplementedError` دیتا ہے اور بتاتا ہے کہ اس کی جگہ کیا استعمال کرنا ہے۔ یہ کبھی بھی کام کرنے کا دکھاوا نہیں کرتا۔

## انہیں آن کریں

Cove کے ٹرمینل میں یہ کمانڈ ایک بار چلائیں:

```sh
python3 -m cove.pythonista
```

اس کے بعد سے، ہر Python اسکرپٹ `import console`، `import dialogs` اور باقی ماڈیولز کو امپورٹ کر سکتا ہے۔ کوئی Pythonista اسکرپٹ Cove کے فولڈر میں کاپی کریں اور اسے چلائیں۔

یہ کمانڈ آپ کے Python کے پیکجز فولڈر میں ایک چھوٹی سی فائل `cove_pythonista.pth` شامل کر دیتی ہے۔ ورچوئل انوائرنمنٹ میں، اسے انوائرنمنٹ کے اندر چلائیں۔ ماڈیولز کو دوبارہ بند کرنے کے لیے `python3 -m cove.pythonista --remove` چلائیں۔

کسی ایک اسکرپٹ کے لیے، اوپر دو لائنیں شامل کرنے سے بھی یہی کام ہوتا ہے:

```python
import cove.pythonista
cove.pythonista.activate()
```

## اہم فرق

- **اصلی Python۔** Cove کا Python اصل CPython ہے جس میں pip اور ٹرمینل شامل ہیں۔ آپ کا اسکرپٹ Pythonista کے ماڈیولز کے ساتھ کوئی بھی پیکج استعمال کر سکتا ہے۔
- **کوئی `ui` اور کوئی Pythonista `scene` نہیں۔** Pythonista کا `ui` ماڈیول اور اس کی `scene` API Cove میں موجود نہیں ہیں۔ ڈائیلاگز کے لیے `dialogs` اور `console` استعمال کریں، یا [ui.showWebPage](reference/ui.md#ui.showWebPage) کے ذریعے اپنا ویب صفحہ دکھائیں۔ `ui` یا `scene` امپورٹ کرنے پر ایک مختصر اشارے کے ساتھ `ImportError` آتا ہے۔
- **منسوخ کرنا Pythonista کی طرح کام کرتا ہے۔** الرٹ کا Cancel بٹن (`console.alert`، `input_alert` ...) `KeyboardInterrupt` پیدا کرتا ہے۔ منسوخ کیا گیا ڈائیلاگ (`list_dialog`، `form_dialog`، `date_dialog` ...) `None` واپس کرتا ہے۔
- **تصاویر PIL تصاویر ہیں۔** تصویر واپس کرنے والے فنکشنز، Pythonista کی طرح، جب بھی Pillow دستیاب ہو ایک PIL تصویر دیتے ہیں (Cove Python میں Pillow پہلے سے شامل ہوتا ہے؛ بغیر Pillow والے ماحول میں وہ فائل کے بائٹس دیتے ہیں)۔
- **ایک وقت میں ایک آواز۔** Cove میں ایک ہی پلیئر ہے۔ نئی آواز چلتی ہوئی آواز کی جگہ لے لیتی ہے۔
- **آپ کے اپنے ماڈیولز پہلے آتے ہیں۔** Python باقی سب چیزوں کے بعد آخر میں Pythonista کے نام تلاش کرتا ہے۔ اگر آپ pip سے اسی نام کا کوئی پیکج انسٹال کرتے ہیں (مثال کے طور پر `keyboard` یا `sound`)، یا اپنے اسکرپٹ کے ساتھ `sound.py` جیسی کوئی فائل رکھتے ہیں، تو Python آپ کا ماڈیول استعمال کرتا ہے۔

## ہر ماڈیول

| Pythonista | Cove میں کام کرتا ہے | کام نہیں کرتا |
| --- | --- | --- |
| `clipboard` | `get`، `set`، `get_image`، `set_image` | 0 سے بڑے انڈیکس کے ساتھ `get_image(idx)` |
| `console` | `alert`، `input_alert`، `password_alert`، `login_alert`، `hud_alert`، `clear`، `quicklook`، `open_in`، `show_image`، `secure_input`، `set_idle_timer_disabled`، `write_link`؛ `set_color`، `set_font`، `hide_output`، `show_activity`، `hide_activity` کچھ نہیں کرتے | `is_in_background` |
| `dialogs` | `list_dialog`، `form_dialog`، `text_dialog`، `edit_list_dialog`، `date_dialog`، `time_dialog`، `datetime_dialog`، `duration_dialog`، `share_text`، `share_url`، `share_image`، `pick_document`، اور `console` کے الرٹس | فارم فیلڈز کے `tint_color` اور `icon` (نظر انداز کر دیے جاتے ہیں) |
| `notification` | تاخیر کے ساتھ `schedule`، تاریخ کا ٹرگر، تکرار (ہر گھنٹے، روزانہ، ہفتہ وار، ماہانہ)، لنک، بٹن اور ایک تصویر؛ `get_scheduled`، `cancel`، `cancel_all`، `remove_delivered`، `remove_all_delivered` | لوکیشن ٹرگرز، ٹیکسٹ فیلڈ والے بٹن، ہر بٹن کے لیے الگ لنک، کسٹم آوازیں (ڈیفالٹ آواز بجتی ہے) |
| `photos` | `pick_asset`، `pick_image`، `capture_image`، `save_image`، `get_assets`، `get_screenshots_album`، `get_recently_added_album`، `create_image_asset`، `get_image`؛ `Asset.get_image`، `get_image_data` | دوسرے البمز، تصاویر میں ترمیم، چھپانا، پسندیدہ بنانا یا حذف کرنا، `get_ui_image`، میٹا ڈیٹا۔ `get_assets` اور البمز میں تازہ ترین 100 تصاویر ہوتی ہیں |
| `location` | `get_location`، `geocode`، `reverse_geocode`، `is_authorized`؛ `start_updates` اور `stop_updates` قبول کیے جاتے ہیں | `render_map_snapshot` |
| `motion` | `get_gravity`، `get_user_acceleration`، `get_attitude`، `get_magnetic_field`؛ `start_updates` اور `stop_updates` قبول کیے جاتے ہیں | ہر ریڈنگ میں تقریباً ایک سیکنڈ کا دسواں حصہ لگتا ہے |
| `sound` | ساؤنڈ فائل کے ساتھ `play_effect`، `stop_effect`، `stop_all_effects`، `set_volume`، `Player`، دورانیے کے ساتھ `Recorder` | Pythonista کی بلٹ ان آوازیں (`'arcade:Coin_1'`)، `pitch` اور `pan` (نظر انداز)، ریکارڈنگ کو وقت سے پہلے روکنا، `Recorder.pause`، `meters`، `MIDIPlayer` |
| `speech` | `say`، `stop`، `is_speaking`، `recognize`، `get_synthesis_languages`، `get_recognition_languages` | |
| `contacts` | `get_all_people`، `find`، `get_person`، `add_person`، `remove_person`، `save`، `revert`، `get_all_groups`، `get_group`، `Group.get_members`؛ نام، ادارہ، عہدہ، فون نمبر، ای میلز، ویب ایڈریس اور سالگرہ | نوٹس، تصاویر، پتے تبدیل کرنا (انہیں پڑھا جا سکتا ہے)، صوتی نام، سابقے اور لاحقے، متعلقہ نام، سوشل پروفائلز، گروپس بنانا یا تبدیل کرنا |
| `reminders` | `get_reminders`، `get_all_calendars`، `get_default_calendar`، `get_calendar`، `save()` کے ساتھ `Reminder`، `delete_reminder`، تاریخ کے ساتھ ایک `Alarm` | فہرستیں بنانا، نام بدلنا یا حذف کرنا، لوکیشن الارمز، ایک سے زیادہ الارم |
| `keychain` | `get_password`، `set_password`، `delete_password`، `get_services`، `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` Safari کھولتا ہے | Pythonista کا بلٹ ان براؤزر |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | انہیں امپورٹ کرنے پر بتایا جاتا ہے کہ ان کی جگہ کیا استعمال کرنا ہے |

## الرٹس اور ڈائیلاگز

یہ Pythonista اسکرپٹ Cove میں بغیر کسی تبدیلی کے چلتا ہے:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert` میں Cancel پر ٹیپ کرنے سے `KeyboardInterrupt` پیدا ہوتا ہے اور اسکرپٹ رک جاتا ہے۔ `list_dialog` بند کرنے پر `None` واپس آتا ہے۔

Cove SDK کے ساتھ بھی یہی کام، جہاں Cancel کبھی اسکرپٹ کو نہیں روکتا:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`، `text_dialog` اور `edit_list_dialog` ایک شیٹ میں چھوٹا ویب صفحہ دکھاتے ہیں۔ اس کا Done بٹن قدریں واپس کرتا ہے، اور شیٹ بند کرنے پر `None` واپس آتا ہے۔

## تصاویر اور کیمرا

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` اور `photos.pick_image()` سسٹم کا فوٹو پکر استعمال کرتے ہیں، جس کے لیے کسی اجازت کی ضرورت نہیں ہوتی۔ `get_assets()` اور `get_screenshots_album()` پہلی بار فوٹو لائبریری تک رسائی کی اجازت مانگتے ہیں۔ ان کے اثاثے `~/Cove SDK/Photos` میں کاپیاں ہوتے ہیں، اس لیے آپ انہیں پڑھ سکتے ہیں، لیکن لائبریری میں ان میں ترمیم یا انہیں حذف نہیں کر سکتے۔

لائبریری میں تازہ ترین تصاویر اکثر HEIC ہوتی ہیں، اور Pillow HEIC نہیں کھول سکتا۔ اس صورت میں `Asset.get_image()` یہ بات بتا دیتا ہے۔ `pick_image()`، `pick_asset()` اور `capture_image()` سے حاصل ہونے والی تصاویر JPEG ہوتی ہیں۔

## آواز اور تقریر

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

Cove میں `Recorder.record()` کو سیکنڈز میں دورانیہ درکار ہوتا ہے، اور ریکارڈنگ اتنی ہی دیر چلتی ہے: وقت سے پہلے `stop()` کرنے پر `NotImplementedError` آتا ہے۔ `recorder.wait()` Cove کا ایک اضافہ ہے: یہ فائل محفوظ ہونے تک انتظار کرتا ہے۔

`play_effect()` کوئی ساؤنڈ فائل چلاتا ہے، جیسے آپ کے اسکرپٹ کے ساتھ رکھی ہوئی `.wav`، `.mp3` یا `.m4a` فائل۔ Pythonista کی بلٹ ان آوازیں Cove میں موجود نہیں ہیں۔

## اطلاعات

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning` جیسا لنک ایک ایسی اطلاع بن جاتا ہے جو ٹیپ کرنے پر Cove میں `Scripts/log.py` چلاتی ہے۔ راستہ Cove کے فولڈر سے لیا جاتا ہے۔ کوئی بھی دوسرا لنک جوں کا توں کھلتا ہے۔

## کی چین، رابطے اور یاد دہانیاں

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

keychain ماڈیول اپنے پاس ورڈز انہی پاس ورڈز کے ساتھ رکھتا ہے جو آپ کے اسکرپٹس [data.keychain.set](reference/data.md#data.keychain.set) کے ذریعے محفوظ کرتے ہیں۔ `contacts` اور `reminders` پہلی بار رسائی کی اجازت مانگتے ہیں، بالکل Pythonista کی طرح۔ Cove میں، رابطوں کی آئی ڈیز ٹیکسٹ ہوتی ہیں، نمبر نہیں۔

## ٹرمینل سے ذاتی ڈیٹا

پہلی بار جب ٹرمینل میں کوئی پروگرام کلپ بورڈ، کی چین یا دیگر ذاتی ڈیٹا پڑھتا ہے، تو Cove آپ سے ایک بار پوچھتا ہے کہ آیا ٹرمینل پروگرامز ایسا کر سکتے ہیں (دیکھیں [تصورات](concepts.md))۔

## Cove SDK کی طرف منتقلی

پرانے اسکرپٹس لانے کے لیے Pythonista کے ماڈیولز ایک تیز طریقہ ہیں۔ نئے اسکرپٹس کے لیے، `cove` ماڈیول زیادہ کام کر سکتا ہے: کیلنڈرز، وجیٹس، Live Activities، Shortcuts، آن ڈیوائس ماڈل، موسم، نقشے، Health، NFC اور بہت کچھ۔ [شروعات کریں](getting-started.md) سے آغاز کریں، یا [حوالہ](reference/index.md) میں کوئی بھی طریقہ تلاش کریں۔

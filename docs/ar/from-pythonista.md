# الانتقال من Pythonista

يحتوي Cove على وحدات تحمل أسماء ودوال وحدات Pythonista نفسها: `clipboard` و`console` و`dialogs` و`notification` و`photos` و`location` و`motion` و`sound` و`speech` و`contacts` و`reminders` و`keychain`. تعمل الكثير من نصوص Pythonista البرمجية في Cove دون أي تعديل.

تعتمد هذه الوحدات على Cove SDK (`import cove`)، لذا فهي تعمل أينما يعمل `import cove`. وعندما يدعم Pythonista ميزة لا يدعمها Cove، ترفع الدالة `NotImplementedError` وتوضح لك البديل المناسب، ولا تتظاهر أبدًا بأنها تعمل.

## تفعيل الوحدات

شغّل هذا الأمر مرة واحدة في طرفية Cove:

```sh
python3 -m cove.pythonista
```

منذ تلك اللحظة، سيتمكن أي نص برمجي بلغة Python من استدعاء `import console` و`import dialogs` وبقية الوحدات. انسخ نص Pythonista البرمجي إلى مجلد Cove وشغّله.

يضيف هذا الأمر ملفًا صغيرًا باسم `cove_pythonista.pth` إلى مجلد حزم Python لديك. وإذا كنت تستخدم بيئة افتراضية، فشغّل الأمر داخلها. لإيقاف الوحدات مجددًا، شغّل `python3 -m cove.pythonista --remove`.

ولتشغيلها في نص برمجي واحد فقط، يكفي إضافة سطرين في بدايته:

```python
import cove.pythonista
cove.pythonista.activate()
```

## الفروق الرئيسية

- **Python حقيقي.** يعتمد Python في Cove على CPython مع pip وطرفية. ويمكن لنصك البرمجي استخدام أي حزمة إلى جانب وحدات Pythonista.
- **لا توجد `ui` ولا `scene` الخاصة بـ Pythonista.** وحدة `ui` وواجهة `scene` في Pythonista غير متوفرتين في Cove. استخدم `dialogs` و`console` لمربعات الحوار، أو اعرض صفحة ويب خاصة بك عبر [ui.showWebPage](reference/ui.md#ui.showWebPage). يؤدي استيراد `ui` أو `scene` إلى رفع `ImportError` مع تلميح قصير.
- **زر الإلغاء يعمل كما في Pythonista.** يرفع زر Cancel في التنبيهات (`console.alert` و`input_alert` ...) الاستثناء `KeyboardInterrupt`. أما إلغاء مربع حوار (`list_dialog` و`form_dialog` و`date_dialog` ...) فيُرجع `None`.
- **الصور هي صور PIL.** الدوال التي تُرجع صورة تعطي صورة PIL، كما في Pythonista، متى ما توفرت مكتبة Pillow (يأتي Cove Python مزودًا بـ Pillow جاهزًا؛ وفي أي بيئة لا تتوفر فيها Pillow تُرجع الدالة بايتات الملف).
- **صوت واحد في كل مرة.** يمتلك Cove مشغّل صوت واحدًا، وأي صوت جديد يحل محل الصوت الذي يتم تشغيله حاليًا.
- **وحداتك الخاصة لها الأولوية.** يبحث Python عن أسماء وحدات Pythonista في النهاية، بعد كل شيء آخر. فإذا ثبّتَ حزمة عبر pip تحمل الاسم نفسه (مثل `keyboard` أو `sound`)، أو وضعت ملفًا مثل `sound.py` بجانب نصك البرمجي، فسيستخدم Python ملفك أنت.

## كل الوحدات

| Pythonista | ما يعمل في Cove | ما لا يعمل |
| --- | --- | --- |
| `clipboard` | `get`، `set`، `get_image`، `set_image` | `get_image(idx)` مع فهرس أكبر من 0 |
| `console` | `alert`، `input_alert`، `password_alert`، `login_alert`، `hud_alert`، `clear`، `quicklook`، `open_in`، `show_image`، `secure_input`، `set_idle_timer_disabled`، `write_link`؛ أما `set_color` و`set_font` و`hide_output` و`show_activity` و`hide_activity` فلا تفعل شيئًا | `is_in_background` |
| `dialogs` | `list_dialog`، `form_dialog`، `text_dialog`، `edit_list_dialog`، `date_dialog`، `time_dialog`، `datetime_dialog`، `duration_dialog`، `share_text`، `share_url`، `share_image`، `pick_document`، وتنبيهات `console` | `tint_color` و`icon` في حقول النماذج (يتم تجاهلهما) |
| `notification` | `schedule` مع تأخير زمني، ومُشغّل تاريخ، وتكرار (كل ساعة، يوميًا، أسبوعيًا، شهريًا)، ورابط، وأزرار، وصورة واحدة؛ و`get_scheduled`، `cancel`، `cancel_all`، `remove_delivered`، `remove_all_delivered` | مُشغّلات الموقع الجغرافي، والأزرار المزودة بحقل نصي، ورابط مختلف لكل زر، والأصوات المخصصة (يتم تشغيل الصوت الافتراضي) |
| `photos` | `pick_asset`، `pick_image`، `capture_image`، `save_image`، `get_assets`، `get_screenshots_album`، `get_recently_added_album`، `create_image_asset`، `get_image`؛ و`Asset.get_image`، `get_image_data` | الألبومات الأخرى، وتعديل الصور أو إخفاؤها أو تفضيلها أو حذفها، و`get_ui_image`، والبيانات الوصفية. يحتفظ `get_assets` والألبومات بأحدث 100 صورة |
| `location` | `get_location`، `geocode`، `reverse_geocode`، `is_authorized`؛ ويتم قبول `start_updates` و`stop_updates` | `render_map_snapshot` |
| `motion` | `get_gravity`، `get_user_acceleration`، `get_attitude`، `get_magnetic_field`؛ ويتم قبول `start_updates` و`stop_updates` | تستغرق كل قراءة نحو عُشر ثانية |
| `sound` | `play_effect` مع ملف صوتي، `stop_effect`، `stop_all_effects`، `set_volume`، `Player`، و`Recorder` مع تحديد المدة | الأصوات المدمجة في Pythonista (`'arcade:Coin_1'`)، و`pitch` و`pan` (يتم تجاهلهما)، وإيقاف التسجيل مبكرًا، و`Recorder.pause`، و`meters`، و`MIDIPlayer` |
| `speech` | `say`، `stop`، `is_speaking`، `recognize`، `get_synthesis_languages`، `get_recognition_languages` | |
| `contacts` | `get_all_people`، `find`، `get_person`، `add_person`، `remove_person`، `save`، `revert`، `get_all_groups`، `get_group`، `Group.get_members`؛ والأسماء والمؤسسة والوظيفة والهواتف والبريد الإلكتروني وعناوين الويب وأعياد الميلاد | الملاحظات، والصور، وتعديل العناوين (يمكن قراءتها فقط)، والأسماء الصوتية، والبادئات واللواحق، والأسماء المرتبطة، والملفات الاجتماعية، وإنشاء المجموعات أو تعديلها |
| `reminders` | `get_reminders`، `get_all_calendars`، `get_default_calendar`، `get_calendar`، و`Reminder` مع `save()`، و`delete_reminder`، و`Alarm` واحد مع تاريخ | إنشاء القوائم أو إعادة تسميتها أو حذفها، وتنبيهات الموقع الجغرافي، وأكثر من تنبيه واحد |
| `keychain` | `get_password`، `set_password`، `delete_password`، `get_services`، `reset_keychain` | |
| `webbrowser` | يفتح `webbrowser.open(url)` متصفح Safari | المتصفح المدمج في Pythonista |
| `ui`، `scene`، `objc_util`، `appex`، `editor`، `keyboard`، `canvas`، `cb` | | يوضح استيرادها البديل المناسب |

## التنبيهات ومربعات الحوار

يعمل نص Pythonista البرمجي التالي في Cove دون أي تغيير:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

يؤدي الضغط على Cancel في `input_alert` إلى رفع `KeyboardInterrupt` وإيقاف النص البرمجي، بينما يؤدي إغلاق `list_dialog` إلى إرجاع `None`.

وإليك المثال نفسه باستخدام Cove SDK، حيث لا يوقف زر Cancel النص البرمجي أبدًا:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

تعرض دوال `form_dialog` و`text_dialog` و`edit_list_dialog` صفحة ويب صغيرة في ورقة منبثقة. يُرجع زر Done القيم المدخلة، بينما يُرجع إغلاق الورقة `None`.

## الصور والكاميرا

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

تستخدم دالتا `photos.pick_asset()` و`photos.pick_image()` منتقي الصور الخاص بالنظام، وهو لا يتطلب أي إذن. أما `get_assets()` و`get_screenshots_album()` فتطلبان إذن الوصول إلى مكتبة الصور في المرة الأولى. وتكون أصولهما عبارة عن نسخ في `~/Cove SDK/Photos`، لذا يمكنك قراءتها، ولكن لا يمكنك تعديلها أو حذفها في المكتبة.

غالبًا ما تكون أحدث الصور في المكتبة بصيغة HEIC، ولا تستطيع مكتبة Pillow فتح صور HEIC؛ وعندها تبلغك `Asset.get_image()` بذلك. أما الصور الناتجة عن `pick_image()` و`pick_asset()` و`capture_image()` فتكون بصيغة JPEG.

## الصوت والنطق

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

تتطلب `Recorder.record()` تحديد مدة بالثواني في Cove، ويستمر التسجيل طوال تلك المدة: يؤدي استدعاء `stop()` قبل انتهائها إلى رفع `NotImplementedError`. وتُعد `recorder.wait()` إضافة خاصة بـ Cove؛ فهي تنتظر حتى يتم حفظ الملف.

تشغّل دالة `play_effect()` ملفًا صوتيًا مثل `.wav` أو `.mp3` أو `.m4a` تضعه بجانب نصك البرمجي. أما الأصوات المدمجة في Pythonista فغير متوفرة في Cove.

## الإشعارات

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

يتحول رابط مثل `pythonista3://Scripts/log.py?action=run&args=morning` إلى إشعار يشغّل `Scripts/log.py` في Cove عند الضغط عليه، ويؤخذ المسار من مجلد Cove. أما أي رابط آخر فيُفتح كما هو.

## سلسلة المفاتيح وجهات الاتصال والتذكيرات

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

تحفظ وحدة keychain كلمات المرور بجانب تلك التي تحفظها نصوصك البرمجية عبر [data.keychain.set](reference/data.md#data.keychain.set). وتطلب `contacts` و`reminders` إذن الوصول في المرة الأولى، تمامًا كما في Pythonista. في Cove، تكون معرّفات جهات الاتصال نصوصًا وليست أرقامًا.

## البيانات الشخصية من الطرفية

في المرة الأولى التي يقرأ فيها برنامج في الطرفية الحافظة أو سلسلة المفاتيح أو أي بيانات شخصية أخرى، يسألك Cove مرة واحدة عمّا إذا كان يُسمح لبرامج الطرفية بذلك (راجع [المفاهيم](concepts.md)).

## الانتقال إلى Cove SDK

تُعد وحدات Pythonista طريقة سريعة لنقل نصوصك البرمجية القديمة. أما للنصوص الجديدة، فتتيح وحدة `cove` إمكانات أوسع: التقويمات، والأدوات، والأنشطة المباشرة، والاختصارات، والنموذج المدمج على الجهاز، والطقس، والخرائط، وتطبيق صحتي، وNFC وغيرها. ابدأ مع [البدء السريع](getting-started.md)، أو ابحث عن أي دالة في [المرجع](reference/index.md).

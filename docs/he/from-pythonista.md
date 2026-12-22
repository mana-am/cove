# מעבר מ-Pythonista

ב-Cove יש מודולים עם השמות והפונקציות של Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` ו-`keychain`. סקריפטים רבים של Pythonista רצים ב-Cove ללא שינוי.

המודולים האלה בנויים על Cove SDK (`import cove`), ולכן הם עובדים בכל מקום שבו `import cove` עובד. כש-Pythonista יודעת לעשות משהו ש-Cove לא יודעת, הפונקציה זורקת `NotImplementedError` ומציינת במה להשתמש במקום זאת. היא לעולם לא מעמידה פנים שזה עובד.

## הפעלת המודולים

הריצו את הפקודה הבאה פעם אחת בטרמינל של Cove:

```sh
python3 -m cove.pythonista
```

מאותו רגע, כל סקריפט Python יכול להריץ `import console`, `import dialogs` ואת השאר. העתיקו סקריפט של Pythonista לתיקייה של Cove והריצו אותו.

הפקודה מוסיפה קובץ קטן, `cove_pythonista.pth`, לתיקיית החבילות של Python. בסביבה וירטואלית (virtual environment), הריצו אותה בתוך הסביבה. כדי לכבות את המודולים שוב, הריצו `python3 -m cove.pythonista --remove`.

עבור סקריפט בודד, שתי שורות בראש הקובץ עושות את אותו הדבר:

```python
import cove.pythonista
cove.pythonista.activate()
```

## ההבדלים העיקריים

- **Python אמיתי.** ה-Python של Cove הוא CPython עם pip וטרמינל. הסקריפט שלכם יכול להשתמש בכל חבילה לצד המודולים של Pythonista.
- **אין `ui` ואין `scene` של Pythonista.** המודול `ui` של Pythonista וה-API של `scene` שלה אינם נמצאים ב-Cove. השתמשו ב-`dialogs` וב-`console` לתיבות דו-שיח, או הציגו דף אינטרנט משלכם באמצעות [ui.showWebPage](reference/ui.md#ui.showWebPage). ייבוא של `ui` או `scene` זורק `ImportError` עם רמז קצר.
- **ביטול עובד כמו ב-Pythonista.** כפתור הביטול בהתראה (`console.alert`, `input_alert` ...) זורק `KeyboardInterrupt`. תיבת דו-שיח שבוטלה (`list_dialog`, `form_dialog`, `date_dialog` ...) מחזירה `None`.
- **תמונות הן תמונות PIL.** פונקציות שמחזירות תמונה נותנות תמונת PIL, כמו ב-Pythonista, בכל פעם ש-Pillow זמינה (Cove Python כולל את Pillow מראש; בסביבה ללא Pillow הן מחזירות את הבייטים של הקובץ).
- **צליל אחד בכל פעם.** ל-Cove יש נגן אחד. צליל חדש מחליף את הצליל שמתנגן כרגע.
- **המודולים שלכם קודמים.** Python מחפש את השמות של Pythonista אחרונים, אחרי כל השאר. אם תתקינו חבילה עם pip שיש לה אותו שם (למשל `keyboard` או `sound`), או תשמרו קובץ כמו `sound.py` לצד הסקריפט שלכם, Python ישתמש בשלכם.

## כל המודולים

| Pythonista | עובד ב-Cove | לא עובד |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` עם אינדקס גדול מ-0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` לא עושים כלום | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, וההתראות מתוך `console` | `tint_color` ו-`icon` של שדות טופס (מתעלמים מהם) |
| `notification` | `schedule` עם השהיה, טריגר תאריך, חזרות (שעתי, יומי, שבועי, חודשי), קישור, כפתורים ותמונה אחת; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | טריגרים של מיקום, כפתורים עם שדה טקסט, קישור שונה לכל כפתור, צלילים מותאמים אישית (מתנגן צליל ברירת המחדל) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | אלבומים אחרים, עריכה, הסתרה, סימון כמועדף או מחיקת תמונות, `get_ui_image`, מטא-נתונים. `get_assets` והאלבומים מחזיקים את 100 התמונות החדשות ביותר |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` ו-`stop_updates` מתקבלות | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` ו-`stop_updates` מתקבלות | כל קריאה לוקחת כעשירית שנייה |
| `sound` | `play_effect` עם קובץ צליל, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` עם אורך | הצלילים המובנים של Pythonista (`'arcade:Coin_1'`), `pitch` ו-`pan` (מתעלמים מהם), עצירת הקלטה מוקדם, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; שמות, ארגון, תפקיד, טלפונים, אימיילים, כתובות אינטרנט וימי הולדת | הערות, תמונות, שינוי כתובות (ניתן לקרוא אותן), שמות פונטיים, קידומות וסיומות, שמות קשורים, פרופילים חברתיים, יצירה או שינוי של קבוצות |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` עם `save()`, `delete_reminder`, `Alarm` אחד עם תאריך | יצירה, שינוי שם או מחיקה של רשימות, התראות מיקום, יותר מהתראה אחת |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` פותח את Safari | הדפדפן המובנה של Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | ייבוא שלהם אומר במה להשתמש במקום זאת |

## התראות ותיבות דו-שיח

הסקריפט הזה של Pythonista רץ ב-Cove ללא שינוי:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

הקשה על ביטול ב-`input_alert` זורקת `KeyboardInterrupt` ועוצרת את הסקריפט. סגירת `list_dialog` מחזירה `None`.

אותו הדבר עם Cove SDK, שבו ביטול לעולם לא עוצר את הסקריפט:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` ו-`edit_list_dialog` מציגות דף אינטרנט קטן בגיליון (sheet). כפתור הסיום שלו מחזיר את הערכים, וסגירת הגיליון מחזירה `None`.

## תמונות והמצלמה

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` ו-`photos.pick_image()` משתמשות בבוחר התמונות של המערכת, שאינו דורש הרשאה. `get_assets()` ו-`get_screenshots_album()` מבקשות גישה לספריית התמונות בפעם הראשונה. הנכסים שלהן הם עותקים ב-`~/Cove SDK/Photos`, כך שתוכלו לקרוא אותם, אך לא לערוך או למחוק אותם בספרייה.

התמונות החדשות ביותר בספרייה הן לעיתים קרובות בפורמט HEIC, ו-Pillow לא יכולה לפתוח HEIC. במקרה כזה `Asset.get_image()` מציינת זאת. תמונות מ-`pick_image()`, `pick_asset()` ו-`capture_image()` הן JPEG.

## צליל ודיבור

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

`Recorder.record()` דורשת אורך בשניות ב-Cove, וההקלטה רצה במשך הזמן הזה: קריאה ל-`stop()` לפני הסיום זורקת `NotImplementedError`. `recorder.wait()` היא תוספת של Cove: היא ממתינה עד שהקובץ נשמר.

`play_effect()` מנגנת קובץ צליל, כגון `.wav`, `.mp3` או `.m4a` ששמתם לצד הסקריפט שלכם. הצלילים המובנים של Pythonista אינם נמצאים ב-Cove.

## עדכונים (Notifications)

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

קישור כמו `pythonista3://Scripts/log.py?action=run&args=morning` הופך לעדכון שמריץ את `Scripts/log.py` ב-Cove כשמקישים עליו. הנתיב נלקח מהתיקייה של Cove. כל קישור אחר נפתח כפי שהוא.

## צרור מפתחות, אנשי קשר ותזכורות

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

המודול keychain שומר את הסיסמאות שלו לצד אלה שהסקריפטים שלכם שומרים עם [data.keychain.set](reference/data.md#data.keychain.set). `contacts` ו-`reminders` מבקשות גישה בפעם הראשונה, כמו ב-Pythonista. ב-Cove, מזהי אנשי קשר הם טקסט, לא מספרים.

## נתונים אישיים מהטרמינל

בפעם הראשונה שתוכנית בטרמינל קוראת מהלוח, מצרור המפתחות או מנתונים אישיים אחרים, Cove שואלת אתכם פעם אחת אם תוכניות טרמינל רשאיות לעשות זאת (ראו [מושגי יסוד](concepts.md)).

## מעבר ל-Cove SDK

המודולים של Pythonista הם דרך מהירה להעביר סקריפטים ישנים. עבור סקריפטים חדשים, המודול `cove` יכול לעשות יותר: לוחות שנה, ווידג׳טים, פעילויות חיות, קיצורים, המודל על המכשיר, מזג אוויר, מפות, בריאות, NFC ועוד. התחילו עם [צעדים ראשונים](getting-started.md), או מצאו כל מתודה ב-[חומר העזר](reference/index.md).

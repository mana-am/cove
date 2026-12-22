# Pythonista मधून येत आहात

Cove मध्ये Pythonista च्या नावांसारखीच आणि तशीच कार्ये करणारी मॉड्यूल्स आहेत: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` आणि `keychain`. अनेक Pythonista स्क्रिप्ट्स Cove मध्ये कोणत्याही बदलाशिवाय चालतात.

ही मॉड्यूल्स Cove SDK (`import cove`) वर आधारित आहेत, त्यामुळे जिथे `import cove` चालते तिथे ती काम करतात. जेव्हा Pythonista एखादी गोष्ट करू शकते जी Cove करू शकत नाही, तेव्हा ते फंक्शन `NotImplementedError` देते आणि त्याऐवजी काय वापरावे ते सांगते. ते काम करत असल्याचे खोटे भासवत नाही.

## ती सुरू करा

Cove च्या टर्मिनलमध्ये ही कमांड एकदा चालवा:

```sh
python3 -m cove.pythonista
```

त्यानंतर, प्रत्येक Python स्क्रिप्ट `import console`, `import dialogs` आणि इतर मॉड्यूल्स इम्पोर्ट करू शकते. Pythonista स्क्रिप्ट Cove च्या फोल्डरमध्ये कॉपी करा आणि चालवा.

ही कमांड तुमच्या Python च्या packages फोल्डरमध्ये `cove_pythonista.pth` नावाची एक छोटी फाइल जोडते. व्हर्च्युअल एन्व्हायर्नमेंटमध्ये असल्यास, ती एन्व्हायर्नमेंटच्या आत चालवा. ही मॉड्यूल्स पुन्हा बंद करण्यासाठी, `python3 -m cove.pythonista --remove` चालवा.

एकाच स्क्रिप्टसाठी, सुरुवातीच्या दोन ओळीही तेच काम करतात:

```python
import cove.pythonista
cove.pythonista.activate()
```

## मुख्य फरक

- **खरे Python.** Cove चे Python हे pip आणि टर्मिनलसह CPython आहे. तुमची स्क्रिप्ट Pythonista च्या मॉड्यूल्ससोबत कोणतेही पॅकेज वापरू शकते.
- **`ui` नाही आणि Pythonista चे `scene` नाही.** Pythonista चे `ui` मॉड्यूल आणि त्याचे `scene` API Cove मध्ये नाहीत. डायलॉगसाठी `dialogs` आणि `console` वापरा, किंवा [ui.showWebPage](reference/ui.md#ui.showWebPage) सह तुमचे स्वतःचे वेब पेज दाखवा. `ui` किंवा `scene` इम्पोर्ट केल्यास एका छोट्या सूचनेसह `ImportError` येतो.
- **Cancel हे Pythonista प्रमाणेच काम करते.** अलर्टचे Cancel बटण (`console.alert`, `input_alert` ...) `KeyboardInterrupt` देते. रद्द केलेला डायलॉग (`list_dialog`, `form_dialog`, `date_dialog` ...) `None` परत करतो.
- **इमेजेस या PIL इमेजेस असतात.** जेव्हा Pillow उपलब्ध असते, तेव्हा चित्र परत करणारी फंक्शन्स Pythonista प्रमाणेच PIL इमेज देतात (Cove Python मध्ये Pillow आधीपासूनच असते; Pillow नसलेल्या एन्व्हायर्नमेंटमध्ये ती फाइलचे बाइट्स देतात).
- **एका वेळी एकच आवाज.** Cove मध्ये एकच प्लेअर आहे. नवीन आवाज सध्या वाजत असलेल्या आवाजाची जागा घेतो.
- **तुमची स्वतःची मॉड्यूल्स आधी येतात.** Python इतर सर्व गोष्टींनंतर शेवटी Pythonista ची नावे शोधते. जर तुम्ही pip द्वारे त्याच नावाचे पॅकेज इन्स्टॉल केले (उदाहरणार्थ `keyboard` किंवा `sound`), किंवा तुमच्या स्क्रिप्टशेजारी `sound.py` सारखी फाइल ठेवली, तर Python तुमचे मॉड्यूल वापरते.

## प्रत्येक मॉड्यूल

| Pythonista | Cove मध्ये चालते | चालत नाही |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | 0 पेक्षा जास्त इंडेक्ससह `get_image(idx)` |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` काहीही करत नाहीत | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, आणि `console` मधील अलर्ट्स | फॉर्म फील्डचे `tint_color` आणि `icon` (दुर्लक्षित केले जातात) |
| `notification` | विलंबासह `schedule`, तारीख ट्रिगर, पुनरावृत्ती (तासाभराने, दररोज, आठवड्यातून, महिन्यातून), लिंक, बटणे आणि एक चित्र; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | लोकेशन ट्रिगर्स, टेक्स्ट फील्ड असलेली बटणे, प्रत्येक बटणासाठी वेगळी लिंक, कस्टम आवाज (डिफॉल्ट आवाज वाजतो) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | इतर अल्बम, फोटो एडिट करणे, लपवणे, फेव्हरेट करणे किंवा डिलीट करणे, `get_ui_image`, मेटाडेटा. `get_assets` आणि अल्बममध्ये सर्वात नवीन 100 फोटो असतात |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` आणि `stop_updates` स्वीकारले जातात | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` आणि `stop_updates` स्वीकारले जातात | प्रत्येक रीडिंगला सुमारे एका सेकंदाचा दहावा भाग लागतो |
| `sound` | साउंड फाइलसह `play_effect`, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, लांबीसह `Recorder` | Pythonista चे अंगभूत आवाज (`'arcade:Coin_1'`), `pitch` आणि `pan` (दुर्लक्षित), रेकॉर्डिंग लवकर थांबवणे, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; नावे, संस्था, नोकरी, फोन, ईमेल, वेब पत्ते आणि वाढदिवस | नोट्स, चित्रे, पत्ते बदलणे (ते वाचता येतात), ध्वन्यात्मक नावे, उपसर्ग आणि प्रत्यय, संबंधित नावे, सोशल प्रोफाइल्स, ग्रुप्स तयार करणे किंवा बदलणे |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `save()` सह `Reminder`, `delete_reminder`, तारखेसह एक `Alarm` | याद्या तयार करणे, नाव बदलणे किंवा डिलीट करणे, लोकेशन अलार्म, एकापेक्षा जास्त अलार्म |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` मुळे Safari उघडतो | Pythonista चा अंगभूत ब्राउझर |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | ते इम्पोर्ट केल्यास त्याऐवजी काय वापरावे ते सांगितले जाते |

## अलर्ट्स आणि डायलॉग्स

ही Pythonista स्क्रिप्ट Cove मध्ये कोणत्याही बदलाशिवाय चालते:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert` मध्ये Cancel वर टॅप केल्यास `KeyboardInterrupt` येतो आणि स्क्रिप्ट थांबते. `list_dialog` बंद केल्यास `None` परत मिळते.

Cove SDK मध्येही असेच आहे, जिथे Cancel मुळे स्क्रिप्ट कधीही थांबत नाही:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` आणि `edit_list_dialog` एका शीटमध्ये छोटे वेब पेज दाखवतात. त्याचे Done बटण व्हॅल्यूज परत करते आणि शीट बंद केल्यास `None` परत मिळते.

## फोटो आणि कॅमेरा

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` आणि `photos.pick_image()` सिस्टम फोटो पिकर वापरतात, ज्याला कोणत्याही परवानगीची गरज नसते. `get_assets()` आणि `get_screenshots_album()` पहिल्यांदा फोटो लायब्ररीच्या अ‍ॅक्सेसची परवानगी मागतात. त्यांचे अ‍ॅसेट्स `~/Cove SDK/Photos` मधील प्रती असतात, त्यामुळे तुम्ही ते वाचू शकता, पण लायब्ररीमध्ये एडिट किंवा डिलीट करू शकत नाही.

लायब्ररीमधील सर्वात नवीन फोटो अनेकदा HEIC असतात आणि Pillow HEIC उघडू शकत नाही. तेव्हा `Asset.get_image()` तसे सांगते. `pick_image()`, `pick_asset()` आणि `capture_image()` मधील चित्रे JPEG असतात.

## आवाज आणि बोलणे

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

Cove मध्ये `Recorder.record()` ला सेकंदांमध्ये लांबी देणे आवश्यक असते आणि रेकॉर्डिंग तितका वेळ चालते: वेळेआधी `stop()` केल्यास `NotImplementedError` येतो. `recorder.wait()` ही Cove ची भर आहे: ती फाइल सेव्ह होईपर्यंत थांबते.

`play_effect()` तुम्ही तुमच्या स्क्रिप्टशेजारी ठेवलेली `.wav`, `.mp3` किंवा `.m4a` सारखी साउंड फाइल वाजवते. Pythonista चे अंगभूत आवाज Cove मध्ये नाहीत.

## नोटिफिकेशन्स

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning` सारख्या लिंकचे रूपांतर एका अशा नोटिफिकेशनमध्ये होते जे टॅप केल्यावर Cove मध्ये `Scripts/log.py` चालवते. हा पाथ Cove च्या फोल्डरमधून घेतला जातो. इतर कोणतीही लिंक जशीच्या तशी उघडते.

## कीचेन, संपर्क आणि रिमाइंडर्स

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

keychain मॉड्यूल तुमचे पासवर्ड्स तुमच्या स्क्रिप्ट्सनी [data.keychain.set](reference/data.md#data.keychain.set) वापरून सेव्ह केलेल्या पासवर्ड्सशेजारी ठेवते. `contacts` आणि `reminders` पहिल्यांदा Pythonista प्रमाणेच अ‍ॅक्सेस मागतात. Cove मध्ये, कॉन्टॅक्ट आयडी हे अंक नसून मजकूर (टेक्स्ट) असतात.

## टर्मिनलमधून वैयक्तिक डेटा

जेव्हा टर्मिनलमधील एखादा प्रोग्राम पहिल्यांदा क्लिपबोर्ड, कीचेन किंवा इतर वैयक्तिक डेटा वाचतो, तेव्हा टर्मिनल प्रोग्राम्सना तसे करण्याची परवानगी द्यायची का ते Cove तुम्हाला एकदा विचारते (पहा [संकल्पना](concepts.md)).

## Cove SDK कडे वळणे

जुन्या स्क्रिप्ट्स आणण्यासाठी Pythonista ची मॉड्यूल्स हा एक जलद मार्ग आहे. नवीन स्क्रिप्ट्ससाठी, `cove` मॉड्यूल बरेच काही करू शकते: कॅलेंडर, विजेट्स, लाइव्ह अ‍ॅक्टिव्हिटीज, शॉर्टकट्स, ऑन-डिव्हाइस मॉडेल, हवामान, नकाशे, Health, NFC आणि बरेच काही. [सुरुवात करणे](getting-started.md) पासून सुरुवात करा, किंवा [संदर्भ](reference/index.md) मध्ये कोणतीही मेथड शोधा.

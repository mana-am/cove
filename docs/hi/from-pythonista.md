# Pythonista से आना

Cove में Pythonista के नामों और फ़ंक्शन वाले मॉड्यूल हैं: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` और `keychain`। कई Pythonista स्क्रिप्ट Cove में बिना किसी बदलाव के चलती हैं।

ये मॉड्यूल Cove SDK (`import cove`) पर बने हैं, इसलिए ये वहीं काम करते हैं जहाँ `import cove` काम करता है। जब Pythonista कुछ ऐसा कर सकता है जो Cove नहीं कर सकता, तो फ़ंक्शन `NotImplementedError` देता है और बताता है कि इसके बजाय क्या उपयोग करना है। यह कभी भी काम करने का दिखावा नहीं करता।

## इन्हें चालू करें

Cove के टर्मिनल में इसे एक बार चलाएँ:

```sh
python3 -m cove.pythonista
```

तब से, हर Python स्क्रिप्ट `import console`, `import dialogs` और बाकी मॉड्यूल को इम्पोर्ट कर सकती है। Pythonista स्क्रिप्ट को Cove के फ़ोल्डर में कॉपी करें और उसे चलाएँ।

यह कमांड आपके Python के पैकेज फ़ोल्डर में एक छोटी फ़ाइल, `cove_pythonista.pth`, जोड़ता है। वर्चुअल एनवायरनमेंट में, इसे एनवायरनमेंट के अंदर चलाएँ। मॉड्यूल को फिर से बंद करने के लिए, `python3 -m cove.pythonista --remove` चलाएँ।

एक ही स्क्रिप्ट के लिए, सबसे ऊपर की दो लाइनें भी यही काम करती हैं:

```python
import cove.pythonista
cove.pythonista.activate()
```

## मुख्य अंतर

- **असली Python।** Cove का Python, pip और टर्मिनल के साथ CPython है। आपकी स्क्रिप्ट Pythonista के मॉड्यूल के साथ किसी भी पैकेज का उपयोग कर सकती है।
- **कोई `ui` नहीं और कोई Pythonista `scene` नहीं।** Pythonista का `ui` मॉड्यूल और इसका `scene` API Cove में नहीं हैं। डायलॉग के लिए `dialogs` और `console` का उपयोग करें, या [ui.showWebPage](reference/ui.md#ui.showWebPage) के साथ अपना खुद का वेब पेज दिखाएँ। `ui` या `scene` को इम्पोर्ट करने पर एक छोटे संकेत के साथ `ImportError` आता है।
- **रद्द करना Pythonista की तरह ही काम करता है।** अलर्ट का रद्द करें बटन (`console.alert`, `input_alert` ...) `KeyboardInterrupt` देता है। रद्द किया गया डायलॉग (`list_dialog`, `form_dialog`, `date_dialog` ...) `None` लौटाता है।
- **इमेज PIL इमेज होती हैं।** जो फ़ंक्शन तस्वीर लौटाते हैं, वे Pythonista की तरह ही, जब भी Pillow उपलब्ध होता है, एक PIL इमेज देते हैं (Cove Python में Pillow पहले से शामिल है; बिना Pillow वाले एनवायरनमेंट में वे फ़ाइल के बाइट्स देते हैं)।
- **एक समय में एक ध्वनि।** Cove में एक प्लेयर है। एक नई ध्वनि उस ध्वनि की जगह ले लेती है जो अभी चल रही है।
- **आपके अपने मॉड्यूल पहले आते हैं।** Python बाकी सब कुछ के बाद, सबसे अंत में Pythonista के नामों की तलाश करता है। यदि आप pip के साथ इसी नाम का कोई पैकेज इंस्टॉल करते हैं (उदाहरण के लिए `keyboard` या `sound`), या अपनी स्क्रिप्ट के बगल में `sound.py` जैसी कोई फ़ाइल रखते हैं, तो Python आपके वाले का उपयोग करता है।

## हर मॉड्यूल

| Pythonista | Cove में काम करता है | काम नहीं करता |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | 0 से अधिक इंडेक्स के साथ `get_image(idx)` |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` कुछ नहीं करते | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, और `console` से अलर्ट | फ़ॉर्म फ़ील्ड के `tint_color` और `icon` (अनदेखा किए जाते हैं) |
| `notification` | देरी के साथ `schedule`, दिनांक ट्रिगर, दोहराव (प्रति घंटा, दैनिक, साप्ताहिक, मासिक), एक लिंक, बटन और एक तस्वीर; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | स्थान ट्रिगर, टेक्स्ट फ़ील्ड वाले बटन, प्रति बटन एक अलग लिंक, कस्टम ध्वनियाँ (डिफ़ॉल्ट ध्वनि बजती है) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | अन्य एल्बम, फ़ोटो संपादित करना, छिपाना, पसंदीदा बनाना या हटाना, `get_ui_image`, मेटाडेटा। `get_assets` और एल्बम में सबसे नई 100 फ़ोटो होती हैं |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` और `stop_updates` स्वीकार किए जाते हैं | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` और `stop_updates` स्वीकार किए जाते हैं | प्रत्येक रीडिंग में लगभग एक सेकंड का दसवाँ हिस्सा लगता है |
| `sound` | ध्वनि फ़ाइल के साथ `play_effect`, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, लंबाई के साथ `Recorder` | Pythonista की अंतर्निहित ध्वनियाँ (`'arcade:Coin_1'`), `pitch` और `pan` (अनदेखा किए जाते हैं), रिकॉर्डिंग को जल्दी रोकना, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; नाम, संगठन, नौकरी, फ़ोन, ईमेल, वेब पते और जन्मदिन | नोट्स, तस्वीरें, पते बदलना (उन्हें पढ़ा जा सकता है), ध्वन्यात्मक नाम, उपसर्ग और प्रत्यय, संबंधित नाम, सोशल प्रोफ़ाइल, समूह बनाना या बदलना |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `save()` के साथ `Reminder`, `delete_reminder`, दिनांक के साथ एक `Alarm` | सूचियाँ बनाना, नाम बदलना या हटाना, स्थान अलार्म, एक से अधिक अलार्म |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` Safari खोलता है | Pythonista का अंतर्निहित ब्राउज़र |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | इन्हें इम्पोर्ट करने पर पता चलता है कि इनके बजाय क्या उपयोग करना है |

## अलर्ट और डायलॉग

यह Pythonista स्क्रिप्ट Cove में बिना किसी बदलाव के चलती है:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert` में रद्द करें पर टैप करने से `KeyboardInterrupt` आता है और स्क्रिप्ट रुक जाती है। `list_dialog` को बंद करने पर `None` लौटता है।

Cove SDK के साथ भी यही बात है, जहाँ रद्द करने से स्क्रिप्ट कभी नहीं रुकती:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` और `edit_list_dialog` एक शीट में एक छोटा वेब पेज दिखाते हैं। इसका पूर्ण बटन मान लौटाता है, और शीट को बंद करने पर `None` लौटता है।

## फ़ोटो और कैमरा

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` और `photos.pick_image()` सिस्टम फ़ोटो पिकर का उपयोग करते हैं, जिसके लिए किसी अनुमति की आवश्यकता नहीं होती। `get_assets()` और `get_screenshots_album()` पहली बार फ़ोटो लाइब्रेरी तक पहुँचने की अनुमति माँगते हैं। उनकी संपत्तियाँ `~/Cove SDK/Photos` में कॉपी होती हैं, इसलिए आप उन्हें पढ़ सकते हैं, लेकिन लाइब्रेरी में संपादित या हटा नहीं सकते।

लाइब्रेरी की सबसे नई फ़ोटो अक्सर HEIC होती हैं, और Pillow HEIC नहीं खोल सकता। तब `Asset.get_image()` ऐसा कहता है। `pick_image()`, `pick_asset()` और `capture_image()` से मिलने वाली तस्वीरें JPEG होती हैं।

## ध्वनि और वाक्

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

Cove में `Recorder.record()` को सेकंड में लंबाई की आवश्यकता होती है, और रिकॉर्डिंग उतने समय तक चलती है: अंत से पहले `stop()` करने पर `NotImplementedError` आता है। `recorder.wait()` Cove का एक अतिरिक्त फ़ीचर है: यह फ़ाइल सहेजे जाने तक प्रतीक्षा करता है।

`play_effect()` एक ध्वनि फ़ाइल चलाता है, जैसे `.wav`, `.mp3` या `.m4a` जिसे आप अपनी स्क्रिप्ट के बगल में रखते हैं। Pythonista की अंतर्निहित ध्वनियाँ Cove में नहीं हैं।

## सूचनाएँ

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning` जैसा लिंक एक सूचना बन जाता है जो टैप करने पर Cove में `Scripts/log.py` चलाता है। पथ Cove के फ़ोल्डर से लिया जाता है। कोई भी अन्य लिंक वैसे ही खुलता है।

## कीचेन, संपर्क और रिमाइंडर

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

कीचेन मॉड्यूल अपने पासवर्ड उन पासवर्ड के बगल में रखता है जिन्हें आपकी स्क्रिप्ट [data.keychain.set](reference/data.md#data.keychain.set) के साथ सहेजती हैं। `contacts` और `reminders` Pythonista की तरह पहली बार एक्सेस माँगते हैं। Cove में, संपर्क आईडी टेक्स्ट होते हैं, संख्याएँ नहीं।

## टर्मिनल से व्यक्तिगत डेटा

पहली बार जब टर्मिनल में कोई प्रोग्राम क्लिपबोर्ड, कीचेन या अन्य व्यक्तिगत डेटा पढ़ता है, तो Cove आपसे एक बार पूछता है कि क्या टर्मिनल प्रोग्राम ऐसा कर सकते हैं (देखें [अवधारणाएँ](concepts.md))।

## Cove SDK पर आगे बढ़ना

पुरानी स्क्रिप्ट को लाने के लिए Pythonista के मॉड्यूल एक तेज़ तरीका हैं। नई स्क्रिप्ट के लिए, `cove` मॉड्यूल और भी बहुत कुछ कर सकता है: कैलेंडर, विजेट, लाइव गतिविधियाँ, शॉर्टकट्स, ऑन-डिवाइस मॉडल, मौसम, मानचित्र, स्वास्थ्य, NFC और बहुत कुछ। [शुरुआत करें](getting-started.md) से शुरू करें, या [संदर्भ](reference/index.md) में कोई भी विधि खोजें।

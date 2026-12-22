# Pythonista बाट आउँदै हुनुहुन्छ

Cove मा Pythonista का नाम र प्रकार्यहरू भएका मोड्युलहरू छन्: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` र `keychain`। धेरैजसो Pythonista स्क्रिप्टहरू Cove मा कुनै परिवर्तन नगरी चल्छन्।

यी मोड्युलहरू Cove SDK (`import cove`) मा आधारित छन्, त्यसैले `import cove` चल्ने सबै ठाउँमा यिनीहरू पनि चल्छन्। जब Pythonista ले गर्न सक्ने काम Cove ले गर्न सक्दैन, तब उक्त प्रकार्यले `NotImplementedError` देखाउँछ र त्यसको सट्टा के प्रयोग गर्ने भनेर बताउँछ। यसले काम गरेजस्तो नाटक कहिल्यै गर्दैन।

## यिनीहरूलाई कसरी अन गर्ने

Cove को टर्मिनलमा यो एक पटक चलाउनुहोस्:

```sh
python3 -m cove.pythonista
```

त्यसपछि, हरेक Python स्क्रिप्टले `import console`, `import dialogs` र बाँकी मोड्युलहरू प्रयोग गर्न सक्छ। Pythonista स्क्रिप्टलाई Cove को फोल्डरमा कपी गर्नुहोस् र चलाउनुहोस्।

यो कमान्डले तपाईंको Python को प्याकेज फोल्डरमा `cove_pythonista.pth` नामको सानो फाइल थप्छ। भर्चुअल वातावरण (virtual environment) मा हुनुहुन्छ भने, यसलाई सोही वातावरणभित्र चलाउनुहोस्। मोड्युलहरूलाई फेरि बन्द गर्न `python3 -m cove.pythonista --remove` चलाउनुहोस्।

एउटा मात्र स्क्रिप्टका लागि, माथिका दुई लाइनले पनि यही काम गर्छन्:

```python
import cove.pythonista
cove.pythonista.activate()
```

## मुख्य भिन्नताहरू

- **वास्तविक Python।** Cove को Python मा pip र टर्मिनलसहितको CPython छ। तपाईंको स्क्रिप्टले Pythonista का मोड्युलहरूसँगै कुनै पनि प्याकेज प्रयोग गर्न सक्छ।
- **`ui` र Pythonista को `scene` छैन।** Pythonista को `ui` मोड्युल र यसको `scene` API Cove मा छैनन्। डाइलगहरूका लागि `dialogs` र `console` प्रयोग गर्नुहोस्, वा [ui.showWebPage](reference/ui.md#ui.showWebPage) मार्फत आफ्नो वेब पेज देखाउनुहोस्। `ui` वा `scene` इम्पोर्ट गर्दा छोटो सङ्केतसहित `ImportError` आउँछ।
- **Cancel ले Pythonista मा जस्तै काम गर्छ।** अलर्टको Cancel बटनले (`console.alert`, `input_alert` ...) `KeyboardInterrupt` उत्पन्न गर्छ। रद्द गरिएको डाइलगले (`list_dialog`, `form_dialog`, `date_dialog` ...) `None` फर्काउँछ।
- **तस्बिरहरू PIL छविहरू हुन्।** तस्बिर फर्काउने प्रकार्यहरूले Pillow उपलब्ध भएसम्म Pythonista मा जस्तै PIL छवि दिन्छन् (Cove Python मा Pillow पहिले नै समावेश छ; Pillow नभएको वातावरणमा यिनीहरूले फाइलको बाइट्स दिन्छन्)।
- **एक पटकमा एउटा मात्र ध्वनि।** Cove मा एउटा मात्र प्लेयर छ। नयाँ ध्वनिले बजिरहेको ध्वनिलाई प्रतिस्थापन गर्छ।
- **तपाईंका आफ्नै मोड्युलहरू पहिले आउँछन्।** Python ले अरू सबै कुरा खोजिसकेपछि मात्र Pythonista का नामहरू खोज्छ। यदि तपाईंले pip बाट उही नामको प्याकेज (उदाहरणका लागि `keyboard` वा `sound`) इन्स्टल गर्नुभयो, वा आफ्नो स्क्रिप्टको छेउमा `sound.py` जस्तो फाइल राख्नुभयो भने, Python ले तपाईंको फाइल प्रयोग गर्छ।

## हरेक मोड्युल

| Pythonista | Cove मा चल्ने | नचल्ने |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | 0 भन्दा माथिको इन्डेक्स भएको `get_image(idx)` |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` ले केही गर्दैनन् | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, र `console` का अलर्टहरू | फारम फिल्डहरूको `tint_color` र `icon` (बेवास्ता गरिन्छ) |
| `notification` | ढिलाइ (delay), मिति ट्रिगर, दोहोरिने (घण्टा, दिन, हप्ता, महिना), लिङ्क, बटनहरू र एउटा तस्बिरसहित `schedule`; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | स्थान ट्रिगरहरू, टेक्स्ट फिल्ड भएका बटनहरू, प्रति बटन फरक लिङ्क, कस्टम ध्वनिहरू (डिफल्ट ध्वनि बज्छ) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | अन्य एल्बमहरू, फोटोहरू एडिट गर्ने, लुकाउने, मन पराउने वा मेटाउने, `get_ui_image`, मेटाडेटा। `get_assets` र एल्बमहरूमा सबैभन्दा नयाँ 100 फोटोहरू मात्र रहन्छन् |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` र `stop_updates` स्वीकार गरिन्छन् | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` र `stop_updates` स्वीकार गरिन्छन् | प्रत्येक रिडिङले लगभग एक सेकेन्डको दसौँ भाग लिन्छ |
| `sound` | ध्वनि फाइलसहित `play_effect`, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, लम्बाइसहित `Recorder` | Pythonista का इन-बिल्ट ध्वनिहरू (`'arcade:Coin_1'`), `pitch` र `pan` (बेवास्ता गरिन्छ), रेकर्डिङ समयअगावै रोक्ने, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; नाम, संस्था, काम, फोन, इमेल, वेब ठेगाना र जन्मदिन | नोटहरू, तस्बिरहरू, ठेगाना परिवर्तन गर्ने (पढ्न सकिन्छ), फोनेटिक नाम, उपसर्ग र प्रत्यय, सम्बन्धित नाम, सामाजिक प्रोफाइल, समूह बनाउने वा परिवर्तन गर्ने |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `save()` सहितको `Reminder`, `delete_reminder`, मितिसहितको एउटा `Alarm` | सूची बनाउने, नाम फेर्ने वा मेटाउने, स्थान अलार्महरू, एकभन्दा बढी अलार्म |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` ले Safari खोल्छ | Pythonista को इन-बिल्ट ब्राउजर |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | यिनीहरूलाई इम्पोर्ट गर्दा सट्टामा के प्रयोग गर्ने भनेर बताउँछ |

## अलर्ट र डाइलगहरू

यो Pythonista स्क्रिप्ट Cove मा कुनै परिवर्तन नगरी चल्छ:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert` मा Cancel थिच्दा `KeyboardInterrupt` आउँछ र स्क्रिप्ट रोकिन्छ। `list_dialog` बन्द गर्दा `None` फर्किन्छ।

Cove SDK मा पनि यही काम गर्न सकिन्छ, जहाँ Cancel ले कहिल्यै स्क्रिप्ट रोक्दैन:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` र `edit_list_dialog` ले सिटमा एउटा सानो वेब पेज देखाउँछन्। यसको Done बटनले मानहरू फर्काउँछ, र सिट बन्द गर्दा `None` फर्किन्छ।

## फोटो र क्यामेरा

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` र `photos.pick_image()` ले सिस्टमको फोटो पिकर प्रयोग गर्छन्, जसलाई कुनै अनुमतिको आवश्यकता पर्दैन। `get_assets()` र `get_screenshots_album()` ले पहिलो पटक फोटो लाइब्रेरीमा पहुँचको लागि अनुमति माग्छन्। तिनका एसेटहरू `~/Cove SDK/Photos` मा कपीका रूपमा रहन्छन्, त्यसैले तपाईं तिनलाई पढ्न सक्नुहुन्छ, तर लाइब्रेरीमा एडिट गर्न वा मेटाउन सक्नुहुन्न।

लाइब्रेरीका सबैभन्दा नयाँ फोटोहरू प्रायः HEIC फर्म्याटमा हुन्छन्, र Pillow ले HEIC खोल्न सक्दैन। त्यस्तो बेला `Asset.get_image()` ले त्यही कुरा बताउँछ। `pick_image()`, `pick_asset()` र `capture_image()` बाट आउने तस्बिरहरू JPEG हुन्छन्।

## ध्वनि र बोली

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

Cove मा `Recorder.record()` लाई सेकेन्डमा लम्बाइ चाहिन्छ, र रेकर्डिङ त्यति नै समयसम्म चल्छ: समय सकिनुअघि `stop()` गर्दा `NotImplementedError` आउँछ। `recorder.wait()` Cove को थप सुविधा हो: यसले फाइल सेभ नभएसम्म पर्खन्छ।

`play_effect()` ले तपाईंले आफ्नो स्क्रिप्टको छेउमा राखेको `.wav`, `.mp3` वा `.m4a` जस्ता ध्वनि फाइलहरू बजाउँछ। Pythonista का इन-बिल्ट ध्वनिहरू Cove मा छैनन्।

## सूचनाहरू (Notifications)

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning` जस्तो लिङ्क एउटा सूचना बन्छ, जसमा ट्याप गर्दा Cove मा `Scripts/log.py` चल्छ। यसको पाथ Cove को फोल्डरबाट लिइन्छ। अन्य कुनै पनि लिङ्क जस्ताको तस्तै खुल्छ।

## Keychain, सम्पर्क र रिमाइन्डरहरू

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

keychain मोड्युलले आफ्ना पासवर्डहरू तपाईंको स्क्रिप्टले [data.keychain.set](reference/data.md#data.keychain.set) बाट सेभ गरेका पासवर्डहरूकै छेउमा राख्छ। `contacts` र `reminders` ले Pythonista मा जस्तै पहिलो पटक पहुँचको लागि अनुमति माग्छन्। Cove मा, सम्पर्क आईडीहरू सङ्ख्या नभई टेक्स्ट हुन्छन्।

## टर्मिनलबाट व्यक्तिगत डेटा

टर्मिनलमा रहेको कुनै प्रोग्रामले पहिलो पटक क्लिपबोर्ड, keychain वा अन्य व्यक्तिगत डेटा पढ्दा, Cove ले तपाईंलाई एक पटक सोध्छ कि टर्मिनल प्रोग्रामहरूले त्यसो गर्न पाउने कि नपाउने (हेर्नुहोस् [अवधारणाहरू](concepts.md))।

## Cove SDK तर्फ अघि बढ्दै

पुराना स्क्रिप्टहरू ल्याउनका लागि Pythonista का मोड्युलहरू छिटो माध्यम हुन्। नयाँ स्क्रिप्टहरूका लागि, `cove` मोड्युलले अझ धेरै काम गर्न सक्छ: क्यालेन्डर, विजेटहरू, Live Activities, Shortcuts, अन-डिभाइस मोडेल, मौसम, नक्सा, Health, NFC र अरू धेरै। [सुरुवात गर्नुहोस्](getting-started.md) बाट थालनी गर्नुहोस्, वा [सन्दर्भ](reference/index.md) मा कुनै पनि मेथड खोज्नुहोस्।

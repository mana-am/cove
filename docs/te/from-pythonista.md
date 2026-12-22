# Pythonista నుండి వస్తున్నారా

Coveలో Pythonista మాడ్యూల్స్ పేర్లు మరియు ఫంక్షన్లతో కూడిన మాడ్యూల్స్ ఉన్నాయి: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` మరియు `keychain`. చాలా Pythonista స్క్రిప్ట్‌లు Coveలో ఎలాంటి మార్పు లేకుండానే నడుస్తాయి.

ఈ మాడ్యూల్స్ Cove SDK (`import cove`) పై నిర్మించబడ్డాయి, కాబట్టి `import cove` పనిచేసే చోటల్లా ఇవి పనిచేస్తాయి. Cove చేయలేని పనిని Pythonista చేయగలిగినప్పుడు, ఆ ఫంక్షన్ `NotImplementedError` ని ఇచ్చి, దానికి బదులుగా ఏమి ఉపయోగించాలో చెబుతుంది. అది పనిచేస్తున్నట్లు ఎప్పుడూ నటించదు.

## వాటిని ఆన్ చేయండి

Cove టెర్మినల్‌లో దీన్ని ఒకసారి రన్ చేయండి:

```sh
python3 -m cove.pythonista
```

అప్పటి నుండి, ప్రతి Python స్క్రిప్ట్ `import console`, `import dialogs` మరియు మిగిలిన వాటిని ఇంపోర్ట్ చేసుకోగలదు. ఒక Pythonista స్క్రిప్ట్‌ను Cove ఫోల్డర్‌లోకి కాపీ చేసి రన్ చేయండి.

ఈ కమాండ్ మీ Python ప్యాకేజీల ఫోల్డర్‌కు `cove_pythonista.pth` అనే చిన్న ఫైల్‌ను జోడిస్తుంది. వర్చువల్ ఎన్విరాన్‌మెంట్‌లో, ఎన్విరాన్‌మెంట్ లోపల దీన్ని రన్ చేయండి. మాడ్యూల్స్‌ను మళ్లీ ఆఫ్ చేయడానికి, `python3 -m cove.pythonista --remove` రన్ చేయండి.

ఒకే స్క్రిప్ట్ కోసం, పైన ఉన్న రెండు లైన్లు అదే పని చేస్తాయి:

```python
import cove.pythonista
cove.pythonista.activate()
```

## ప్రధాన తేడాలు

- **నిజమైన Python.** Cove యొక్క Python అనేది pip మరియు టెర్మినల్‌తో కూడిన CPython. మీ స్క్రిప్ట్ Pythonista మాడ్యూల్స్‌తో పాటు ఏ ప్యాకేజీనైనా ఉపయోగించగలదు.
- **`ui` మరియు Pythonista `scene` లేవు.** Pythonista యొక్క `ui` మాడ్యూల్ మరియు దాని `scene` API Coveలో లేవు. డైలాగ్‌ల కోసం `dialogs` మరియు `console` ఉపయోగించండి, లేదా [ui.showWebPage](reference/ui.md#ui.showWebPage) తో మీ స్వంత వెబ్ పేజీని చూపించండి. `ui` లేదా `scene` ని ఇంపోర్ట్ చేస్తే చిన్న సూచనతో `ImportError` వస్తుంది.
- **Pythonista లో లాగే Cancel పనిచేస్తుంది.** అలర్ట్‌లోని Cancel బటన్ (`console.alert`, `input_alert` ...) `KeyboardInterrupt` ని ఇస్తుంది. రద్దు చేయబడిన డైలాగ్ (`list_dialog`, `form_dialog`, `date_dialog` ...) `None` ని తిరిగి ఇస్తుంది.
- **చిత్రాలు PIL చిత్రాలు.** Pillow అందుబాటులో ఉన్నప్పుడల్లా, Pythonista లో లాగే చిత్రాన్ని తిరిగి ఇచ్చే ఫంక్షన్లు PIL చిత్రాన్ని ఇస్తాయి (Cove Python లో Pillow ముందే ఉంటుంది; Pillow లేని ఎన్విరాన్‌మెంట్‌లో అవి ఫైల్ బైట్‌లను ఇస్తాయి).
- **ఒకేసారి ఒకే సౌండ్.** Coveలో ఒకే ప్లేయర్ ఉంది. కొత్త సౌండ్ ప్రస్తుతం ప్లే అవుతున్న దాన్ని భర్తీ చేస్తుంది.
- **మీ స్వంత మాడ్యూల్స్ మొదటి వస్తాయి.** Python అన్నింటికంటే చివరగా Pythonista పేర్ల కోసం చూస్తుంది. మీరు pip తో అదే పేరుతో ప్యాకేజీని ఇన్‌స్టాల్ చేస్తే (ఉదాహరణకు `keyboard` లేదా `sound`), లేదా మీ స్క్రిప్ట్ పక్కన `sound.py` వంటి ఫైల్‌ను ఉంచితే, Python మీదాన్ని ఉపయోగిస్తుంది.

## ప్రతి మాడ్యూల్

| Pythonista | Coveలో పనిచేసేవి | పనిచేయనివి |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | 0 కంటే ఎక్కువ ఇండెక్స్‌తో `get_image(idx)` |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` ఏమీ చేయవు | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, మరియు `console` నుండి వచ్చే అలర్ట్‌లు | ఫారమ్ ఫీల్డ్‌ల `tint_color` మరియు `icon` (విస్మరించబడతాయి) |
| `notification` | ఆలస్యంతో `schedule`, తేదీ ట్రిగ్గర్, పునరావృతాలు (గంటకోసారి, రోజువారీ, వారానికోసారి, నెలవారీ), లింక్, బటన్లు మరియు ఒక చిత్రం; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | లొకేషన్ ట్రిగ్గర్లు, టెక్స్ట్ ఫీల్డ్‌తో కూడిన బటన్లు, బటన్‌కు వేరే లింక్, కస్టమ్ సౌండ్‌లు (డిఫాల్ట్ సౌండ్ ప్లే అవుతుంది) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | ఇతర ఆల్బమ్‌లు, ఫోటోలను ఎడిట్ చేయడం, దాచడం, ఫేవరెట్ చేయడం లేదా తొలగించడం, `get_ui_image`, మెటాడేటా. `get_assets` మరియు ఆల్బమ్‌లు సరికొత్త 100 ఫోటోలను కలిగి ఉంటాయి |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` మరియు `stop_updates` అంగీకరించబడతాయి | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` మరియు `stop_updates` అంగీకరించబడతాయి | ప్రతి రీడింగ్‌కు సెకనులో పదో వంతు సమయం పడుతుంది |
| `sound` | సౌండ్ ఫైల్‌తో `play_effect`, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, నిడివితో `Recorder` | Pythonista అంతర్నిర్మిత సౌండ్‌లు (`'arcade:Coin_1'`), `pitch` మరియు `pan` (విస్మరించబడతాయి), రికార్డింగ్‌ను ముందుగానే ఆపడం, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; పేర్లు, సంస్థ, ఉద్యోగం, ఫోన్‌లు, ఇమెయిల్‌లు, వెబ్ చిరునామాలు మరియు పుట్టినరోజులు | గమనికలు, చిత్రాలు, చిరునామాలను మార్చడం (వాటిని చదవవచ్చు), ఫోనెటిక్ పేర్లు, ప్రిఫిక్స్‌లు మరియు సఫిక్స్‌లు, సంబంధిత పేర్లు, సోషల్ ప్రొఫైల్‌లు, గ్రూపులను తయారు చేయడం లేదా మార్చడం |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `save()` తో `Reminder`, `delete_reminder`, తేదీతో ఒక `Alarm` | జాబితాలను తయారు చేయడం, పేరు మార్చడం లేదా తొలగించడం, లొకేషన్ అలారాలు, ఒకటి కంటే ఎక్కువ అలారాలు |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` Safari ని తెరుస్తుంది | Pythonista అంతర్నిర్మిత బ్రౌజర్ |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | వాటిని ఇంపోర్ట్ చేస్తే బదులుగా ఏమి ఉపయోగించాలో చెబుతుంది |

## అలర్ట్‌లు మరియు డైలాగ్‌లు

ఈ Pythonista స్క్రిప్ట్ Coveలో ఎలాంటి మార్పు లేకుండానే నడుస్తుంది:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert` లో Cancel నొక్కడం వల్ల `KeyboardInterrupt` వస్తుంది మరియు స్క్రిప్ట్ ఆగిపోతుంది. `list_dialog` ని మూసివేస్తే `None` వస్తుంది.

Cove SDK తో కూడా ఇదే విధంగా ఉంటుంది, ఇక్కడ Cancel స్క్రిప్ట్‌ను ఎప్పుడూ ఆపదు:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` మరియు `edit_list_dialog` ఒక షీట్‌లో చిన్న వెబ్ పేజీని చూపుతాయి. దాని Done బటన్ విలువలను తిరిగి ఇస్తుంది మరియు షీట్‌ను మూసివేస్తే `None` వస్తుంది.

## ఫోటోలు మరియు కెమెరా

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` మరియు `photos.pick_image()` సిస్టమ్ ఫోటో పికర్‌ను ఉపయోగిస్తాయి, దీనికి అనుమతి అవసరం లేదు. `get_assets()` మరియు `get_screenshots_album()` మొదటిసారి ఫోటో లైబ్రరీకి యాక్సెస్ కోసం అడుగుతాయి. వాటి అసెట్‌లు `~/Cove SDK/Photos` లో కాపీలుగా ఉంటాయి, కాబట్టి మీరు వాటిని చదవగలరు, కానీ లైబ్రరీలో వాటిని ఎడిట్ చేయలేరు లేదా తొలగించలేరు.

లైబ్రరీలోని సరికొత్త ఫోటోలు తరచుగా HEIC ఫార్మాట్‌లో ఉంటాయి మరియు Pillow HEIC ని తెరవలేదు. అప్పుడు `Asset.get_image()` ఆ విషయాన్ని చెబుతుంది. `pick_image()`, `pick_asset()` మరియు `capture_image()` నుండి వచ్చే చిత్రాలు JPEG లో ఉంటాయి.

## సౌండ్ మరియు స్పీచ్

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

Coveలో `Recorder.record()` కి సెకన్లలో నిడివి అవసరం, మరియు రికార్డింగ్ అంత సమయం పాటు నడుస్తుంది: ముగియకముందే `stop()` చేస్తే `NotImplementedError` వస్తుంది. `recorder.wait()` అనేది Cove అదనపు ఫీచర్: ఫైల్ సేవ్ అయ్యే వరకు ఇది వేచి ఉంటుంది.

`play_effect()` మీ స్క్రిప్ట్ పక్కన ఉంచిన `.wav`, `.mp3` లేదా `.m4a` వంటి సౌండ్ ఫైల్‌ను ప్లే చేస్తుంది. Pythonista అంతర్నిర్మిత సౌండ్‌లు Coveలో లేవు.

## నోటిఫికేషన్లు

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning` వంటి లింక్‌ను నొక్కినప్పుడు Coveలో `Scripts/log.py` ని రన్ చేసే నోటిఫికేషన్‌గా మారుతుంది. పాత్ Cove ఫోల్డర్ నుండి తీసుకోబడుతుంది. ఏదైనా ఇతర లింక్ ఉన్నది ఉన్నట్లుగా తెరుచుకుంటుంది.

## కీచైన్, కాంటాక్ట్స్ మరియు రిమైండర్స్

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

కీచైన్ మాడ్యూల్ మీ స్క్రిప్ట్‌లు [data.keychain.set](reference/data.md#data.keychain.set) తో సేవ్ చేసే పాస్‌వర్డ్‌ల పక్కనే దాని పాస్‌వర్డ్‌లను ఉంచుతుంది. Pythonista లో లాగే `contacts` మరియు `reminders` మొదటిసారి యాక్సెస్ కోసం అడుగుతాయి. Coveలో, కాంటాక్ట్ ఐడిలు సంఖ్యలు కాదు, టెక్స్ట్ రూపంలో ఉంటాయి.

## టెర్మినల్ నుండి వ్యక్తిగత డేటా

టెర్మినల్‌లోని ఒక ప్రోగ్రామ్ మొదటిసారి క్లిప్‌బోర్డ్, కీచైన్ లేదా ఇతర వ్యక్తిగత డేటాను చదివినప్పుడు, టెర్మినల్ ప్రోగ్రామ్‌లు అలా చేయవచ్చా అని Cove మిమ్మల్ని ఒకసారి అడుగుతుంది ([భావనలు](concepts.md) చూడండి).

## Cove SDK కి మారడం

పాత స్క్రిప్ట్‌లను తీసుకురావడానికి Pythonista మాడ్యూల్స్ ఒక వేగవంతమైన మార్గం. కొత్త స్క్రిప్ట్‌ల కోసం, `cove` మాడ్యూల్ మరిన్ని పనులు చేయగలదు: క్యాలెండర్లు, విడ్జెట్‌లు, లైవ్ యాక్టివిటీస్, షార్ట్‌కట్స్, ఆన్-డివైస్ మోడల్, వాతావరణం, మ్యాప్‌లు, హెల్త్, NFC మరియు మరిన్ని. [ప్రారంభించడం](getting-started.md) తో మొదలుపెట్టండి, లేదా [రిఫరెన్స్](reference/index.md) లో ఏదైనా మెథడ్‌ను కనుగొనండి.

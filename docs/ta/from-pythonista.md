# Pythonista-விலிருந்து வருதல்

Cove-இல் Pythonista-வின் பெயர்கள் மற்றும் செயல்பாடுகளைக் கொண்ட மாடியூல்கள் உள்ளன: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` மற்றும் `keychain`. பல Pythonista ஸ்கிரிப்ட்கள் Cove-இல் எந்த மாற்றமும் இன்றி இயங்கும்.

இந்த மாடியூல்கள் Cove SDK (`import cove`) அடிப்படையில் உருவாக்கப்பட்டுள்ளன, எனவே `import cove` வேலை செய்யும் இடங்களிலெல்லாம் இவையும் வேலை செய்யும். Cove-ஆல் செய்ய முடியாத ஒன்றை Pythonista செய்யும்போது, அந்தச் செயல்பாடு `NotImplementedError`-ஐ எழுப்பி அதற்குப் பதிலாக எதைப் பயன்படுத்த வேண்டும் என்று கூறும். அது வேலை செய்வது போல் ஒருபோதும் நடிக்காது.

## அவற்றை இயக்குதல்

Cove-இன் டெர்மினலில் இதை ஒருமுறை இயக்கவும்:

```sh
python3 -m cove.pythonista
```

அதன் பிறகு, ஒவ்வொரு Python ஸ்கிரிப்டும் `import console`, `import dialogs` மற்றும் மற்றவற்றைப் பயன்படுத்தலாம். ஒரு Pythonista ஸ்கிரிப்டை Cove-இன் கோப்புறையில் நகலெடுத்து இயக்கவும்.

இந்தக் கட்டளை உங்கள் Python-இன் packages கோப்புறையில் `cove_pythonista.pth` என்ற சிறிய கோப்பைச் சேர்க்கிறது. ஒரு virtual environment-இல், அந்த environment-இற்குள் இதை இயக்கவும். மாடியூல்களை மீண்டும் முடக்க, `python3 -m cove.pythonista --remove` என்பதை இயக்கவும்.

ஒரே ஒரு ஸ்கிரிப்டிற்கு, மேலே உள்ள இரண்டு வரிகள் அதே வேலையைச் செய்யும்:

```python
import cove.pythonista
cove.pythonista.activate()
```

## முக்கிய வேறுபாடுகள்

- **உண்மையான Python.** Cove-இன் Python என்பது pip மற்றும் டெர்மினலுடன் கூடிய CPython ஆகும். உங்கள் ஸ்கிரிப்ட் Pythonista-வின் மாடியூல்களுடன் எந்தப் பேக்கேஜையும் பயன்படுத்தலாம்.
- **`ui` மற்றும் Pythonista `scene` இல்லை.** Pythonista-வின் `ui` மாடியூலும் அதன் `scene` API-யும் Cove-இல் இல்லை. டயலாக்குகளுக்கு `dialogs` மற்றும் `console`-ஐப் பயன்படுத்தவும், அல்லது [ui.showWebPage](reference/ui.md#ui.showWebPage) மூலம் உங்கள் சொந்த வலைப்பக்கத்தைக் காட்டவும். `ui` அல்லது `scene`-ஐ import செய்தால் ஒரு சிறிய குறிப்புடன் `ImportError` எழும்.
- **Cancel என்பது Pythonista-வில் உள்ளது போலவே வேலை செய்யும்.** ஒரு எச்சரிக்கையின் Cancel பொத்தான் (`console.alert`, `input_alert` ...) `KeyboardInterrupt`-ஐ எழுப்பும். ரத்து செய்யப்பட்ட டயலாக் (`list_dialog`, `form_dialog`, `date_dialog` ...) `None`-ஐத் திருப்பி அனுப்பும்.
- **படங்கள் PIL படங்களாகும்.** Pillow கிடைக்கும் போதெல்லாம், படத்தைத் திருப்பி அனுப்பும் செயல்பாடுகள் Pythonista-வில் உள்ளது போல் PIL படத்தைத் தரும் (Cove Python-இல் Pillow இயல்பாகவே உள்ளது; Pillow இல்லாத சூழலில் அவை கோப்பின் bytes-ஐத் தரும்).
- **ஒரு நேரத்தில் ஒரு ஒலி.** Cove-இல் ஒரு பிளேயர் மட்டுமே உள்ளது. புதிய ஒலி, இப்போது ஒலித்துக் கொண்டிருப்பதை மாற்றும்.
- **உங்கள் சொந்த மாடியூல்களுக்கு முன்னுரிமை.** மற்ற எல்லாவற்றிற்கும் பிறகுதான் Pythonista-வின் பெயர்களை Python தேடும். அதே பெயரில் (உதாரணமாக `keyboard` அல்லது `sound`) pip மூலம் ஒரு பேக்கேஜை நிறுவினால், அல்லது உங்கள் ஸ்கிரிப்டிற்கு அருகில் `sound.py` போன்ற கோப்பை வைத்திருந்தால், Python உங்களுடையதைப் பயன்படுத்தும்.

## ஒவ்வொரு மாடியூலும்

| Pythonista | Cove-இல் வேலை செய்பவை | வேலை செய்யாதவை |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | 0-க்கு மேல் index கொண்ட `get_image(idx)` |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` ஆகியவை எதுவும் செய்யாது | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, மற்றும் `console`-இலிருந்து வரும் எச்சரிக்கைகள் | படிவப் புலங்களின் `tint_color` மற்றும் `icon` (புறக்கணிக்கப்படும்) |
| `notification` | தாமதத்துடன் `schedule`, தேதி trigger, மீண்டும் நிகழ்தல் (மணிநேரம், தினசரி, வாராந்திரம், மாதாந்திரம்), ஒரு இணைப்பு, பொத்தான்கள் மற்றும் ஒரு படம்; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | இருப்பிட triggers, உரைப் புலத்துடன் கூடிய பொத்தான்கள், ஒவ்வொரு பொத்தானுக்கும் வெவ்வேறு இணைப்பு, தனிப்பயன் ஒலிகள் (இயல்புநிலை ஒலி ஒலிக்கும்) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | பிற ஆல்பங்கள், புகைப்படங்களைத் திருத்துதல், மறைத்தல், பிடித்தவை ஆக்குதல் அல்லது நீக்குதல், `get_ui_image`, மெட்டாடேட்டா. `get_assets` மற்றும் ஆல்பங்களில் மிகப் புதிய 100 புகைப்படங்கள் இருக்கும் |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` மற்றும் `stop_updates` ஏற்றுக்கொள்ளப்படும் | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` மற்றும் `stop_updates` ஏற்றுக்கொள்ளப்படும் | ஒவ்வொரு அளவீடும் சுமார் ஒரு வினாடியில் பத்தில் ஒரு பங்கு எடுக்கும் |
| `sound` | ஒலிக் கோப்புடன் `play_effect`, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, நீளத்துடன் `Recorder` | Pythonista-வின் உள்ளமைக்கப்பட்ட ஒலிகள் (`'arcade:Coin_1'`), `pitch` மற்றும் `pan` (புறக்கணிக்கப்படும்), பதிவை முன்கூட்டியே நிறுத்துதல், `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; பெயர்கள், நிறுவனம், பணி, தொலைபேசிகள், மின்னஞ்சல்கள், இணைய முகவரிகள் மற்றும் பிறந்தநாள்கள் | குறிப்புகள், படங்கள், முகவரிகளை மாற்றுதல் (அவற்றைப் படிக்கலாம்), ஒலிப்புப் பெயர்கள், முன்னொட்டுகள் மற்றும் பின்னொட்டுகள், தொடர்புடைய பெயர்கள், சமூக சுயவிவரங்கள், குழுக்களை உருவாக்குதல் அல்லது மாற்றுதல் |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `save()` உடன் `Reminder`, `delete_reminder`, தேதியுடன் ஒரு `Alarm` | பட்டியல்களை உருவாக்குதல், மறுபெயரிடுதல் அல்லது நீக்குதல், இருப்பிட அலாரங்கள், ஒன்றுக்கு மேற்பட்ட அலாரங்கள் |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` Safari-ஐத் திறக்கும் | Pythonista-வின் உள்ளமைக்கப்பட்ட உலாவி |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | அவற்றை import செய்வது பதிலாக எதைப் பயன்படுத்த வேண்டும் என்று கூறும் |

## எச்சரிக்கைகள் மற்றும் டயலாக்குகள்

இந்த Pythonista ஸ்கிரிப்ட் Cove-இல் எந்த மாற்றமும் இன்றி இயங்கும்:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert`-இல் Cancel-ஐத் தட்டுவது `KeyboardInterrupt`-ஐ எழுப்பி ஸ்கிரிப்டை நிறுத்தும். `list_dialog`-ஐ மூடுவது `None`-ஐத் திருப்பி அனுப்பும்.

Cove SDK-இலும் இதேதான், ஆனால் இங்கே Cancel ஒருபோதும் ஸ்கிரிப்டை நிறுத்தாது:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` மற்றும் `edit_list_dialog` ஆகியவை ஒரு ஷீட்டில் சிறிய வலைப்பக்கத்தைக் காட்டும். அதன் Done பொத்தான் மதிப்புகளைத் திருப்பி அனுப்பும், ஷீட்டை மூடுவது `None`-ஐத் திருப்பி அனுப்பும்.

## புகைப்படங்கள் மற்றும் கேமரா

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` மற்றும் `photos.pick_image()` ஆகியவை கணினியின் புகைப்படத் தேர்வியைப் பயன்படுத்துகின்றன, இதற்கு அனுமதி தேவையில்லை. `get_assets()` மற்றும் `get_screenshots_album()` ஆகியவை முதல் முறையாகப் புகைப்பட நூலகத்திற்கான அணுகலைக் கேட்கும். அவற்றின் சொத்துக்கள் `~/Cove SDK/Photos`-இல் நகல்களாக இருக்கும், எனவே அவற்றைப் படிக்கலாம், ஆனால் நூலகத்தில் திருத்தவோ நீக்கவோ முடியாது.

நூலகத்தில் உள்ள மிகப் புதிய புகைப்படங்கள் பெரும்பாலும் HEIC வடிவத்தில் இருக்கும், Pillow-ஆல் HEIC-ஐத் திறக்க முடியாது. அப்போது `Asset.get_image()` அதைத் தெரிவிக்கும். `pick_image()`, `pick_asset()` மற்றும் `capture_image()` ஆகியவற்றிலிருந்து வரும் படங்கள் JPEG ஆகும்.

## ஒலி மற்றும் பேச்சு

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

Cove-இல் `Recorder.record()`-க்கு விநாடிகளில் ஒரு நீளம் தேவை, மேலும் பதிவு அந்த நேரம் வரை இயங்கும்: முடிவதற்கு முன் `stop()` செய்தால் `NotImplementedError` எழும். `recorder.wait()` என்பது Cove-இன் கூடுதல் அம்சம்: கோப்பு சேமிக்கப்படும் வரை இது காத்திருக்கும்.

`play_effect()` உங்கள் ஸ்கிரிப்டிற்கு அருகில் நீங்கள் வைக்கும் `.wav`, `.mp3` அல்லது `.m4a` போன்ற ஒலிக் கோப்பை இயக்கும். Pythonista-வின் உள்ளமைக்கப்பட்ட ஒலிகள் Cove-இல் இல்லை.

## அறிவிப்புகள்

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning` போன்ற இணைப்பு, தட்டப்படும்போது Cove-இல் `Scripts/log.py`-ஐ இயக்கும் அறிவிப்பாக மாறும். பாதை Cove-இன் கோப்புறையிலிருந்து எடுக்கப்படுகிறது. மற்ற எந்த இணைப்பும் அப்படியே திறக்கும்.

## கீசெயின், தொடர்புகள் மற்றும் நினைவூட்டல்கள்

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

[data.keychain.set](reference/data.md#data.keychain.set) மூலம் உங்கள் ஸ்கிரிப்ட்கள் சேமிக்கும் கடவுச்சொற்களுக்கு அருகிலேயே keychain மாடியூல் தன் கடவுச்சொற்களை வைத்திருக்கும். Pythonista-வில் உள்ளது போல் `contacts` மற்றும் `reminders` முதல் முறையாக அணுகலைக் கேட்கும். Cove-இல், தொடர்பு ஐடிகள் எண்கள் அல்ல, உரை ஆகும்.

## டெர்மினலிலிருந்து தனிப்பட்ட தரவு

டெர்மினலில் உள்ள ஒரு நிரல் முதல் முறையாக கிளிப்போர்டு, கீசெயின் அல்லது பிற தனிப்பட்ட தரவைப் படிக்கும்போது, டெர்மினல் நிரல்கள் அதைச் செய்யலாமா என்று Cove உங்களிடம் ஒருமுறை கேட்கும் ([கருத்துகள்](concepts.md) பார்க்கவும்).

## Cove SDK-க்கு நகர்தல்

பழைய ஸ்கிரிப்ட்களைக் கொண்டுவர Pythonista-வின் மாடியூல்கள் ஒரு விரைவான வழியாகும். புதிய ஸ்கிரிப்ட்களுக்கு, `cove` மாடியூல் இன்னும் அதிகமாகச் செய்ய முடியும்: நாள்காட்டிகள், விட்ஜெட்கள், நேரலை செயல்பாடுகள், குறுக்குவழிகள், சாதனத்திலேயே இயங்கும் மாடல், வானிலை, வரைபடங்கள், Health, NFC மற்றும் பல. [தொடங்குதல்](getting-started.md) உடன் தொடங்கவும், அல்லது [குறிப்பு](reference/index.md)-இல் எந்தவொரு முறையையும் கண்டறியவும்.

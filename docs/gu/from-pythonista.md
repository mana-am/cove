# Pythonista માંથી આવવું

Cove પાસે Pythonista ના નામ અને ફંક્શન્સ ધરાવતા મોડ્યુલ્સ છે: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` અને `keychain`. ઘણી Pythonista સ્ક્રિપ્ટ્સ Cove માં કોઈપણ ફેરફાર વગર ચાલે છે.

આ મોડ્યુલ્સ Cove SDK (`import cove`) પર બનેલા છે, તેથી જ્યાં પણ `import cove` કામ કરે છે ત્યાં તે કામ કરે છે. જ્યારે Pythonista કંઈક એવું કરી શકે જે Cove ન કરી શકે, ત્યારે ફંક્શન `NotImplementedError` આપે છે અને જણાવે છે કે તેના બદલે શું વાપરવું. તે ક્યારેય કામ કરવાનો ડોળ કરતું નથી.

## તેમને ચાલુ કરો

Cove ના ટર્મિનલમાં આ એકવાર ચલાવો:

```sh
python3 -m cove.pythonista
```

ત્યારથી, દરેક Python સ્ક્રિપ્ટ `import console`, `import dialogs` અને બાકીના મોડ્યુલ્સ ઇમ્પોર્ટ કરી શકે છે. Pythonista સ્ક્રિપ્ટને Cove ના ફોલ્ડરમાં કૉપી કરો અને ચલાવો.

આ કમાન્ડ તમારા Python ના પેકેજ ફોલ્ડરમાં એક નાની ફાઇલ, `cove_pythonista.pth`, ઉમેરે છે. વર્ચ્યુઅલ એન્વાયર્નમેન્ટમાં, તેને એન્વાયર્નમેન્ટની અંદર ચલાવો. મોડ્યુલ્સને ફરીથી બંધ કરવા માટે, `python3 -m cove.pythonista --remove` ચલાવો.

કોઈ એક સ્ક્રિપ્ટ માટે, ઉપરની બે લાઇન પણ એ જ કામ કરે છે:

```python
import cove.pythonista
cove.pythonista.activate()
```

## મુખ્ય તફાવતો

- **અસલી Python.** Cove નું Python એ pip અને ટર્મિનલ સાથેનું CPython છે. તમારી સ્ક્રિપ્ટ Pythonista ના મોડ્યુલ્સની સાથે કોઈપણ પેકેજનો ઉપયોગ કરી શકે છે.
- **કોઈ `ui` નહીં અને કોઈ Pythonista `scene` નહીં.** Pythonista નું `ui` મોડ્યુલ અને તેનું `scene` API Cove માં નથી. ડાયલોગ્સ માટે `dialogs` અને `console` નો ઉપયોગ કરો, અથવા [ui.showWebPage](reference/ui.md#ui.showWebPage) વડે તમારું પોતાનું વેબ પેજ બતાવો. `ui` અથવા `scene` ઇમ્પોર્ટ કરવાથી ટૂંકી હિન્ટ સાથે `ImportError` આવે છે.
- **Cancel બટન Pythonista ની જેમ જ કામ કરે છે.** એલર્ટનું Cancel બટન (`console.alert`, `input_alert` ...) `KeyboardInterrupt` આપે છે. રદ કરેલ ડાયલોગ (`list_dialog`, `form_dialog`, `date_dialog` ...) `None` પરત કરે છે.
- **છબીઓ PIL છબીઓ છે.** જ્યારે પણ Pillow ઉપલબ્ધ હોય ત્યારે ચિત્ર પરત કરતા ફંક્શન્સ Pythonista ની જેમ PIL છબી આપે છે (Cove Python માં પહેલેથી જ Pillow સામેલ છે; Pillow વગરના એન્વાયર્નમેન્ટમાં તે ફાઇલના બાઇટ્સ આપે છે).
- **એક સમયે એક જ અવાજ.** Cove માં એક જ પ્લેયર છે. નવો અવાજ હાલમાં વાગી રહેલા અવાજનું સ્થાન લે છે.
- **તમારા પોતાના મોડ્યુલ્સ પહેલા આવે છે.** Python બાકી બધા પછી, છેલ્લે Pythonista ના નામો શોધે છે. જો તમે pip વડે એવું પેકેજ ઇન્સ્ટોલ કરો જેનું નામ સમાન હોય (ઉદાહરણ તરીકે `keyboard` અથવા `sound`), અથવા તમારી સ્ક્રિપ્ટની બાજુમાં `sound.py` જેવી ફાઇલ રાખો, તો Python તમારું મોડ્યુલ વાપરે છે.

## દરેક મોડ્યુલ

| Pythonista | Cove માં કામ કરે છે | કામ કરતું નથી |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | 0 થી વધુ ઇન્ડેક્સ સાથે `get_image(idx)` |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` કંઈ કરતા નથી | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, અને `console` ના એલર્ટ્સ | ફોર્મ ફીલ્ડ્સના `tint_color` અને `icon` (અવગણવામાં આવે છે) |
| `notification` | વિલંબ, તારીખ ટ્રિગર, પુનરાવર્તન (કલાકદીઠ, દૈનિક, સાપ્તાહિક, માસિક), લિંક, બટનો અને એક ચિત્ર સાથે `schedule`; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | લોકેશન ટ્રિગર્સ, ટેક્સ્ટ ફીલ્ડવાળા બટનો, દરેક બટન માટે અલગ લિંક, કસ્ટમ અવાજો (ડિફૉલ્ટ અવાજ વાગે છે) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | અન્ય આલ્બમ્સ, ફોટા એડિટ કરવા, છુપાવવા, ફેવરિટ કરવા અથવા ડિલીટ કરવા, `get_ui_image`, મેટાડેટા. `get_assets` અને આલ્બમ્સમાં સૌથી નવા 100 ફોટા રહે છે |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` અને `stop_updates` સ્વીકારવામાં આવે છે | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` અને `stop_updates` સ્વીકારવામાં આવે છે | દરેક રીડિંગમાં લગભગ સેકન્ડનો દસમો ભાગ લાગે છે |
| `sound` | સાઉન્ડ ફાઇલ સાથે `play_effect`, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, લંબાઈ સાથે `Recorder` | Pythonista ના બિલ્ટ-ઇન અવાજો (`'arcade:Coin_1'`), `pitch` અને `pan` (અવગણવામાં આવે છે), રેકોર્ડિંગ વહેલું બંધ કરવું, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; નામો, સંસ્થા, નોકરી, ફોન, ઇમેઇલ, વેબ સરનામાં અને જન્મદિવસ | નોંધો, ચિત્રો, સરનામાં બદલવા (તે વાંચી શકાય છે), ફોનેટિક નામો, પ્રત્યય અને ઉપસર્ગ, સંબંધિત નામો, સોશિયલ પ્રોફાઇલ્સ, જૂથો બનાવવા કે બદલવા |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `save()` સાથે `Reminder`, `delete_reminder`, તારીખ સાથે એક `Alarm` | લિસ્ટ બનાવવા, નામ બદલવું કે ડિલીટ કરવું, લોકેશન એલાર્મ, એકથી વધુ એલાર્મ |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` Safari ખોલે છે | Pythonista નું બિલ્ટ-ઇન બ્રાઉઝર |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | તેમને ઇમ્પોર્ટ કરવાથી જણાવે છે કે તેના બદલે શું વાપરવું |

## એલર્ટ્સ અને ડાયલોગ્સ

આ Pythonista સ્ક્રિપ્ટ Cove માં કોઈપણ ફેરફાર વગર ચાલે છે:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert` માં Cancel પર ટૅપ કરવાથી `KeyboardInterrupt` આવે છે અને સ્ક્રિપ્ટ અટકી જાય છે. `list_dialog` બંધ કરવાથી `None` પરત મળે છે.

Cove SDK સાથે પણ એવું જ છે, જ્યાં Cancel ક્યારેય સ્ક્રિપ્ટને અટકાવતું નથી:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` અને `edit_list_dialog` શીટમાં એક નાનું વેબ પેજ બતાવે છે. તેનું Done બટન મૂલ્યો પરત કરે છે, અને શીટ બંધ કરવાથી `None` પરત મળે છે.

## ફોટા અને કૅમેરા

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` અને `photos.pick_image()` સિસ્ટમ ફોટો પિકરનો ઉપયોગ કરે છે, જેના માટે કોઈ પરવાનગીની જરૂર નથી. `get_assets()` અને `get_screenshots_album()` પહેલી વાર ફોટો લાઇબ્રેરીની ઍક્સેસ માંગે છે. તેમની એસેટ્સ `~/Cove SDK/Photos` માં કૉપી થયેલી હોય છે, તેથી તમે તેમને વાંચી શકો છો, પરંતુ લાઇબ્રેરીમાં એડિટ કે ડિલીટ કરી શકતા નથી.

લાઇબ્રેરીમાંના સૌથી નવા ફોટા ઘણીવાર HEIC હોય છે, અને Pillow HEIC ખોલી શકતું નથી. ત્યારે `Asset.get_image()` તેમ જણાવે છે. `pick_image()`, `pick_asset()` અને `capture_image()` માંથી મળતા ચિત્રો JPEG હોય છે.

## અવાજ અને સ્પીચ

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

Cove માં `Recorder.record()` ને સેકન્ડમાં લંબાઈની જરૂર પડે છે, અને રેકોર્ડિંગ તેટલા સમય સુધી ચાલે છે: સમય પૂરો થાય તે પહેલાં `stop()` કરવાથી `NotImplementedError` આવે છે. `recorder.wait()` એ Cove નો ઉમેરો છે: તે ફાઇલ સેવ થાય ત્યાં સુધી રાહ જુએ છે.

`play_effect()` તમારી સ્ક્રિપ્ટની બાજુમાં મૂકેલી `.wav`, `.mp3` અથવા `.m4a` જેવી સાઉન્ડ ફાઇલ વગાડે છે. Pythonista ના બિલ્ટ-ઇન અવાજો Cove માં નથી.

## નોટિફિકેશન્સ

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning` જેવી લિંક એક નોટિફિકેશન બની જાય છે જેના પર ટૅપ કરવાથી Cove માં `Scripts/log.py` ચાલે છે. પાથ Cove ના ફોલ્ડરમાંથી લેવામાં આવે છે. બીજી કોઈપણ લિંક જેમ છે તેમ જ ખૂલે છે.

## કીચેન, કોન્ટેક્ટ્સ અને રિમાઇન્ડર્સ

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

કીચેન મોડ્યુલ તેના પાસવર્ડ્સને તમારી સ્ક્રિપ્ટ્સ [data.keychain.set](reference/data.md#data.keychain.set) વડે સેવ કરે છે તેની બાજુમાં જ રાખે છે. `contacts` અને `reminders` Pythonista ની જેમ પહેલી વાર ઍક્સેસ માંગે છે. Cove માં, કોન્ટેક્ટ આઈડી ટેક્સ્ટ હોય છે, નંબર નહીં.

## ટર્મિનલમાંથી વ્યક્તિગત ડેટા

જ્યારે ટર્મિનલમાં કોઈ પ્રોગ્રામ પહેલી વાર ક્લિપબોર્ડ, કીચેન અથવા અન્ય વ્યક્તિગત ડેટા વાંચે છે, ત્યારે Cove તમને એકવાર પૂછે છે કે શું ટર્મિનલ પ્રોગ્રામ્સ તે કરી શકે છે (જુઓ [ખ્યાલો](concepts.md)).

## Cove SDK તરફ આગળ વધવું

જૂની સ્ક્રિપ્ટ્સ લાવવા માટે Pythonista ના મોડ્યુલ્સ એક ઝડપી રસ્તો છે. નવી સ્ક્રિપ્ટ્સ માટે, `cove` મોડ્યુલ ઘણું બધું કરી શકે છે: કૅલેન્ડર્સ, વિજેટ્સ, લાઇવ એક્ટિવિટીઝ, શૉર્ટકટ્સ, ઑન-ડિવાઇસ મોડલ, હવામાન, નકશા, Health, NFC અને વધુ. [શરૂઆત કરો](getting-started.md) થી શરૂ કરો, અથવા [રેફરન્સ](reference/index.md) માં કોઈપણ મેથડ શોધો.

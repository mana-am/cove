# Kuhamia kutoka Pythonista

Cove ina moduli zenye majina na vipengele vya Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` na `keychain`. Hati nyingi za Pythonista huendeshwa katika Cove bila kubadilishwa.

Moduli hizi zimejengwa juu ya Cove SDK (`import cove`), kwa hivyo zinafanya kazi popote ambapo `import cove` inafanya kazi. Wakati Pythonista inaweza kufanya jambo ambalo Cove haiwezi, kipengele hicho hutoa `NotImplementedError` na kusema cha kutumia badala yake. Haijawahi kujifanya inafanya kazi.

## Ziwashe

Endesha hii mara moja katika terminal ya Cove:

```sh
python3 -m cove.pythonista
```

Kuanzia hapo, kila hati ya Python inaweza kutumia `import console`, `import dialogs` na nyinginezo. Nakili hati ya Pythonista kwenye folda ya Cove na uiendeshe.

Amri hii huongeza faili ndogo, `cove_pythonista.pth`, kwenye folda ya vifurushi vya Python yako. Katika mazingira pepe, iendeshe ndani ya mazingira hayo. Ili kuzima moduli hizi tena, endesha `python3 -m cove.pythonista --remove`.

Kwa hati moja, mistari miwili juu hufanya vivyo hivyo:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Tofauti kuu

- **Python halisi.** Python ya Cove ni CPython yenye pip na terminal. Hati yako inaweza kutumia kifurushi chochote pamoja na moduli za Pythonista.
- **Hakuna `ui` na hakuna `scene` ya Pythonista.** Moduli ya `ui` ya Pythonista na API yake ya `scene` hazipo katika Cove. Tumia `dialogs` na `console` kwa visanduku vya mazungumzo, au onyesha ukurasa wako wa wavuti ukitumia [ui.showWebPage](reference/ui.md#ui.showWebPage). Kuingiza `ui` au `scene` hutoa `ImportError` pamoja na dokezo fupi.
- **Ghairi hufanya kazi kama katika Pythonista.** Kitufe cha Ghairi cha tahadhari (`console.alert`, `input_alert` ...) hutoa `KeyboardInterrupt`. Kisanduku cha mazungumzo kilichoghairiwa (`list_dialog`, `form_dialog`, `date_dialog` ...) hurejesha `None`.
- **Picha ni picha za PIL.** Vipengele vinavyorejesha picha hutoa picha ya PIL, kama katika Pythonista, wakati wowote Pillow inapopatikana (Cove Python inajumuisha Pillow moja kwa moja; katika mazingira bila Pillow hutoa baiti za faili).
- **Sauti moja kwa wakati.** Cove ina kichezaji kimoja. Sauti mpya hubadilisha ile inayocheza.
- **Moduli zako huja kwanza.** Python hutafuta majina ya Pythonista mwisho, baada ya kila kitu kingine. Ukisakinisha kifurushi kwa pip chenye jina lilelile (kwa mfano `keyboard` au `sound`), au ukiweka faili kama `sound.py` karibu na hati yako, Python hutumia yako.

## Kila moduli

| Pythonista | Inafanya kazi katika Cove | Haifanyi kazi |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` yenye fahirisi iliyo juu ya 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` hazifanyi lolote | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, na tahadhari kutoka `console` | `tint_color` na `icon` za sehemu za fomu (hupuuzwa) |
| `notification` | `schedule` yenye ucheleweshaji, kichocheo cha tarehe, marudio (kila saa, kila siku, kila wiki, kila mwezi), kiungo, vitufe na picha moja; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | vichocheo vya eneo, vitufe vyenye sehemu ya maandishi, kiungo tofauti kwa kila kitufe, sauti maalum (sauti chaguo-msingi hucheza) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | albamu nyingine, kuhariri, kuficha, kupenda au kufuta picha, `get_ui_image`, metadata. `get_assets` na albamu zina picha 100 mpya zaidi |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` na `stop_updates` zinakubaliwa | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` na `stop_updates` zinakubaliwa | kila usomaji huchukua takriban sehemu ya kumi ya sekunde |
| `sound` | `play_effect` yenye faili ya sauti, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` yenye urefu | sauti zilizojengwa ndani za Pythonista (`'arcade:Coin_1'`), `pitch` na `pan` (hupuuzwa), kusimamisha rekodi mapema, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; majina, shirika, kazi, simu, barua pepe, anwani za wavuti na siku za kuzaliwa | maelezo, picha, kubadilisha anwani (zinaweza kusomwa), majina ya kifonetiki, viambishi awali na tamati, majina yanayohusiana, wasifu wa kijamii, kutengeneza au kubadilisha vikundi |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` yenye `save()`, `delete_reminder`, `Alarm` moja yenye tarehe | kutengeneza, kubadilisha jina au kufuta orodha, kengele za eneo, zaidi ya kengele moja |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` hufungua Safari | kivinjari kilichojengwa ndani cha Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | kuziingiza husema cha kutumia badala yake |

## Tahadhari na visanduku vya mazungumzo

Hati hii ya Pythonista huendeshwa katika Cove bila kubadilishwa:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Kugonga Ghairi katika `input_alert` hutoa `KeyboardInterrupt` na kusimamisha hati. Kufunga `list_dialog` hurejesha `None`.

Vivyo hivyo kwa Cove SDK, ambapo Ghairi haisimamishi hati kamwe:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` na `edit_list_dialog` huonyesha ukurasa mdogo wa wavuti katika laha. Kitufe chake cha Nimemaliza hurejesha thamani, na kufunga laha hurejesha `None`.

## Picha na kamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` na `photos.pick_image()` hutumia kichagua picha cha mfumo, ambacho hakihitaji ruhusa. `get_assets()` na `get_screenshots_album()` huomba ufikiaji wa maktaba ya picha mara ya kwanza. Vipengee vyake ni nakala katika `~/Cove SDK/Photos`, kwa hivyo unaweza kuvisoma, lakini si kuvihariri au kuvifuta katika maktaba.

Picha mpya zaidi katika maktaba mara nyingi ni HEIC, na Pillow haiwezi kufungua HEIC. `Asset.get_image()` basi husema hivyo. Picha kutoka `pick_image()`, `pick_asset()` na `capture_image()` ni JPEG.

## Sauti na hotuba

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

`Recorder.record()` inahitaji urefu kwa sekunde katika Cove, na kurekodi huendelea kwa muda huo: `stop()` kabla ya mwisho hutoa `NotImplementedError`. `recorder.wait()` ni nyongeza ya Cove: husubiri hadi faili ihifadhiwe.

`play_effect()` hucheza faili ya sauti, kama vile `.wav`, `.mp3` au `.m4a` unayoweka karibu na hati yako. Sauti zilizojengwa ndani za Pythonista hazipo katika Cove.

## Arifa

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Kiungo kama `pythonista3://Scripts/log.py?action=run&args=morning` huwa arifa inayoendesha `Scripts/log.py` katika Cove inapogongwa. Njia huchukuliwa kutoka kwenye folda ya Cove. Kiungo kingine chochote hufunguka jinsi kilivyo.

## Keychain, anwani na vikumbusho

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Moduli ya keychain huweka nywila zake karibu na zile ambazo hati zako huhifadhi kwa [data.keychain.set](reference/data.md#data.keychain.set). `contacts` na `reminders` huomba ufikiaji mara ya kwanza, kama katika Pythonista. Katika Cove, vitambulisho vya anwani ni maandishi, si nambari.

## Data binafsi kutoka terminal

Mara ya kwanza programu katika terminal inaposoma ubao wa kunakili, keychain au data nyingine binafsi, Cove hukuuliza mara moja kama programu za terminal zinaweza kufanya hivyo (tazama [Dhana](concepts.md)).

## Kuhamia kwenye Cove SDK

Moduli za Pythonista ni njia ya haraka ya kuleta hati za zamani. Kwa hati mpya, moduli ya `cove` inaweza kufanya zaidi: kalenda, wijeti, Live Activities, Shortcuts, muundo ulio kwenye kifaa, hali ya hewa, ramani, Afya, NFC na mengine mengi. Anza na [Kuanza](getting-started.md), au tafuta mbinu yoyote katika [marejeleo](reference/index.md).

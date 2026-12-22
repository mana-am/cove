# Ag teacht ó Pythonista

Tá modúil ag Cove a bhfuil ainmneacha agus feidhmeanna Pythonista orthu: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` agus `keychain`. Ritheann go leor scripteanna Pythonista i Cove gan athrú.

Tá na modúil seo tógtha ar an Cove SDK (`import cove`), mar sin oibríonn siad cibé áit a n-oibríonn `import cove`. Nuair is féidir le Pythonista rud éigin a dhéanamh nach féidir le Cove a dhéanamh, ardaíonn an fheidhm `NotImplementedError` agus deir sé cad ba chóir a úsáid ina áit. Ní ligeann sé air go n-oibríonn sé riamh.

## Cuir ar siúl iad

Rith é seo uair amháin i dteirminéal Cove:

```sh
python3 -m cove.pythonista
```

Ó shin i leith, is féidir le gach script Python `import console`, `import dialogs` agus an chuid eile a úsáid. Cóipeáil script Pythonista isteach i bhfillteán Cove agus rith í.

Cuireann an t-ordú comhad beag, `cove_pythonista.pth`, le fillteán pacáistí do Python. I dtimpeallacht fhíorúil, rith é laistigh den timpeallacht. Chun na modúil a mhúchadh arís, rith `python3 -m cove.pythonista --remove`.

Do script amháin, déanann dhá líne ag an mbarr an rud céanna:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Na príomhdhifríochtaí

- **Fíor-Python.** Is é CPython le pip agus teirminéal é Python Cove. Is féidir le do script aon phacáiste a úsáid in aice le modúil Pythonista.
- **Gan `ui` agus gan `scene` Pythonista.** Níl modúl `ui` Pythonista ná a API `scene` i Cove. Úsáid `dialogs` agus `console` le haghaidh dialóg, nó taispeáin do leathanach gréasáin féin le [ui.showWebPage](reference/ui.md#ui.showWebPage). Ardaíonn iompórtáil `ui` nó `scene` `ImportError` le leid ghearr.
- **Oibríonn Cealaigh mar atá i Pythonista.** Ardaíonn cnaipe Cealaigh foláirimh (`console.alert`, `input_alert` ...) `KeyboardInterrupt`. Filleann dialóg chealaithe (`list_dialog`, `form_dialog`, `date_dialog` ...) `None`.
- **Is íomhánna PIL iad na híomhánna.** Tugann feidhmeanna a fhilleann pictiúr íomhá PIL, mar atá i Pythonista, aon uair a bhíonn Pillow ar fáil (cuimsíonn Cove Python Pillow as an mbosca; i dtimpeallacht gan Pillow tugann siad bearta an chomhaid).
- **Fuaim amháin ag an am.** Tá seinnteoir amháin ag Cove. Tagann fuaim nua in áit na fuaime atá á seinm.
- **Tagann do mhodúil féin ar dtús.** Lorgaíonn Python ainmneacha Pythonista go deireanach, i ndiaidh gach rud eile. Má shuiteálann tú pacáiste le pip a bhfuil an t-ainm céanna air (mar shampla `keyboard` nó `sound`), nó má choinníonn tú comhad ar nós `sound.py` in aice le do script, úsáideann Python do cheann féin.

## Gach modúl

| Pythonista | Oibríonn i Cove | Ní oibríonn |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` le hinnéacs os cionn 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; ní dhéanann `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` faic | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, agus na foláirimh ó `console` | `tint_color` agus `icon` réimsí foirme (déantar neamhaird díobh) |
| `notification` | `schedule` le moill, truicear dáta, athdhéanamh (gach uair, gach lá, gach seachtain, gach mí), nasc, cnaipí agus pictiúr amháin; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | truicear suímh, cnaipí le réimse téacs, nasc difriúil in aghaidh an chnaipe, fuaimeanna saincheaptha (seinntear an fhuaim réamhshocraithe) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | albaim eile, eagarthóireacht, folú, cur le ceanáin nó scriosadh grianghraf, `get_ui_image`, meiteashonraí. Coinníonn `get_assets` agus na halbaim na 100 grianghraf is nuaí |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; glactar le `start_updates` agus `stop_updates` | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; glactar le `start_updates` agus `stop_updates` | tógann gach léamh thart ar dheichiú cuid de shoicind |
| `sound` | `play_effect` le comhad fuaime, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` le fad | fuaimeanna ionsuite Pythonista (`'arcade:Coin_1'`), `pitch` agus `pan` (déantar neamhaird díobh), taifeadadh a stopadh go luath, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; ainmneacha, eagraíocht, post, fóin, ríomhphoist, seoltaí gréasáin agus laethanta breithe | nótaí, pictiúir, seoltaí a athrú (is féidir iad a léamh), ainmneacha foghraíochta, réimíreanna agus iarmhíreanna, ainmneacha gaolmhara, próifílí sóisialta, grúpaí a chruthú nó a athrú |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` le `save()`, `delete_reminder`, `Alarm` amháin le dáta | liostaí a chruthú, a athainmniú nó a scriosadh, aláraim suímh, níos mó ná aláram amháin |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | osclaíonn `webbrowser.open(url)` Safari | brabhsálaí ionsuite Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | deir a n-iompórtáil cad ba chóir a úsáid ina n-áit |

## Foláirimh agus dialóga

Ritheann an script Pythonista seo i Cove gan athrú:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Ardaíonn tapáil Cealaigh in `input_alert` `KeyboardInterrupt` agus stopann sé an script. Filleann dúnadh `list_dialog` `None`.

An rud céanna leis an Cove SDK, áit nach stopann Cealaigh an script riamh:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

Taispeánann `form_dialog`, `text_dialog` agus `edit_list_dialog` leathanach gréasáin beag i mbileog. Filleann a chnaipe Déanta na luachanna, agus filleann dúnadh na bileoige `None`.

## Grianghraif agus an ceamara

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

Úsáideann `photos.pick_asset()` agus `photos.pick_image()` roghnóir grianghraf an chórais, nach dteastaíonn cead uaidh. Iarrann `get_assets()` agus `get_screenshots_album()` rochtain ar an leabharlann grianghraf an chéad uair. Is cóipeanna in `~/Cove SDK/Photos` iad a gcuid sócmhainní, mar sin is féidir leat iad a léamh, ach ní féidir leat iad a chur in eagar ná a scriosadh sa leabharlann.

Is minic gur HEIC iad na grianghraif is nuaí sa leabharlann, agus ní féidir le Pillow HEIC a oscailt. Deir `Asset.get_image()` é sin ansin. Is JPEG iad pictiúir ó `pick_image()`, `pick_asset()` agus `capture_image()`.

## Fuaim agus caint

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

Teastaíonn fad i soicindí ó `Recorder.record()` i Cove, agus ritheann an taifeadadh ar feadh an fhaid sin: ardaíonn `stop()` roimh an deireadh `NotImplementedError`. Is breisiú Cove é `recorder.wait()`: fanann sé go dtí go sábháiltear an comhad.

Seinneann `play_effect()` comhad fuaime, amhail `.wav`, `.mp3` nó `.m4a` a chuireann tú in aice le do script. Níl fuaimeanna ionsuite Pythonista i Cove.

## Fógraí

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Déantar fógra de nasc ar nós `pythonista3://Scripts/log.py?action=run&args=morning` a ritheann `Scripts/log.py` i Cove nuair a thapáiltear é. Tógtar an cosán ó fhillteán Cove. Osclaítear aon nasc eile mar atá sé.

## Slabhra eochracha, teagmhálacha agus meabhrúcháin

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Coinníonn an modúl keychain a chuid focal faire in aice leis na cinn a shábhálann do scripteanna le [data.keychain.set](reference/data.md#data.keychain.set). Iarrann `contacts` agus `reminders` rochtain an chéad uair, mar atá i Pythonista. I Cove, is téacs iad aitheantais teagmhála, ní uimhreacha.

## Sonraí pearsanta ón teirminéal

An chéad uair a léann ríomhchlár sa teirminéal an ghearrthaisce, an slabhra eochracha nó sonraí pearsanta eile, fiafraíonn Cove díot uair amháin an bhfuil cead ag ríomhchláir teirminéil é sin a dhéanamh (féach [Coincheapa](concepts.md)).

## Ag bogadh ar aghaidh go dtí an Cove SDK

Is bealach tapa iad modúil Pythonista chun seanscripteanna a thabhairt anall. Do scripteanna nua, is féidir leis an modúl `cove` níos mó a dhéanamh: féilirí, giuirléidí, Gníomhaíochtaí Beo, Aicearraí, an tsamhail ar an ngléas, aimsir, léarscáileanna, Sláinte, NFC agus tuilleadh. Tosaigh le [Ag tosú](getting-started.md), nó aimsigh aon mhodh sa [tagairt](reference/index.md).

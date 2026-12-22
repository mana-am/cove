# Að koma frá Pythonista

Cove er með einingar sem bera nöfn og föll frá Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` og `keychain`. Margar Pythonista-skriftur keyra óbreyttar í Cove.

Þessar einingar eru byggðar á Cove SDK (`import cove`), þannig að þær virka alls staðar þar sem `import cove` virkar. Þegar Pythonista getur gert eitthvað sem Cove getur ekki, kastar fallið `NotImplementedError` og segir hvað á að nota í staðinn. Það lætur aldrei eins og það virki.

## Kveiktu á þeim

Keyrðu þetta einu sinni í útstöðinni í Cove:

```sh
python3 -m cove.pythonista
```

Eftir það getur hver Python-skrifta gert `import console`, `import dialogs` og svo framvegis. Afritaðu Pythonista-skriftu í möppuna hjá Cove og keyrðu hana.

Skipunin bætir við lítilli skrá, `cove_pythonista.pth`, í pakkamöppu Python. Í sýndarumhverfi skaltu keyra hana inni í umhverfinu. Til að slökkva aftur á einingunum skaltu keyra `python3 -m cove.pythonista --remove`.

Fyrir staka skriftu gera tvær línur efst það sama:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Helstu munirnir

- **Alvöru Python.** Python í Cove er CPython með pip og útstöð. Skriftan þín getur notað hvaða pakka sem er við hlið eininga Pythonista.
- **Ekkert `ui` og ekkert Pythonista `scene`.** `ui`-einingin í Pythonista og `scene` API-ið hennar eru ekki í Cove. Notaðu `dialogs` og `console` fyrir glugga, eða birtu þína eigin vefsíðu með [ui.showWebPage](reference/ui.md#ui.showWebPage). Innflutningur á `ui` eða `scene` kastar `ImportError` með stuttri ábendingu.
- **Hætta við virkar eins og í Pythonista.** Cancel-hnappurinn í tilkynningu (`console.alert`, `input_alert` ...) kastar `KeyboardInterrupt`. Gluggi sem er lokað (`list_dialog`, `form_dialog`, `date_dialog` ...) skilar `None`.
- **Myndir eru PIL-myndir.** Föll sem skila mynd gefa PIL-mynd, eins og í Pythonista, þegar Pillow er til staðar (Cove Python inniheldur Pillow sjálfgefið; í umhverfi án Pillow skila þau bætum skráarinnar).
- **Eitt hljóð í einu.** Cove er með einn spilara. Nýtt hljóð kemur í stað þess sem er í spilun.
- **Þínar eigin einingar ganga fyrir.** Python leitar að nöfnum Pythonista síðast, á eftir öllu öðru. Ef þú setur upp pakka með pip sem heitir sama nafni (til dæmis `keyboard` eða `sound`), eða geymir skrá eins og `sound.py` við hlið skriftunnar þinnar, notar Python þína skrá.

## Allar einingar

| Pythonista | Virkar í Cove | Virkar ekki |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` með vísi yfir 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` gera ekkert | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, og tilkynningarnar úr `console` | `tint_color` og `icon` á reitum í eyðublöðum (hunsað) |
| `notification` | `schedule` með töf, dagsetningarkveikju, endurtekningum (á klukkutíma fresti, daglega, vikulega, mánaðarlega), tengli, hnöppum og einni mynd; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | staðsetningarkveikjur, hnappar með textareit, mismunandi tengill á hvern hnapp, sérsniðin hljóð (sjálfgefið hljóð spilar) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | önnur albúm, breytingar, fela, merkja sem uppáhald eða eyða myndum, `get_ui_image`, lýsigögn. `get_assets` og albúmin geyma nýjustu 100 myndirnar |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` og `stop_updates` eru samþykkt | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` og `stop_updates` eru samþykkt | hver lestur tekur um tíunda hluta úr sekúndu |
| `sound` | `play_effect` með hljóðskrá, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` með lengd | innbyggð hljóð Pythonista (`'arcade:Coin_1'`), `pitch` og `pan` (hunsað), stöðva upptöku snemma, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; nöfn, fyrirtæki, starf, símanúmer, netföng, vefslóðir og afmælisdagar | glósur, myndir, breyta heimilisföngum (þau má lesa), hljóðrituð nöfn, forskeyti og viðskeyti, tengd nöfn, samfélagsmiðlar, búa til eða breyta hópum |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` með `save()`, `delete_reminder`, einn `Alarm` með dagsetningu | búa til, endurnefna eða eyða listum, staðsetningaráminningar, fleiri en ein áminning |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` opnar Safari | innbyggður vafri Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | innflutningur á þeim segir hvað á að nota í staðinn |

## Tilkynningar og gluggar

Þessi Pythonista-skrifta keyrir óbreytt í Cove:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Að ýta á Hætta við í `input_alert` kastar `KeyboardInterrupt` og stöðvar skriftuna. Að loka `list_dialog` skilar `None`.

Sama með Cove SDK, þar sem Hætta við stöðvar aldrei skriftuna:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` og `edit_list_dialog` sýna litla vefsíðu í blaði. Lokið-hnappurinn skilar gildunum og lokun blaðsins skilar `None`.

## Myndir og myndavélin

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` og `photos.pick_image()` nota kerfismyndavalinn, sem krefst engrar heimildar. `get_assets()` og `get_screenshots_album()` biðja um aðgang að myndasafninu í fyrsta sinn. Eignir þeirra eru afrit í `~/Cove SDK/Photos`, þannig að þú getur lesið þær, en ekki breytt þeim eða eytt í safninu.

Nýjustu myndirnar í safninu eru oft HEIC og Pillow getur ekki opnað HEIC. `Asset.get_image()` segir þá til um það. Myndir úr `pick_image()`, `pick_asset()` og `capture_image()` eru JPEG.

## Hljóð og tal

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

`Recorder.record()` þarf lengd í sekúndum í Cove og upptakan stendur yfir svo lengi: `stop()` fyrir lokin kastar `NotImplementedError`. `recorder.wait()` er viðbót í Cove: hún bíður þar til skráin er vistuð.

`play_effect()` spilar hljóðskrá, eins og `.wav`, `.mp3` eða `.m4a` sem þú setur við hlið skriftunnar þinnar. Innbyggð hljóð Pythonista eru ekki í Cove.

## Tilkynningar

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Tengill eins og `pythonista3://Scripts/log.py?action=run&args=morning` verður að tilkynningu sem keyrir `Scripts/log.py` í Cove þegar ýtt er á hana. Slóðin er tekin úr möppu Cove. Allir aðrir tenglar opnast eins og þeir eru.

## Lyklakippa, tengiliðir og áminningar

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

`keychain`-einingin geymir lykilorð sín við hlið þeirra sem skriftur þínar vista með [data.keychain.set](reference/data.md#data.keychain.set). `contacts` og `reminders` biðja um aðgang í fyrsta sinn, eins og í Pythonista. Í Cove eru auðkenni tengiliða texti, ekki tölur.

## Persónuupplýsingar úr útstöðinni

Í fyrsta sinn sem forrit í útstöðinni les klippiborðið, lyklakippuna eða önnur persónugögn spyr Cove þig einu sinni hvort forrit í útstöðinni megi gera það (sjá [Hugtök](concepts.md)).

## Að færa sig yfir í Cove SDK

Einingar Pythonista eru fljótleg leið til að færa gamlar skriftur yfir. Fyrir nýjar skriftur getur `cove`-einingin gert meira: dagatöl, græjur, Virkni í beinni, Flýtileiðir, líkanið á tækinu, veður, kort, Heilsa, NFC og fleira. Byrjaðu á [Hefjast handa](getting-started.md), eða finndu hvaða aðferð sem er í [tilvísuninni](reference/index.md).

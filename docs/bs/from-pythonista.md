# Prelazak sa Pythoniste

Cove ima module sa nazivima i funkcijama iz Pythoniste: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` i `keychain`. Mnoge Pythonista skripte rade u Cove bez ikakvih izmjena.

Ovi moduli su izgrađeni na Cove SDK-u (`import cove`), pa rade svugdje gdje radi `import cove`. Kada Pythonista može uraditi nešto što Cove ne može, funkcija podiže `NotImplementedError` i navodi šta koristiti umjesto toga. Nikada se ne pretvara da radi.

## Uključivanje

Pokrenite ovo jednom u Cove terminalu:

```sh
python3 -m cove.pythonista
```

Od tada svaka Python skripta može koristiti `import console`, `import dialogs` i ostale module. Kopirajte Pythonista skriptu u Cove folder i pokrenite je.

Ova naredba dodaje malu datoteku, `cove_pythonista.pth`, u vaš Python folder s paketima. U virtuelnom okruženju pokrenite je unutar tog okruženja. Da biste ponovo isključili module, pokrenite `python3 -m cove.pythonista --remove`.

Za pojedinačnu skriptu, dvije linije na vrhu rade isto:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Glavne razlike

- **Pravi Python.** Coveov Python je CPython sa pipom i terminalom. Vaša skripta može koristiti bilo koji paket uz Pythonistine module.
- **Nema `ui` i nema Pythonista `scene`.** Pythonistin `ui` modul i njegov `scene` API nisu u Cove. Koristite `dialogs` i `console` za dijaloge, ili prikažite vlastitu web stranicu pomoću [ui.showWebPage](reference/ui.md#ui.showWebPage). Uvoz `ui` ili `scene` podiže `ImportError` uz kratku napomenu.
- **Otkaži radi kao u Pythonisti.** Dugme za otkazivanje u upozorenju (`console.alert`, `input_alert` ...) podiže `KeyboardInterrupt`. Otkazani dijalog (`list_dialog`, `form_dialog`, `date_dialog` ...) vraća `None`.
- **Slike su PIL slike.** Funkcije koje vraćaju sliku daju PIL sliku, kao u Pythonisti, kad god je Pillow dostupan (Cove Python već uključuje Pillow; u okruženju bez Pillowa vraćaju bajtove datoteke).
- **Jedan zvuk istovremeno.** Cove ima jedan plejer. Novi zvuk zamjenjuje onaj koji trenutno svira.
- **Vaši vlastiti moduli imaju prednost.** Python traži Pythonistine nazive posljednje, nakon svega ostalog. Ako pomoću pipa instalirate paket s istim nazivom (na primjer `keyboard` ili `sound`), ili držite datoteku kao što je `sound.py` pored svoje skripte, Python koristi vaš modul.

## Svi moduli

| Pythonista | Radi u Cove | Ne radi |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` sa indeksom većim od 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` ne rade ništa | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, te upozorenja iz `console` | `tint_color` i `icon` polja forme (ignorišu se) |
| `notification` | `schedule` sa odgodom, datumskim okidačem, ponavljanjima (satno, dnevno, sedmično, mjesečno), linkom, dugmadima i jednom slikom; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | lokacijski okidači, dugmad sa tekstualnim poljem, različit link po dugmetu, prilagođeni zvukovi (svira podrazumijevani zvuk) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | ostali albumi, uređivanje, skrivanje, označavanje omiljenim ili brisanje fotografija, `get_ui_image`, metapodaci. `get_assets` i albumi sadrže najnovijih 100 fotografija |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` i `stop_updates` su prihvaćeni | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` i `stop_updates` su prihvaćeni | svako očitanje traje oko desetinku sekunde |
| `sound` | `play_effect` sa zvučnom datotekom, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` sa trajanjem | Pythonistini ugrađeni zvukovi (`'arcade:Coin_1'`), `pitch` i `pan` (ignorišu se), prijevremeno zaustavljanje snimanja, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; imena, organizacija, posao, telefoni, e-pošta, web adrese i rođendani | bilješke, slike, mijenjanje adresa (mogu se čitati), fonetska imena, prefiksi i sufiksi, povezana imena, društveni profili, kreiranje ili mijenjanje grupa |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` sa `save()`, `delete_reminder`, jedan `Alarm` sa datumom | kreiranje, preimenovanje ili brisanje lista, lokacijski alarmi, više od jednog alarma |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` otvara Safari | Pythonistin ugrađeni preglednik |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | uvoz ovih modula kaže šta koristiti umjesto njih |

## Upozorenja i dijalozi

Ova Pythonista skripta radi u Cove bez izmjena:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Dodirivanje dugmeta za otkazivanje u `input_alert` podiže `KeyboardInterrupt` i zaustavlja skriptu. Zatvaranje `list_dialog` vraća `None`.

Isto to sa Cove SDK-om, gdje otkazivanje nikada ne zaustavlja skriptu:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` i `edit_list_dialog` prikazuju malu web stranicu u panelu. Njegovo dugme za završetak vraća vrijednosti, a zatvaranje panela vraća `None`.

## Fotografije i kamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` i `photos.pick_image()` koriste sistemski birač fotografija, za koji nije potrebna dozvola. `get_assets()` i `get_screenshots_album()` prvi put traže pristup biblioteci fotografija. Njihovi resursi su kopije u `~/Cove SDK/Photos`, pa ih možete čitati, ali ne i uređivati ili brisati u biblioteci.

Najnovije fotografije u biblioteci su često u HEIC formatu, a Pillow ne može otvoriti HEIC. `Asset.get_image()` tada to i javi. Slike iz `pick_image()`, `pick_asset()` i `capture_image()` su u JPEG formatu.

## Zvuk i govor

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

`Recorder.record()` u Cove zahtijeva trajanje u sekundama, i snimanje traje toliko dugo: `stop()` prije kraja podiže `NotImplementedError`. `recorder.wait()` je dodatak u Cove: čeka dok se datoteka ne sačuva.

`play_effect()` pušta zvučnu datoteku, kao što je `.wav`, `.mp3` ili `.m4a` koju stavite pored svoje skripte. Pythonistini ugrađeni zvukovi nisu u Cove.

## Obavještenja

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Link poput `pythonista3://Scripts/log.py?action=run&args=morning` postaje obavještenje koje pokreće `Scripts/log.py` u Cove kada ga dodirnete. Putanja se uzima iz Cove foldera. Svaki drugi link se otvara takav kakav jeste.

## Privjesak za ključeve, kontakti i podsjetnici

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Modul `keychain` čuva svoje lozinke pored onih koje vaše skripte čuvaju pomoću [data.keychain.set](reference/data.md#data.keychain.set). `contacts` i `reminders` prvi put traže pristup, kao u Pythonisti. U Cove su ID-jevi kontakata tekst, a ne brojevi.

## Lični podaci iz terminala

Prvi put kada program u terminalu čita međuspremnik, privjesak za ključeve ili druge lične podatke, Cove vas jednom pita smiju li programi u terminalu to raditi (pogledajte [Koncepti](concepts.md)).

## Prelazak na Cove SDK

Pythonistini moduli su brz način da prenesete stare skripte. Za nove skripte, modul `cove` može više: kalendare, widgete, Aktivnosti uživo, Prečice, model na uređaju, vrijeme, mape, Zdravlje, NFC i još mnogo toga. Počnite sa [Početak rada](getting-started.md), ili pronađite bilo koju metodu u [referenci](reference/index.md).

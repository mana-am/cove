# Prelazak s Pythoniste

Cove ima module s nazivima i funkcijama iz Pythoniste: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` i `keychain`. Mnoge Pythonista skripte u Coveu rade bez ikakvih izmjena.

Ti su moduli izgrađeni na Cove SDK-u (`import cove`), pa rade svugdje gdje radi `import cove`. Kada Pythonista može nešto što Cove ne može, funkcija izbacuje `NotImplementedError` i navodi što koristiti umjesto toga. Nikada se ne pretvara da radi.

## Uključivanje

Pokrenite ovo jednom u Coveovom terminalu:

```sh
python3 -m cove.pythonista
```

Od tada svaka Python skripta može koristiti `import console`, `import dialogs` i ostale module. Kopirajte Pythonista skriptu u Coveovu mapu i pokrenite je.

Naredba dodaje malu datoteku, `cove_pythonista.pth`, u mapu s vašim Python paketima. U virtualnom okruženju pokrenite je unutar tog okruženja. Da biste ponovno isključili module, pokrenite `python3 -m cove.pythonista --remove`.

Za pojedinačnu skriptu, dvije linije na vrhu rade isto:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Glavne razlike

- **Pravi Python.** Coveov Python je CPython s pipom i terminalom. Vaša skripta može koristiti bilo koji paket uz Pythonistine module.
- **Nema `ui` i nema Pythonistinog `scene`.** Pythonistin modul `ui` i njegov `scene` API nisu u Coveu. Koristite `dialogs` i `console` za dijaloške okvire ili prikažite vlastitu web stranicu pomoću [ui.showWebPage](reference/ui.md#ui.showWebPage). Uvoz `ui` ili `scene` izbacuje `ImportError` s kratkim savjetom.
- **Odustani radi kao u Pythonisti.** Gumb Odustani u upozorenju (`console.alert`, `input_alert` ...) izbacuje `KeyboardInterrupt`. Otkazani dijaloški okvir (`list_dialog`, `form_dialog`, `date_dialog` ...) vraća `None`.
- **Slike su PIL slike.** Funkcije koje vraćaju sliku daju PIL sliku, kao u Pythonisti, kad god je Pillow dostupan (Cove Python uključuje Pillow odmah po instalaciji; u okruženju bez Pillowa vraćaju bajtove datoteke).
- **Jedan zvuk istovremeno.** Cove ima jedan reproduktor. Novi zvuk zamjenjuje onaj koji trenutno svira.
- **Vaši vlastiti moduli imaju prednost.** Python traži Pythonistine nazive na kraju, nakon svega ostalog. Ako pomoću pipa instalirate paket istog naziva (na primjer `keyboard` ili `sound`), ili držite datoteku poput `sound.py` pored svoje skripte, Python koristi vašu.

## Svi moduli

| Pythonista | Radi u Coveu | Ne radi |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` s indeksom većim od 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` ne rade ništa | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` i upozorenja iz `console` | `tint_color` i `icon` polja obrasca (zanemareno) |
| `notification` | `schedule` s odgodom, datumskim okidačem, ponavljanjima (svaki sat, dnevno, tjedno, mjesečno), poveznicom, gumbima i jednom slikom; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | lokacijski okidači, gumbi s tekstualnim poljem, različita poveznica po gumbu, prilagođeni zvukovi (svira zadani zvuk) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | ostali albumi, uređivanje, skrivanje, označavanje omiljenim ili brisanje fotografija, `get_ui_image`, metapodaci. `get_assets` i albumi sadrže najnovijih 100 fotografija |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` i `stop_updates` su prihvaćeni | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` i `stop_updates` su prihvaćeni | svako očitanje traje oko desetinke sekunde |
| `sound` | `play_effect` sa zvučnom datotekom, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` s trajanjem | ugrađeni zvukovi Pythoniste (`'arcade:Coin_1'`), `pitch` i `pan` (zanemareno), rano zaustavljanje snimanja, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; imena, organizacija, posao, telefoni, e-pošta, web adrese i rođendani | bilješke, slike, mijenjanje adresa (mogu se čitati), fonetska imena, prefiksi i sufiksi, povezana imena, profili na društvenim mrežama, izrada ili mijenjanje grupa |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` s `save()`, `delete_reminder`, jedan `Alarm` s datumom | izrada, preimenovanje ili brisanje popisa, lokacijski alarmi, više od jednog alarma |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` otvara Safari | ugrađeni preglednik Pythoniste |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | uvoz navodi što koristiti umjesto toga |

## Upozorenja i dijaloški okviri

Ova Pythonista skripta radi u Coveu bez izmjena:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Dodir na Odustani u `input_alert` izbacuje `KeyboardInterrupt` i zaustavlja skriptu. Zatvaranje `list_dialog` vraća `None`.

Isto s Cove SDK-om, gdje Odustani nikada ne zaustavlja skriptu:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` i `edit_list_dialog` prikazuju malu web stranicu u listu. Njezin gumb Gotovo vraća vrijednosti, a zatvaranje lista vraća `None`.

## Fotografije i kamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` i `photos.pick_image()` koriste sistemski birač fotografija, za koji nije potrebno dopuštenje. `get_assets()` i `get_screenshots_album()` prvi put traže pristup medijateci fotografija. Njihove stavke su kopije u `~/Cove SDK/Photos`, pa ih možete čitati, ali ne i uređivati ili brisati u medijateci.

Najnovije fotografije u medijateci često su u formatu HEIC, a Pillow ne može otvoriti HEIC. `Asset.get_image()` tada to i navodi. Slike iz `pick_image()`, `pick_asset()` i `capture_image()` su u formatu JPEG.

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

`Recorder.record()` u Coveu zahtijeva trajanje u sekundama i snimanje traje toliko dugo: `stop()` prije kraja izbacuje `NotImplementedError`. `recorder.wait()` je Coveov dodatak: čeka dok se datoteka ne spremi.

`play_effect()` reproducira zvučnu datoteku, poput `.wav`, `.mp3` ili `.m4a`, koju stavite pored svoje skripte. Ugrađeni zvukovi Pythoniste nisu u Coveu.

## Obavijesti

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Poveznica poput `pythonista3://Scripts/log.py?action=run&args=morning` postaje obavijest koja pokreće `Scripts/log.py` u Coveu kada je dodirnete. Putanja se uzima iz Coveove mape. Svaka druga poveznica otvara se kakva jest.

## Privjesak ključeva, kontakti i podsjetnici

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Modul keychain čuva svoje lozinke pored onih koje vaše skripte spremaju pomoću [data.keychain.set](reference/data.md#data.keychain.set). `contacts` i `reminders` prvi put traže pristup, kao u Pythonisti. U Coveu su ID-ovi kontakata tekst, a ne brojevi.

## Osobni podaci iz terminala

Prvi put kada program u terminalu čita međuspremnik, Privjesak ključeva ili druge osobne podatke, Cove vas jednom pita smiju li programi u terminalu to raditi (pogledajte [Koncepti](concepts.md)).

## Prelazak na Cove SDK

Pythonistini moduli brz su način za prenošenje starih skripti. Za nove skripte, modul `cove` može više: kalendari, widgeti, Aktivnosti uživo, Prečaci, model na uređaju, vrijeme, karte, Zdravlje, NFC i drugo. Započnite s [Početak rada](getting-started.md) ili pronađite bilo koju metodu u [referenci](reference/index.md).

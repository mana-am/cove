# Pāreja no Pythonista

Cove piedāvā moduļus ar tādiem pašiem nosaukumiem un funkcijām kā Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` un `keychain`. Daudzi Pythonista skripti Cove darbojas bez izmaiņām.

Šie moduļi ir veidoti uz Cove SDK (`import cove`) bāzes, tāpēc tie darbojas visur, kur darbojas `import cove`. Ja Pythonista spēj izdarīt ko tādu, ko Cove nespēj, funkcija izsauc `NotImplementedError` un norāda, ko izmantot tā vietā. Tā nekad neizliekas, ka darbojas.

## Kā tos ieslēgt

Palaidiet šo komandu vienreiz Cove terminālī:

```sh
python3 -m cove.pythonista
```

Turpmāk ikviens Python skripts varēs izmantot `import console`, `import dialogs` un pārējos moduļus. Iekopējiet Pythonista skriptu Cove mapē un palaidiet to.

Šī komanda jūsu Python pakotņu mapē pievieno nelielu failu `cove_pythonista.pth`. Virtuālajā vidē palaidiet to pašā vidē. Lai moduļus atkal izslēgtu, palaidiet `python3 -m cove.pythonista --remove`.

Atsevišķam skriptam to pašu paveic divas rindiņas tā sākumā:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Galvenās atšķirības

- **Īsts Python.** Cove Python ir CPython ar pip un termināli. Jūsu skripts var izmantot jebkuru pakotni līdzās Pythonista moduļiem.
- **Nav `ui` un nav Pythonista `scene`.** Pythonista modulis `ui` un tā `scene` API nav pieejami Cove. Dialoglodziņiem izmantojiet `dialogs` un `console`, vai parādiet savu tīmekļa lapu ar [ui.showWebPage](reference/ui.md#ui.showWebPage). Importējot `ui` vai `scene`, tiek izsaukts `ImportError` ar īsu norādi.
- **Atcelšana darbojas tāpat kā Pythonista.** Brīdinājuma poga Atcelt (`console.alert`, `input_alert` ...) izsauc `KeyboardInterrupt`. Atcelts dialoglodziņš (`list_dialog`, `form_dialog`, `date_dialog` ...) atgriež `None`.
- **Attēli ir PIL attēli.** Funkcijas, kas atgriež attēlu, sniedz PIL attēlu tāpat kā Pythonista, kad vien ir pieejams Pillow (Cove Python iekļauj Pillow uzreiz pēc noklusējuma; vidē bez Pillow tās atgriež faila baitus).
- **Viena skaņa vienlaikus.** Cove ir viens atskaņotājs. Jauna skaņa aizstāj pašlaik atskaņoto.
- **Jūsu pašu moduļi ir prioritāri.** Python meklē Pythonista nosaukumus pēdējos, aiz visa pārējā. Ja ar pip instalējat pakotni ar tādu pašu nosaukumu (piemēram, `keyboard` vai `sound`) vai blakus skriptam glabājat tādu failu kā `sound.py`, Python izmantos jūsu failu.

## Katrs modulis

| Pythonista | Darbojas Cove | Nedarbojas |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` ar indeksu virs 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` nedara neko | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` un brīdinājumi no `console` | formas lauku `tint_color` un `icon` (tiek ignorēti) |
| `notification` | `schedule` ar aizkavi, datuma trigeri, atkārtojumiem (ik stundu, katru dienu, katru nedēļu, katru mēnesi), saiti, pogām un vienu attēlu; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | atrašanās vietas trigeri, pogas ar teksta lauku, atšķirīga saite katrai pogai, pielāgotas skaņas (atskaņo noklusējuma skaņu) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | citi albumi, fotoattēlu rediģēšana, slēpšana, pievienošana izlasei vai dzēšana, `get_ui_image`, metadati. `get_assets` un albumi satur 100 jaunākos fotoattēlus |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` un `stop_updates` tiek pieņemti | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` un `stop_updates` tiek pieņemti | katrs nolasījums aizņem aptuveni desmitdaļu sekundes |
| `sound` | `play_effect` ar skaņas failu, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` ar ilgumu | Pythonista iebūvētās skaņas (`'arcade:Coin_1'`), `pitch` un `pan` (tiek ignorēti), ieraksta apturēšana priekšlaicīgi, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; vārdi, organizācija, amats, tālruņi, e-pasti, tīmekļa adreses un dzimšanas dienas | piezīmes, attēli, adrešu maiņa (tās var nolasīt), fonētiskie vārdi, prefiksi un sufiksi, saistītie vārdi, sociālie profili, grupu izveide vai maiņa |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` ar `save()`, `delete_reminder`, viens `Alarm` ar datumu | sarakstu izveide, pārdēvēšana vai dzēšana, atrašanās vietas signāli, vairāk nekā viens signāls |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` atver Safari | Pythonista iebūvētais pārlūks |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | tos importējot, tiek norādīts, ko izmantot tā vietā |

## Brīdinājumi un dialoglodziņi

Šis Pythonista skripts Cove darbojas bez izmaiņām:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Pieskaroties Atcelt funkcijā `input_alert`, tiek izsaukts `KeyboardInterrupt` un skripts apstājas. Aizverot `list_dialog`, tiek atgriezts `None`.

Tas pats ar Cove SDK, kur atcelšana nekad neaptur skriptu:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` un `edit_list_dialog` parāda nelielu tīmekļa lapu uznirstošajā logā. Tā poga Gatavs atgriež vērtības, bet loga aizvēršana atgriež `None`.

## Fotoattēli un kamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` un `photos.pick_image()` izmanto sistēmas fotoattēlu atlasītāju, kam nav nepieciešama atļauja. `get_assets()` un `get_screenshots_album()` pirmajā reizē pieprasa piekļuvi fotoattēlu bibliotēkai. To vienumi ir kopijas mapē `~/Cove SDK/Photos`, tāpēc varat tos lasīt, bet ne rediģēt vai dzēst bibliotēkā.

Jaunākie fotoattēli bibliotēkā bieži ir HEIC formātā, un Pillow nevar atvērt HEIC. Tad `Asset.get_image()` par to paziņo. Attēli no `pick_image()`, `pick_asset()` un `capture_image()` ir JPEG formātā.

## Skaņa un runa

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

`Recorder.record()` Cove vidē prasa norādīt ilgumu sekundēs, un ierakstīšana turpinās tik ilgi: `stop()` izsaukšana pirms beigām izsauc `NotImplementedError`. `recorder.wait()` ir Cove papildinājums: tas gaida, līdz fails tiek saglabāts.

`play_effect()` atskaņo skaņas failu, piemēram, `.wav`, `.mp3` vai `.m4a`, ko novietojat blakus skriptam. Pythonista iebūvētās skaņas nav pieejamas Cove.

## Paziņojumi

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Tāda saite kā `pythonista3://Scripts/log.py?action=run&args=morning` kļūst par paziņojumu, kas, tam pieskaroties, Cove palaiž `Scripts/log.py`. Ceļš tiek ņemts no Cove mapes. Jebkura cita saite tiek atvērta tāda, kāda tā ir.

## Atslēgu piekariņš, kontakti un atgādinājumi

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Modulis `keychain` glabā paroles līdzās tām, kuras jūsu skripti saglabā ar [data.keychain.set](reference/data.md#data.keychain.set). `contacts` un `reminders` pirmajā reizē pieprasa piekļuvi tāpat kā Pythonista. Cove vidē kontaktu ID ir teksts, nevis skaitļi.

## Personas dati no termināļa

Pirmo reizi, kad programma terminālī nolasa starpliktuvi, atslēgu piekariņu vai citus personas datus, Cove vienreiz pajautā, vai termināļa programmas drīkst to darīt (skatiet [Jēdzieni](concepts.md)).

## Pāreja uz Cove SDK

Pythonista moduļi ir ātrs veids, kā pārnest vecos skriptus. Jauniem skriptiem modulis `cove` piedāvā vairāk iespēju: kalendārus, logrīkus, Dzīvās aktivitātes, Saīsnes, ierīcē esošo modeli, laikapstākļus, kartes, Veselību, NFC un daudz ko citu. Sāciet ar [Darba sākšana](getting-started.md) vai atrodiet jebkuru metodi [uzvednē](reference/index.md).

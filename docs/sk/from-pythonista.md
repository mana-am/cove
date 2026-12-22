# Prechod z Pythonista

Cove má moduly s názvami a funkciami ako v Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` a `keychain`. Mnohé skripty z Pythonista bežia v Cove bez akýchkoľvek úprav.

Tieto moduly sú postavené na Cove SDK (`import cove`), takže fungujú všade, kde funguje `import cove`. Keď Pythonista dokáže niečo, čo Cove nie, funkcia vyvolá `NotImplementedError` a povie vám, čo použiť namiesto toho. Nikdy nepredstiera, že funguje.

## Zapnutie modulov

Spustite tento príkaz raz v termináli Cove:

```sh
python3 -m cove.pythonista
```

Odvtedy môže každý skript v Python používať `import console`, `import dialogs` a ostatné moduly. Skopírujte skript z Pythonista do priečinka Cove a spustite ho.

Príkaz pridá malý súbor `cove_pythonista.pth` do priečinka balíkov vášho Python. Vo virtuálnom prostredí ho spustite priamo v danom prostredí. Ak chcete moduly opäť vypnúť, spustite `python3 -m cove.pythonista --remove`.

Pre jeden konkrétny skript urobia to isté dva riadky na jeho začiatku:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Hlavné rozdiely

- **Skutočný Python.** Python v Cove je CPython s pip a terminálom. Váš skript môže popri moduloch z Pythonista používať akýkoľvek balík.
- **Žiadne `ui` ani `scene` z Pythonista.** Modul `ui` z Pythonista a jeho API `scene` v Cove nie sú. Na dialógy použite `dialogs` a `console`, alebo zobrazte vlastnú webovú stránku cez [ui.showWebPage](reference/ui.md#ui.showWebPage). Importovanie `ui` alebo `scene` vyvolá `ImportError` s krátkym tipom.
- **Zrušenie funguje ako v Pythonista.** Tlačidlo Zrušiť v upozornení (`console.alert`, `input_alert` ...) vyvolá `KeyboardInterrupt`. Zrušený dialóg (`list_dialog`, `form_dialog`, `date_dialog` ...) vráti `None`.
- **Obrázky sú obrázky PIL.** Funkcie, ktoré vracajú obrázok, vracajú obrázok PIL ako v Pythonista vždy, keď je k dispozícii Pillow (Cove Python obsahuje Pillow hneď po inštalácii; v prostredí bez Pillow vracajú bajty súboru).
- **Vždy len jeden zvuk.** Cove má jeden prehrávač. Nový zvuk nahradí ten, ktorý práve hrá.
- **Vaše vlastné moduly majú prednosť.** Python hľadá názvy z Pythonista až ako posledné, po všetkom ostatnom. Ak si cez pip nainštalujete balík s rovnakým názvom (napríklad `keyboard` alebo `sound`), alebo máte vedľa skriptu súbor ako `sound.py`, Python použije ten váš.

## Prehľad všetkých modulov

| Pythonista | Funguje v Cove | Nefunguje |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` s indexom väčším ako 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` nerobia nič | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` a upozornenia z `console` | `tint_color` a `icon` polí formulára (ignorované) |
| `notification` | `schedule` s oneskorením, dátumovým spúšťačom, opakovaním (každú hodinu, denne, týždenne, mesačne), odkazom, tlačidlami a jedným obrázkom; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | polohové spúšťače, tlačidlá s textovým poľom, rôzny odkaz pre každé tlačidlo, vlastné zvuky (prehrá sa predvolený zvuk) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | ostatné albumy, úprava, skrývanie, pridávanie medzi obľúbené alebo mazanie fotiek, `get_ui_image`, metadáta. `get_assets` a albumy obsahujú 100 najnovších fotiek |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` a `stop_updates` sú akceptované | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` a `stop_updates` sú akceptované | každé meranie trvá približne desatinu sekundy |
| `sound` | `play_effect` so zvukovým súborom, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` s dĺžkou | vstavané zvuky z Pythonista (`'arcade:Coin_1'`), `pitch` a `pan` (ignorované), predčasné zastavenie nahrávania, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; mená, organizácia, pozícia, telefóny, e-maily, webové adresy a narodeniny | poznámky, obrázky, úprava adries (dajú sa čítať), fonetické mená, tituly pred a za menom, príbuzné mená, sociálne profily, vytváranie alebo úprava skupín |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` s `save()`, `delete_reminder`, jeden `Alarm` s dátumom | vytváranie, premenovanie alebo mazanie zoznamov, polohové pripomienky, viac ako jeden alarm |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` otvorí Safari | vstavaný prehliadač v Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | ich importovanie povie, čo použiť namiesto nich |

## Upozornenia a dialógy

Tento skript z Pythonista beží v Cove bez zmien:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Klepnutie na Zrušiť v `input_alert` vyvolá `KeyboardInterrupt` a zastaví skript. Zatvorenie `list_dialog` vráti `None`.

To isté s Cove SDK, kde zrušenie nikdy nezastaví skript:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` a `edit_list_dialog` zobrazia malú webovú stránku v hárku. Tlačidlo Hotovo vráti hodnoty a zatvorenie hárku vráti `None`.

## Fotky a kamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` a `photos.pick_image()` používajú systémový výber fotiek, ktorý nevyžaduje povolenie. `get_assets()` a `get_screenshots_album()` si pri prvom spustení vyžiadajú prístup ku knižnici fotiek. Ich položky sú kópie v `~/Cove SDK/Photos`, takže ich môžete čítať, ale nemôžete ich v knižnici upravovať ani mazať.

Najnovšie fotky v knižnici sú často vo formáte HEIC a Pillow nevie otvoriť HEIC. `Asset.get_image()` vás na to upozorní. Obrázky z `pick_image()`, `pick_asset()` a `capture_image()` sú vo formáte JPEG.

## Zvuk a reč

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

`Recorder.record()` vyžaduje v Cove dĺžku v sekundách a nahrávanie beží presne tak dlho: zavolanie `stop()` pred koncom vyvolá `NotImplementedError`. `recorder.wait()` je doplnok v Cove: čaká, kým sa súbor uloží.

`play_effect()` prehrá zvukový súbor, napríklad `.wav`, `.mp3` alebo `.m4a`, ktorý uložíte vedľa svojho skriptu. Vstavané zvuky z Pythonista v Cove nie sú.

## Hlásenia

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Odkaz ako `pythonista3://Scripts/log.py?action=run&args=morning` sa zmení na hlásenie, ktoré po klepnutí spustí `Scripts/log.py` v Cove. Cesta sa berie z priečinka Cove. Akýkoľvek iný odkaz sa otvorí tak, ako je.

## Kľúčenka, kontakty a pripomienky

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Modul `keychain` ukladá svoje heslá vedľa tých, ktoré vaše skripty ukladajú pomocou [data.keychain.set](reference/data.md#data.keychain.set). `contacts` a `reminders` si pri prvom použití vyžiadajú prístup, rovnako ako v Pythonista. V Cove sú ID kontaktov textové reťazce, nie čísla.

## Osobné údaje z terminálu

Keď program v termináli prvýkrát číta schránku, kľúčenku alebo iné osobné údaje, Cove sa vás raz opýta, či to programy v termináli smú robiť (pozrite si [Koncepty](concepts.md)).

## Prechod na Cove SDK

Moduly z Pythonista sú rýchly spôsob, ako preniesť staré skripty. Pre nové skripty dokáže modul `cove` oveľa viac: kalendáre, widgety, Aktivity naživo, Skratky, model priamo v zariadení, počasie, mapy, Zdravie, NFC a ďalšie. Začnite s [Úvodom](getting-started.md) alebo si vyhľadajte ľubovoľnú metódu v [referencii](reference/index.md).

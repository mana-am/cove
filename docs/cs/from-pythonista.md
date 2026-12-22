# Přechod z Pythonisty

Cove má moduly se stejnými názvy a funkcemi jako Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` a `keychain`. Řada skriptů z Pythonisty běží v Cove beze změn.

Tyto moduly jsou postavené na Cove SDK (`import cove`), takže fungují všude, kde funguje `import cove`. Když Pythonista umí něco, co Cove ne, funkce vyvolá `NotImplementedError` a napíše, co použít místo ní. Nikdy nepředstírá, že funguje.

## Jak je zapnout

Spusťte jednou v terminálu Cove:

```sh
python3 -m cove.pythonista
```

Od té chvíle může každý skript v Pythonu používat `import console`, `import dialogs` a ostatní moduly. Zkopírujte skript z Pythonisty do složky Cove a spusťte ho.

Příkaz přidá malý soubor `cove_pythonista.pth` do složky s balíčky vašeho Pythonu. Ve virtuálním prostředí ho spusťte uvnitř daného prostředí. Pro opětovné vypnutí modulů spusťte `python3 -m cove.pythonista --remove`.

Pro jeden konkrétní skript udělají totéž dva řádky na jeho začátku:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Hlavní rozdíly

- **Skutečný Python.** Python v Cove je CPython s pipem a terminálem. Váš skript může vedle modulů Pythonisty používat jakýkoli balíček.
- **Žádné `ui` ani `scene` z Pythonisty.** Modul `ui` a API `scene` z Pythonisty v Cove nejsou. Na dialogy použijte `dialogs` a `console`, nebo zobrazte vlastní webovou stránku pomocí [ui.showWebPage](reference/ui.md#ui.showWebPage). Import `ui` nebo `scene` vyvolá `ImportError` s krátkou nápovědou.
- **Zrušení funguje jako v Pythonistě.** Tlačítko Zrušit u upozornění (`console.alert`, `input_alert` ...) vyvolá `KeyboardInterrupt`. Zrušený dialog (`list_dialog`, `form_dialog`, `date_dialog` ...) vrátí `None`.
- **Obrázky jsou PIL obrázky.** Funkce, které vracejí obrázek, vrací PIL obrázek stejně jako v Pythonistě, kdykoli je k dispozici Pillow (Cove Python má Pillow v základu; v prostředí bez Pillow vrací bajty souboru).
- **Jeden zvuk najednou.** Cove má jeden přehrávač. Nový zvuk nahradí ten, který právě hraje.
- **Vaše vlastní moduly mají přednost.** Python hledá názvy z Pythonisty až jako poslední, po všem ostatním. Pokud pomocí pipu nainstalujete balíček se stejným názvem (například `keyboard` nebo `sound`), nebo máte vedle skriptu soubor jako `sound.py`, Python použije ten váš.

## Přehled modulů

| Pythonista | Funguje v Cove | Nefunguje |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` s indexem větším než 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` nedělají nic | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` a upozornění z `console` | `tint_color` a `icon` polí formuláře (ignorují se) |
| `notification` | `schedule` se zpožděním, časovým spouštěčem, opakováním (každou hodinu, denně, týdně, měsíčně), odkazem, tlačítky a jedním obrázkem; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | polohové spouštěče, tlačítka s textovým polem, jiný odkaz pro každé tlačítko, vlastní zvuky (přehraje se výchozí zvuk) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | ostatní alba, úpravy, skrývání, přidávání do oblíbených nebo mazání fotek, `get_ui_image`, metadata. `get_assets` a alba obsahují 100 nejnovějších fotek |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` a `stop_updates` jsou akceptovány | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` a `stop_updates` jsou akceptovány | každé čtení trvá přibližně desetinu sekundy |
| `sound` | `play_effect` se zvukovým souborem, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` s délkou | vestavěné zvuky Pythonisty (`'arcade:Coin_1'`), `pitch` a `pan` (ignorují se), předčasné zastavení nahrávání, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; jména, organizace, pracovní pozice, telefony, e-maily, webové adresy a narozeniny | poznámky, obrázky, úpravy adres (lze je číst), fonetická jména, předpony a přípony, související jména, profily na sociálních sítích, vytváření nebo úpravy skupin |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` s `save()`, `delete_reminder`, jeden `Alarm` s datem | vytváření, přejmenování nebo mazání seznamů, polohové alarmy, více než jeden alarm |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` otevře Safari | vestavěný prohlížeč Pythonisty |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | při importu vypíšou, co použít místo nich |

## Upozornění a dialogy

Tento skript z Pythonisty běží v Cove beze změn:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Klepnutí na Zrušit v `input_alert` vyvolá `KeyboardInterrupt` a skript zastaví. Zavření `list_dialog` vrátí `None`.

Totéž s Cove SDK, kde zrušení skript nikdy nezastaví:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` a `edit_list_dialog` zobrazí malou webovou stránku v listu. Její tlačítko Hotovo vrátí hodnoty a zavření listu vrátí `None`.

## Fotky a fotoaparát

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` a `photos.pick_image()` používají systémový výběr fotek, který nepotřebuje žádné oprávnění. `get_assets()` a `get_screenshots_album()` při prvním použití požádají o přístup ke knihovně fotek. Jejich položky jsou kopie v `~/Cove SDK/Photos`, takže je můžete číst, ale ne upravovat ani mazat v knihovně.

Nejnovější fotky v knihovně bývají ve formátu HEIC a Pillow neumí HEIC otevřít. `Asset.get_image()` na to v takovém případě upozorní. Obrázky z `pick_image()`, `pick_asset()` a `capture_image()` jsou ve formátu JPEG.

## Zvuk a řeč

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

`Recorder.record()` vyžaduje v Cove délku v sekundách a nahrávání běží přesně tak dlouho: `stop()` před koncem vyvolá `NotImplementedError`. `recorder.wait()` je rozšíření v Cove: počká, dokud se soubor neuloží.

`play_effect()` přehraje zvukový soubor, například `.wav`, `.mp3` nebo `.m4a`, který umístíte vedle skriptu. Vestavěné zvuky Pythonisty v Cove nejsou.

## Oznámení

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Odkaz jako `pythonista3://Scripts/log.py?action=run&args=morning` se stane oznámením, které po klepnutí spustí `Scripts/log.py` v Cove. Cesta se bere ze složky Cove. Jakýkoli jiný odkaz se otevře tak, jak je.

## Klíčenka, kontakty a připomínky

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Modul `keychain` ukládá hesla vedle těch, která vaše skripty ukládají pomocí [data.keychain.set](reference/data.md#data.keychain.set). `contacts` a `reminders` si při prvním použití vyžádají přístup, stejně jako v Pythonistě. V Cove jsou ID kontaktů text, nikoli čísla.

## Osobní data z terminálu

Když program v terminálu poprvé čte schránku, Klíčenku nebo jiná osobní data, Cove se vás jednou zeptá, zda to programy v terminálu smějí dělat (viz [Koncepty](concepts.md)).

## Přechod na Cove SDK

Moduly Pythonisty jsou rychlý způsob, jak přenést staré skripty. Pro nové skripty toho modul `cove` umí víc: kalendáře, widgety, Živé aktivity, Zkratky, lokální model na zařízení, počasí, mapy, Zdraví, NFC a další. Začněte v [Začínáme](getting-started.md) nebo vyhledejte libovolnou metodu v [referenci](reference/index.md).

# Przejście z Pythonisty

Cove ma moduły o nazwach i funkcjach takich jak w Pythoniście: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` i `keychain`. Wiele skryptów z Pythonisty działa w Cove bez żadnych zmian.

Moduły te są zbudowane na Cove SDK (`import cove`), więc działają wszędzie tam, gdzie działa `import cove`. Gdy Pythonista potrafi coś, czego Cove nie obsługuje, funkcja zgłasza `NotImplementedError` i informuje, czego użyć w zamian. Nigdy nie udaje, że działa.

## Jak je włączyć

Uruchom to raz w terminalu Cove:

```sh
python3 -m cove.pythonista
```

Od tego momentu każdy skrypt Pythona może używać `import console`, `import dialogs` i pozostałych modułów. Skopiuj skrypt z Pythonisty do folderu Cove i uruchom go.

Polecenie dodaje mały plik `cove_pythonista.pth` do folderu pakietów Pythona. W środowisku wirtualnym uruchom je wewnątrz tego środowiska. Aby ponownie wyłączyć moduły, uruchom `python3 -m cove.pythonista --remove`.

W przypadku pojedynczego skryptu dwie linie na początku robią to samo:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Główne różnice

- **Prawdziwy Python.** Python w Cove to CPython z pip i terminalem. Twój skrypt może korzystać z dowolnego pakietu obok modułów Pythonisty.
- **Brak `ui` i brak `scene` z Pythonisty.** Moduł `ui` z Pythonisty oraz jego API `scene` nie są dostępne w Cove. Do okien dialogowych użyj `dialogs` i `console`, albo wyświetl własną stronę internetową za pomocą [ui.showWebPage](reference/ui.md#ui.showWebPage). Zaimportowanie `ui` lub `scene` zgłasza `ImportError` z krótką wskazówką.
- **Anulowanie działa jak w Pythoniście.** Przycisk Anuluj w alercie (`console.alert`, `input_alert` ...) zgłasza `KeyboardInterrupt`. Anulowane okno dialogowe (`list_dialog`, `form_dialog`, `date_dialog` ...) zwraca `None`.
- **Obrazy to obrazy PIL.** Funkcje zwracające obraz dają obiekt PIL, tak jak w Pythoniście, o ile dostępny jest Pillow (Cove Python zawiera Pillow od razu; w środowisku bez Pillow zwracają bajty pliku).
- **Jeden dźwięk naraz.** Cove ma jeden odtwarzacz. Nowy dźwięk zastępuje ten, który właśnie gra.
- **Twoje własne moduły mają pierwszeństwo.** Python szuka nazw Pythonisty na samym końcu, po wszystkim innym. Jeśli zainstalujesz przez pip pakiet o tej samej nazwie (na przykład `keyboard` lub `sound`) albo trzymasz plik taki jak `sound.py` obok swojego skryptu, Python użyje Twojego.

## Wszystkie moduły

| Pythonista | Działa w Cove | Nie działa |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` z indeksem większym niż 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` nic nie robią | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` oraz alerty z `console` | `tint_color` i `icon` pól formularza (ignorowane) |
| `notification` | `schedule` z opóźnieniem, wyzwalaczem daty, powtórzeniami (co godzinę, codziennie, co tydzień, co miesiąc), linkiem, przyciskami i jednym obrazkiem; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | wyzwalacze lokalizacji, przyciski z polem tekstowym, inny link dla każdego przycisku, własne dźwięki (odtwarzany jest dźwięk domyślny) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | inne albumy, edycja, ukrywanie, dodawanie do ulubionych lub usuwanie zdjęć, `get_ui_image`, metadane. `get_assets` i albumy zawierają 100 najnowszych zdjęć |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` i `stop_updates` są akceptowane | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` i `stop_updates` są akceptowane | każdy odczyt trwa około jednej dziesiątej sekundy |
| `sound` | `play_effect` z plikiem dźwiękowym, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` z określoną długością | wbudowane dźwięki Pythonisty (`'arcade:Coin_1'`), `pitch` i `pan` (ignorowane), wcześniejsze zatrzymanie nagrania, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; imiona i nazwiska, organizacja, stanowisko, telefony, e-maile, adresy WWW i urodziny | notatki, zdjęcia, zmiana adresów (można je odczytać), nazwy fonetyczne, prefiksy i sufiksy, powiązane osoby, profile społecznościowe, tworzenie lub zmiana grup |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` z `save()`, `delete_reminder`, jeden `Alarm` z datą | tworzenie, zmiana nazwy lub usuwanie list, alarmy lokalizacyjne, więcej niż jeden alarm |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` otwiera Safari | wbudowana przeglądarka Pythonisty |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | zaimportowanie ich informuje, czego użyć w zamian |

## Alerty i okna dialogowe

Ten skrypt z Pythonisty działa w Cove bez zmian:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Stuknięcie Anuluj w `input_alert` zgłasza `KeyboardInterrupt` i zatrzymuje skrypt. Zamknięcie `list_dialog` zwraca `None`.

To samo w Cove SDK, gdzie Anuluj nigdy nie zatrzymuje skryptu:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` i `edit_list_dialog` wyświetlają małą stronę internetową w arkuszu. Przycisk Gotowe zwraca wartości, a zamknięcie arkusza zwraca `None`.

## Zdjęcia i aparat

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` i `photos.pick_image()` używają systemowego selektora zdjęć, który nie wymaga uprawnień. `get_assets()` i `get_screenshots_album()` proszą za pierwszym razem o dostęp do biblioteki zdjęć. Ich zasoby są kopiami w `~/Cove SDK/Photos`, więc możesz je odczytywać, ale nie możesz ich edytować ani usuwać w bibliotece.

Najnowsze zdjęcia w bibliotece są często w formacie HEIC, a Pillow nie potrafi otwierać HEIC. `Asset.get_image()` informuje o tym w takim przypadku. Obrazy z `pick_image()`, `pick_asset()` i `capture_image()` są w formacie JPEG.

## Dźwięk i mowa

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

`Recorder.record()` wymaga w Cove podania długości w sekundach i nagrywanie trwa dokładnie tyle czasu: `stop()` przed końcem zgłasza `NotImplementedError`. `recorder.wait()` to dodatek Cove: czeka, aż plik zostanie zapisany.

`play_effect()` odtwarza plik dźwiękowy, taki jak `.wav`, `.mp3` lub `.m4a`, umieszczony obok skryptu. Wbudowane dźwięki Pythonisty nie są dostępne w Cove.

## Powiadomienia

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Link taki jak `pythonista3://Scripts/log.py?action=run&args=morning` staje się powiadomieniem, które po stuknięciu uruchamia `Scripts/log.py` w Cove. Ścieżka jest brana z folderu Cove. Każdy inny link otwiera się tak, jak jest.

## Pęk kluczy, kontakty i przypomnienia

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Moduł keychain przechowuje swoje hasła obok tych, które Twoje skrypty zapisują za pomocą [data.keychain.set](reference/data.md#data.keychain.set). `contacts` i `reminders` proszą za pierwszym razem o dostęp, tak jak w Pythoniście. W Cove identyfikatory kontaktów są tekstem, a nie liczbami.

## Dane osobowe z terminala

Gdy program w terminalu po raz pierwszy odczytuje schowek, pęk kluczy lub inne dane osobowe, Cove pyta Cię jednorazowo, czy programy terminalowe mogą to robić (zobacz [Pojęcia](concepts.md)).

## Przejście na Cove SDK

Moduły Pythonisty to szybki sposób na przeniesienie starych skryptów. W przypadku nowych skryptów moduł `cove` potrafi więcej: kalendarze, widżety, Wydarzenia na żywo, Skróty, model na urządzeniu, pogodę, mapy, Zdrowie, NFC i wiele więcej. Zacznij od [Pierwsze kroki](getting-started.md) lub znajdź dowolną metodę w [dokumentacji API](reference/index.md).

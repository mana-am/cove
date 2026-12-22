# Umstieg von Pythonista

Cove bietet Module mit den Namen und Funktionen von Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` und `keychain`. Viele Pythonista-Skripte laufen in Cove unverändert.

Diese Module basieren auf dem Cove SDK (`import cove`) und funktionieren überall dort, wo `import cove` verfügbar ist. Kann Pythonista etwas, das Cove nicht unterstützt, löst die Funktion `NotImplementedError` aus und nennt die passende Alternative. Sie täuscht niemals vor zu funktionieren.

## Module aktivieren

Führen Sie diesen Befehl einmal im Terminal von Cove aus:

```sh
python3 -m cove.pythonista
```

Ab sofort kann jedes Python-Skript `import console`, `import dialogs` und die übrigen Module nutzen. Kopieren Sie ein Pythonista-Skript einfach in den Ordner von Cove und starten Sie es.

Der Befehl legt eine kleine Datei namens `cove_pythonista.pth` im Paketordner Ihrer Python-Installation an. In einer virtuellen Umgebung führen Sie ihn direkt innerhalb dieser Umgebung aus. Um die Module wieder zu deaktivieren, starten Sie `python3 -m cove.pythonista --remove`.

Für ein einzelnes Skript erreichen zwei Zeilen am Dateianfang dasselbe:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Die wichtigsten Unterschiede

- **Echtes Python.** Das Python in Cove ist CPython mit pip und einem Terminal. Ihr Skript kann neben den Pythonista-Modulen jedes beliebige Paket verwenden.
- **Kein `ui` und kein Pythonista-`scene`.** Das `ui`-Modul von Pythonista und dessen `scene`-API sind in Cove nicht enthalten. Nutzen Sie `dialogs` und `console` für Dialoge oder zeigen Sie eine eigene Webseite mit [ui.showWebPage](reference/ui.md#ui.showWebPage) an. Der Import von `ui` oder `scene` löst einen `ImportError` mit einem kurzen Hinweis aus.
- **Abbrechen funktioniert wie in Pythonista.** Die Taste Abbrechen in einem Hinweis (`console.alert`, `input_alert` ...) löst `KeyboardInterrupt` aus. Ein abgebrochener Dialog (`list_dialog`, `form_dialog`, `date_dialog` ...) gibt `None` zurück.
- **Bilder sind PIL-Bilder.** Funktionen, die ein Bild zurückgeben, liefern wie in Pythonista ein PIL-Bild, sofern Pillow verfügbar ist (Cove Python enthält Pillow standardmäßig; in einer Umgebung ohne Pillow liefern sie die Bytes der Datei).
- **Immer nur ein Ton gleichzeitig.** Cove hat nur einen Player. Ein neuer Ton ersetzt den aktuell laufenden.
- **Eigene Module haben Vorrang.** Python sucht zuletzt nach den Pythonista-Namen, nach allem anderen. Wenn Sie über pip ein Paket mit demselben Namen installieren (z. B. `keyboard` oder `sound`) oder eine Datei wie `sound.py` neben Ihrem Skript ablegen, verwendet Python Ihre Version.

## Alle Module im Überblick

| Pythonista | Funktioniert in Cove | Funktioniert nicht |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` mit einem Index größer 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` tun nichts | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` sowie die Hinweise aus `console` | `tint_color` und `icon` von Formularfeldern (werden ignoriert) |
| `notification` | `schedule` mit Verzögerung, Datumsauslöser, Wiederholungen (stündlich, täglich, wöchentlich, monatlich), Link, Tasten und einem Bild; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | Ortsauslöser, Tasten mit Textfeld, unterschiedliche Links pro Taste, eigene Töne (es ertönt der Standardton) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | andere Alben, Bearbeiten, Ausblenden, Favorisieren oder Löschen von Fotos, `get_ui_image`, Metadaten. `get_assets` und die Alben enthalten die neuesten 100 Fotos |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` und `stop_updates` werden akzeptiert | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` und `stop_updates` werden akzeptiert | jede Messung dauert etwa eine Zehntelsekunde |
| `sound` | `play_effect` mit einer Audiodatei, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` mit Längenangabe | Pythonistas integrierte Töne (`'arcade:Coin_1'`), `pitch` und `pan` (werden ignoriert), vorzeitiges Stoppen einer Aufnahme, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; Namen, Organisation, Beruf, Telefonnummern, E-Mails, Webadressen und Geburtstage | Notizen, Bilder, Ändern von Adressen (sie können gelesen werden), phonetische Namen, Präfixe und Suffixe, zugehörige Namen, soziale Profile, Erstellen oder Ändern von Gruppen |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` mit `save()`, `delete_reminder`, ein `Alarm` mit Datum | Erstellen, Umbenennen oder Löschen von Listen, ortsabhängige Alarme, mehr als ein Alarm |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` öffnet Safari | Pythonistas integrierter Browser |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | der Import nennt die passende Alternative |

## Hinweise und Dialoge

Dieses Pythonista-Skript läuft unverändert in Cove:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Tippen auf Abbrechen in `input_alert` löst `KeyboardInterrupt` aus und beendet das Skript. Das Schließen von `list_dialog` gibt `None` zurück.

Dasselbe mit dem Cove SDK, bei dem Abbrechen das Skript nie beendet:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` und `edit_list_dialog` zeigen eine kleine Webseite in einem Blatt an. Die Taste Fertig gibt die Werte zurück, und das Schließen des Blatts gibt `None` zurück.

## Fotos und Kamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` und `photos.pick_image()` nutzen die System-Fotoauswahl, die keine Berechtigung erfordert. `get_assets()` und `get_screenshots_album()` fragen beim ersten Mal nach dem Zugriff auf die Fotomediathek. Ihre Elemente sind Kopien in `~/Cove SDK/Photos`, sodass Sie sie lesen, aber nicht in der Mediathek bearbeiten oder löschen können.

Die neuesten Fotos in der Mediathek liegen oft im HEIC-Format vor, und Pillow kann HEIC nicht öffnen. `Asset.get_image()` weist in diesem Fall darauf hin. Bilder aus `pick_image()`, `pick_asset()` und `capture_image()` sind JPEG.

## Ton und Sprache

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

`Recorder.record()` benötigt in Cove eine Dauer in Sekunden, und die Aufnahme läuft genau so lange: Ein `stop()` vor Ablauf der Zeit löst `NotImplementedError` aus. `recorder.wait()` ist eine Ergänzung von Cove: Es wartet, bis die Datei gespeichert ist.

`play_effect()` spielt eine Audiodatei ab, etwa eine `.wav`-, `.mp3`- oder `.m4a`-Datei, die neben Ihrem Skript liegt. Pythonistas integrierte Töne sind in Cove nicht enthalten.

## Mitteilungen

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Ein Link wie `pythonista3://Scripts/log.py?action=run&args=morning` wird zu einer Mitteilung, die beim Antippen `Scripts/log.py` in Cove ausführt. Der Pfad bezieht sich auf den Ordner von Cove. Jeder andere Link wird unverändert geöffnet.

## Schlüsselbund, Kontakte und Erinnerungen

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Das Modul keychain speichert seine Passwörter neben denen, die Ihre Skripte mit [data.keychain.set](reference/data.md#data.keychain.set) sichern. `contacts` und `reminders` fragen beim ersten Aufruf nach dem Zugriff, genau wie in Pythonista. In Cove sind Kontakt-IDs Text und keine Zahlen.

## Persönliche Daten aus dem Terminal

Wenn ein Programm im Terminal zum ersten Mal auf die Zwischenablage, den Schlüsselbund oder andere persönliche Daten zugreift, fragt Cove Sie einmalig, ob Terminalprogramme das dürfen (siehe [Konzepte](concepts.md)).

## Weiter zum Cove SDK

Die Module von Pythonista sind ein schneller Weg, um alte Skripte zu übernehmen. Für neue Skripte bietet das `cove`-Modul mehr Möglichkeiten: Kalender, Widgets, Live-Aktivitäten, Kurzbefehle, das lokale Modell auf dem Gerät, Wetter, Karten, Health, NFC und vieles mehr. Starten Sie mit [Erste Schritte](getting-started.md) oder schlagen Sie jede Methode in der [Referenz](reference/index.md) nach.

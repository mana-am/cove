# Passare da Pythonista a Cove

Cove include moduli con gli stessi nomi e funzioni di Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` e `keychain`. Molti script di Pythonista funzionano in Cove senza modifiche.

Questi moduli si basano sul Cove SDK (`import cove`), quindi funzionano ovunque funzioni `import cove`. Quando Pythonista può fare qualcosa che Cove non supporta, la funzione solleva `NotImplementedError` indicando cosa usare al suo posto. Non finge mai di funzionare.

## Come attivarli

Esegui questo comando una volta nel terminale di Cove:

```sh
python3 -m cove.pythonista
```

Da quel momento, ogni script Python potrà eseguire `import console`, `import dialogs` e così via. Copia uno script di Pythonista nella cartella di Cove ed eseguilo.

Il comando aggiunge un piccolo file, `cove_pythonista.pth`, nella cartella dei pacchetti Python. In un ambiente virtuale, eseguilo all'interno dell'ambiente. Per disattivare di nuovo i moduli, esegui `python3 -m cove.pythonista --remove`.

Per un singolo script, due righe all'inizio ottengono lo stesso risultato:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Le differenze principali

- **Vero Python.** Il Python di Cove è CPython con pip e un terminale. Il tuo script può usare qualsiasi pacchetto insieme ai moduli di Pythonista.
- **Niente `ui` e niente `scene` di Pythonista.** Il modulo `ui` di Pythonista e la sua API `scene` non sono presenti in Cove. Usa `dialogs` e `console` per le finestre di dialogo, oppure mostra una tua pagina web con [ui.showWebPage](reference/ui.md#ui.showWebPage). Importare `ui` o `scene` solleva `ImportError` con un breve suggerimento.
- **Annulla funziona come in Pythonista.** Il pulsante Annulla di un avviso (`console.alert`, `input_alert` ...) solleva `KeyboardInterrupt`. Una finestra di dialogo annullata (`list_dialog`, `form_dialog`, `date_dialog` ...) restituisce `None`.
- **Le immagini sono immagini PIL.** Le funzioni che restituiscono un'immagine forniscono un'immagine PIL, come in Pythonista, ogni volta che Pillow è disponibile (Cove Python include Pillow già pronto; in un ambiente senza Pillow restituiscono i byte del file).
- **Un suono alla volta.** Cove ha un solo lettore. Un nuovo suono sostituisce quello in riproduzione.
- **I tuoi moduli hanno la precedenza.** Python cerca i nomi di Pythonista per ultimi, dopo tutto il resto. Se installi con pip un pacchetto con lo stesso nome (ad esempio `keyboard` o `sound`), o tieni un file come `sound.py` accanto al tuo script, Python usa il tuo.

## Tutti i moduli

| Pythonista | Funziona in Cove | Non funziona |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` con un indice maggiore di 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` non fanno nulla | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` e gli avvisi di `console` | `tint_color` e `icon` dei campi del modulo (ignorati) |
| `notification` | `schedule` con un ritardo, un trigger di data, ripetizioni (ogni ora, giorno, settimana, mese), un link, pulsanti e un'immagine; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | trigger di posizione, pulsanti con campo di testo, un link diverso per pulsante, suoni personalizzati (viene riprodotto il suono predefinito) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | altri album, modifica, occultamento, aggiunta ai preferiti o eliminazione di foto, `get_ui_image`, metadati. `get_assets` e gli album contengono le 100 foto più recenti |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` e `stop_updates` sono accettati | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` e `stop_updates` sono accettati | ogni lettura richiede circa un decimo di secondo |
| `sound` | `play_effect` con un file audio, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` con una durata | suoni integrati di Pythonista (`'arcade:Coin_1'`), `pitch` e `pan` (ignorati), interruzione anticipata della registrazione, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; nomi, organizzazione, lavoro, telefoni, e-mail, indirizzi web e compleanni | note, immagini, modifica degli indirizzi (possono essere letti), nomi fonetici, prefissi e suffissi, nomi correlati, profili social, creazione o modifica di gruppi |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` con `save()`, `delete_reminder`, un `Alarm` con una data | creazione, rinomina o eliminazione di elenchi, avvisi basati sulla posizione, più di un avviso |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` apre Safari | browser integrato di Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | l'importazione indica cosa usare al suo posto |

## Avvisi e finestre di dialogo

Questo script di Pythonista funziona in Cove senza modifiche:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Toccare Annulla in `input_alert` solleva `KeyboardInterrupt` e interrompe lo script. Chiudere `list_dialog` restituisce `None`.

Lo stesso con il Cove SDK, dove Annulla non interrompe mai lo script:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` e `edit_list_dialog` mostrano una piccola pagina web in un foglio. Il pulsante Fine restituisce i valori e la chiusura del foglio restituisce `None`.

## Foto e fotocamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` e `photos.pick_image()` usano il selettore di foto di sistema, che non richiede alcuna autorizzazione. `get_assets()` e `get_screenshots_album()` chiedono l'accesso alla libreria foto la prima volta. I loro elementi sono copie in `~/Cove SDK/Photos`, quindi puoi leggerli, ma non modificarli né eliminarli nella libreria.

Le foto più recenti nella libreria sono spesso in formato HEIC e Pillow non può aprire i file HEIC. In tal caso `Asset.get_image()` lo segnala. Le immagini provenienti da `pick_image()`, `pick_asset()` e `capture_image()` sono in formato JPEG.

## Suono e voce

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

In Cove `Recorder.record()` richiede una durata in secondi e la registrazione dura per quel tempo: chiamare `stop()` prima della fine solleva `NotImplementedError`. `recorder.wait()` è un'aggiunta di Cove: attende il salvataggio del file.

`play_effect()` riproduce un file audio, ad esempio `.wav`, `.mp3` o `.m4a`, posizionato accanto al tuo script. I suoni integrati di Pythonista non sono presenti in Cove.

## Notifiche

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Un link come `pythonista3://Scripts/log.py?action=run&args=morning` diventa una notifica che esegue `Scripts/log.py` in Cove quando viene toccata. Il percorso viene preso dalla cartella di Cove. Qualsiasi altro link si apre così com'è.

## Portachiavi, contatti e promemoria

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Il modulo keychain conserva le sue password accanto a quelle salvate dai tuoi script con [data.keychain.set](reference/data.md#data.keychain.set). `contacts` e `reminders` chiedono l'accesso la prima volta, come in Pythonista. In Cove, gli ID dei contatti sono testo, non numeri.

## Dati personali dal terminale

La prima volta che un programma nel terminale legge gli appunti, il Portachiavi o altri dati personali, Cove ti chiede una volta se i programmi da terminale possono farlo (vedi [Concetti](concepts.md)).

## Passare al Cove SDK

I moduli di Pythonista sono un modo rapido per portare i vecchi script su Cove. Per i nuovi script, il modulo `cove` offre molto di più: calendari, widget, Attività in tempo reale, Comandi Rapidi, il modello sul dispositivo, meteo, mappe, Salute, NFC e altro ancora. Inizia con [Primi passi](getting-started.md), oppure cerca qualsiasi metodo nel [riferimento](reference/index.md).

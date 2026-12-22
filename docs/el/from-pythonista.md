# Μετάβαση από το Pythonista

Το Cove διαθέτει μονάδες με τα ονόματα και τις συναρτήσεις του Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` και `keychain`. Πολλά scripts του Pythonista τρέχουν στο Cove χωρίς αλλαγές.

Αυτές οι μονάδες βασίζονται στο Cove SDK (`import cove`), οπότε λειτουργούν όπου λειτουργεί και το `import cove`. Όταν το Pythonista μπορεί να κάνει κάτι που το Cove δεν μπορεί, η συνάρτηση εγείρει `NotImplementedError` και αναφέρει τι να χρησιμοποιήσετε αντ' αυτού. Δεν προσποιείται ποτέ ότι λειτουργεί.

## Ενεργοποίηση

Εκτελέστε αυτή την εντολή μία φορά στο τερματικό του Cove:

```sh
python3 -m cove.pythonista
```

Από εκεί και πέρα, κάθε Python script μπορεί να κάνει `import console`, `import dialogs` και τα υπόλοιπα. Αντιγράψτε ένα Pythonista script στον φάκελο του Cove και τρέξτε το.

Η εντολή προσθέτει ένα μικρό αρχείο, το `cove_pythonista.pth`, στον φάκελο πακέτων της Python σας. Σε ένα εικονικό περιβάλλον, εκτελέστε την μέσα στο περιβάλλον. Για να απενεργοποιήσετε ξανά τις μονάδες, εκτελέστε `python3 -m cove.pythonista --remove`.

Για ένα μεμονωμένο script, δύο γραμμές στην κορυφή κάνουν το ίδιο:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Οι κύριες διαφορές

- **Πραγματική Python.** Η Python του Cove είναι CPython με pip και τερματικό. Το script σας μπορεί να χρησιμοποιήσει οποιοδήποτε πακέτο δίπλα στις μονάδες του Pythonista.
- **Χωρίς `ui` και χωρίς το `scene` του Pythonista.** Η μονάδα `ui` του Pythonista και το `scene` API του δεν υπάρχουν στο Cove. Χρησιμοποιήστε `dialogs` και `console` για παράθυρα διαλόγου ή εμφανίστε τη δική σας ιστοσελίδα με το [ui.showWebPage](reference/ui.md#ui.showWebPage). Η εισαγωγή του `ui` ή του `scene` εγείρει `ImportError` με μια σύντομη υπόδειξη.
- **Η ακύρωση λειτουργεί όπως στο Pythonista.** Το κουμπί Ακύρωση μιας ειδοποίησης (`console.alert`, `input_alert` ...) εγείρει `KeyboardInterrupt`. Ένα ακυρωμένο παράθυρο διαλόγου (`list_dialog`, `form_dialog`, `date_dialog` ...) επιστρέφει `None`.
- **Οι εικόνες είναι εικόνες PIL.** Οι συναρτήσεις που επιστρέφουν μια εικόνα δίνουν μια εικόνα PIL, όπως στο Pythonista, όποτε είναι διαθέσιμο το Pillow (η Cove Python περιλαμβάνει το Pillow εξαρχής· σε περιβάλλον χωρίς Pillow δίνουν τα bytes του αρχείου).
- **Ένας ήχος τη φορά.** Το Cove έχει ένα πρόγραμμα αναπαραγωγής. Ένας νέος ήχος αντικαθιστά αυτόν που παίζει.
- **Οι δικές σας μονάδες προηγούνται.** Η Python αναζητά τα ονόματα του Pythonista τελευταία, μετά από όλα τα άλλα. Αν εγκαταστήσετε ένα πακέτο με pip που έχει το ίδιο όνομα (για παράδειγμα `keyboard` ή `sound`) ή διατηρείτε ένα αρχείο όπως `sound.py` δίπλα στο script σας, η Python χρησιμοποιεί το δικό σας.

## Κάθε μονάδα

| Pythonista | Λειτουργεί στο Cove | Δεν λειτουργεί |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` με δείκτη μεγαλύτερο από 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`· τα `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` δεν κάνουν τίποτα | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, και οι ειδοποιήσεις από το `console` | τα `tint_color` και `icon` των πεδίων φόρμας (αγνοούνται) |
| `notification` | `schedule` με καθυστέρηση, ενεργοποίηση ημερομηνίας, επαναλήψεις (ωριαία, ημερήσια, εβδομαδιαία, μηνιαία), σύνδεσμο, κουμπιά και μία εικόνα· `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | ενεργοποιήσεις τοποθεσίας, κουμπιά με πεδίο κειμένου, διαφορετικός σύνδεσμος ανά κουμπί, προσαρμοσμένοι ήχοι (παίζει ο προεπιλεγμένος ήχος) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`· `Asset.get_image`, `get_image_data` | άλλα άλμπουμ, επεξεργασία, απόκρυψη, προσθήκη στα αγαπημένα ή διαγραφή φωτογραφιών, `get_ui_image`, μεταδεδομένα. Το `get_assets` και τα άλμπουμ κρατούν τις 100 πιο πρόσφατες φωτογραφίες |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`· τα `start_updates` και `stop_updates` γίνονται δεκτά | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`· τα `start_updates` και `stop_updates` γίνονται δεκτά | κάθε ανάγνωση διαρκεί περίπου ένα δέκατο του δευτερολέπτου |
| `sound` | `play_effect` με αρχείο ήχου, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` με διάρκεια | ενσωματωμένοι ήχοι του Pythonista (`'arcade:Coin_1'`), `pitch` και `pan` (αγνοούνται), πρόωρη διακοπή εγγραφής, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`· ονόματα, οργανισμός, εργασία, τηλέφωνα, email, διευθύνσεις ιστού και γενέθλια | σημειώσεις, εικόνες, αλλαγή διευθύνσεων (μπορούν να διαβαστούν), φωνητικά ονόματα, προθέματα και επιθέματα, σχετικά ονόματα, προφίλ κοινωνικών δικτύων, δημιουργία ή αλλαγή ομάδων |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` με `save()`, `delete_reminder`, ένα `Alarm` με ημερομηνία | δημιουργία, μετονομασία ή διαγραφή λιστών, ειδοποιήσεις τοποθεσίας, περισσότερες από μία ειδοποιήσεις |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | το `webbrowser.open(url)` ανοίγει το Safari | το ενσωματωμένο πρόγραμμα περιήγησης του Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | η εισαγωγή τους αναφέρει τι να χρησιμοποιήσετε αντ' αυτού |

## Ειδοποιήσεις και παράθυρα διαλόγου

Αυτό το Pythonista script τρέχει στο Cove χωρίς αλλαγές:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Πατώντας Ακύρωση στο `input_alert` εγείρεται `KeyboardInterrupt` και το script σταματά. Κλείνοντας το `list_dialog` επιστρέφεται `None`.

Το ίδιο με το Cove SDK, όπου η Ακύρωση δεν σταματά ποτέ το script:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

Τα `form_dialog`, `text_dialog` και `edit_list_dialog` εμφανίζουν μια μικρή ιστοσελίδα σε ένα φύλλο. Το κουμπί Τέλος επιστρέφει τις τιμές και το κλείσιμο του φύλλου επιστρέφει `None`.

## Φωτογραφίες και κάμερα

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

Τα `photos.pick_asset()` και `photos.pick_image()` χρησιμοποιούν τον επιλογέα φωτογραφιών του συστήματος, ο οποίος δεν χρειάζεται άδεια. Τα `get_assets()` και `get_screenshots_album()` ζητούν πρόσβαση στη βιβλιοθήκη φωτογραφιών την πρώτη φορά. Τα στοιχεία τους είναι αντίγραφα στο `~/Cove SDK/Photos`, ώστε να μπορείτε να τα διαβάσετε, αλλά όχι να τα επεξεργαστείτε ή να τα διαγράψετε στη βιβλιοθήκη.

Οι νεότερες φωτογραφίες στη βιβλιοθήκη είναι συχνά HEIC και το Pillow δεν μπορεί να ανοίξει HEIC. Το `Asset.get_image()` τότε το αναφέρει. Οι εικόνες από τα `pick_image()`, `pick_asset()` και `capture_image()` είναι JPEG.

## Ήχος και ομιλία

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

Το `Recorder.record()` χρειάζεται διάρκεια σε δευτερόλεπτα στο Cove και η εγγραφή διαρκεί τόσο: η κλήση της `stop()` πριν από το τέλος εγείρει `NotImplementedError`. Η `recorder.wait()` είναι μια προσθήκη του Cove: περιμένει μέχρι να αποθηκευτεί το αρχείο.

Η `play_effect()` αναπαράγει ένα αρχείο ήχου, όπως `.wav`, `.mp3` ή `.m4a`, που βάζετε δίπλα στο script σας. Οι ενσωματωμένοι ήχοι του Pythonista δεν υπάρχουν στο Cove.

## Γνωστοποιήσεις

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Ένας σύνδεσμος όπως `pythonista3://Scripts/log.py?action=run&args=morning` γίνεται μια γνωστοποίηση που τρέχει το `Scripts/log.py` στο Cove όταν πατηθεί. Η διαδρομή λαμβάνεται από τον φάκελο του Cove. Οποιοσδήποτε άλλος σύνδεσμος ανοίγει ως έχει.

## Κλειδοθήκη, επαφές και υπομνήσεις

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Η μονάδα keychain διατηρεί τους κωδικούς πρόσβασής της δίπλα σε αυτούς που αποθηκεύουν τα scripts σας με το [data.keychain.set](reference/data.md#data.keychain.set). Τα `contacts` και `reminders` ζητούν πρόσβαση την πρώτη φορά, όπως στο Pythonista. Στο Cove, τα αναγνωριστικά επαφών είναι κείμενο, όχι αριθμοί.

## Προσωπικά δεδομένα από το τερματικό

Την πρώτη φορά που ένα πρόγραμμα στο τερματικό διαβάζει το πρόχειρο, την Κλειδοθήκη ή άλλα προσωπικά δεδομένα, το Cove σας ρωτά μία φορά αν επιτρέπεται στα προγράμματα τερματικού να το κάνουν (δείτε [Έννοιες](concepts.md)).

## Μετάβαση στο Cove SDK

Οι μονάδες του Pythonista είναι ένας γρήγορος τρόπος για να μεταφέρετε παλιά scripts. Για νέα scripts, η μονάδα `cove` μπορεί να κάνει περισσότερα: ημερολόγια, widgets, Ζωντανές δραστηριότητες, Συντομεύσεις, το μοντέλο στη συσκευή, καιρό, χάρτες, Υγεία, NFC και άλλα. Ξεκινήστε με τα [Πρώτα βήματα](getting-started.md) ή βρείτε οποιαδήποτε μέθοδο στην [αναφορά](reference/index.md).

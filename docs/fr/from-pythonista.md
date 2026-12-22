# Passer de Pythonista à Cove

Cove propose des modules portant les noms et fonctions de ceux de Pythonista : `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` et `keychain`. De nombreux scripts Pythonista s'exécutent dans Cove sans aucune modification.

Ces modules reposent sur le SDK Cove (`import cove`), ils fonctionnent donc partout où `import cove` fonctionne. Lorsque Pythonista fait quelque chose que Cove ne prend pas en charge, la fonction lève `NotImplementedError` et indique quoi utiliser à la place. Elle ne fait jamais semblant de fonctionner.

## Les activer

Exécutez cette commande une fois dans le terminal de Cove :

```sh
python3 -m cove.pythonista
```

À partir de là, chaque script Python peut utiliser `import console`, `import dialogs` et les autres. Copiez un script Pythonista dans le dossier de Cove et exécutez-le.

La commande ajoute un petit fichier, `cove_pythonista.pth`, dans le dossier des paquets de votre Python. Dans un environnement virtuel, exécutez-la à l'intérieur de l'environnement. Pour désactiver les modules, exécutez `python3 -m cove.pythonista --remove`.

Pour un seul script, deux lignes en haut du fichier produisent le même effet :

```python
import cove.pythonista
cove.pythonista.activate()
```

## Les principales différences

- **Un vrai Python.** Le Python de Cove est CPython avec pip et un terminal. Votre script peut utiliser n'importe quel paquet en plus des modules Pythonista.
- **Pas de `ui` ni de `scene` Pythonista.** Le module `ui` de Pythonista et son API `scene` ne sont pas dans Cove. Utilisez `dialogs` et `console` pour les boîtes de dialogue, ou affichez votre propre page web avec [ui.showWebPage](reference/ui.md#ui.showWebPage). Importer `ui` ou `scene` lève `ImportError` avec une courte indication.
- **Annuler fonctionne comme dans Pythonista.** Le bouton Annuler d'une alerte (`console.alert`, `input_alert`...) lève `KeyboardInterrupt`. Une boîte de dialogue annulée (`list_dialog`, `form_dialog`, `date_dialog`...) renvoie `None`.
- **Les images sont des images PIL.** Les fonctions qui renvoient une image retournent une image PIL, comme dans Pythonista, dès que Pillow est disponible (Cove Python inclut Pillow par défaut ; dans un environnement sans Pillow, elles renvoient les octets du fichier).
- **Un seul son à la fois.** Cove dispose d'un seul lecteur. Un nouveau son remplace celui en cours de lecture.
- **Vos propres modules passent en premier.** Python recherche les noms de Pythonista en dernier, après tout le reste. Si vous installez avec pip un paquet portant le même nom (par exemple `keyboard` ou `sound`), ou si vous gardez un fichier tel que `sound.py` à côté de votre script, Python utilise le vôtre.

## Chaque module

| Pythonista | Fonctionne dans Cove | Ne fonctionne pas |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` avec un index supérieur à 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link` ; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` ne font rien | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, ainsi que les alertes de `console` | `tint_color` et `icon` des champs de formulaire (ignorés) |
| `notification` | `schedule` avec un délai, un déclencheur de date, des répétitions (horaire, quotidienne, hebdomadaire, mensuelle), un lien, des boutons et une image ; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | déclencheurs de lieu, boutons avec champ de texte, lien différent par bouton, sons personnalisés (le son par défaut est joué) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image` ; `Asset.get_image`, `get_image_data` | autres albums, modification, masquage, ajout aux favoris ou suppression de photos, `get_ui_image`, métadonnées. `get_assets` et les albums contiennent les 100 photos les plus récentes |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized` ; `start_updates` et `stop_updates` sont acceptés | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field` ; `start_updates` et `stop_updates` sont acceptés | chaque lecture prend environ un dixième de seconde |
| `sound` | `play_effect` avec un fichier audio, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` avec une durée | sons intégrés de Pythonista (`'arcade:Coin_1'`), `pitch` et `pan` (ignorés), arrêt anticipé d'un enregistrement, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members` ; noms, organisation, poste, téléphones, e-mails, adresses web et anniversaires | notes, photos, modification des adresses (elles peuvent être lues), noms phonétiques, préfixes et suffixes, noms associés, profils sociaux, création ou modification de groupes |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` avec `save()`, `delete_reminder`, une `Alarm` avec une date | création, renommage ou suppression de listes, alarmes de lieu, plus d'une alarme |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` ouvre Safari | navigateur intégré de Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | leur importation indique quoi utiliser à la place |

## Alertes et boîtes de dialogue

Ce script Pythonista s'exécute dans Cove sans modification :

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Toucher Annuler dans `input_alert` lève `KeyboardInterrupt` et arrête le script. Fermer `list_dialog` renvoie `None`.

La même chose avec le SDK Cove, où Annuler n'arrête jamais le script :

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` et `edit_list_dialog` affichent une petite page web dans une feuille. Son bouton OK renvoie les valeurs, et fermer la feuille renvoie `None`.

## Photos et appareil photo

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` et `photos.pick_image()` utilisent le sélecteur de photos système, qui ne nécessite aucune autorisation. `get_assets()` et `get_screenshots_album()` demandent l'accès à la photothèque la première fois. Leurs éléments sont des copies dans `~/Cove SDK/Photos`, vous pouvez donc les lire, mais pas les modifier ni les supprimer dans la photothèque.

Les photos les plus récentes de la photothèque sont souvent au format HEIC, et Pillow ne peut pas ouvrir le HEIC. `Asset.get_image()` le signale alors. Les images issues de `pick_image()`, `pick_asset()` et `capture_image()` sont au format JPEG.

## Son et parole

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

`Recorder.record()` nécessite une durée en secondes dans Cove, et l'enregistrement dure exactement ce temps : appeler `stop()` avant la fin lève `NotImplementedError`. `recorder.wait()` est un ajout de Cove : il attend que le fichier soit enregistré.

`play_effect()` lit un fichier audio, tel qu'un `.wav`, `.mp3` ou `.m4a` placé à côté de votre script. Les sons intégrés de Pythonista ne sont pas dans Cove.

## Notifications

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Un lien tel que `pythonista3://Scripts/log.py?action=run&args=morning` devient une notification qui exécute `Scripts/log.py` dans Cove lorsqu'on la touche. Le chemin est pris depuis le dossier de Cove. Tout autre lien s'ouvre tel quel.

## Trousseau, contacts et rappels

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Le module keychain conserve ses mots de passe à côté de ceux que vos scripts enregistrent avec [data.keychain.set](reference/data.md#data.keychain.set). `contacts` et `reminders` demandent l'accès la première fois, comme dans Pythonista. Dans Cove, les identifiants de contacts sont du texte, pas des nombres.

## Données personnelles depuis le terminal

La première fois qu'un programme dans le terminal lit le presse-papiers, le trousseau ou d'autres données personnelles, Cove vous demande une fois si les programmes du terminal peuvent le faire (voir [Concepts](concepts.md)).

## Passer au SDK Cove

Les modules de Pythonista sont un moyen rapide de reprendre d'anciens scripts. Pour de nouveaux scripts, le module `cove` offre davantage : calendriers, widgets, Activités en direct, Raccourcis, le modèle sur l'appareil, météo, cartes, Santé, NFC et plus encore. Commencez par [Premiers pas](getting-started.md), ou trouvez n'importe quelle méthode dans la [référence](reference/index.md).

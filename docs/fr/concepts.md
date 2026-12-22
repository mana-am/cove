# Concepts

Cette page explique le fonctionnement du SDK Cove : le trajet d’un appel, ce qui peut mal tourner, les autorisations nécessaires, ce qui fonctionne en arrière-plan et l’emplacement des fichiers. Lisez-la une fois ; les guides et la référence s’appuient dessus.

## Comment fonctionne un appel

Chaque méthode possède un nom complet, tel que `pim.calendar.getEvents`. Cove tient à jour une table unique de ces méthodes. Python, Node et le terminal accèdent tous à la même table, de sorte que la même méthode se comporte de la même manière partout.

- **Python** (Cove Python : `python3` dans le terminal de Cove, le bouton Exécuter, les notebooks, les actions Raccourcis) : `import cove`. Un appel attend d’être terminé et renvoie le résultat. Les noms utilisent des tirets bas (`cove.pim.calendar.get_events`) et chaque paramètre est nommé (`start_date="2026-12-15"`). Pendant qu’un appel attend, les autres threads Python continuent de s’exécuter.
- **Node** (Cove Node : `node` dans le terminal de Cove et le bouton Exécuter) : `import { pim } from 'cove'` ou `const { pim } = require('cove')`. Un appel renvoie une Promise. Les noms utilisent le camelCase et les paramètres forment un seul objet (`{ startDate: '2026-12-15' }`).
- **Le terminal** : `cove call <method> '<json>'` affiche le résultat au format JSON, prêt pour `jq` ; lorsque le résultat est nul (une annulation, rien trouvé), il n’affiche rien, ce que `[ -z "$answer" ]` permet de vérifier. Cela fonctionne depuis n’importe quel langage et n’importe quel programme Linux. Il se termine avec 0 si l’appel a réussi, 1 s’il a échoué, 2 si le nom de la méthode ou les paramètres sont incorrects, et 130 après Ctrl+C. Deux commandes courtes : `cove notify "Title" "Text"` et `cove methods`.

Les paramètres et les résultats sont au format JSON, une façon simple d’écrire des données sous forme de texte : texte, nombres, vrai et faux, listes et objets. Les dates sont au format texte ISO 8601, tel que `2026-12-15` ou `2026-12-15T09:30` (heure locale sans fuseau horaire).

Les méthodes les plus utilisées ont des noms courts en Python et en Node : `cove.notify`, `cove.speak`, `cove.copy` et `cove.paste`.

Le module `cove` est fourni avec Cove et correspond toujours à l’app. Ne faites pas `pip install` ou `npm install` sur un paquet appelé `cove` ; celui de Cove est de toute façon trouvé en premier. Si votre version de Cove est plus récente qu’une méthode dont vous avez besoin dans le module, appelez-la par son nom : `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` en Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` en Node.

Le module ne fonctionne qu’à l’intérieur de Cove sur iPhone et iPad (`python3`, `python3-linux` et Cove `node`). Sur un ordinateur, ou dans le `node-linux` de Linux, il lève l’erreur `needs-app`. Les autres programmes Linux peuvent utiliser `cove call`.

<a id="errors"></a>

## Erreurs

Un appel qui ne fonctionne pas lève `cove.CoveError` en Python et `CoveError` en Node. Dans le terminal, `cove call` affiche `cove: <code>: <message>`. L’erreur comporte un `code`, un message et `retryable`, qui indique si réessayer plus tard peut fonctionner.

| Code | Ce qui s’est passé | Réessayable |
| --- | --- | --- |
| `permission-denied` | L’utilisateur ne l’a pas autorisé (une autorisation système ou l’accès au terminal). | non |
| `needs-foreground` | L’appel nécessite que Cove soit ouvert à l’écran, et il ne l’est pas (bouton de widget, exécution de Raccourcis en arrière-plan). | oui |
| `capability-unavailable` | Cet appareil ou ce système ne peut pas le faire : pas d’appareil photo, iOS plus ancien, Apple Intelligence désactivé, pas de réseau. | non |
| `invalid-input` | Un paramètre est manquant, a un mauvais type ou une valeur qu’il ne peut pas prendre. | non |
| `busy` | Quelque chose d’autre l’utilise en ce moment. | oui |
| `timeout` | Cela a pris plus de temps que la méthode ne le permet. Cove l’a arrêté. | oui |
| `cancelled` | Le programme l’a arrêté : Ctrl+C, ou le programme s’est terminé avant. | non |
| `unknown-method` | Aucune méthode de ce nom dans ce Cove. Mettez à jour Cove ou vérifiez le nom. | non |
| `native-error` | iOS a signalé une erreur. Le message indique de quoi il s’agissait. | non |
| `needs-app` | Le module s’exécute en dehors de Cove. | non |

Que faire pour chacun d’eux, en termes simples : [Quand quelque chose ne va pas](troubleshooting.md).

Un utilisateur qui annule n’est pas une erreur. Lorsqu’une personne touche Annuler dans une boîte de dialogue, ferme un sélecteur ou une feuille de partage, l’appel renvoie `None` en Python et `null` en Node. Vérifiez toujours ce cas.

```python
import cove

try:
    photo = cove.media.photo_picker.pick_single()
    if photo is None:
        print("No photo chosen.")
except cove.CoveError as error:
    if error.code == "needs-foreground":
        print("Open Cove and run this again.")
    else:
        raise
```

## Annuler avec Ctrl+C

Appuyez sur Ctrl+C dans le terminal pendant qu’un appel attend, et l’appel est également annulé : une boîte de dialogue ouverte se ferme, la synthèse vocale s’arrête, une page web cesse de se charger. En Python, vous obtenez l’habituel `KeyboardInterrupt`. `cove call` se termine avec 130. Lorsqu’un programme Node se termine, ses appels inachevés sont annulés.

Chaque méthode a également une limite de temps. Lorsqu’elle expire, Cove annule l’appel et il échoue avec `timeout`. Les boîtes de dialogue et les sélecteurs attendent jusqu’à dix minutes ; la plupart des autres appels, 30 secondes. La référence indique la limite de chaque méthode.

## Autorisations

Les méthodes qui lisent des données personnelles ou utilisent le matériel ont besoin de l’autorisation système la première fois : Calendriers, Rappels, Contacts, Localisation, Photos, Appareil photo, Micro, Reconnaissance vocale, Notifications, Mouvements et forme, Bluetooth, Santé et Alarmes. La référence indique de quelle autorisation chaque méthode a besoin.

- Le premier appel affiche l’invite système. Effectuez ce premier appel avec Cove ouvert à l’écran, par exemple en exécutant le script une fois depuis l’éditeur.
- Si l’utilisateur refuse, les appels échouent avec `permission-denied`. L’utilisateur peut modifier cela dans Réglages › Apps › Cove.
- Certains domaines disposent d’une méthode qui ne fait que demander, comme `pim.calendar.requestAccess`. Vous n’en avez pas besoin : tout appel demande l’autorisation si nécessaire.

Les scripts dans Cove sont les vôtres, donc Cove ne redemande pas pour chaque script. iOS décide une fois pour tout Cove.

### L’approbation unique du terminal

N’importe quel programme Linux peut s’exécuter dans le terminal de Cove, y compris les paquets que vous avez installés. Ainsi, la première fois qu’un programme du terminal (`cove call` ou un programme qui l’exécute) lit un type de données personnelles, comme votre calendrier ou votre position, Cove vous demande : « Autoriser les programmes du terminal à utiliser le calendrier ? ». Votre réponse est conservée pour ce type de données.

- Les programmes en Cove Python et Cove Node (`python3`, `node`, le bouton Exécuter) n’en ont pas besoin ; seuls les autres programmes du terminal sont concernés.
- Consultez vos réponses avec `cove call app.terminalAccess.list`. Oubliez-les avec `cove call app.terminalAccess.reset` pour que la question vous soit posée à nouveau.
- Si vous avez refusé, l’appel échoue avec `permission-denied`. La question nécessite que Cove soit à l’écran ; sans cela, l’appel échoue avec `needs-foreground`.

<a id="foreground-and-background"></a>

## Premier plan et arrière-plan

Certaines méthodes affichent quelque chose à l’écran : boîtes de dialogue, listes, sélecteurs, feuille de partage, appareil photo, aperçus de fichiers. D’autres ont besoin que Cove soit à l’écran pour d’autres raisons, comme la position actuelle. Elles ne fonctionnent que lorsque Cove est ouvert à l’écran.

Les scripts peuvent aussi s’exécuter sans fenêtre : depuis une action Raccourcis qui n’ouvre pas Cove, depuis un bouton sur un widget de l’écran d’accueil, ou depuis le script d’actualisation d’un widget. Dans ces cas, ces méthodes échouent avec `needs-foreground`. Tout le reste fonctionne : notifications, calendrier (une fois autorisé), écritures dans le presse-papiers, Trousseau, fichiers, pages web hors écran, widgets.

Vérifiez avant d’appeler. `app.capabilities.get` renvoie, pour chaque méthode, si elle peut être utilisée ici et maintenant, et pourquoi pas le cas échéant :

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

La raison est `device` (cet appareil n’en dispose pas), `os` (il faut une version plus récente d’iOS), `needs-foreground` (Cove n’est pas à l’écran) ou `entry` (ce mode d’exécution ne peut pas l’utiliser). Depuis le terminal, `cove methods` affiche la même liste.

<a id="files-and-paths"></a>

## Fichiers et chemins

Les fichiers que le SDK crée pour vous vont dans `~/Cove SDK/<kind>` : le dossier Cove SDK dans le dossier personnel du terminal (`~`), dont Linux dispose toujours, quel que soit le dossier ouvert dans l’éditeur. Il se trouve à l’intérieur de l’app, donc l’app Fichiers ne l’affiche pas : pour conserver un fichier, déplacez-le dans le dossier de Cove ou un projet, ou laissez l’utilisateur l’enregistrer avec `data.fileExport.save`. Par exemple :

- `Photos` : les photos que vous avez choisies, ou les plus récentes de votre photothèque.
- `Camera` : les photos et vidéos que vous avez prises.
- `Scans` : les pages de documents numérisées.
- `Imports` : les fichiers que vous avez choisis avec le sélecteur de fichiers système.
- `Clipboard` : les images provenant du presse-papiers.
- `Recordings` : l’audio que vous avez enregistré.

Les captures d’écran de pages web (`web.screenshot`) ont également un dossier à cet endroit. Les méthodes renvoient le chemin complet de chaque fichier. Le même chemin fonctionne dans Cove Python, Cove Node et le terminal, quel que soit le dossier ouvert. Déplacez ou supprimez ces fichiers lorsque vous n’en avez plus besoin.

Lorsque vous donnez un chemin de fichier à une méthode :

- Les chemins complets sont les plus sûrs : `os.path.abspath("notes.txt")` en Python, `path.resolve('notes.txt')` en Node.
- Les paramètres dont le type est `path` dans la référence interprètent un chemin relatif par rapport au dossier actuel du programme (le dossier actuel du terminal pour `cove call`).
- Les autres paramètres de fichier lisent un chemin relatif par rapport au dossier de Cove (Documents), tel que `Scripts/water.py`. Les scripts nommés par un bouton de widget, une notification ou un lien `cove://run` fonctionnent de la même manière.
- Depuis le terminal, le fichier doit se trouver dans un dossier ouvert par Cove (comme le propre dossier de Cove ou un projet que vous avez ouvert), et pas uniquement dans Linux (comme `/tmp`). Le dossier personnel `~` fonctionne aussi, et c’est là que se trouvent les fichiers ci-dessus.

## D’où vient une exécution

Vos scripts peuvent démarrer depuis l’extérieur de l’éditeur : un lien, le bouton d’un widget de l’écran d’accueil, une notification touchée ou Raccourcis. Le script découvre comment il a démarré dans `cove.context` (Python) ou `context` (Node). Cette information est lue depuis la variable d’environnement `COVE_CONTEXT`, afin que les programmes dans d’autres langages puissent aussi la lire. Lorsque vous exécutez un script manuellement, elle est vide.

| `source` | Démarré par | Autres champs |
| --- | --- | --- |
| `link` | un lien `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | un lien `cove://x-callback-url/run?script=...` depuis une autre app | `url`, `input` |
| `notification` | un toucher sur une notification envoyée avec `run` | `notification`: `{ id, action }` |
| `widget` | le bouton d’un widget ou son script d’actualisation | `widget`, `action` (`button` ou `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Liens :

- `cove://run?script=Scripts/report.py&arg=today` exécute le script dans un nouveau terminal, afin que vous voyiez sa sortie. Répétez `arg` pour ajouter des arguments ; ils arrivent dans `sys.argv[1:]` ou `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` l’exécute sans fenêtre et ouvre `x-success` avec `result=<output>` (`x-error` avec `errorMessage=` en cas d’échec). Les apps compatibles avec x-callback-url peuvent l’utiliser.
- La première fois qu’un lien nomme un script, Cove demande s’il faut l’exécuter. « Toujours autoriser » mémorise ce script.

Depuis Raccourcis, les actions de Cove Exécuter une commande shell, Exécuter du code Python et Exécuter un script Python démarrent votre script sans ouvrir Cove. Le script lit l’entrée du raccourci avec `shortcuts.getInput` et définit le résultat de l’action avec `shortcuts.setOutput`. Consultez le [guide Raccourcis](guides/shortcuts.md).

## Vérifier ce qui fonctionne

- `cove methods` dans le terminal liste chaque méthode et indique si elle peut être utilisée maintenant.
- `app.capabilities.get` donne la même chose dans un script, avec la version du SDK et la version du système.
- Chaque entrée de la référence indique où la méthode fonctionne, quelle autorisation elle nécessite, sa limite de temps et la version de Cove qui l’a ajoutée.

Pour les personnes qui travaillent sur Cove même : le SDK dispose d’un autotest dans `sdk/tests` du code source de Cove. Il exécute toutes les méthodes qu’il peut en Python, Node et dans le terminal, sur un simulateur, et liste les vérifications que seule une personne peut effectuer.

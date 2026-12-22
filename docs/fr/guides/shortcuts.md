# Lancer des scripts depuis Raccourcis et des liens

Les actions de Cove dans Raccourcis exécutent vos scripts Python, Node ou shell sans ouvrir Cove. `shortcuts.getInput` transmet du texte au script et `shortcuts.setOutput` renvoie son résultat. `shortcuts.run` permet d’appeler un raccourci depuis un script, et les liens `cove://run` lancent un script depuis n’importe où.

## Les actions de Cove dans Raccourcis

| Action | Fonction |
| --- | --- |
| **Exécuter du code Python** | Exécute dans Cove Python le code que vous saisissez, sans ouvrir Cove. Les arguments sont transmis dans `sys.argv[1:]`. Renvoie ce que le code a affiché. |
| **Exécuter un script Python** | Exécute un fichier `.py` du dossier de Cove, comme `Scripts/report.py`, sans ouvrir Cove. Les arguments sont transmis dans `sys.argv[1:]`. |
| **Exécuter une commande shell** | Exécute une commande dans l’environnement Linux de Cove, depuis le dossier de Cove, sans ouvrir l’app. Les données fournies sont transmises sur l’entrée standard. Cette action prend en charge Node (`node Scripts/tool.mjs`), Bash et d’autres langages. |
| **Exécuter une commande dans Cove** | Ouvre Cove et lance la commande dans un nouveau terminal, où vous pouvez voir le résultat. |

Toutes ces actions fonctionnent avec les automatisations personnelles et Siri. Pour les trois premières, vous pouvez activer Arrêter en cas d’échec afin d’interrompre le raccourci si le script se termine sur une erreur.

## Entrée et sortie

`shortcuts.getInput()` renvoie le texte fourni par le raccourci pour cette exécution, à savoir le champ Entrée de l’action **Exécuter une commande shell**. La méthode renvoie `None` (en Node, `null`) si le lancement ne vient pas de Raccourcis. Pour les actions Python, passez le texte dans Arguments et lisez `sys.argv`.

`shortcuts.setOutput` définit ce que l’action renvoie et remplace la sortie affichée par le script. Le texte est renvoyé tel quel. Les listes et les objets sont renvoyés sous forme de texte JSON. La méthode renvoie faux si Raccourcis n’a pas lancé le script.

Voici un script Python pour l’action **Exécuter une commande shell**, avec la commande `python3 Scripts/words.py` et du texte dans le champ Entrée.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Le raccourci reçoit `{"words": 12, "characters": 64}`. Pour lire les valeurs, utilisez Obtenir le dictionnaire à partir de l’entrée.

Voici le même exemple en Node, avec la commande `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Voici la version Bash, avec la commande du terminal.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Ce qui fonctionne sans fenêtre

Les actions ci-dessus, les boutons de widgets et les liens x-callback-url exécutent votre script sans ouvrir Cove.

- Les méthodes qui fonctionnent sans fenêtre couvrent les notifications, le calendrier, les rappels, les contacts, les fichiers, le trousseau, iCloud, `web.evaluate`, le modèle local et les widgets.
- Les méthodes qui affichent une interface ou nécessitent que Cove soit à l’écran échouent avec `needs-foreground`. Cela concerne `ui.*`, les sélecteurs, l’appareil photo, la feuille de partage, la lecture du presse-papiers, la position actuelle, le retour haptique et `shortcuts.run`.
- Cove doit être ouvert pour demander une autorisation. Lancez le script une fois dans Cove et répondez aux demandes avant de l’automatiser.
- Le système alloue moins de mémoire aux apps en arrière-plan et peut interrompre des scripts gourmands, par exemple s’ils traitent de grands tableaux NumPy ou Pandas. Pour ces scripts, utilisez **Exécuter une commande dans Cove**.

Pour vérifier la disponibilité d’une méthode, `cove.app.capabilities.get()["methods"]["ui.alert"]` indique `{"available": false, "reason": "needs-foreground"}` quand aucune fenêtre n’est ouverte.

## Exécuter un raccourci depuis un script

`shortcuts.run` ouvre l’app Raccourcis, exécute l’un de vos raccourcis à partir de son nom exact, revient à Cove et renvoie le résultat du raccourci sous forme de texte. Cove doit être ouvert à l’écran.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

La méthode renvoie `None` (`null`) si le raccourci n’a renvoyé aucun résultat ou si vous l’avez interrompu. Si Raccourcis ne revient pas à Cove, l’appel échoue avec `timeout` après le délai fixé par `timeout` (300 secondes par défaut). `shortcuts.open(name="Log Water")` affiche simplement le raccourci.

## Lancer un script avec un lien

Toute app, page web ou raccourci (via Ouvrir les URL) peut lancer un script du dossier de Cove.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` est un chemin relatif au dossier de Cove ou un chemin absolu. Les scripts Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby et shell sont pris en charge.
- Chaque `arg` devient un argument (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` transmet du texte au script, qui le retrouve dans `cove.context["input"]`.
- Cove s’ouvre et lance le script dans un nouveau terminal. La première fois, Cove vous propose Exécuter, Toujours autoriser ou Annuler. Toute page web peut ouvrir ce type de lien. Autorisez uniquement les scripts de confiance à se lancer de cette façon.

Pour lancer un script sans ouvrir de terminal et récupérer son résultat, utilisez la forme x-callback-url.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Si le script se termine avec le code 0, Cove ouvre `x-success` avec `result=<what it printed>`. Sinon, Cove ouvre `x-error` avec `errorMessage` et `errorCode`.

## Connaître l’origine d’une exécution

`cove.context` (Python) et `context` (Node) indiquent au script comment il a été lancé. Ils valent `{}` si vous lancez le script vous-même ou s’il est lancé par une action de Raccourcis. Dans ce dernier cas, utilisez `shortcuts.getInput()`.

| `source` | Déclencheur | Autres données du contexte |
| --- | --- | --- |
| `link` | un lien `cove://run` | `url`, `input` |
| `x-callback-url` | un lien `cove://x-callback-url/run` | `url`, `input` |
| `notification` | un toucher sur une notification envoyée avec `run` | `notification` contient `{id, action}` (`open` ou l’identifiant du bouton) |
| `widget` | un bouton ou un script d’actualisation de widget | `widget` (son identifiant), `action` (`button` ou `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

Le contexte est disponible au format JSON dans la variable d’environnement `COVE_CONTEXT`, que les scripts shell et les autres langages peuvent aussi lire.

## En cas de problème

- Si l’action ne renvoie rien, le script n’a rien affiché et n’a pas appelé `setOutput`. Consultez les exécutions récentes dans Cove ou dans le widget correspondant pour voir ce qui s’est passé.
- `needs-foreground` indique que le script a utilisé une méthode qui exige que Cove soit à l’écran. Consultez la liste ci-dessus.
- `permission-denied` indique qu’une autorisation a été refusée. Activez-la dans Réglages › Apps › Cove.
- Si un lien reste sans effet, le chemin `script` n’existe pas dans le dossier de Cove ou vous avez touché Annuler.

## Pour aller plus loin

- Dans le dossier `cove-sdk` des exemples de Cove, `shortcuts_io.sh` illustre l’entrée et la sortie de l’action Exécuter une commande shell. `run_from_link.py` se lance depuis un lien `cove://run` ou un élément Spotlight et montre le contenu de `cove.context`.
- [Votre programme du jour dans une notification](morning-agenda.md) se lance chaque matin grâce à une automatisation.
- [Enregistrer une page web au format Markdown](save-web-page.md) se lance depuis le menu de partage de Safari via un raccourci.
- La page [Concepts](../concepts.md) détaille les autorisations, l’exécution en arrière-plan et les erreurs.

# Résumer le contenu du presse-papiers avec le modèle local

`ai.local.generate` répond à une instruction grâce au modèle intégré à l’appareil d’Apple. Un script peut ainsi lire le texte que vous avez copié, le résumer et placer le résumé dans le presse-papiers, directement sur l’appareil et hors ligne.

## Ce que vous allez créer

Copiez un article ou un long message, puis lancez le script. Une alerte affiche un résumé en trois phrases. Touchez Copier pour remplacer le contenu du presse-papiers par le résumé.

## Ce qu’il vous faut

- iOS ou iPadOS 26 ou version ultérieure, sur un appareil compatible avec Apple Intelligence. Activez Apple Intelligence dans Réglages.
- Cove ouvert à l’écran pour lire le presse-papiers et afficher une alerte.
- Le script fonctionne hors ligne et sans clé d’API. Toutes les données restent sur l’appareil.

Le modèle est compact. Il sait résumer, reformuler et extraire des informations d’un texte. Ses connaissances générales sont limitées.

## Vérifier la disponibilité du modèle

```python
import cove

print(cove.ai.local.get_status())
```

`available` vaut vrai si le modèle est utilisable. Sinon, `reason` indique la cause, `os` (version du système antérieure à 26) ou `device`. `detail` donne des précisions, par exemple `appleIntelligenceNotEnabled` ou `modelNotReady` (téléchargement en cours). `message` contient une phrase que vous pouvez afficher.

<a id="in-python"></a>

## Le script en Python

Enregistrez-le sous `Scripts/summarize.py`.

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()` et `cove.copy()` sont des raccourcis pour `cove.data.clipboard.read()` et `cove.data.clipboard.write()`.
- `ui.alert` renvoie l’indice du bouton touché. Copier correspond à 0. Si vous fermez l’alerte sans faire de choix, la méthode renvoie `None`.
- Le script limite le texte à 12 000 caractères. Le modèle ne peut lire qu’une quantité limitée de texte à la fois. Les textes très longs font échouer l’appel.

<a id="in-node"></a>

## Le script en Node

Enregistrez-le sous `Scripts/summarize.mjs`.

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## Exécuter le script

Copiez du texte, passez dans Cove, puis touchez Exécuter ou saisissez cette commande dans le terminal.

```sh
python3 Scripts/summarize.py
```

Le système peut vous demander si Cove peut coller du contenu provenant d’une autre app. Touchez Autoriser le collage.

## Obtenir des réponses structurées

`ai.local.generate_object` (en Node, `ai.local.generateObject`) renvoie des données conformes à un schéma JSON. Vous pouvez par exemple l’utiliser pour extraire les tâches mentionnées dans un message.

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

La réponse respecte toujours cette structure. Le champ `description` de chaque propriété guide le modèle.

## En cas de problème

- `capability-unavailable` indique que le modèle est indisponible. `ai.local.getStatus()` en donne la raison.
- `needs-foreground` indique que Cove doit être à l’écran pour lire le presse-papiers et afficher une alerte. Pour lancer le script depuis un bouton de widget ou un raccourci en arrière-plan, transmettez le texte en entrée du raccourci et envoyez le résumé par notification.
- `invalid-input` indique que la demande et la réponse sont trop longues pour le modèle, ou que la langue du texte est incompatible. `status["languages"]` répertorie les langues prises en charge.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Pour aller plus loin

- Retrouvez des scripts prêts à l’emploi dans le dossier `cove-sdk` des exemples de Cove. `web_summary.mjs` résume une page web ou indique pourquoi le modèle est indisponible. `clipboard.mjs` nettoie le texte copié.
- Traduisez le résumé hors ligne avec [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Faites-le lire à voix haute avec `cove.speak(text=summary)`.
- Pour résumer des pages web, consultez [Enregistrer une page web au format Markdown](save-web-page.md).

# Premiers pas

Votre premier script avec le SDK Cove ne prend que quelques minutes : il envoie une notification et dit bonjour à voix haute. Vous n'avez besoin que de Cove : le module `cove` (la partie de Cove avec laquelle vos scripts communiquent) est intégré, il n'y a donc rien à installer.

## Python

Créez un fichier appelé `hello.py` dans n'importe quel dossier ouvert dans Cove :

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Appuyez sur ▶ (Exécuter) en haut à droite de l'éditeur, ou tapez `python3 hello.py` dans le terminal de Cove. La première fois, iOS demande si Cove peut envoyer des notifications : touchez Autoriser. La notification apparaît alors, et votre appareil dit « Hello from Cove ».

En Python, chaque appel attend la fin de son exécution et renvoie le résultat. Les noms utilisent des tirets bas, et chaque paramètre (une valeur que vous passez à l'appel) est nommé : `title="..."`.

### Cove Python et Python Linux

Cove inclut deux environnements Python, et le module `cove` fonctionne dans les deux :

- **Cove Python (`python3`, `pip`, le bouton ▶ Exécuter, les notebooks et Raccourcis)** : Python 3.14 exécuté nativement dans l'app. Il démarre en quelques millisecondes, fonctionne hors ligne avec NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` et `apple_fm_sdk` déjà intégrés, et vous permet d'installer des paquets en pur Python avec `pip install`.
- **Python Linux (`python3-linux`, `pip-linux` ou `COVE_PYTHON_DISABLE=1`)** : le Python Linux complet dans l'environnement terminal de Cove. Utilisez-le lorsqu'un paquet nécessite une compilation C/Rust native ou des bibliothèques système Linux, ou lorsque vous travaillez avec des fichiers situés en dehors des dossiers de Cove.

## JavaScript et TypeScript

Créez un fichier appelé `hello.mjs` :

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Appuyez sur ▶ (Exécuter), ou tapez `node hello.mjs` dans le terminal. Dans Node, chaque appel renvoie une Promise : la manière qu'a JavaScript de dire « la réponse arrive un peu plus tard ». Écrivez `await` devant l'appel pour l'attendre. Les paramètres forment un seul objet, `{ title: '...' }`. L'extension `.mjs` vous permet d'utiliser `await` au niveau supérieur du fichier. Dans un fichier `.js`, utilisez `const { notify } = require('cove')` à l'intérieur d'une fonction `async`. Vous préférez TypeScript ? Nommez le fichier `hello.ts` : Cove l'exécute tel quel, et l'éditeur connaît les types de chaque méthode.

## Le terminal

N'importe quel programme dans le terminal de Cove peut utiliser le SDK avec `cove call`, il fonctionne donc aussi depuis Bash, PHP, Ruby et les programmes Linux :

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` prend le nom complet de la méthode et ses paramètres au format JSON (des données écrites sous forme de texte, comme `{"text":"Hi"}`), et affiche le résultat en JSON. Lorsqu'il n'y a pas de résultat (`null`, par exemple après avoir touché Annuler), il n'affiche rien. `cove methods` liste chaque méthode et indique si elle peut être utilisée immédiatement.

## Poser une question

Les boîtes de dialogue fonctionnent de la même manière. Ce script demande votre nom et vous salue :

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

Lorsque vous touchez Annuler, l'appel renvoie `None` en Python et `null` dans Node. Ce n'est pas une erreur.

## Quand quelque chose se passe mal

Un appel qui ne fonctionne pas lève une erreur avec un code qui explique pourquoi :

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

Les codes les plus courants : `permission-denied` (vous avez refusé une autorisation ; modifiez-la dans Réglages › Apps › Cove) et `needs-foreground` (la méthode affiche quelque chose à l'écran, Cove doit donc être ouvert). Chaque code, expliqué simplement avec la marche à suivre : [Quand quelque chose se passe mal](troubleshooting.md).

## Exemples prêts à l'emploi

Cove est livré avec de courts scripts d'exemple pour chaque partie du SDK. Choisissez **Fichier › Ouvrir les exemples** dans Cove (ou touchez et maintenez l'icône de Cove et choisissez **Exemples et cours**), ouvrez le dossier `cove-sdk`, ouvrez un fichier et appuyez sur ▶. [Exemples](examples.md) les liste tous, avec ce que chacun fait et l'autorisation qu'il peut demander.

- `hello_device.py` : les scripts ci-dessus dans un seul fichier : informations sur l'appareil, une vibration tactile, une phrase à voix haute.
- `dialogs.py` : champs de texte, listes, dates, alertes et bannières.
- `notifications.py` : une notification avec des boutons qui relance le script lorsque vous la touchez.
- `device_status.sh` : la même chose depuis bash, avec `cove call` et `jq`.

Chaque exemple gère les fonctionnalités dont l'appareil ne dispose pas (un simulateur n'a pas d'appareil photo) avec un court message, vous pouvez donc tous les exécuter.

## Étapes suivantes

- Créer un widget d'écran d'accueil : [Widget d'eau](guides/water-widget.md).
- Récupérer les événements du jour chaque matin : [Agenda du matin](guides/morning-agenda.md).
- Exécuter un script depuis Raccourcis ou Siri : [Raccourcis](guides/shortcuts.md).
- Dialoguer avec le modèle embarqué d'Apple grâce au paquet Python officiel d'Apple, avec le même code que sur Mac : [Le paquet Python d'Apple (apple_fm_sdk)](apple-foundation-models.md).
- Laisser un assistant IA écrire des scripts pour vous : exécutez **Cove SDK: Add Instructions for AI to This Project** depuis la palette de commandes, ou consultez [Utiliser avec des assistants IA](ai-assistants.md).
- Ouvrir cette documentation depuis Cove : exécutez **Cove SDK: Open Documentation** depuis la palette de commandes ou le menu Aide. Elle s'ouvre sur le site web dans votre langue, ou sur la copie en anglais intégrée à Cove lorsque vous êtes hors ligne.
- Voir toutes les méthodes : [Référence](reference/index.md).

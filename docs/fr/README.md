# SDK Cove

Faites agir votre iPhone ou iPad en quelques lignes de code : un rappel chaque matin, un widget avec un bouton, le texte d'une photo. Le SDK Cove est intégré à Cove. Rien à installer, il fonctionne hors ligne, et il est identique en Python, en Node et dans le terminal.

## Ce que vous pouvez créer

Chacun de ces exemples est une courte recette avec le script complet, prêt à être copié.

- **[Un widget avec un bouton](guides/water-widget.md)** : comptez vos verres d'eau depuis l'écran d'accueil, sans ouvrir Cove.
- **[Votre journée en une notification](guides/morning-agenda.md)** : les événements du jour de votre calendrier, chaque matin.
- **[Le texte d'une photo](guides/photo-ocr.md)** : choisissez une photo et copiez le texte qu'elle contient.
- **[Résumer ce que vous avez copié](guides/summarize-clipboard.md)** : l'IA embarquée d'Apple, gratuite et confidentielle.
- **[Enregistrer une page web](guides/save-web-page.md)** : conservez n'importe quel article en Markdown propre.
- **[Safari et la feuille de partage](guides/safari-and-share.md)** : exécutez des scripts utilisateur dans Safari et envoyez des pages, du texte ou des photos vers Cove.
- **[Lancer depuis Raccourcis ou Siri](guides/shortcuts.md)** : passez une entrée et récupérez un résultat.
- **[Où suis-je, et la météo](guides/location-weather.md)** : votre adresse, les prévisions et les cafés à proximité.
- **[Exemples prêts à l'emploi](examples.md)** : déjà sur votre appareil. Ouvrez-en un et appuyez sur Exécuter.

## Votre premier script

Cela prend moins d'une minute. Ouvrez Cove, créez un nouveau fichier nommé `hello.py` (ou `hello.mjs` pour Node), et collez ceci :

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
```

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
```

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
```

Appuyez sur ▶ (Exécuter) en haut à droite de l'éditeur. La première fois, iOS vous demande si Cove peut envoyer des notifications : touchez Autoriser. Une notification apparaît, et votre appareil dit bonjour.

Un appel SDK se résume à cela : un nom, comme `notify`, et quelques valeurs, comme le titre. [Bien démarrer](getting-started.md) va un peu plus loin, avec une question et une réponse.

## Ce qu'il sait faire

- Notifications, widgets sur l'écran d'accueil, Activités en direct et recherche Spotlight.
- Vos calendriers, rappels et contacts, votre position, les plans, alarmes et minuteurs, la météo et Santé.
- Photos et appareil photo, lecture de texte et de codes QR, synthèse et reconnaissance vocale, lecture et enregistrement audio.
- Le presse-papiers, le Trousseau pour les mots de passe et clés, le sélecteur de fichiers et iCloud Drive.
- Alertes, listes, sélecteurs de date, aperçus de fichiers et pages web à l'écran.
- Raccourcis et Siri, liens qui exécutent vos scripts, ainsi que l'IA embarquée et la traduction d'Apple.

Tout s'exécute sur votre appareil. Cove n'a aucun serveur intermédiaire : votre calendrier, vos photos et votre position ne quittent jamais votre iPhone ou iPad, sauf si votre propre script les envoie quelque part.

## Vocabulaire utile

- **Méthode** : une action que le SDK peut effectuer, comme `pim.calendar.getEvents` (lire les événements du calendrier). La partie avant le dernier point est son groupe : `pim` pour les données personnelles, `media` pour les photos et le son, etc.
- **Paramètre** : une valeur que vous passez à une méthode, comme le `title` d'une notification.
- **Autorisation** : iOS vous demande une fois la permission avant que Cove puisse accéder à votre calendrier, vos photos, votre position et d'autres données privées. Vous pouvez modifier votre choix plus tard dans Réglages › Apps › Cove.
- **JSON** : une façon simple d'écrire des données sous forme de texte, comme `{"title": "Hi"}`. Le terminal l'utilise pour les paramètres et les résultats.
- **Promise et await** : en Node, un appel renvoie une Promise, ce qui signifie que la réponse arrive un peu plus tard. Écrivez `await` devant l'appel pour l'attendre.

## Pour aller plus loin

- [Bien démarrer](getting-started.md) : vos premiers scripts en Python, Node et dans le terminal, étape par étape.
- [Exemples](examples.md) : les scripts prêts à l'emploi, ce que chacun fait et comment l'ouvrir.
- [En cas de problème](troubleshooting.md) : chaque erreur expliquée simplement, et comment la résoudre.
- [Utiliser avec des assistants IA](ai-assistants.md) : demandez à ChatGPT, Claude, Codex ou Cursor d'écrire des scripts Cove pour vous.
- [Concepts](concepts.md) : fonctionnement des appels, des autorisations, de l'arrière-plan et des fichiers.
- [Venir de Scriptable](from-scriptable.md) : chaque API Scriptable et son équivalent dans Cove.
- [Venir de Pythonista](from-pythonista.md) : les modules de Pythonista dans Cove, ce qui fonctionne et ce qui ne fonctionne pas.
- [Le paquet Python d'Apple (apple_fm_sdk)](apple-foundation-models.md) : le paquet officiel d'Apple pour son modèle embarqué, intégré à Cove : conversations, streaming et outils, avec le même code que sur Mac.
- [Référence](reference/index.md) : chaque méthode, avec son utilisation en Python, Node et dans le terminal, ainsi qu'un exemple.

Pour ouvrir cette documentation depuis Cove, exécutez **Cove SDK: Open Documentation** depuis le menu Aide, ou depuis la palette de commandes (la liste consultable de toutes les commandes de Cove ; ⇧⌘P sur un clavier). Elle s'ouvre sur ce site dans votre langue. Une copie en anglais est intégrée à Cove pour les moments où vous êtes hors ligne.

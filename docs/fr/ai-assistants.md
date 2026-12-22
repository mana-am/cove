# Utiliser avec des assistants IA

Les assistants IA comme ChatGPT, Claude, Codex, Cursor et GitHub Copilot peuvent écrire des scripts Cove pour vous, une fois qu'ils connaissent le Cove SDK. Cove publie tout ce dont ils ont besoin : un skill, une courte note pour votre projet et toute la documentation en un seul fichier.

## La méthode la plus rapide : un lien

Dans un assistant de chat, commencez votre demande par le lien vers toute la documentation :

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Si l'assistant ne peut pas ouvrir les liens, téléchargez plutôt le fichier et joignez-le au chat.

## Dans Cove : une commande

Ouvrez votre projet dans Cove et exécutez **Cove SDK : Ajouter les instructions pour l'IA à ce projet** depuis le menu Aide ou la Palette de commandes (la liste consultable de toutes les commandes de Cove ; ⇧⌘P sur un clavier). Cela ajoute une section Cove SDK au fichier `AGENTS.md` du projet, ainsi que le skill `cove-sdk` dans `.agents/skills/` et `.claude/skills/` (sous forme de copies, pas de liens).

Les fichiers voyagent avec le projet via iCloud Drive ou Git, afin que l'outil d'IA sur votre ordinateur les trouve et que les scripts qu'il écrit s'exécutent dans Cove.

Cove AI, le propre chat de Cove avec votre clé API, connaît déjà le SDK et peut consulter à la demande les paramètres exacts des méthodes et des exemples. Il n'y a rien à configurer.

Cove inclut également une version de l'agent open source **Cline** dans la barre latérale, à utiliser avec votre propre clé API. Exécutez la commande ci-dessus dans votre projet pour que Cline lise aussi `AGENTS.md` et le skill `cove-sdk`.

## À la main : le skill

Un skill est un dossier d'instructions qu'un outil d'IA lit lorsqu'une tâche l'exige. Le skill Cove SDK contient un court guide (`SKILL.md`), la liste de chaque méthode (`INDEX.md`) et la référence complète (`references/`).

1. Téléchargez [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) et décompressez-le. Vous obtenez un dossier nommé `cove-sdk`.
2. Placez ce dossier là où votre outil cherche les skills. Claude Code : `.claude/skills/cove-sdk` dans votre projet, ou `~/.claude/skills/cove-sdk` pour tous vos projets. Codex : `.agents/skills/cove-sdk` dans votre projet, ou `~/.agents/skills/cove-sdk`.
3. Demandez ce que vous voulez, par exemple « un script Cove qui lit le texte dans une photo ». L'outil ouvre le skill de lui-même lorsque la tâche concerne Cove.

Cursor, GitHub Copilot et les autres outils qui ne lisent pas les skills utilisent la note ci-dessous.

## N'importe quel outil : la note AGENTS.md

De nombreux outils d'IA lisent un fichier nommé `AGENTS.md` à la racine de votre projet. Copiez-y [la note Cove SDK](https://coveide.app/docs/skill/AGENTS.md). Elle est courte : les règles pour Python, Node et le terminal, les erreurs, les autorisations, les fichiers et où trouver chaque méthode.

Le même texte fonctionne dans `CLAUDE.md` (Claude Code) et `.github/copilot-instructions.md` (GitHub Copilot).

## Conseils pour de bons résultats

- Précisez où s'exécute le script : « un script pour Cove sur iPhone », en Python, Node ou dans le terminal.
- Demandez-lui de gérer l'annulation (`None` en Python, `null` en Node) et les erreurs que vous pouvez corriger, comme `permission-denied`.
- Exécutez le nouveau script une fois dans Cove avec l'app ouverte, afin qu'iOS puisse demander les autorisations.
- Si un nom n'existe pas, le script s'arrête avec une erreur. Demandez à l'assistant de vérifier le nom dans `INDEX.md`.

## Tous les fichiers

| Fichier | Ce que c'est |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | La liste des pages web et de la documentation de Cove, pour les outils d'IA. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | La liste des pages de documentation uniquement. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Toute la documentation dans un seul fichier Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Le skill, sous forme de dossier à décompresser. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Le guide du skill, avec [INDEX.md](https://coveide.app/docs/skill/INDEX.md) et `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | La note pour le fichier `AGENTS.md` d'un projet. |

Chaque page de cette documentation existe aussi en Markdown brut, à son adresse avec `.md` à la place du dernier slash, comme [docs/getting-started.md](https://coveide.app/docs/getting-started.md). La page d'accueil est [docs/index.md](https://coveide.app/docs/index.md).

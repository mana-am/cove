# Un widget de suivi de l’eau avec un bouton

Un script définit la mise en page du widget avec `extension.widget.set`. Le widget l’affiche sur l’écran d’accueil. Son bouton lance un autre script qui ajoute un verre au compteur et réaffiche le widget, sans ouvrir Cove.

## Ce que vous allez créer

Un petit widget avec une goutte, un compteur (« 5 verres sur 8 »), une barre de progression et un bouton « +1 verre ». Chaque appui ajoute un verre. Le compteur repart à zéro tous les jours.

## Ce qu’il vous faut

- Cove sur iPhone ou iPad. Les widgets fonctionnent sans autorisation.
- Trois petits fichiers dans un sous-dossier `water` du dossier de Cove (Sur mon iPhone › Cove › water).

## Comment fonctionnent les widgets pilotés par script

- Votre script envoie une mise en page avec des piles, du texte, des symboles, une barre de progression et des boutons. Cove la conserve et le widget « Cove Script » l’affiche.
- Le widget affiche la dernière mise en page enregistrée jusqu’à ce qu’un script rappelle `set`. Il utilise directement cette mise en page pour s’afficher.
- Un bouton désigne un script. Quand vous touchez le bouton, le script s’exécute en arrière-plan, puis le widget s’affiche de nouveau.
- Les scripts lancés depuis un bouton s’exécutent sans interface. Les boîtes de dialogue, les sélecteurs et les autres méthodes qui nécessitent d’ouvrir Cove renvoient `needs-foreground`.

<a id="in-python"></a>

## Les scripts en Python

`water/water.py` tient le compteur à jour et dessine le widget.

```python
import json
from datetime import date
from pathlib import Path

import cove

GOAL = 8
STATE = Path(__file__).with_name("count.json")


def load():
    try:
        state = json.loads(STATE.read_text())
    except (FileNotFoundError, ValueError):
        state = {}
    if state.get("day") != date.today().isoformat():
        state = {"day": date.today().isoformat(), "glasses": 0}
    return state


def save(state):
    STATE.write_text(json.dumps(state))


def show(state):
    glasses = state["glasses"]
    cove.extension.widget.set(
        id="water",
        spec={
            "background": "#E8F4FF",
            "content": {"type": "vstack", "alignment": "leading", "spacing": 6, "children": [
                {"type": "symbol", "name": "drop.fill", "size": 24, "color": "blue"},
                {"type": "text", "text": f"{glasses} of {GOAL} glasses", "size": 18, "weight": "bold"},
                {"type": "progress", "value": min(glasses, GOAL), "total": GOAL, "color": "blue"},
                {"type": "button", "script": "water/add.py", "title": "+1 glass"},
            ]},
        },
        refresh={"script": "water/show.py", "minutes": 60},
    )
```

Le bouton lance `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` dessine le widget sans ajouter de verre. Lancez-le une fois pour créer le widget. Le paramètre `refresh` ci-dessus le relance environ toutes les heures, pour que le compteur reparte à zéro chaque jour.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Les scripts en Node

`water/water.mjs` :

```js
import { readFileSync, writeFileSync } from 'node:fs';
import { extension } from 'cove';

const GOAL = 8;
const STATE = new URL('./count.json', import.meta.url);
const today = () => new Date().toLocaleDateString('en-CA'); // YYYY-MM-DD, local time

export function load() {
  let state = {};
  try { state = JSON.parse(readFileSync(STATE, 'utf8')); } catch {}
  return state.day === today() ? state : { day: today(), glasses: 0 };
}

export function save(state) {
  writeFileSync(STATE, JSON.stringify(state));
}

export async function show(state) {
  await extension.widget.set({
    id: 'water',
    spec: {
      background: '#E8F4FF',
      content: { type: 'vstack', alignment: 'leading', spacing: 6, children: [
        { type: 'symbol', name: 'drop.fill', size: 24, color: 'blue' },
        { type: 'text', text: `${state.glasses} of ${GOAL} glasses`, size: 18, weight: 'bold' },
        { type: 'progress', value: Math.min(state.glasses, GOAL), total: GOAL, color: 'blue' },
        { type: 'button', script: 'water/add.mjs', title: '+1 glass' },
      ] },
    },
    refresh: { script: 'water/show.mjs', minutes: 60 },
  });
}
```

`water/add.mjs` :

```js
import { load, save, show } from './water.mjs';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

`water/show.mjs` :

```js
import { load, show } from './water.mjs';

await show(load());
```

<a id="in-tsx"></a>

## Les scripts en TypeScript, avec JSX

Dans un fichier `.tsx`, vous pouvez écrire la mise en page en JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` et les autres composants viennent de `cove`. Chacun produit le même nœud que dans les exemples précédents. Ainsi, `<Text size={18}>Hi</Text>` équivaut à `{ type: 'text', text: 'Hi', size: 18 }`. L’éditeur propose les propriétés à la saisie et signale les erreurs.

`water/water.tsx` :

```tsx
/** @jsxImportSource cove */
import { readFileSync, writeFileSync } from 'node:fs';
import { extension, VStack, Symbol, Text, Progress, Button } from 'cove';

const GOAL = 8;
const STATE = new URL('./count.json', import.meta.url);
const today = () => new Date().toLocaleDateString('en-CA'); // YYYY-MM-DD, local time

export type State = { day: string; glasses: number };

export function load(): State {
  let state: Partial<State> = {};
  try { state = JSON.parse(readFileSync(STATE, 'utf8')); } catch {}
  return state.day === today() ? (state as State) : { day: today(), glasses: 0 };
}

export function save(state: State) {
  writeFileSync(STATE, JSON.stringify(state));
}

export async function show(state: State) {
  await extension.widget.set({
    id: 'water',
    spec: {
      background: '#E8F4FF',
      content: (
        <VStack alignment="leading" spacing={6}>
          <Symbol name="drop.fill" size={24} color="blue" />
          <Text size={18} weight="bold">{state.glasses} of {GOAL} glasses</Text>
          <Progress value={Math.min(state.glasses, GOAL)} total={GOAL} color="blue" />
          <Button script="water/add.ts">+1 glass</Button>
        </VStack>
      ),
    },
    refresh: { script: 'water/show.ts', minutes: 60 },
  });
}
```

`water/add.ts` :

```ts
import { load, save, show } from './water.tsx';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

`water/show.ts` :

```ts
import { load, show } from './water.tsx';

await show(load());
```

Comment JSX fonctionne ici :

- La première ligne, `/** @jsxImportSource cove */`, indique à TypeScript et à l’éditeur que le JSX de ce fichier décrit des mises en page de widgets. Sans elle, Cove exécute tout de même un fichier `.tsx` qui importe `cove` et ne mentionne pas React, mais l’éditeur affiche des erreurs. Pour configurer tout un dossier, ajoutez `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` à son `tsconfig.json`.
- Le texte entre les balises `<Text>` est le texte affiché. Dans `<Button>` ou `<Link>`, il sert de titre. Les autres enfants définissent l’apparence du composant.
- Dans une pile, le texte devient un nœud de texte. Les valeurs `null`, `false` et `undefined` sont ignorées, ce qui permet d’écrire `{done && <Text>Done</Text>}`. Les listes produites par `map` sont aplaties.
- Vos propres composants sont des fonctions qui renvoient un nœud, comme `function Drop() { return <Symbol name="drop.fill" />; }`.
- Vous pouvez mélanger JSX et objets. Un enfant peut être `{ type: 'divider' }`. Dans un fichier `.mjs` sans JSX, appelez les composants directement, comme dans `Text({ children: 'Hi' })`.
- Le nœud `date` s’appelle `DateText` pour que le `Date` natif de JavaScript reste accessible. `Symbol` masque le `Symbol` natif dans le fichier. Pour utiliser les deux, importez le composant sous un autre nom avec `import { Symbol as Icon } from 'cove'`.

## Ajouter le widget à l’écran d’accueil

1. Lancez `water/show.py` (ou `water/show.mjs`, `water/show.ts`) une fois dans Cove. Touchez Exécuter ou saisissez `python3 water/show.py` dans le terminal depuis le dossier de Cove.
2. Maintenez le doigt sur l’écran d’accueil, touchez Modifier, puis Ajouter un widget. Recherchez Cove et choisissez **Cove Script**. Sélectionnez le petit format et ajoutez-le.
3. Maintenez le doigt sur le nouveau widget et touchez Modifier le widget. Choisissez **water**.
4. Touchez « +1 glass ». Le compteur augmente après un court instant.

Les chemins des scripts dans la mise en page (`script` d’un bouton, `refresh`) sont relatifs au dossier de Cove ou absolus.

## Les bases de la mise en page

Un nœud s’écrit `{"type": ..., ...}`, avec `children` pour les piles. Les types disponibles sont `vstack`, `hstack`, `zstack`, `text`, `symbol` (nom d’un symbole SF), `image` (chemin d’un fichier que Cove copie et réduit), `spacer`, `divider`, `date` (compte à rebours ou durée relative actualisés en direct), `gauge`, `progress`, `button` et `link`. Chaque nœud accepte `padding`, `frame`, `background`, `cornerRadius`, `opacity` et `foreground`. Indiquez les couleurs au format `#RRGGBB` ou par un nom comme `blue`, `secondary` ou `accent`. Une liste de couleurs forme un dégradé.

En JSX, les types sont des composants qui acceptent les mêmes propriétés : `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (pour `date`), `Gauge`, `Progress`, `Button` et `Link`.

Pour adapter la mise en page à plusieurs formats, renseignez `families` avec `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Un format sans nœud dédié utilise `content`. Consultez la liste complète dans [extension.widget.set](../reference/extension.md#extension.widget.set).

## Limites

- Chaque widget accepte jusqu’à 500 nœuds, 24 niveaux d’imbrication, 256 Ko de mise en page et 10 images. Au-delà, Cove renvoie `invalid-input`.
- Un script d’actualisation s’exécute environ toutes les `minutes` minutes (15 au minimum). iOS choisit le moment exact, souvent plus tard.
- Le widget change uniquement quand un script appelle `set`. Pour une horloge ou un compte à rebours, utilisez un nœud `date` qui s’actualise tout seul.
- Les scripts de bouton et d’actualisation s’exécutent sans fenêtre. Les méthodes sans interface, comme celles des notifications, des fichiers et du calendrier, fonctionnent. `ui.*`, les sélecteurs et les retours haptiques sont indisponibles.

## Résoudre les problèmes

- Le widget indique qu’il n’a rien à afficher. Lancez `show.py` une fois, puis modifiez le widget et choisissez de nouveau `water`.
- Rien ne se passe quand vous touchez le bouton. Son chemin `script` doit pointer vers un fichier existant, à partir du dossier de Cove. Essayez `python3 water/add.py` dans le terminal pour voir les erreurs.
- `invalid-input` indique que l’identifiant contient des caractères autres que des lettres, des chiffres, `.`, `_` et `-`, ou que la mise en page dépasse une limite ci-dessus. Le message indique la cause.

## Pour aller plus loin

- Dans le dossier `cove-sdk` des exemples de Cove, `widget_counter.py` propose un compteur dont le bouton +1 relance le même script. `water_widget.tsx` reprend ce widget dans un seul fichier TSX. `countdown.mjs` affiche une activité en direct.
- Pour lister ou supprimer les widgets, consultez [extension.widget.list](../reference/extension.md#extension.widget.list) et [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Pour penser à boire grâce à une notification quotidienne, consultez [Votre journée dans une notification matinale](morning-agenda.md).
- Pour en savoir plus sur l’exécution sans fenêtre, consultez [Concepts](../concepts.md).

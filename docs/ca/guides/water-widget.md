# Un giny d’aigua amb un botó

Un script defineix la disposició del giny amb `extension.widget.set` i el giny la mostra a la pantalla d’inici. Quan toques el botó, s’executa un altre script que suma un got i torna a dibuixar el giny sense obrir Cove.

## Què crearàs

Un giny petit amb una gota, el text «5 de 8 gots», una barra de progrés i un botó «+1 got». Cada toc suma un got. El recompte torna a zero cada dia.

## Què necessites

- Cove a l’iPhone o a l’iPad. Els ginys funcionen sense permisos.
- Tres fitxers curts dins d’una carpeta `water` a la carpeta de Cove (Al meu iPhone › Cove › water).

## Com funcionen els ginys amb scripts

- L’script envia una disposició amb piles, text, símbols, una barra de progrés i botons. Cove la desa i el giny «Cove Script» la dibuixa.
- El giny mostra l’última disposició desada fins que un script torna a cridar `set`.
- Cada botó indica quin script ha d’executar. Quan el toques, l’script s’executa en segon pla i el giny es torna a dibuixar.
- Els scripts que s’executen des d’un botó no poden mostrar res a la pantalla. Els diàlegs, els selectors i altres mètodes que requereixen que Cove estigui obert fallen amb `needs-foreground`.

<a id="in-python"></a>

## Els scripts en Python

`water/water.py` desa el recompte i dibuixa el giny:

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

El botó executa `water/add.py`:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` dibuixa el giny sense sumar cap got. Executa’l un cop per crear el giny. El `refresh` de més amunt també l’executa aproximadament cada hora, de manera que cada dia comença a zero.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Els scripts en Node

`water/water.mjs`:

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

`water/add.mjs`:

```js
import { load, save, show } from './water.mjs';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

`water/show.mjs`:

```js
import { load, show } from './water.mjs';

await show(load());
```

<a id="in-tsx"></a>

## Els scripts en TypeScript amb JSX

En un fitxer `.tsx` pots escriure la disposició en JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` i la resta de components provenen de `cove`. Cada component crea el mateix node que abans. Per exemple, `<Text size={18}>Hi</Text>` equival a `{ type: 'text', text: 'Hi', size: 18 }`. L’editor autocompleta les propietats i assenyala els errors.

`water/water.tsx`:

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

`water/add.ts`:

```ts
import { load, save, show } from './water.tsx';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

`water/show.ts`:

```ts
import { load, show } from './water.tsx';

await show(load());
```

Així funciona el JSX en aquests scripts:

- La primera línia, `/** @jsxImportSource cove */`, indica a TypeScript i a l’editor que el JSX del fitxer defineix disposicions de ginys. Sense aquesta línia, Cove pot executar igualment un fitxer `.tsx` que importi `cove` i que no faci referència a React, però l’editor hi mostrarà errors. Per aplicar-ho a tota una carpeta, posa `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` al seu `tsconfig.json`.
- El text dins de `<Text>` és el que es mostra. El text dins de `<Button>` o `<Link>` n’és el títol. Els altres elements fills en defineixen l’aspecte.
- El text d’una pila es converteix en un node de text. S’ometen `null`, `false` i `undefined`, de manera que `{done && <Text>Done</Text>}` funciona. Les llistes de `map` es despleguen en una sola llista.
- Els components propis són funcions que retornen un node, com ara `function Drop() { return <Symbol name="drop.fill" />; }`.
- Pots combinar JSX i objectes. Per exemple, un fill pot ser `{ type: 'divider' }`. En un fitxer `.mjs` sense JSX, crida els components com a funcions, per exemple amb `Text({ children: 'Hi' })`.
- El node `date` s’anomena `DateText` perquè el `Date` de JavaScript continuï funcionant. `Symbol` oculta el `Symbol` de JavaScript dins del fitxer. Si els necessites tots dos, importa el component amb un altre nom, com ara `import { Symbol as Icon } from 'cove'`.

## Afegeix el giny a la pantalla d’inici

1. Executa `water/show.py` (o `water/show.mjs`, `water/show.ts`) un cop a Cove. Toca Executa o escriu `python3 water/show.py` al terminal des de la carpeta de Cove.
2. Mantén premuda la pantalla d’inici, toca Edita i després Afegeix un giny. Cerca Cove i tria **Cove Script**. Tria la mida petita i afegeix-lo.
3. Mantén premut el giny nou i toca Edita el giny. Tria **water**.
4. Toca «+1 glass». Al cap d’un moment el nombre augmenta.

Les rutes dels scripts en una disposició (el `script` d’un botó o el `refresh`) poden ser absolutes o relatives a la carpeta de Cove.

## Conceptes bàsics de la disposició

Un node és `{"type": ..., ...}`, amb `children` en el cas de les piles. Els tipus són `vstack`, `hstack`, `zstack`, `text`, `symbol` (el nom d’un símbol d’SF Symbols), `image` (una ruta de fitxer que Cove copia i redimensiona), `spacer`, `divider`, `date` (un compte enrere o un temps relatiu que s’actualitza), `gauge`, `progress`, `button` i `link`. Tots els nodes admeten `padding`, `frame`, `background`, `cornerRadius`, `opacity` i `foreground`. Els colors es poden indicar en format `#RRGGBB` o amb noms com `blue`, `secondary` o `accent`. Una llista de colors crea un degradat.

En JSX, els tipus són components amb les mateixes propietats, és a dir, `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (per a `date`), `Gauge`, `Progress`, `Button` i `Link`.

Per definir diverses mides, passa `families` amb `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Les mides sense node propi fan servir `content`. La llista completa és a [extension.widget.set](../reference/extension.md#extension.widget.set).

## Límits

- Cada giny admet fins a 500 nodes, 24 nivells de profunditat, 256 KB de disposició i 10 imatges. Les disposicions que superen aquests límits fallen amb `invalid-input`.
- Un script d’actualització s’executa aproximadament cada `minutes` minuts (com a mínim 15). iOS decideix quan s’executa i sovint ho fa més tard.
- El giny canvia quan un script crida `set`. Per als rellotges i els comptes enrere, fes servir un node `date` que s’actualitza tot sol.
- Els scripts dels botons i els d’actualització no tenen finestra. Poden fer servir les notificacions, els fitxers, el calendari i altres mètodes que no requereixen interacció. `ui.*`, els selectors i la resposta hàptica no hi funcionen.

## Què pot fallar

- El giny diu que no té res per mostrar. Executa `show.py` un cop, edita el giny i torna a triar `water`.
- En tocar el botó no passa res. Comprova que la ruta `script` del botó apunti a un fitxer existent i sigui relativa a la carpeta de Cove. Prova `python3 water/add.py` al terminal per veure els errors.
- Si veus `invalid-input`, l’identificador conté caràcters diferents de lletres, dígits, `.`, `_` i `-`, o la disposició supera algun dels límits anteriors. El missatge d’error t’indica la causa.

## Passos següents

- A la carpeta `cove-sdk` dels exemples de Cove, `widget_counter.py` és un comptador en un sol fitxer, amb un botó +1 que executa el mateix script. `water_widget.tsx` conté aquest giny en un sol fitxer TSX. `countdown.mjs` mostra una activitat en directe.
- Per llistar o eliminar ginys, consulta [extension.widget.list](../reference/extension.md#extension.widget.list) i [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Per recordar-te de beure aigua amb una notificació diària, consulta [El teu dia en una notificació matinal](morning-agenda.md).
- Trobaràs més informació sobre l’execució sense finestra a [Conceptes](../concepts.md).

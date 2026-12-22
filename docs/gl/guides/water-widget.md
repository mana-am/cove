# Un widget para contar vasos de auga cun botón

Un script describe o deseño do widget con `extension.widget.set`. O widget móstrao na pantalla de inicio e o botón executa outro script que suma un vaso e volve debuxar o widget sen abrir Cove.

## Que vas crear

Un widget pequeno cunha pinga, o texto «5 de 8 vasos», unha barra de progreso e o botón «+1 glass». Cada toque suma un vaso. A conta volve a cero todos os días.

## Que precisas

- Cove no iPhone ou iPad. Os widgets funcionan sen permisos.
- Tres ficheiros curtos nun cartafol `water` dentro do cartafol de Cove (No meu iPhone › Cove › water).

## Como funcionan os widgets de scripts

- O teu script envía un deseño con pilas, texto, símbolos, unha barra de progreso e botóns. Cove gárdao e o widget «Cove Script» debúxao.
- O widget mostra o último deseño gardado ata que un script volve chamar a `set`.
- Cada botón indica que script debe executar. Ao tocalo, o script execútase en segundo plano e o widget vólvese debuxar.
- Os scripts dos botóns execútanse sen interface en pantalla. Os diálogos, os selectores e os demais métodos que requiren ter Cove aberto fallan con `needs-foreground`.

<a id="in-python"></a>

## Os scripts en Python

`water/water.py` leva a conta e debuxa o widget:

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

O botón executa `water/add.py`:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` debuxa o widget sen sumar ningún vaso. Execútao unha vez para crear o widget. A opción `refresh` anterior tamén o executa aproximadamente cada hora, para que a conta comece de cero ao cambiar de día.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Os scripts en Node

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

## Os scripts en TypeScript con JSX

Nun ficheiro `.tsx` podes escribir o deseño en JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` e os demais compoñentes veñen de `cove` e cada un crea o mesmo nodo ca antes. Por exemplo, `<Text size={18}>Hi</Text>` equivale a `{ type: 'text', text: 'Hi', size: 18 }`. O editor completa as súas propiedades e sinala os erros.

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

Como funciona JSX aquí:

- A primeira liña, `/** @jsxImportSource cove */`, indica a TypeScript e ao editor que o JSX do ficheiro crea deseños de widgets. Sen ela, Cove segue executando un ficheiro `.tsx` que importe `cove` e omita React, aínda que o editor sinala erros. Para aplicar a configuración a todo un cartafol, pon `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` no seu `tsconfig.json`.
- O texto dentro de `<Text>` é o que se mostra. Dentro de `<Button>` ou `<Link>`, o texto é o título e os demais elementos fillos determinan o aspecto.
- O texto dunha pila convértese nun nodo de texto. Omítense `null`, `false` e `undefined`, así que `{done && <Text>Done</Text>}` funciona. As listas de `map` quedan nun só nivel.
- Os teus compoñentes son funcións que devolven un nodo, como `function Drop() { return <Symbol name="drop.fill" />; }`.
- Podes combinar JSX con obxectos. Un fillo pode ser `{ type: 'divider' }`. Nun ficheiro `.mjs` sen JSX, chama aos compoñentes como funcións, por exemplo `Text({ children: 'Hi' })`.
- O compoñente do nodo `date` chámase `DateText` para seguir usando o `Date` de JavaScript. `Symbol` oculta o `Symbol` de JavaScript nese ficheiro. Se precisas os dous, importa o compoñente con outro nome: `import { Symbol as Icon } from 'cove'`.

## Engádeo á pantalla de inicio

1. Executa `water/show.py` (ou `water/show.mjs`, `water/show.ts`) unha vez en Cove. Toca Executar ou escribe `python3 water/show.py` no terminal desde o cartafol de Cove.
2. Mantén premida a pantalla de inicio, toca Editar e logo Engadir widget. Busca Cove e escolle **Cove Script**. Selecciona o tamaño pequeno e engádeo.
3. Mantén premido o widget novo e toca Editar widget. Escolle **water**.
4. Toca «+1 glass». O número aumenta ao cabo dun intre.

As rutas dos scripts no deseño (`script` dun botón e `refresh`) poden ser relativas ao cartafol de Cove ou absolutas.

## Conceptos básicos do deseño

Un nodo ten a forma `{"type": ..., ...}` e as pilas levan `children`. Os tipos son `vstack`, `hstack`, `zstack`, `text`, `symbol` (nome dun SF Symbol), `image` (ruta dun ficheiro que Cove copia e reduce), `spacer`, `divider`, `date` (conta atrás ou tempo relativo que se actualiza en directo), `gauge`, `progress`, `button` e `link`. Todos os nodos admiten `padding`, `frame`, `background`, `cornerRadius`, `opacity` e `foreground`. As cores indícanse con `#RRGGBB` ou con nomes como `blue`, `secondary` ou `accent`. Unha lista de cores crea un degradado.

En JSX, os tipos son compoñentes coas mesmas propiedades: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (para `date`), `Gauge`, `Progress`, `Button` e `Link`.

Para definir varios tamaños, usa `families` co formato `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Se un tamaño carece de nodo propio, usa `content`. A lista completa está en [extension.widget.set](../reference/extension.md#extension.widget.set).

## Límites

- Cada widget admite ata 500 nodos, 24 niveis de profundidade, 256 KB de deseño e 10 imaxes. Os deseños que superan eses límites fallan con `invalid-input`.
- O script de actualización execútase aproximadamente co intervalo indicado en `minutes` (15 como mínimo). iOS decide o momento exacto, que adoita ser máis tarde.
- O widget só cambia cando un script chama a `set`. Para reloxos e contas atrás, usa un nodo `date`, que se actualiza só.
- Os scripts de botóns e de actualización execútanse sen xanela. Funcionan as notificacións, os ficheiros, o calendario e outros métodos que non precisan interface. `ui.*`, os selectores e a resposta háptica requiren ter Cove aberto.

## Problemas habituais

- Se o widget indica que non ten nada que mostrar, executa `show.py` unha vez, edita o widget e volve escoller `water`.
- Se ao tocar o botón non pasa nada, comproba que a ruta `script` apunta a un ficheiro existente e é relativa ao cartafol de Cove. Proba `python3 water/add.py` no terminal para ver os erros.
- Se aparece `invalid-input`, o identificador contén algún carácter distinto de letras, díxitos, `.`, `_` e `-`, ou o deseño supera algún dos límites anteriores. A mensaxe indica a causa.

## Seguintes pasos

- No cartafol `cove-sdk` dos exemplos de Cove, `widget_counter.py` é un contador dun só ficheiro cuxo botón +1 executa o mesmo script. `water_widget.tsx` contén este widget nun único ficheiro TSX. `countdown.mjs` mostra unha actividade en directo.
- Para listar e eliminar widgets, consulta [extension.widget.list](../reference/extension.md#extension.widget.list) e [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Para lembrar beber auga cunha notificación diaria, consulta [O teu día nunha notificación cada mañá](morning-agenda.md).
- Para saber máis sobre a execución sen xanela, consulta [Conceptos](../concepts.md).

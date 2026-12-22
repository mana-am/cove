# Un widget con un botón para registrar el agua que bebes

Un script define el diseño del widget con `extension.widget.set`. El widget lo muestra en la pantalla de inicio. Su botón ejecuta otro script que suma un vaso y vuelve a dibujar el widget sin abrir Cove.

## Qué vas a crear

Un widget pequeño con una gota de agua, un contador («5 de 8 vasos»), una barra de progreso y un botón «+1 vaso». Cada toque suma un vaso. El contador vuelve a cero cada día.

## Qué necesitas

- Cove en el iPhone o iPad. Los widgets funcionan sin permisos.
- Tres archivos pequeños en una carpeta `water` dentro de la carpeta de Cove (En mi iPhone › Cove › water).

## Cómo funcionan los widgets de scripts

- Tu script envía un diseño con pilas, texto, símbolos, una barra de progreso y botones. Cove lo guarda y el widget «Cove Script» lo dibuja.
- El widget muestra el último diseño guardado sin ejecutar tu script. Lo conserva hasta que un script vuelve a llamar a `set`.
- Cada botón indica qué script se ejecutará. Al tocarlo, ese script se ejecuta en segundo plano y después el widget vuelve a dibujarse.
- Los scripts que se ejecutan desde un botón funcionan sin interfaz en pantalla. Los diálogos, selectores y demás métodos que requieren que Cove esté abierto devuelven `needs-foreground`.

<a id="in-python"></a>

## Los scripts en Python

`water/water.py` lleva la cuenta y dibuja el widget.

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

El botón ejecuta `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` dibuja el widget sin sumar ningún vaso. Ejecútalo una vez para crear el widget. El parámetro `refresh` de arriba lo ejecuta aproximadamente cada hora, para que cada día empiece en cero.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Los scripts en Node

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

## Los scripts en TypeScript con JSX

En un archivo `.tsx` puedes escribir el diseño en JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` y los demás componentes vienen de `cove`. Cada uno crea el mismo nodo que en los ejemplos anteriores. Por ejemplo, `<Text size={18}>Hi</Text>` equivale a `{ type: 'text', text: 'Hi', size: 18 }`. El editor autocompleta las propiedades y marca los errores.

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

Cómo funciona JSX en estos scripts:

- La primera línea, `/** @jsxImportSource cove */`, indica a TypeScript y al editor que el JSX de este archivo define el diseño de un widget. Sin esa línea, Cove puede ejecutar un archivo `.tsx` que importe `cove` y no mencione React, pero el editor mostrará errores. Para configurar toda una carpeta, añade `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` a su `tsconfig.json`.
- El texto dentro de `<Text>` es el que se muestra. Dentro de `<Button>` o `<Link>`, el texto es el título y los demás elementos hijos definen su aspecto.
- El texto de una pila se convierte en un nodo de texto. Se omiten `null`, `false` y `undefined`, así que puedes usar `{done && <Text>Done</Text>}`. Las listas generadas con `map` se aplanan.
- Puedes crear componentes con funciones que devuelvan un nodo, como `function Drop() { return <Symbol name="drop.fill" />; }`.
- Puedes combinar JSX y objetos. Por ejemplo, un hijo puede ser `{ type: 'divider' }`. En un archivo `.mjs` sin JSX, llama a los componentes directamente, como en `Text({ children: 'Hi' })`.
- El nodo `date` se llama `DateText` para que puedas seguir usando el `Date` de JavaScript. `Symbol` oculta el `Symbol` de JavaScript en ese archivo. Si necesitas ambos, importa el componente con otro nombre: `import { Symbol as Icon } from 'cove'`.

## Añade el widget a la pantalla de inicio

1. Ejecuta `water/show.py` (o `water/show.mjs`, `water/show.ts`) una vez en Cove. Toca Ejecutar o escribe `python3 water/show.py` en el terminal desde la carpeta de Cove.
2. Mantén pulsada la pantalla de inicio, toca Editar y después Añadir widget. Busca Cove y elige **Cove Script**. Selecciona el tamaño pequeño y añádelo.
3. Mantén pulsado el nuevo widget, toca Editar widget y elige **water**.
4. Toca «+1 glass». El número subirá al cabo de un momento.

Las rutas de los scripts en el diseño (el `script` de un botón y `refresh`) pueden ser relativas a la carpeta de Cove o absolutas.

## Conceptos básicos del diseño

Un nodo tiene la forma `{"type": ..., ...}`, con `children` para las pilas. Los tipos disponibles son `vstack`, `hstack`, `zstack`, `text`, `symbol` (el nombre de un símbolo de SF Symbols), `image` (la ruta de un archivo que Cove copia y reduce), `spacer`, `divider`, `date` (una cuenta atrás o un tiempo relativo que se actualiza), `gauge`, `progress`, `button` y `link`. Todos los nodos admiten `padding`, `frame`, `background`, `cornerRadius`, `opacity` y `foreground`. Los colores se pueden indicar como `#RRGGBB` o mediante nombres como `blue`, `secondary` o `accent`. Una lista de colores crea un degradado.

En JSX, los tipos son componentes con las mismas propiedades: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (para `date`), `Gauge`, `Progress`, `Button` y `Link`.

Para definir diseños para distintos tamaños, usa `families`: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Un tamaño sin nodo propio usa `content`. Consulta la lista completa en [extension.widget.set](../reference/extension.md#extension.widget.set).

## Límites

- Cada widget admite hasta 500 nodos, 24 niveles de profundidad, 256 KB de diseño y 10 imágenes. Si superas alguno de estos límites, Cove devuelve `invalid-input`.
- El script de actualización se ejecuta aproximadamente cada `minutes` minutos (15 como mínimo). iOS decide el momento exacto y suele ejecutarlo más tarde.
- El widget solo cambia cuando un script llama a `set`. Para relojes y cuentas atrás, usa un nodo `date`, que se actualiza solo.
- Los scripts de botones y de actualización se ejecutan sin ventana. Funcionan las notificaciones, los archivos, el calendario y otros métodos que no requieren interfaz. `ui.*`, los selectores y la respuesta háptica no están disponibles.

## Solución de problemas

- El widget indica que no tiene nada que mostrar. Ejecuta `show.py` una vez, edita el widget y vuelve a elegir `water`.
- Al tocar el botón, no pasa nada. Su ruta `script` debe apuntar a un archivo existente y ser relativa a la carpeta de Cove. Prueba `python3 water/add.py` en el terminal para ver los errores.
- `invalid-input` indica que el identificador contiene caracteres distintos de letras, números, `.`, `_` y `-`, o que el diseño supera alguno de los límites. El mensaje indica la causa.

## Próximos pasos

- En la carpeta `cove-sdk` de los ejemplos de Cove, `widget_counter.py` es un contador en un solo archivo cuyo botón +1 ejecuta el mismo script. `water_widget.tsx` contiene este widget en un solo archivo TSX. `countdown.mjs` muestra una actividad en directo.
- Para listar y eliminar widgets, consulta [extension.widget.list](../reference/extension.md#extension.widget.list) y [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Para acordarte de beber agua con una notificación diaria, consulta [Tu día en una notificación cada mañana](morning-agenda.md).
- Para saber más sobre cómo ejecutar scripts sin ventana, consulta [Conceptos](../concepts.md).

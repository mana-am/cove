# En vattenwidget med en knapp

Ett skript beskriver widgetens layout med `extension.widget.set`. Widgeten visar layouten på hemskärmen. När du trycker på knappen körs ett annat skript som räknar ett glas och ritar om widgeten utan att öppna Cove.

## Det här bygger du

En liten widget med en droppe, texten ”5 of 8 glasses”, en förloppsindikator och knappen ”+1 glass”. Varje tryck lägger till ett glas. Räknaren börjar om varje dag.

## Det här behöver du

- Cove på iPhone eller iPad. Widgetar fungerar utan behörigheter.
- Tre korta filer i undermappen `water` i Coves mapp (På min iPhone › Cove › water).

## Så fungerar skriptwidgetar

- Skriptet skickar en layout med staplar, text, symboler, en förloppsindikator och knappar. Cove sparar layouten och widgeten ”Cove Script” visar den.
- Widgeten visar den senaste layouten tills ett skript anropar `set` igen.
- Varje knapp anger vilket skript som ska köras. När du trycker på knappen körs skriptet i bakgrunden och sedan ritas widgeten om.
- Skript som körs från en knapp körs utan gränssnitt. Dialogrutor, väljare och andra metoder som kräver att Cove är öppet ger `needs-foreground`.

<a id="in-python"></a>

## Skripten i Python

`water/water.py` håller reda på antalet glas och ritar widgeten:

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

Knappen kör `water/add.py`:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` ritar widgeten utan att lägga till ett glas. Kör det en gång för att skapa widgeten. Med `refresh` ovan körs det dessutom ungefär varje timme, så att varje ny dag börjar på noll.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Skripten i Node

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

## Skripten i TypeScript med JSX

I en `.tsx`-fil kan du skriva layouten i JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` och de övriga komponenterna kommer från `cove`. Varje komponent skapar samma typ av nod som ovan. `<Text size={18}>Hi</Text>` motsvarar `{ type: 'text', text: 'Hi', size: 18 }`. Redigeraren föreslår egenskaper och markerar fel.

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

Så fungerar JSX här:

- Första raden, `/** @jsxImportSource cove */`, talar om för TypeScript och redigeraren att filens JSX beskriver widgetlayouter. Utan raden kan Cove fortfarande köra en `.tsx`-fil som importerar `cove` och saknar referenser till React, men redigeraren visar fel. Om inställningen ska gälla en hel mapp lägger du till `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` i mappens `tsconfig.json`.
- Texten i `<Text>` är nodens text. Texten i `<Button>` eller `<Link>` är dess titel. Övriga underordnade element styr utseendet.
- Text i en stapel blir en textnod. `null`, `false` och `undefined` hoppas över, så `{done && <Text>Done</Text>}` fungerar. Nästlade listor från `map` blir en enda lista.
- Du kan skriva egna komponenter som funktioner som returnerar en nod, till exempel `function Drop() { return <Symbol name="drop.fill" />; }`.
- Du kan blanda JSX och objekt. En underordnad nod kan till exempel vara `{ type: 'divider' }`. Anropa komponenterna direkt i en `.mjs`-fil utan JSX, som i `Text({ children: 'Hi' })`.
- Noden `date` heter `DateText` så att JavaScripts egen `Date` fortfarande fungerar. `Symbol` skymmer JavaScripts egen `Symbol` i filen. Om du behöver båda importerar du Cove-komponenten under ett annat namn, som i `import { Symbol as Icon } from 'cove'`.

## Lägg widgeten på hemskärmen

1. Kör `water/show.py` (eller `water/show.mjs`, `water/show.ts`) en gång i Cove. Tryck på Kör eller skriv `python3 water/show.py` i terminalen från Coves mapp.
2. Håll fingret på hemskärmen, tryck på Ändra och sedan på Lägg till widget. Leta upp Cove och välj **Cove Script**. Välj den lilla storleken och lägg till widgeten.
3. Håll fingret på den nya widgeten och tryck på Ändra widget. Välj **water**.
4. Tryck på ”+1 glass”. Efter en liten stund ökar antalet.

Sökvägar till skript i en layout (knappens `script` och `refresh`) kan vara relativa till Coves mapp eller absoluta.

## Grunderna i layout

En nod skrivs som `{"type": ..., ...}`, med `children` för staplar. Typerna är `vstack`, `hstack`, `zstack`, `text`, `symbol` (namnet på en SF-symbol), `image` (en filsökväg till en bild som Cove kopierar och förminskar), `spacer`, `divider`, `date` (en nedräkning eller relativ tid som uppdateras), `gauge`, `progress`, `button` och `link`. Alla noder kan ta `padding`, `frame`, `background`, `cornerRadius`, `opacity` och `foreground`. Ange färger som `#RRGGBB` eller med namn som `blue`, `secondary` eller `accent`. En lista med färger ger en toning.

I JSX motsvaras typerna av komponenter med samma egenskaper. De heter `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (för `date`), `Gauge`, `Progress`, `Button` och `Link`.

Ange `families` för olika storlekar, till exempel `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. En storlek utan egen nod använder `content`. Hela listan finns i [extension.widget.set](../reference/extension.md#extension.widget.set).

## Begränsningar

- Varje widget får ha högst 500 noder, 24 nivåer, 256 KB layoutdata och 10 bilder. Större layouter ger `invalid-input`.
- Uppdateringsskriptet körs ungefär med det intervall i minuter som anges i `minutes` (minst 15). iOS bestämmer den faktiska tidpunkten, som ofta blir senare.
- Widgeten ändras bara när ett skript anropar `set`. Använd en `date`-nod för klockor och nedräkningar, så uppdateras den automatiskt.
- Knapp- och uppdateringsskript körs utan fönster. Notiser, filer, kalender och andra metoder som fungerar i bakgrunden går att använda. `ui.*`, väljare och haptik kräver att Cove är öppet.

## Om något går fel

- Om widgeten säger att den inte har något att visa kör du `show.py` en gång, ändrar widgeten och väljer `water` igen.
- Om inget händer när du trycker måste du kontrollera att knappens `script` pekar på en befintlig fil relativt Coves mapp. Kör `python3 water/add.py` i terminalen för att se eventuella fel.
- Om du får `invalid-input` innehåller ID:t andra tecken än bokstäver, siffror, `.`, `_` och `-`, eller så överskrider layouten en gräns ovan. Felmeddelandet anger vilken.

## Nästa steg

- I mappen `cove-sdk` bland Coves exempel finns `widget_counter.py`, där +1-knappen kör samma skript. `water_widget.tsx` innehåller hela vattenwidgeten i en TSX-fil. `countdown.mjs` visar en Liveaktivitet.
- Lista och ta bort widgetar med [extension.widget.list](../reference/extension.md#extension.widget.list) och [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Påminn dig själv om att dricka med en daglig notis. Se [Din dag i en morgonnotis](morning-agenda.md).
- Läs om körning utan fönster i [Grundbegrepp](../concepts.md).

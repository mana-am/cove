# Vízkövető widget gombbal

Az egyik szkript az `extension.widget.set` hívással írja le a főképernyőn megjelenő widget elrendezését. A gomb egy másik szkriptet indít, amely hozzáad egy poharat, majd frissíti a widgetet a Cove megnyitása nélkül.

## Mit készítesz?

Egy kis widgetet, amelyen vízcsepp, „5 a 8 pohárból” felirat, folyamatjelző és „+1 glass” (+1 pohár) gomb látható. Minden koppintás egy pohárral növeli a számlálót, amely naponta nulláról indul.

## Mire lesz szükséged?

- Cove iPhone-on vagy iPaden. A widgetekhez nem kell engedély.
- Három rövid fájl a Cove mappáján belüli `water` mappában (Saját iPhone-on › Cove › water).

## Hogyan működnek a szkripttel vezérelt widgetek?

- A szkript elküldi az elrendezést a kötegekkel, szövegekkel, szimbólumokkal, a folyamatjelzővel és a gombokkal. A Cove eltárolja, a „Cove Script” widget pedig megjeleníti.
- A widget a tárolt elrendezést jeleníti meg, és ehhez nem futtatja a szkriptet. Az elrendezés addig marad látható, amíg egy szkript újra meg nem hívja a `set` metódust.
- A gomb megadja a futtatandó szkriptet. Koppintáskor a szkript a háttérben lefut, majd a widget újrarajzolódik.
- A gombról indított szkriptek semmit sem jeleníthetnek meg a képernyőn. A párbeszédablakok, a választók és a Cove nyitott ablakát igénylő egyéb műveletek `needs-foreground` hibát adnak.

<a id="in-python"></a>

## A szkriptek Pythonban

A `water/water.py` követi a poharak számát és megjeleníti a widgetet.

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

A gomb a `water/add.py` szkriptet futtatja.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

A `water/show.py` megjeleníti a widgetet a számláló növelése nélkül. Futtasd egyszer a widget létrehozásához. A fenti `refresh` beállítás nagyjából óránként lefuttatja, így az új nap nulláról indul.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## A szkriptek Node-ban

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

## A szkriptek TypeScriptben, JSX-szel

A `.tsx` fájlban JSX-szel is leírhatod az elrendezést. A `VStack`, a `Symbol`, a `Text`, a `Progress`, a `Button` és a többi komponens a `cove` modulból érkezik. Mind ugyanazt a csomópontot hozza létre, mint fent. A `<Text size={18}>Hi</Text>` például a `{ type: 'text', text: 'Hi', size: 18 }` megfelelője. A szerkesztő kiegészíti a tulajdonságokat és jelzi a hibákat.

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

Így működik itt a JSX.

- Az első sor, a `/** @jsxImportSource cove */` jelzi a TypeScriptnek és a szerkesztőnek, hogy a fájl JSX-kódja widgetelrendezést hoz létre. A Cove e sor nélkül is futtatja azokat a `.tsx` fájlokat, amelyek importálják a `cove` modult, és nem hivatkoznak a Reactre, a szerkesztő azonban hibákat jelez. Egy egész mappához a mappa `tsconfig.json` fájljába írd be ezt: `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}`.
- A `<Text>` belsejében lévő szöveg a komponens szövege. A `<Button>` és a `<Link>` belsejében lévő szöveg a címük, a többi gyermekelem pedig a megjelenésüket határozza meg.
- A kötegben lévő szöveg szöveges csomóponttá válik. A `null`, a `false` és az `undefined` kimarad, így a `{done && <Text>Done</Text>}` működik. A `map` által létrehozott listák elemei egy szintre kerülnek.
- Saját komponenst csomópontot visszaadó függvénnyel írhatsz, például így: `function Drop() { return <Symbol name="drop.fill" />; }`.
- A JSX és az objektumok együtt is használhatók. Egy gyermekelem lehet például `{ type: 'divider' }`. JSX nélküli `.mjs` fájlban hívd meg a komponenst, például így: `Text({ children: 'Hi' })`.
- A `date` csomópont komponense a `DateText`, így a JavaScript saját `Date` típusa továbbra is használható. A `Symbol` ugyanebben a fájlban elfedi a JavaScript saját `Symbol` típusát. Ha mindkettő kell, importáld a komponenst más néven, például így: `import { Symbol as Icon } from 'cove'`.

## Tedd ki a főképernyőre

1. Futtasd egyszer a `water/show.py` (vagy a `water/show.mjs`, illetve a `water/show.ts`) szkriptet a Cove-ban. Koppints a Run gombra, vagy a Cove mappájában írd be a terminálba a `python3 water/show.py` parancsot.
2. Tartsd megérintve a főképernyőt, koppints a Szerkesztés, majd a Widget hozzáadása gombra. Keresd meg a Cove-ot, és válaszd a **Cove Script** widgetet. Válaszd a kis méretet, és add hozzá.
3. Tartsd megérintve az új widgetet, majd koppints a Widget szerkesztése lehetőségre. Válaszd a **water** elemet.
4. Koppints a „+1 glass” gombra. A szám egy pillanat múlva nő.

Az elrendezésben megadott szkriptútvonalak (a gomb `script` mezője, illetve a `refresh`) lehetnek a Cove mappájához viszonyítottak vagy abszolútak.

## Az elrendezés alapjai

A csomópont formája `{"type": ..., ...}`. A kötegekhez `children` is tartozik. A típusok a következők: `vstack`, `hstack`, `zstack`, `text`, `symbol` (egy SF Symbol neve), `image` (fájlútvonal, a Cove másolja és lekicsinyíti a képet), `spacer`, `divider`, `date` (élő visszaszámlálás vagy relatív idő), `gauge`, `progress`, `button` és `link`. Minden csomópont fogadja a `padding`, `frame`, `background`, `cornerRadius`, `opacity` és `foreground` mezőket. A színek megadhatók `#RRGGBB` formában vagy névvel, például `blue`, `secondary` vagy `accent`. A színlista színátmenetet ad.

A JSX-ben a típusok azonos tulajdonságú komponensek: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (a `date` megfelelője), `Gauge`, `Progress`, `Button` és `Link`.

A különböző méretekhez add meg a `families` mezőt ilyen formában: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Amelyik mérethez nincs külön csomópont, az a `content` tartalmát használja. A teljes lista az [extension.widget.set](../reference/extension.md#extension.widget.set) leírásában található.

## Korlátok

- Widgetenként legfeljebb 500 csomópont, 24 szintnyi egymásba ágyazás, 256 KB elrendezés és 10 kép használható. A korlát túllépésekor `invalid-input` hibát kapsz.
- A frissítőszkript nagyjából `minutes` percenként fut (legalább 15 perc). A tényleges időpontot az iOS határozza meg, gyakran későbbre.
- A widget csak akkor változik, amikor egy szkript meghívja a `set` metódust. Órához és visszaszámláláshoz használj `date` csomópontot, amely magától frissül.
- A gombról indított és a frissítőszkriptek ablak nélkül futnak. Az értesítések, a fájlok, a naptár és más felületet nem igénylő műveletek működnek. A `ui.*` metódusok, a választók és a haptikus visszajelzések nem érhetők el.

## Mi romolhat el?

- A widget azt írja, hogy nincs mit megjelenítenie. Futtasd egyszer a `show.py` szkriptet, majd szerkeszd a widgetet, és válaszd újra a `water` elemet.
- Koppintáskor semmi sem történik. A gomb `script` útvonalának a Cove mappájához képest létező fájlra kell mutatnia. A hibák megtekintéséhez próbáld ki a terminálban a `python3 water/add.py` parancsot.
- Az `invalid-input` hiba akkor jelentkezik, ha az azonosító betűkön, számjegyeken, `.`, `_` és `-` karaktereken kívül mást is tartalmaz, vagy az elrendezés túllépi valamelyik fenti korlátot. A hibaüzenet megmondja, melyikről van szó.

## Következő lépések

- A Cove példái között, a `cove-sdk` mappában található `widget_counter.py` egy egyfájlos számláló, amelynek +1 gombja ugyanazt a szkriptet futtatja. Ugyanott a `water_widget.tsx` ezt a widgetet egyetlen TSX-fájlban valósítja meg, a `countdown.mjs` pedig élő tevékenységet jelenít meg.
- Widgetek listázása és eltávolítása az [extension.widget.list](../reference/extension.md#extension.widget.list) és az [extension.widget.remove](../reference/extension.md#extension.widget.remove) metódussal.
- Emlékeztesd magad az ivásra napi értesítéssel. Lásd [A napod egyetlen reggeli értesítésben](morning-agenda.md).
- Az ablak nélküli futtatásról az [Alapfogalmak](../concepts.md) oldalon olvashatsz.

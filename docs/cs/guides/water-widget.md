# Widget pro pitný režim s tlačítkem

Skript pomocí `extension.widget.set` popíše rozložení widgetu a ten ho zobrazí na ploše. Jeho tlačítko spustí další skript, který přičte sklenici a widget překreslí bez otevření Cove.

## Co vytvoříte

Malý widget s kapkou, nápisem „5 z 8 sklenic“, ukazatelem průběhu a tlačítkem „+1 glass“. Každým klepnutím přidáte sklenici. Počet se každý den vynuluje.

## Co potřebujete

- Cove na iPhonu nebo iPadu. Widgety nevyžadují žádná oprávnění.
- Tři krátké soubory v podsložce `water` ve složce Cove (V mém iPhonu › Cove › water).

## Jak skriptové widgety fungují

- Skript odešle rozložení, které může obsahovat skupiny prvků, text, symboly, ukazatel průběhu a tlačítka. Cove rozložení uloží a widget „Cove Script“ ho vykreslí.
- Widget kvůli vykreslení skript nespouští. Zobrazuje poslední rozložení, dokud skript znovu nezavolá `set`.
- Tlačítko odkazuje na skript. Po klepnutí se skript spustí na pozadí a widget se pak překreslí.
- Skripty spuštěné tlačítkem nemohou nic zobrazit na obrazovce. Dialogy, výběry a další metody, které vyžadují otevřené Cove, skončí chybou `needs-foreground`.

<a id="in-python"></a>

## Skripty v Python

Soubor `water/water.py` udržuje počet sklenic a vykresluje widget:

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

Tlačítko spouští soubor `water/add.py`:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

Skript `water/show.py` vykreslí widget, aniž by přičetl sklenici. Prvním spuštěním widget vytvoříte. Výše uvedené nastavení `refresh` skript spustí také přibližně každou hodinu, takže nový den začíná od nuly.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Skripty v Node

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

## Skripty v TypeScript s JSX

V souboru `.tsx` můžete rozložení zapsat pomocí JSX. Komponenty `VStack`, `Symbol`, `Text`, `Progress`, `Button` a další pocházejí z modulu `cove`. Každá vytvoří stejný typ uzlu jako výše. Například `<Text size={18}>Hi</Text>` odpovídá uzlu `{ type: 'text', text: 'Hi', size: 18 }`. Editor doplňuje vlastnosti komponent a označuje chyby.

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

Jak tady JSX funguje:

- První řádek `/** @jsxImportSource cove */` říká TypeScript a editoru, že JSX v souboru slouží k tvorbě rozložení widgetů. Cove i bez něj spustí soubor `.tsx`, který importuje `cove` a nezmiňuje React, ale editor zobrazí chyby. Pro celou složku přidejte do jejího souboru `tsconfig.json` nastavení `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}`.
- Text uvnitř `<Text>` tvoří jeho obsah. Text uvnitř `<Button>` nebo `<Link>` tvoří popisek. Ostatní vnořené prvky určují vzhled.
- Text ve skupině se změní na textový uzel. Hodnoty `null`, `false` a `undefined` se vynechávají, takže funguje i `{done && <Text>Done</Text>}`. Seznamy z `map` se rozbalí na jednotlivé položky.
- Vlastní komponenty jsou funkce, které vracejí uzel, například `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX můžete kombinovat s objekty. Vnořený prvek může být například `{ type: 'divider' }`. V souboru `.mjs` bez JSX zavolejte komponentu přímo, například `Text({ children: 'Hi' })`.
- Uzlu `date` odpovídá `DateText`, takže můžete dál používat vestavěné `Date` z JavaScriptu. Komponenta `Symbol` v souboru překryje vestavěné `Symbol`. Pokud potřebujete obojí, importujte komponentu pod jiným názvem pomocí `import { Symbol as Icon } from 'cove'`.

## Přidání na plochu

1. V Cove jednou spusťte `water/show.py` (nebo `water/show.mjs`, `water/show.ts`). Klepněte na Run nebo v terminálu ve složce Cove zadejte `python3 water/show.py`.
2. Podržte prst na ploše, klepněte na Upravit a pak na Přidat widget. Najděte Cove a vyberte **Cove Script**. Zvolte malou velikost a widget přidejte.
3. Podržte prst na novém widgetu a klepněte na Upravit widget. Vyberte **water**.
4. Klepněte na „+1 glass“. Po chvíli se číslo zvýší.

Cesty ke skriptům v rozložení (`script` u tlačítka a `refresh`) jsou relativní vůči složce Cove nebo absolutní.

## Základy rozložení

Uzel má tvar `{"type": ..., ...}`. Skupiny používají `children` pro vnořené prvky. K dispozici jsou typy `vstack`, `hstack`, `zstack`, `text`, `symbol` (název symbolu SF), `image` (cesta k souboru, který Cove zkopíruje a zmenší), `spacer`, `divider`, `date` (živý odpočet nebo relativní čas), `gauge`, `progress`, `button` a `link`. Každý uzel přijímá `padding`, `frame`, `background`, `cornerRadius`, `opacity` a `foreground`. Barvy zadejte jako `#RRGGBB` nebo názvem, například `blue`, `secondary` či `accent`. Seznam barev vytvoří přechod.

V JSX těmto typům odpovídají komponenty se stejnými vlastnostmi, tedy `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (pro `date`), `Gauge`, `Progress`, `Button` a `Link`.

Pro různé velikosti použijte `families` ve tvaru `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Velikost bez vlastního uzlu použije `content`. Úplný seznam najdete u [extension.widget.set](../reference/extension.md#extension.widget.set).

## Omezení

- Widget může mít nejvýše 500 uzlů, 24 úrovní zanoření, rozložení o velikosti 256 KB a 10 obrázků. Při překročení limitu se vrátí chyba `invalid-input`.
- Obnovovací skript se spouští přibližně v intervalu `minutes` (nejméně 15 minut). Skutečný čas určuje iOS a často obnovu spustí později.
- Widget se změní jen po volání `set`. Pro hodiny a odpočet použijte uzel `date`, který se aktualizuje sám.
- Skripty spuštěné tlačítkem nebo při obnově nemají okno. Fungují oznámení, soubory, kalendář a další metody bez interakce. Metody `ui.*`, výběry a haptická odezva nejsou dostupné.

## Když něco nefunguje

- Widget hlásí, že nemá co zobrazit. Jednou spusťte `show.py`, pak upravte widget a znovu vyberte `water`.
- Po klepnutí se nic neděje. Cesta `script` u tlačítka musí odkazovat na existující soubor relativně ke složce Cove. Spusťte v terminálu `python3 water/add.py` a podívejte se na případné chyby.
- `invalid-input` znamená, že identifikátor obsahuje jiné znaky než písmena, číslice, `.`, `_` a `-` nebo že rozložení překračuje některý z výše uvedených limitů. Zpráva uvede konkrétní příčinu.

## Co dál

- Ve složce `cove-sdk` mezi příklady v Cove najdete jednosouborový čítač `widget_counter.py`, jehož tlačítko +1 spouští stejný skript. Soubor `water_widget.tsx` obsahuje tento widget v jediném souboru TSX. Soubor `countdown.mjs` zobrazí živou aktivitu.
- Výpis a odebrání widgetů zajišťují metody [extension.widget.list](../reference/extension.md#extension.widget.list) a [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Pití si můžete připomínat denním oznámením podle návodu [Váš den v jednom ranním oznámení](morning-agenda.md).
- Další informace o spouštění bez okna najdete v části [Základní pojmy](../concepts.md).

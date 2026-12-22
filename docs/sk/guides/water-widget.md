# Widget s tlačidlom na sledovanie pitného režimu

Skript opíše rozloženie widgetu pomocou `extension.widget.set` a widget ho zobrazí na ploche. Jeho tlačidlo spustí ďalší skript, ktorý pripočíta pohár a widget prekreslí bez otvorenia aplikácie Cove.

## Čo vytvoríte

Malý widget s kvapkou, textom „5 z 8 pohárov“, ukazovateľom priebehu a tlačidlom „+1 pohár“. Každým klepnutím pripočítate pohár. Každý deň sa začína od nuly.

## Čo potrebujete

- Cove na iPhone alebo iPade. Widgety nepotrebujú žiadne povolenia.
- Tri krátke súbory v priečinku `water` v priečinku aplikácie Cove (Na mojom iPhone › Cove › water).

## Ako fungujú skriptové widgety

- Skript odošle rozloženie so zásobníkmi, textom, symbolmi, ukazovateľom priebehu a tlačidlami. Cove ho uloží a widget „Cove Script“ ho vykreslí.
- Widget pri vykresľovaní skript nespúšťa. Zobrazuje posledné rozloženie, kým skript znova nezavolá `set`.
- Tlačidlo odkazuje na skript. Klepnutím ho spustíte na pozadí a widget sa potom prekreslí.
- Skripty spustené tlačidlom nemôžu nič zobraziť na obrazovke. Dialógy, výbery a ďalšie metódy vyžadujúce otvorenú aplikáciu Cove zlyhajú s chybou `needs-foreground`.

<a id="in-python"></a>

## Skripty v Python

Skript `water/water.py` uchováva počet pohárov a vykresľuje widget.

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

Tlačidlo spúšťa skript `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

Skript `water/show.py` vykreslí widget bez pripočítania pohára. Spustite ho raz, aby sa widget vytvoril. Nastavenie `refresh` vyššie ho potom spúšťa približne raz za hodinu, takže nový deň začne od nuly.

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

V súbore `.tsx` môžete rozloženie zapísať pomocou JSX. Komponenty `VStack`, `Symbol`, `Text`, `Progress`, `Button` a ďalšie pochádzajú z `cove` a vytvárajú rovnaké uzly ako vyššie. Zápis `<Text size={18}>Hi</Text>` zodpovedá uzlu `{ type: 'text', text: 'Hi', size: 18 }`. Editor dopĺňa vlastnosti komponentov a označuje chyby.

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

Ako tu funguje JSX

- Prvý riadok `/** @jsxImportSource cove */` oznámi TypeScript a editoru, že JSX v súbore vytvára rozloženie widgetu. Cove spustí súbor `.tsx` aj bez tohto riadka, ak importuje `cove` a neodkazuje na React, editor však zobrazí chyby. Pre celý priečinok vložte `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` do súboru `tsconfig.json`.
- Text v `<Text>` je jeho obsah. Text v `<Button>` alebo `<Link>` je jeho názov. Ostatné podradené prvky určujú vzhľad.
- Text v zásobníku sa zmení na textový uzol. Hodnoty `null`, `false` a `undefined` sa vynechajú, takže zápis `{done && <Text>Done</Text>}` funguje. Zoznamy z `map` sa vložia bez vnorenia.
- Vlastné komponenty sú funkcie, ktoré vracajú uzol, napríklad `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX môžete kombinovať s objektmi. Podradený prvok môže byť napríklad `{ type: 'divider' }`. V súbore `.mjs` bez JSX volajte komponenty priamo pomocou `Text({ children: 'Hi' })`.
- Uzlu `date` zodpovedá `DateText`, takže vstavaný `Date` v JavaScripte funguje ďalej. `Symbol` v danom súbore prekryje vstavaný `Symbol` JavaScriptu. Ak potrebujete oba, importujte komponent pod iným názvom pomocou `import { Symbol as Icon } from 'cove'`.

## Pridanie na plochu

1. V aplikácii Cove raz spustite `water/show.py` (alebo `water/show.mjs`, `water/show.ts`). Klepnite na Spustiť alebo v termináli z priečinka aplikácie Cove zadajte `python3 water/show.py`.
2. Podržte prst na ploche, klepnite na Upraviť a potom na Pridať widget. Vyhľadajte Cove a vyberte **Cove Script**. Vyberte malú veľkosť a pridajte widget.
3. Podržte prst na novom widgete, klepnite na Upraviť widget a vyberte **water**.
4. Klepnite na „+1 glass“. Po chvíli sa počet zvýši.

Cesty k skriptom v rozložení (`script` tlačidla, `refresh`) môžu byť relatívne k priečinku aplikácie Cove alebo absolútne.

## Základy rozloženia

Uzol má tvar `{"type": ..., ...}`. Zásobníky používajú `children`. Dostupné typy sú `vstack`, `hstack`, `zstack`, `text`, `symbol` (názov symbolu zo SF Symbols), `image` (cesta k súboru, ktorý Cove skopíruje a zmenší), `spacer`, `divider`, `date` (živý odpočet alebo relatívny čas), `gauge`, `progress`, `button` a `link`. Každý uzol prijíma `padding`, `frame`, `background`, `cornerRadius`, `opacity` a `foreground`. Farby zadávajte vo formáte `#RRGGBB` alebo názvom, napríklad `blue`, `secondary` či `accent`. Zoznam farieb vytvorí farebný prechod.

V JSX týmto typom zodpovedajú komponenty s rovnakými vlastnosťami: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (pre `date`), `Gauge`, `Progress`, `Button` a `Link`.

Pre rôzne veľkosti použite `families` v tvare `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Veľkosť bez vlastného uzla použije `content`. Úplný zoznam nájdete v [extension.widget.set](../reference/extension.md#extension.widget.set).

## Obmedzenia

- Jeden widget môže mať najviac 500 uzlov, 24 úrovní vnorenia, 256 KB údajov rozloženia a 10 obrázkov. Pri prekročení limitu sa zobrazí chyba `invalid-input`.
- Obnovovací skript sa spúšťa približne každých `minutes` minút (najmenej 15). Presný čas určuje iOS a často ho posunie na neskôr.
- Widget sa zmení až po zavolaní `set`. Na hodiny a odpočty použite uzol `date`, ktorý sa aktualizuje sám.
- Skripty tlačidiel aj obnovovacie skripty bežia bez okna. Fungujú hlásenia, súbory, kalendár a ďalšie metódy na pozadí. Volania `ui.*`, výbery a haptika vyžadujú popredie.

## Čo sa môže pokaziť

- Widget nemá čo zobraziť. Raz spustite `show.py`, potom upravte widget a znova vyberte `water`.
- Po klepnutí sa nič nedeje. Cesta `script` tlačidla musí smerovať na existujúci súbor a byť relatívna k priečinku aplikácie Cove. Skúste v termináli spustiť `python3 water/add.py`, aby ste videli prípadné chyby.
- `invalid-input` znamená, že identifikátor obsahuje aj iné znaky než písmená, číslice, `.`, `_` a `-` alebo že rozloženie prekračuje niektorý z limitov vyššie. Správa uvedie podrobnosti.

## Ďalšie kroky

- Verziu v jednom súbore nájdete v príkladoch aplikácie Cove v priečinku `cove-sdk`. V počítadle `widget_counter.py` tlačidlo +1 spúšťa ten istý skript. Súbor `water_widget.tsx` obsahuje tento widget v jednom súbore TSX. Skript `countdown.mjs` zobrazí živú aktivitu.
- Na zobrazenie zoznamu a odstránenie widgetov použite [extension.widget.list](../reference/extension.md#extension.widget.list) a [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Nastavte si denné hlásenie, ktoré vám pripomenie pitie. Pozrite si [Váš deň v jednom rannom hlásení](morning-agenda.md).
- Ďalšie informácie o spúšťaní bez okna nájdete v časti [Základné pojmy](../concepts.md).

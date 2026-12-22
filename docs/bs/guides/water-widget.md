# Widget za praćenje unosa vode s dugmetom

Skripta opisuje raspored widgeta pomoću `extension.widget.set`. Widget ga prikazuje na početnom ekranu, a dugme pokreće drugu skriptu koja doda čašu i ponovo prikaže widget bez otvaranja aplikacije Cove.

## Šta ćete napraviti

Mali widget s kapljicom, tekstom „5 od 8 čaša“, trakom napretka i dugmetom „+1 čaša“. Svaki dodir dodaje jednu čašu. Brojanje se svaki dan vraća na nulu.

## Šta vam treba

- Cove na iPhone ili iPad uređaju. Widgetima nisu potrebne dozvole.
- Tri kratke datoteke u mapi `water` unutar mape aplikacije Cove (Na mojem iPhoneu › Cove › water).

## Kako rade widgeti koje pokreću skripte

- Skripta šalje raspored sa skupinama elemenata, tekstom, simbolima, trakom napretka i dugmadima. Cove ga sprema, a widget „Cove Script“ prikazuje.
- Widget prikazuje posljednji raspored sve dok neka skripta ponovo ne pozove `set`. Za sam prikaz ne pokreće vašu skriptu.
- Dugme navodi skriptu. Dodir pokreće skriptu u pozadini, a zatim se widget ponovo prikazuje.
- Skripte pokrenute dugmetom rade bez prikaza na ekranu. Dijalozi, odabir i druge metode koje zahtijevaju otvoren Cove vraćaju grešku `needs-foreground`.

<a id="in-python"></a>

## Skripte u jeziku Python

`water/water.py` čuva broj čaša i iscrtava widget:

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

Dugme pokreće `water/add.py`:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` prikazuje widget bez dodavanja čaše. Pokrenite je jednom da napravite widget. Postavka `refresh` iznad pokreće je otprilike svakog sata, tako da novi dan počinje od nule.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Skripte u Node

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

## Skripte u TypeScriptu s JSX-om

U datoteci `.tsx` raspored možete napisati kao JSX. Komponente `VStack`, `Symbol`, `Text`, `Progress`, `Button` i ostale dolaze iz modula `cove` i stvaraju iste čvorove kao iznad. Tako `<Text size={18}>Hi</Text>` odgovara zapisu `{ type: 'text', text: 'Hi', size: 18 }`. Uređivač automatski dopunjava njihova svojstva i označava greške.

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

Kako JSX ovdje radi:

- Prvi red, `/** @jsxImportSource cove */`, govori jeziku TypeScript i uređivaču da JSX u ovoj datoteci definira rasporede widgeta. Cove može pokrenuti i datoteku `.tsx` bez tog reda ako uvozi `cove` i ne spominje React, ali će uređivač prikazati greške. Da to postavite za cijelu mapu, dodajte `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` u njen `tsconfig.json`.
- Tekst unutar `<Text>` njegov je sadržaj. Tekst unutar `<Button>` ili `<Link>` služi kao naslov, a ostali podređeni elementi određuju izgled.
- Tekst u skupini postaje tekstualni čvor. Vrijednosti `null`, `false` i `undefined` se izostavljaju, pa izraz `{done && <Text>Done</Text>}` radi. Ugniježđene liste iz `map` spajaju se u jednu listu.
- Vlastite komponente pišete kao funkcije koje vraćaju čvor, npr. `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX i objekte možete kombinirati, pa podređeni element može biti `{ type: 'divider' }`. U datoteci `.mjs` bez JSX-a pozovite komponentu kao funkciju, npr. `Text({ children: 'Hi' })`.
- Za čvor `date` koristi se `DateText`, pa ugrađeni `Date` u JavaScriptu i dalje radi. `Symbol` u toj datoteci zaklanja ugrađeni `Symbol` iz JavaScripta. Ako trebate oba, uvezite ga pod drugim imenom, npr. `import { Symbol as Icon } from 'cove'`.

## Dodavanje na početni ekran

1. Jednom pokrenite `water/show.py` (ili `water/show.mjs`, `water/show.ts`) u Cove. Dodirnite Run ili u terminalu, iz mape aplikacije Cove, unesite `python3 water/show.py`.
2. Dodirnite i držite početni ekran, dodirnite Uredi, pa Dodaj widget. Pronađite Cove i odaberite **Cove Script**. Odaberite malu veličinu i dodajte widget.
3. Dodirnite i držite novi widget, pa dodirnite Uredi widget. Odaberite **water**.
4. Dodirnite „+1 glass“. Broj će se povećati nakon trenutka.

Putanje do skripti u rasporedu (`script` dugmeta i `refresh`) mogu biti relativne u odnosu na mapu aplikacije Cove ili apsolutne.

## Osnove rasporeda

Čvor je `{"type": ..., ...}`, uz `children` za skupine. Dostupni su `vstack`, `hstack`, `zstack`, `text`, `symbol` (naziv simbola iz SF Symbols), `image` (putanja datoteke koju Cove kopira i smanjuje), `spacer`, `divider`, `date` (odbrojavanje uživo ili relativno vrijeme), `gauge`, `progress`, `button` i `link`. Svaki čvor prihvata `padding`, `frame`, `background`, `cornerRadius`, `opacity` i `foreground`. Boja može biti u formatu `#RRGGBB` ili imati naziv poput `blue`, `secondary` ili `accent`. Lista boja daje gradijent.

U JSX-u su tipovi komponente s istim svojstvima. To su `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (za `date`), `Gauge`, `Progress`, `Button` i `Link`.

Za različite veličine navedite `families` u obliku `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Veličina bez vlastitog čvora koristi `content`. Potpuni popis je u dokumentaciji za [extension.widget.set](../reference/extension.md#extension.widget.set).

## Ograničenja

- Najviše 500 čvorova, 24 nivoa dubine, 256 KB za raspored i 10 slika po widgetu. Veći rasporedi vraćaju `invalid-input`.
- Skripta za osvježavanje pokreće se otprilike svakih `minutes` minuta (najmanje 15). Stvarni trenutak određuje iOS, često kasnije.
- Widget se mijenja samo kad skripta pozove `set`. Za satove i odbrojavanje koristite čvor `date`, koji se sam ažurira.
- Skripte dugmadi i osvježavanja rade bez prozora. Dostupne su obavijesti, datoteke, kalendar i druge metode koje rade u pozadini. `ui.*`, odabir i dodirne povratne informacije nisu dostupni.

## Mogući problemi

- Ako widget kaže da nema šta prikazati, jednom pokrenite `show.py`, uredite widget i ponovo odaberite `water`.
- Ako se ništa ne dogodi na dodir, putanja `script` na dugmetu mora voditi do postojeće datoteke u odnosu na mapu aplikacije Cove. Pokrenite `python3 water/add.py` u terminalu da vidite greške.
- `invalid-input` znači da identifikator sadrži znakove osim slova, cifara, `.`, `_` i `-` ili da raspored prelazi neko od navedenih ograničenja. U poruci piše o čemu je riječ.

## Sljedeći koraci

- Verzije u jednoj datoteci nalaze se u mapi `cove-sdk` među primjerima u Cove. `widget_counter.py` je brojač čije dugme +1 pokreće istu skriptu, a `water_widget.tsx` je ovaj widget u jednoj TSX datoteci. `countdown.mjs` prikazuje Aktivnost uživo.
- Za prikaz liste i uklanjanje widgeta koristite [extension.widget.list](../reference/extension.md#extension.widget.list) i [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Za dnevni podsjetnik da popijete vodu pogledajte [Vaš dan u jednoj jutarnjoj obavijesti](morning-agenda.md).
- Više o izvršavanju bez prozora pročitajte u [Osnovnim pojmovima](../concepts.md).

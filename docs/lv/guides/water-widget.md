# Ūdens uzskaites logrīks ar pogu

Skripts apraksta logrīka izkārtojumu ar `extension.widget.set`; logrīks to parāda sākuma ekrānā, un tā poga palaiž citu skriptu, kas pieskaita glāzi un pārzīmē logrīku, neatverot Cove.

## Ko jūs izveidosiet

Nelielu logrīku: pilienu, "5 of 8 glasses", progresa joslu un "+1 glass" pogu. Katrs pieskāriens pieskaita glāzi. Uzskaite katru dienu sākas no jauna.

## Kas jums būs nepieciešams

- Cove jūsu iPhone vai iPad ierīcē. Atļaujas nav vajadzīgas: logrīkiem tās nav nepieciešamas.
- Trīs īsi faili mapē `water` Cove mapē (Manā iPhone › Cove › water).

## Kā darbojas skriptu logrīki

- Jūsu skripts nosūta izkārtojumu: kaudzes, tekstu, simbolus, progresa joslu, pogas. Cove to saglabā, un "Cove Script" logrīks to uzzīmē.
- Logrīks nepalaiž jūsu skriptu, lai uzzīmētu sevi. Tas rāda pēdējo izkārtojumu, līdz skripts atkal izsauc `set`.
- Poga norāda uz skriptu. Pieskaroties tai, šis skripts tiek palaists fonā, un pēc tam logrīks tiek uzzīmēts no jauna.
- Skripti, kas tiek palaisti no pogas, nevar neko parādīt ekrānā: dialoglodziņi, atlasītāji un citas metodes, kas darbojas tikai atvērtā Cove, neizdodas ar `needs-foreground`.

<a id="in-python"></a>

## Skripti Python valodā

`water/water.py` uztur uzskaiti un zīmē logrīku:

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

`water/add.py` ir tas, ko palaiž poga:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` uzzīmē logrīku bez skaitīšanas. Jūs to palaižat vienreiz, lai izveidotu logrīku; augstāk norādītais `refresh` arī palaiž to aptuveni reizi stundā, lai jauna diena sāktos ar nulli.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Skripti Node vidē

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

## Skripti TypeScript valodā ar JSX

Failā `.tsx` izkārtojumu varat rakstīt kā JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` un pārējie nāk no `cove`, un katrs no tiem izveido tādu pašu mezglu kā augstāk: `<Text size={18}>Hi</Text>` ir `{ type: 'text', text: 'Hi', size: 18 }`. Redaktors pabeidz to rekvizītus un atzīmē kļūdas.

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

Kā šeit darbojas JSX:

- Pirmā rinda, `/** @jsxImportSource cove */`, norāda TypeScript un redaktoram, ka JSX šajā failā veido logrīku izkārtojumus. Bez tās Cove tik un tā palaiž `.tsx` failu, kas importē `cove` un nepiemin React, taču redaktors rāda kļūdas. Visai mapei ievietojiet `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` tās failā `tsconfig.json`.
- Teksts iekš `<Text>` ir tā teksts. Teksts iekš `<Button>` vai `<Link>` ir tā nosaukums; citi bērni nosaka tā izskatu.
- Teksts kaudzē kļūst par teksta mezglu. `null`, `false` un `undefined` tiek izlaisti, tāpēc `{done && <Text>Done</Text>}` darbojas. Saraksti no `map` tiek saplacināti.
- Jūsu pašu komponentes ir funkcijas, kas atgriež mezglu: `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX un objektus var jaukt: bērns var būt `{ type: 'divider' }`. Failā `.mjs` bez JSX izsauciet komponentes: `Text({ children: 'Hi' })`.
- Mezgls `date` ir `DateText`, lai JavaScript iebūvētais `Date` joprojām darbotos. `Symbol` šajā failā aizsedz JavaScript iebūvēto `Symbol`; importējiet to ar citu nosaukumu, ja jums nepieciešami abi: `import { Symbol as Icon } from 'cove'`.

## Novietojiet to sākuma ekrānā

1. Palaidiet `water/show.py` (vai `water/show.mjs`, `water/show.ts`) vienreiz lietotnē Cove: pieskarieties Palaist vai terminālī no Cove mapes ierakstiet `python3 water/show.py`.
2. Pieskarieties un turiet sākuma ekrānu, pieskarieties Rediģēt, pēc tam Pievienot logrīku. Atrodiet Cove un izvēlieties **Cove Script**. Izvēlieties mazo izmēru un pievienojiet to.
3. Pieskarieties un turiet jauno logrīku un pieskarieties Rediģēt logrīku. Izvēlieties **water**.
4. Pieskarieties "+1 glass". Skaitlis pēc brīža palielināsies.

Skriptu ceļi izkārtojumā (pogas `script`, `refresh`) ir relatīvi pret Cove mapi vai absolūti.

## Izkārtojuma pamati

Mezgls ir `{"type": ..., ...}` ar `children` kaudzēm. Tipi: `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbol nosaukums), `image` (faila ceļš; Cove to nokopē un samazina), `spacer`, `divider`, `date` (tiešraides atskaite vai relatīvais laiks), `gauge`, `progress`, `button` un `link`. Katrs mezgls pieņem `padding`, `frame`, `background`, `cornerRadius`, `opacity` un `foreground`. Krāsas ir `#RRGGBB` vai nosaukumi, piemēram, `blue`, `secondary` vai `accent`; krāsu saraksts ir gradients.

JSX sintaksē tipi ir komponentes ar tiem pašiem rekvizītiem: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (priekš `date`), `Gauge`, `Progress`, `Button` un `Link`.

Dažādiem izmēriem norādiet `families`: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Izmērs bez sava mezgla izmanto `content`. Pilns saraksts ir pieejams sadaļā [extension.widget.set](../reference/extension.md#extension.widget.set).

## Ierobežojumi

- Ne vairāk kā 500 mezglu, 24 līmeņu dziļums, 256 KB izkārtojuma un 10 attēli vienā logrīkā. Lielāki izkārtojumi neizdodas ar `invalid-input`.
- Atsvaidzināšanas skripts tiek palaists aptuveni ik pēc `minutes` (vismaz 15). iOS izlemj reālo laiku, bieži vien vēlāk.
- Logrīks mainās tikai tad, kad skripts izsauc `set`. Pulksteņiem un atskaitēm izmantojiet `date` mezglu: tas atjauninās pats.
- Pogu un atsvaidzināšanas skriptiem nav loga. Paziņojumi, faili, kalendārs un citas klusās metodes darbojas; `ui.*`, atlasītāji un haptika nedarbojas.

## Kas var noiet greizi

- Logrīks rāda, ka tam nav ko parādīt: palaidiet `show.py` vienreiz, pēc tam rediģējiet logrīku un vēlreiz izvēlieties `water`.
- Pieskaroties nekas nenotiek: pogas `script` ceļam ir jānorāda uz esošu failu relatīvi pret Cove mapi. Lai redzētu kļūdas, terminālī izmēģiniet `python3 water/add.py`.
- `invalid-input`: id satur rakstzīmes, kas nav burti, cipari, `.`, `_` un `-`, vai arī izkārtojums pārkāpj kādu no iepriekš minētajiem ierobežojumiem. Ziņojums norāda, kuru.

## Nākamie soļi

- Viena faila versija: `widget_counter.py` Cove piemēru mapē `cove-sdk` — skaitītājs, kura +1 poga palaiž to pašu skriptu; `water_widget.tsx` turpat ir šis logrīks vienā TSX failā. `countdown.mjs` parāda Tiešraides aktivitāti.
- Logrīku saraksts un noņemšana: [extension.widget.list](../reference/extension.md#extension.widget.list) un [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Atgādiniet sev padzerties ar ikdienas paziņojumu: skatiet [Jūsu diena vienā rīta paziņojumā](morning-agenda.md).
- Vairāk par darbību bez loga: [Koncepti](../concepts.md).

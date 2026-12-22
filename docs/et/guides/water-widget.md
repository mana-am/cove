# Nupuga veeklaaside loendur

Skript kirjeldab vidina paigutust meetodiga `extension.widget.set`. Vidin kuvab selle avakuval ja selle nupp käivitab Cove’i avamata teise skripti, mis lisab ühe klaasi ja joonistab vidina uuesti.

## Mida lood

Väikesel vidinal on veetilk, tekst „5 klaasi 8-st“, edenemisriba ja nupp „+1 klaas“. Iga puudutus lisab ühe klaasi. Iga päev algab loendus nullist.

## Mida vajad

- Cove iPhone’is või iPadis. Vidinad ei vaja juurdepääsulube.
- Kolm lühikest faili Cove’i kausta alamkaustas `water`) (Minu iPhone’is › Cove › water).

## Kuidas skriptividinad töötavad

- Skript saadab paigutuse, kuhu kuuluvad virnad, tekst, sümbolid, edenemisriba ja nupud. Cove salvestab paigutuse ja vidin „Cove Script“ joonistab selle.
- Vidin kuvab viimati saadud paigutust seni, kuni skript kutsub uuesti välja `set`. Vidin ise joonistamiseks skripti ei käivita.
- Nupp viitab skriptile. Puudutamisel käivitub skript taustal ja seejärel joonistatakse vidin uuesti.
- Nupust käivitatud skript ei saa midagi ekraanile kuvada. Dialoogid, valijad ja muud avatud Cove’i nõudvad meetodid annavad vea `needs-foreground`.

<a id="in-python"></a>

## Skriptid Pythonis

`water/water.py` peab arvestust ja joonistab vidina:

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

Nupp käivitab skripti `water/add.py`:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` joonistab vidina loenduri väärtust muutmata. Käivita see vidina loomiseks üks kord. Ülal määratud `refresh` käivitab skripti umbes kord tunnis, nii et uus päev algab nullist.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Skriptid Node’is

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

## Skriptid TypeScriptis koos JSX-iga

Failis `.tsx` saad paigutuse kirja panna JSX-is. `VStack`, `Symbol`, `Text`, `Progress`, `Button` ja teised komponendid tulevad moodulist `cove`. Igaüks neist loob samasuguse sõlme nagu eespool. Näiteks `<Text size={18}>Hi</Text>` vastab sõlmele `{ type: 'text', text: 'Hi', size: 18 }`. Redaktor pakub nende atribuutide automaatlõpetust ja märgib vead.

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

Kuidas JSX siin töötab:

- Esimene rida `/** @jsxImportSource cove */` ütleb TypeScriptile ja redaktorile, et faili JSX kirjeldab vidina paigutust. Selle reata käivitab Cove ikka `.tsx`-faili, mis impordib mooduli `cove` ja kus Reacti ei mainita, kuid redaktor kuvab vigu. Kogu kausta jaoks lisa `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` kausta faili `tsconfig.json`.
- Elemendis `<Text>` olev tekst kuvatakse tekstina. Elemendis `<Button>` või `<Link>` olev tekst on selle pealkiri. Muud alamelemendid määravad välimuse.
- Virnas olev tekst muutub tekstisõlmeks. `null`, `false` ja `undefined` jäetakse vahele, seega `{done && <Text>Done</Text>}` töötab. Meetodi `map` loodud loendid tasandatakse.
- Sinu komponendid on funktsioonid, mis tagastavad sõlme, näiteks `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX-i ja objekte saab kombineerida. Alamelement võib olla `{ type: 'divider' }`. JSX-ita `.mjs`-failis kutsu komponent otse välja, näiteks `Text({ children: 'Hi' })`.
- Sõlme `date` komponent on `DateText`, nii et JavaScripti enda `Date` jääb kasutatavaks. `Symbol` varjab failis JavaScripti enda `Symbol`-it. Kui vajad mõlemat, impordi komponent teise nimega: `import { Symbol as Icon } from 'cove'`.

## Lisa vidin avakuvale

1. Käivita Cove’is üks kord `water/show.py` (või `water/show.mjs`, `water/show.ts`). Puuduta käivitusnuppu või sisesta Cove’i kaustas terminali `python3 water/show.py`.
2. Hoia sõrme avakuval, puuduta valikut Muuda ja seejärel Lisa vidin. Leia Cove ja vali **Cove Script**. Vali väike suurus ja lisa vidin.
3. Hoia sõrme uuel vidinal ja puuduta valikut Muuda vidinat. Vali **water**.
4. Puuduta nuppu „+1 klaas“. Hetke pärast suureneb arv ühe võrra.

Paigutuses olevad skriptiteed (nupu `script` ja `refresh`) algavad Cove’i kaustast või on absoluutsed.

## Paigutuse alused

Sõlm on `{"type": ..., ...}` ja virnadel on lisaks `children`. Tüübid on `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbolsi sümboli nimi), `image` (failitee, millelt Cove kopeerib pildi ja vähendab seda), `spacer`, `divider`, `date` (jooksev loendus või suhteline aeg), `gauge`, `progress`, `button` ja `link`. Iga sõlm toetab atribuute `padding`, `frame`, `background`, `cornerRadius`, `opacity` ja `foreground`. Värvid on kujul `#RRGGBB` või nimed nagu `blue`, `secondary` või `accent`. Värviloend loob värviülemineku.

JSX-is vastavad tüüpidele samade atribuutidega komponendid `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (tüübile `date`), `Gauge`, `Progress`, `Button` ja `Link`.

Eri suuruste jaoks määra `families`, näiteks `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Kui suurusel puudub oma sõlm, kasutatakse välja `content`. Täielik loend on meetodi [extension.widget.set](../reference/extension.md#extension.widget.set) kirjelduses.

## Piirangud

- Vidina kohta on lubatud kuni 500 sõlme, 24 pesastustaset, 256 KB paigutusandmeid ja 10 pilti. Piirangu ületamisel tagastatakse `invalid-input`.
- Värskendusskript käivitub umbes iga `minutes` minuti järel (vähemalt 15). Tegeliku aja määrab iOS ja käivitus võib toimuda hiljem.
- Vidin muutub ainult siis, kui skript kutsub välja `set`. Kellade ja loenduste jaoks kasuta sõlme `date`, mis värskendub ise.
- Nupu- ja värskendusskriptid töötavad ilma aknata. Teavitused, failid, kalender ja muud kasutajaliidest mittevajavad meetodid töötavad. `ui.*`, valijad ja haptiline tagasiside pole saadaval.

## Kui midagi läheb valesti

- Vidin ütleb, et kuvada pole midagi. Käivita `show.py` üks kord, seejärel muuda vidinat ja vali uuesti `water`.
- Puudutamisel ei juhtu midagi. Nupu `script`-tee peab viitama olemasolevale failile ja algama Cove’i kaustast. Vigade nägemiseks proovi terminalis käsku `python3 water/add.py`.
- `invalid-input` tähendab, et identifikaatoris on peale tähtede, numbrite, `.`, `_` ja `-` muid märke või paigutus ületab mõnda eespool nimetatud piirangut. Veateade täpsustab põhjust.

## Järgmised sammud

- Cove’i näidete kaustas `cove-sdk` on ühe faili versioon `widget_counter.py`, kus loenduri +1 nupp käivitab sama skripti. Samas asuv `water_widget.tsx` sisaldab seda vidinat ühes TSX-failis. `countdown.mjs` kuvab reaalajategevuse.
- Vidinate loendi kuvamiseks ja nende eemaldamiseks kasuta meetodeid [extension.widget.list](../reference/extension.md#extension.widget.list) ja [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Tuleta endale iga päev teavitusega vee joomist meelde. Vaata juhendit [Sinu päev ühes hommikuses teavituses](morning-agenda.md).
- Lisateavet aknata käitamise kohta leiad jaotisest [Põhimõisted](../concepts.md).

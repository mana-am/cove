# Un widget de hidratare cu buton

Un script definește aspectul widgetului cu `extension.widget.set`. Widgetul apare pe ecranul principal, iar butonul său rulează un alt script care adaugă un pahar și actualizează afișajul fără să deschidă Cove.

## Ce vei construi

Un widget mic cu o picătură, textul „5 din 8 pahare”, o bară de progres și un buton „+1 glass” (+1 pahar). Fiecare atingere adaugă un pahar. Numărătoarea pornește de la zero în fiecare zi.

## De ce ai nevoie

- Cove pe iPhone sau iPad. Widgeturile nu necesită permisiuni.
- Trei fișiere scurte în subdosarul `water` din dosarul Cove (Pe iPhone-ul meu › Cove › water).

## Cum funcționează widgeturile bazate pe scripturi

- Scriptul trimite structura widgetului, cu stive, text, simboluri, o bară de progres și butoane. Cove o salvează, iar widgetul „Cove Script” o afișează.
- Widgetul afișează ultima structură primită până când un script apelează din nou `set`. Pentru afișare, widgetul folosește structura salvată.
- Butonul indică scriptul de rulat. Când îl atingi, scriptul rulează în fundal, apoi widgetul se actualizează.
- Scripturile pornite de la un buton nu pot afișa nimic pe ecran. Dialogurile, selectoarele și celelalte metode care necesită ca aplicația Cove să fie deschisă returnează eroarea `needs-foreground`.

<a id="in-python"></a>

## Scripturile în Python

`water/water.py` ține evidența paharelor și afișează widgetul:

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

`water/add.py` este scriptul pe care îl rulează butonul:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` afișează widgetul fără să adauge vreun pahar. Rulează-l o dată pentru a crea widgetul. Setarea `refresh` de mai sus îl rulează apoi aproximativ o dată pe oră, astfel încât fiecare zi să înceapă de la zero.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Scripturile în Node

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

## Scripturile în TypeScript cu JSX

Într-un fișier `.tsx` poți descrie structura în JSX. Componentele `VStack`, `Symbol`, `Text`, `Progress`, `Button` și celelalte provin din `cove` și generează aceleași noduri ca mai sus. De exemplu, `<Text size={18}>Hi</Text>` corespunde nodului `{ type: 'text', text: 'Hi', size: 18 }`. Editorul completează proprietățile și semnalează greșelile.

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

Cum funcționează JSX aici:

- Prima linie, `/** @jsxImportSource cove */`, îi spune compilatorului TypeScript și editorului că JSX din acest fișier descrie structura unui widget. Fără ea, Cove rulează în continuare fișierele `.tsx` care importă `cove` și nu menționează React, dar editorul afișează erori. Pentru un dosar întreg, adaugă `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` în fișierul `tsconfig.json` al dosarului.
- Textul din `<Text>` este conținutul său. În `<Button>` sau `<Link>`, textul devine titlul, iar celelalte elemente copil îi definesc aspectul.
- Textul dintr-o stivă devine un nod de text. Valorile `null`, `false` și `undefined` sunt omise, astfel că `{done && <Text>Done</Text>}` funcționează. Listele rezultate din `map` sunt aplatizate.
- Poți scrie propriile componente ca funcții care returnează un nod, de exemplu `function Drop() { return <Symbol name="drop.fill" />; }`.
- Poți combina JSX cu obiecte. Un element copil poate fi `{ type: 'divider' }`. Într-un fișier `.mjs` fără JSX, apelează direct componentele, ca în `Text({ children: 'Hi' })`.
- Componenta pentru nodul `date` se numește `DateText`, astfel încât `Date` din JavaScript rămâne disponibil. Componenta `Symbol` ascunde simbolul nativ `Symbol` în acel fișier. Dacă ai nevoie de ambele, importă componenta sub alt nume, ca în `import { Symbol as Icon } from 'cove'`.

## Adaugă widgetul pe ecranul principal

1. Rulează o dată `water/show.py` (sau `water/show.mjs`, `water/show.ts`) în Cove. Atinge Run sau tastează `python3 water/show.py` în terminal, din dosarul Cove.
2. Ține apăsat pe ecranul principal, atinge Editați, apoi Adăugați un widget. Găsește Cove și alege **Cove Script**. Selectează dimensiunea mică și adaugă widgetul.
3. Ține apăsat pe noul widget și atinge Editați widgetul. Alege **water**.
4. Atinge „+1 glass”. Numărul crește după o clipă.

Căile către scripturi din structură (`script` pentru butoane, `refresh`) sunt relative la dosarul Cove sau absolute.

## Structura widgetului

Un nod are forma `{"type": ..., ...}`, cu `children` în cazul stivelor. Tipurile sunt `vstack`, `hstack`, `zstack`, `text`, `symbol` (numele unui simbol SF), `image` (o cale către un fișier pe care Cove îl copiază și îl micșorează), `spacer`, `divider`, `date` (o numărătoare inversă sau un timp relativ actualizat în timp real), `gauge`, `progress`, `button` și `link`. Fiecare nod acceptă `padding`, `frame`, `background`, `cornerRadius`, `opacity` și `foreground`. Culorile se scriu ca `#RRGGBB` sau cu nume precum `blue`, `secondary` ori `accent`. O listă de culori formează un gradient.

În JSX, tipurile sunt componente cu aceleași proprietăți, și anume `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (pentru `date`), `Gauge`, `Progress`, `Button` și `Link`.

Pentru dimensiuni diferite, specifică `families` în forma `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Dimensiunile fără nod propriu folosesc `content`. Lista completă se găsește la [extension.widget.set](../reference/extension.md#extension.widget.set).

## Limite

- Fiecare widget acceptă maximum 500 de noduri, 24 de niveluri de imbricare, 256 KB pentru structură și 10 imagini. Dacă depășești o limită, primești eroarea `invalid-input`.
- Scriptul de actualizare rulează aproximativ la fiecare `minutes` minute (minimum 15). iOS stabilește momentul efectiv, adesea mai târziu.
- Widgetul se schimbă numai când un script apelează `set`. Pentru ceasuri și numărători inverse, folosește un nod `date`, care se actualizează singur.
- Scripturile de buton și de actualizare rulează fără fereastră. Poți folosi notificările, fișierele, calendarul și alte metode care nu au nevoie de interfață. Metodele `ui.*`, selectoarele și feedbackul haptic nu sunt disponibile.

## Probleme posibile

- Widgetul spune că nu are nimic de afișat. Rulează o dată `show.py`, apoi editează widgetul și alege din nou `water`.
- Nu se întâmplă nimic când atingi butonul. Calea `script` a butonului trebuie să indice un fișier existent, relativ la dosarul Cove. Încearcă `python3 water/add.py` în terminal pentru a vedea erorile.
- `invalid-input` apare dacă identificatorul conține alte caractere decât litere, cifre, `.`, `_` și `-` sau dacă structura depășește una dintre limitele de mai sus. Mesajul indică problema.

## Pașii următori

- Pentru o variantă într-un singur fișier, găsești în subdosarul `cove-sdk` din exemplele Cove fișierul `widget_counter.py`, un contor al cărui buton +1 rulează același script. În același loc, `water_widget.tsx` implementează widgetul de aici într-un singur fișier TSX, iar `countdown.mjs` afișează o activitate live.
- Afișează lista de widgeturi și elimină-le cu [extension.widget.list](../reference/extension.md#extension.widget.list) și [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Trimite-ți o notificare zilnică pentru a-ți aminti să bei apă. Vezi [Ziua ta într-o singură notificare de dimineață](morning-agenda.md).
- Pentru mai multe detalii despre rularea fără fereastră, vezi [Concepte](../concepts.md).

# Ura zenbatzeko botoidun widgeta

Script batek widgetaren diseinua zehazten du `extension.widget.set` bidez, eta widgetak hasierako pantailan erakusten du. Botoia sakatzean, beste script batek baso bat gehitzen du eta widgeta berriro marrazten du, Cove ireki gabe.

## Zer sortuko duzu?

Widget txiki bat, ur-tanta batekin, «8 basotik 5» dioen testuarekin, aurrerapen-barra batekin eta «+1 baso» botoiarekin. Sakatze bakoitzean baso bat gehitzen da. Kontagailua egunero zerora itzultzen da.

## Zer behar duzu?

- Cove iPhone edo iPad gailuan. Widgetek ez dute baimenik behar.
- Hiru fitxategi labur Cove karpetako `water` karpetan (Nire iPhonean › Cove › water).

## Nola funtzionatzen dute script bidezko widgetek?

- Scriptak diseinua bidaltzen du, pilak, testua, ikurrak, aurrerapen-barra eta botoiak barne. Covek diseinua gordetzen du, eta «Cove Script» widgetak marrazten du.
- Widgetak gordetako azken diseinua erakusten du script batek berriro `set` deitu arte.
- Botoiak zer script exekutatu behar den adierazten du. Sakatzean, scripta atzeko planoan exekutatzen da, eta widgeta berriro marrazten da.
- Botoi bidez exekutatutako scriptek ezin dute ezer erakutsi pantailan. Elkarrizketa-koadroek, hautatzaileek eta Cove irekita egotea behar duten beste metodoek `needs-foreground` errorea ematen dute.

<a id="in-python"></a>

## Scriptak Pythonen

`water/water.py` fitxategiak kontagailua gordetzen eta widgeta marrazten du:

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

Botoiak `water/add.py` exekutatzen du:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` fitxategiak widgeta marrazten du, kontagailua handitu gabe. Exekutatu behin widgeta sortzeko. Goiko `refresh` ezarpenak ere gutxi gorabehera orduro exekutatzen du, egun berria zerotik hasteko.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Scriptak Noden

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

## Scriptak TypeScripten, JSXrekin

`.tsx` fitxategi batean, diseinua JSX bidez idatz dezakezu. `VStack`, `Symbol`, `Text`, `Progress`, `Button` eta gainerako osagaiak `cove` modulutik datoz. Bakoitzak goian ikusitako nodo bera sortzen du. Adibidez, `<Text size={18}>Hi</Text>` eta `{ type: 'text', text: 'Hi', size: 18 }` baliokideak dira. Editoreak propietateak osatzen ditu eta akatsak markatzen ditu.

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

Horrela funtzionatzen du JSXk script hauetan:

- Lehen lerroak, `/** @jsxImportSource cove */`, fitxategiko JSXak widgeten diseinuak sortzen dituela adierazten die TypeScripti eta editoreari. Lerro hori gabe ere, Covek exekuta dezake `cove` inportatzen duen eta React aipatzen ez duen `.tsx` fitxategia, baina editoreak erroreak erakutsiko ditu. Karpeta osoari aplikatzeko, jarri `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` karpeta horretako `tsconfig.json` fitxategian.
- `<Text>` barruko testua erakusten den testua da. `<Button>` edo `<Link>` barruko testua izenburua da. Gainerako ume-elementuek itxura zehazten dute.
- Pilako testua testu-nodo bihurtzen da. `null`, `false` eta `undefined` baztertu egiten dira, eta horregatik `{done && <Text>Done</Text>}` erabil daiteke. `map` bidezko zerrendak berdindu egiten dira.
- Zeure osagaiak nodo bat itzultzen duten funtzioak dira, adibidez `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX eta objektuak nahas ditzakezu. Ume-elementu bat `{ type: 'divider' }` izan daiteke. JSXrik gabeko `.mjs` fitxategi batean, deitu osagaiei funtzio gisa, adibidez `Text({ children: 'Hi' })`.
- `date` nodoa `DateText` da, JavaScripten `Date` erabilgarri egon dadin. `Symbol` osagaiak JavaScripten `Symbol` ezkutatzen du fitxategi horretan. Biak behar badituzu, inportatu osagaia beste izen batekin, adibidez `import { Symbol as Icon } from 'cove'`.

## Gehitu hasierako pantailan

1. Exekutatu behin `water/show.py` (edo `water/show.mjs`, `water/show.ts`) Coven. Sakatu Exekutatu, edo idatzi `python3 water/show.py` terminalean Cove karpetatik.
2. Eduki sakatuta hasierako pantaila, sakatu Editatu eta gero Gehitu widgeta. Bilatu Cove eta aukeratu **Cove Script**. Hautatu tamaina txikia eta gehitu.
3. Eduki sakatuta widget berria eta sakatu Editatu widgeta. Aukeratu **water**.
4. Sakatu «+1 glass». Handik gutxira zenbakia handituko da.

Diseinuko scripten bideak (botoi baten `script` edo `refresh`) Cove karpetarekiko erlatiboak edo absolutuak izan daitezke.

## Diseinuaren oinarriak

Nodo batek `{"type": ..., ...}` forma du, eta pilek `children` ere badute. Mota hauek daude: `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbols ikur baten izena), `image` (fitxategirako bidea, Covek irudia kopiatu eta txikitzen du), `spacer`, `divider`, `date` (eguneratzen den atzerako kontaketa edo denbora erlatiboa), `gauge`, `progress`, `button` eta `link`. Nodo guztiek `padding`, `frame`, `background`, `cornerRadius`, `opacity` eta `foreground` onartzen dituzte. Koloreak `#RRGGBB` formatuan edo `blue`, `secondary` edo `accent` gisako izenen bidez eman daitezke. Kolore-zerrenda batek gradientea sortzen du.

JSXn, mota horiek propietate berak dituzten osagaiak dira: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date` motarako), `Gauge`, `Progress`, `Button` eta `Link`.

Tamaina desberdinetarako, eman `families` balioa: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Nodo propiorik gabeko tamainek `content` erabiltzen dute. Zerrenda osoa [extension.widget.set](../reference/extension.md#extension.widget.set) atalean dago.

## Mugak

- Gehienez 500 nodo, 24 mailako sakonera, 256 KB diseinurako eta 10 irudi widget bakoitzeko. Muga gainditzen duten diseinuek `invalid-input` errorea ematen dute.
- Freskatze-scripta gutxi gorabehera `minutes` minutuan behin exekutatzen da (gutxienez 15). iOSek erabakitzen du noiz exekutatu, eta sarritan beranduago egiten du.
- Widgeta aldatzeko, script batek `set` deitu behar du. Erlojuetarako eta atzerako kontaketetarako, erabili berez eguneratzen den `date` nodo bat.
- Botoien eta freskatzearen scriptek ez dute leihorik. Jakinarazpenak, fitxategiak, egutegia eta pantailarik behar ez duten beste metodoak erabil daitezke. `ui.*`, hautatzaileak eta erantzun haptikoa ez dabiltza.

## Arazoak konpontzea

- Widgetak erakusteko ezer ez duela dio. Exekutatu `show.py` behin, editatu widgeta eta aukeratu berriro `water`.
- Sakatzean ez da ezer gertatzen. Botoiaren `script` bideak dagoen fitxategi batera eraman behar du, Cove karpetatik abiatuta. Probatu `python3 water/add.py` terminalean erroreak ikusteko.
- `invalid-input` agertzen bada, identifikatzaileak letrez, digituez, `.`, `_` eta `-` karaktereez bestelakoak ditu, edo diseinuak goiko mugaren bat gainditzen du. Mezuak arrazoia adierazten du.

## Hurrengo urratsak

- Coveko adibideen `cove-sdk` karpetan, `widget_counter.py` fitxategi bakarreko kontagailu bat da. +1 botoiak script bera exekutatzen du. Karpeta bereko `water_widget.tsx` fitxategiak widget hau TSX fitxategi bakarrean biltzen du. `countdown.mjs` fitxategiak zuzeneko jarduera bat erakusten du.
- Widgetak zerrendatu eta kentzeko, ikusi [extension.widget.list](../reference/extension.md#extension.widget.list) eta [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Eguneroko jakinarazpen batek ura edatea gogoraraz diezazun, ikusi [Zure eguna goizeko jakinarazpen batean](morning-agenda.md).
- Leiho gabe exekutatzeari buruzko informazio gehiago [Kontzeptuak](../concepts.md) atalean dago.

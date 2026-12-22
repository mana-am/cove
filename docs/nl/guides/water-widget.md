# Een widget met een knop om glazen water te tellen

Een script beschrijft de indeling met `extension.widget.set`. De widget toont die indeling op het beginscherm. Met de knop start je een ander script dat een glas bijtelt en de widget opnieuw tekent, zonder Cove te openen.

## Wat je maakt

Een kleine widget met een druppel, “5 van 8 glazen”, een voortgangsbalk en een knop “+1 glass”. Elke tik voegt een glas toe. De teller begint elke dag opnieuw.

## Wat je nodig hebt

- Cove op je iPhone of iPad. Widgets hebben geen toestemming nodig.
- Drie korte bestanden in de map `water` in de map van Cove (Op mijn iPhone › Cove › water).

## Hoe scriptwidgets werken

- Je script stuurt een indeling met stapels, tekst, symbolen, een voortgangsbalk en knoppen. Cove bewaart de indeling en de widget “Cove Script” tekent die.
- De widget voert je script niet uit om zichzelf te tekenen. Hij toont de laatste indeling totdat een script opnieuw `set` aanroept.
- Aan een knop koppel je een script. Als je op de knop tikt, draait dat script op de achtergrond. Daarna wordt de widget opnieuw getekend.
- Scripts die via een knop draaien, kunnen niets op het scherm tonen. Dialoogvensters, kiezers en andere methoden die een geopend Cove vereisen, geven de fout `needs-foreground`.

<a id="in-python"></a>

## De scripts in Python

`water/water.py` houdt de stand bij en tekent de widget:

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

De knop voert `water/add.py` uit:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` tekent de widget zonder een glas bij te tellen. Voer het één keer uit om de widget te maken. Met de bovenstaande instelling voor `refresh` draait het ook ongeveer elk uur, zodat elke nieuwe dag bij nul begint.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## De scripts in Node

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

## De scripts in TypeScript met JSX

In een `.tsx`-bestand kun je de indeling in JSX schrijven. `VStack`, `Symbol`, `Text`, `Progress`, `Button` en de andere componenten komen uit `cove`. Elke component maakt hetzelfde type knooppunt als hierboven. Zo komt `<Text size={18}>Hi</Text>` overeen met `{ type: 'text', text: 'Hi', size: 18 }`. De editor vult de props aan en markeert fouten.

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

Zo werkt JSX hier:

- De eerste regel, `/** @jsxImportSource cove */`, vertelt TypeScript en de editor dat de JSX in dit bestand een widgetindeling beschrijft. Zonder die regel voert Cove een `.tsx`-bestand dat `cove` importeert en nergens React noemt gewoon uit, maar de editor toont fouten. Voor een hele map zet je `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` in het bestand `tsconfig.json` van die map.
- Tekst binnen `<Text>` is de inhoud ervan. Tekst binnen `<Button>` of `<Link>` is het opschrift. Andere onderliggende elementen bepalen het uiterlijk.
- Tekst in een stapel wordt een tekstknooppunt. `null`, `false` en `undefined` worden overgeslagen, dus `{done && <Text>Done</Text>}` werkt. Lijsten uit `map` worden uitgevlakt.
- Je eigen componenten zijn functies die een knooppunt teruggeven, zoals `function Drop() { return <Symbol name="drop.fill" />; }`.
- Je kunt JSX en objecten combineren. Een onderliggend element kan bijvoorbeeld `{ type: 'divider' }` zijn. In een `.mjs`-bestand zonder JSX roep je de component rechtstreeks aan, bijvoorbeeld `Text({ children: 'Hi' })`.
- Het knooppunt `date` heet in JSX `DateText`, zodat je de ingebouwde `Date` van JavaScript kunt blijven gebruiken. `Symbol` krijgt in dat bestand voorrang op de ingebouwde `Symbol` van JavaScript. Heb je beide nodig, importeer de component dan onder een andere naam met `import { Symbol as Icon } from 'cove'`.

## Op het beginscherm zetten

1. Voer `water/show.py` (of `water/show.mjs`, `water/show.ts`) één keer uit in Cove. Tik op Run of typ `python3 water/show.py` in de terminal vanuit de map van Cove.
2. Houd het beginscherm ingedrukt, tik op Wijzig en vervolgens op Voeg widget toe. Zoek Cove en kies **Cove Script**. Kies het kleine formaat en voeg de widget toe.
3. Houd de nieuwe widget ingedrukt en tik op Wijzig widget. Kies **water**.
4. Tik op “+1 glass”. Het getal gaat even later omhoog.

Scriptpaden in een indeling (`script` van een knop of `refresh`) zijn relatief aan de map van Cove of absoluut.

## De indeling opbouwen

Een knooppunt heeft de vorm `{"type": ..., ...}`. Stapels gebruiken `children` voor de onderliggende elementen. De typen zijn `vstack`, `hstack`, `zstack`, `text`, `symbol` (de naam van een SF-symbool), `image` (een bestandspad, Cove kopieert en verkleint de afbeelding), `spacer`, `divider`, `date` (een aftelling die meeloopt of een relatieve tijd), `gauge`, `progress`, `button` en `link`. Elk knooppunt ondersteunt `padding`, `frame`, `background`, `cornerRadius`, `opacity` en `foreground`. Geef kleuren op als `#RRGGBB` of met namen zoals `blue`, `secondary` of `accent`. Een lijst met kleuren geeft een kleurverloop.

In JSX zijn de typen componenten met dezelfde props, namelijk `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (voor `date`), `Gauge`, `Progress`, `Button` en `Link`.

Gebruik voor verschillende formaten `families` met de vorm `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Een formaat zonder eigen knooppunt gebruikt `content`. De volledige lijst staat bij [extension.widget.set](../reference/extension.md#extension.widget.set).

## Limieten

- Per widget maximaal 500 knooppunten, 24 niveaus diep, 256 KB aan indeling en 10 afbeeldingen. Een grotere indeling geeft `invalid-input`.
- Een vernieuwingsscript draait ongeveer om de `minutes` minuten (minstens 15). iOS bepaalt het daadwerkelijke tijdstip en voert het script vaak later uit.
- De widget verandert alleen als een script `set` aanroept. Gebruik voor klokken en aftellingen een `date`-knooppunt, dat zichzelf bijwerkt.
- Scripts voor knoppen en vernieuwing hebben geen venster. Meldingen, bestanden, agenda en andere methoden zonder interactie werken. Methoden als `ui.*`, kiezers en voelbare feedback zijn niet beschikbaar.

## Als er iets misgaat

- De widget zegt dat er niets te tonen is. Voer `show.py` één keer uit, wijzig de widget en kies opnieuw `water`.
- Er gebeurt niets als je tikt. Het `script`-pad van de knop moet relatief aan de map van Cove naar een bestaand bestand verwijzen. Probeer `python3 water/add.py` in de terminal om eventuele fouten te zien.
- Bij `invalid-input` bevat de ID andere tekens dan letters, cijfers, `.`, `_` en `-`, of overschrijdt de indeling een limiet hierboven. De foutmelding geeft de oorzaak aan.

## Volgende stappen

- In de map `cove-sdk` bij de voorbeelden van Cove staat `widget_counter.py`, een teller in één bestand waarvan de knop +1 hetzelfde script uitvoert. In diezelfde map vind je deze widget in één TSX-bestand, `water_widget.tsx`. `countdown.mjs` toont een live activiteit.
- Toon of verwijder widgets met [extension.widget.list](../reference/extension.md#extension.widget.list) en [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Herinner jezelf eraan om water te drinken met een dagelijkse melding. Zie [Je dag in één ochtendmelding](morning-agenda.md).
- Lees meer over uitvoeren zonder venster in [Basisbegrippen](../concepts.md).

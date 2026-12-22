# Vesilasilaskuri, jossa on painike

Skripti määrittää widgetin asettelun metodilla `extension.widget.set`. Widget näkyy Koti-valikossa. Sen painike ajaa toisen skriptin, joka lisää laskuriin yhden lasin ja piirtää widgetin uudelleen avaamatta Covea.

## Mitä teet

Pienen widgetin, jossa on pisara, teksti ”5/8 lasia”, edistymispalkki ja painike ”+1 lasi”. Jokainen napautus lisää yhden lasin. Laskuri nollautuu päivittäin.

## Mitä tarvitset

- Coven iPhonessa tai iPadissa. Widgetit toimivat ilman käyttöoikeuksia.
- Kolme lyhyttä tiedostoa Coven kansion `water`-alikansiossa (Omassa iPhonessa › Cove › water).

## Näin skriptiwidgetit toimivat

- Skripti lähettää asettelun, jossa on pinoja, tekstiä, symboleja, edistymispalkki ja painikkeita. Cove tallentaa sen, ja ”Cove Script” -widget piirtää sen.
- Widget näyttää viimeksi tallennetun asettelun, kunnes jokin skripti kutsuu taas metodia `set`. Piirtäminen ei käynnistä skriptiä.
- Painike osoittaa skriptiin. Napautus ajaa skriptin taustalla, minkä jälkeen widget piirretään uudelleen.
- Painikkeesta ajetut skriptit eivät voi näyttää mitään näytöllä. Valintaikkunat, valitsimet ja muut Coven avaamista edellyttävät metodit palauttavat virheen `needs-foreground`.

<a id="in-python"></a>

## Skriptit Pythonilla

`water/water.py` pitää kirjaa laseista ja piirtää widgetin.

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

Painike ajaa skriptin `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` piirtää widgetin lisäämättä lasia laskuriin. Luo widget ajamalla skripti kerran. Yllä oleva `refresh` ajaa sen myös noin tunnin välein, joten jokainen päivä alkaa nollasta.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Skriptit Nodella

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

## Skriptit TypeScriptillä ja JSX:llä

Voit kirjoittaa `.tsx`-tiedoston asettelun JSX:llä. Komponentit `VStack`, `Symbol`, `Text`, `Progress`, `Button` ja muut tulevat moduulista `cove` ja luovat samanlaiset solmut kuin edellä. Esimerkiksi `<Text size={18}>Hi</Text>` vastaa solmua `{ type: 'text', text: 'Hi', size: 18 }`. Editori täydentää komponenttien ominaisuudet ja merkitsee virheet.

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

Näin JSX toimii tässä esimerkissä.

- Ensimmäinen rivi `/** @jsxImportSource cove */` kertoo TypeScriptille ja editorille, että tiedoston JSX kuvaa widgetin asettelua. Ilman sitäkin Cove ajaa `.tsx`-tiedoston, joka tuo moduulin `cove` ja jossa ei mainita Reactia, mutta editori näyttää virheitä. Voit määrittää asetuksen koko kansiolle lisäämällä `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` sen `tsconfig.json`-tiedostoon.
- Elementin `<Text>` sisällä oleva teksti näkyy widgetissä. Elementin `<Button>` tai `<Link>` sisällä oleva teksti on sen otsikko. Muut alielementit määräävät sen ulkoasun.
- Pinon tekstistä tulee tekstisolmu. Arvot `null`, `false` ja `undefined` ohitetaan, joten `{done && <Text>Done</Text>}` toimii. Funktion `map` tuottamat listat puretaan yksittäisiksi alielementeiksi.
- Omat komponenttisi ovat funktioita, jotka palauttavat solmun, esimerkiksi `function Drop() { return <Symbol name="drop.fill" />; }`.
- Voit yhdistää JSX:ää ja olioita. Alielementti voi olla esimerkiksi `{ type: 'divider' }`. Jos käytät `.mjs`-tiedostoa ilman JSX:ää, kutsu komponenttia suoraan, esimerkiksi `Text({ children: 'Hi' })`.
- Solmua `date` vastaa `DateText`, joten JavaScriptin oma `Date` on käytettävissä. `Symbol` peittää JavaScriptin oman `Symbol`-funktion kyseisessä tiedostossa. Jos tarvitset molempia, tuo komponentti toisella nimellä näin: `import { Symbol as Icon } from 'cove'`.

## Lisää widget Koti-valikkoon

1. Aja `water/show.py` (tai `water/show.mjs`, `water/show.ts`) kerran Covessa. Napauta Suorita tai kirjoita Coven kansiossa avattuun päätteeseen `python3 water/show.py`.
2. Pidä Koti-valikkoa painettuna, napauta Muokkaa ja sitten Lisää widget. Etsi Cove ja valitse **Cove Script**. Valitse pieni koko ja lisää widget.
3. Pidä uutta widgettiä painettuna ja napauta Muokkaa widgettiä. Valitse **water**.
4. Napauta ”+1 lasi”. Luku kasvaa hetken kuluttua.

Asettelun skriptipolut (painikkeen `script` ja `refresh`) ovat joko suhteessa Coven kansioon tai absoluuttisia.

## Asettelun perusteet

Solmu on `{"type": ..., ...}`, ja pinoissa on lisäksi `children`. Tyypit ovat `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbols -symbolin nimi), `image` (tiedostopolku, josta Cove kopioi kuvan ja pienentää sen), `spacer`, `divider`, `date` (päivittyvä lähtölaskenta tai suhteellinen aika), `gauge`, `progress`, `button` ja `link`. Kaikki solmut tukevat ominaisuuksia `padding`, `frame`, `background`, `cornerRadius`, `opacity` ja `foreground`. Värit annetaan muodossa `#RRGGBB` tai nimellä, kuten `blue`, `secondary` tai `accent`. Väriluettelo muodostaa liukuvärin.

JSX:ssä tyypit ovat samoja ominaisuuksia käyttäviä komponentteja: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (tyypille `date`), `Gauge`, `Progress`, `Button` ja `Link`.

Määritä eri kokojen solmut parametrissa `families`, esimerkiksi `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Jos koolle ei ole omaa solmua, käytetään arvoa `content`. Koko luettelo on metodin [extension.widget.set](../reference/extension.md#extension.widget.set) ohjeessa.

## Rajoitukset

- Widgetissä voi olla enintään 500 solmua, 24 sisäkkäistä tasoa, 256 kilotavua asettelutietoja ja 10 kuvaa. Rajan ylittyessä saat virheen `invalid-input`.
- Päivitysskripti ajetaan suunnilleen `minutes`-parametrin mukaisin välein (vähintään 15 minuuttia). iOS päättää todellisen ajan, joka on usein myöhäisempi.
- Widget muuttuu vasta, kun skripti kutsuu metodia `set`. Käytä kelloihin ja lähtölaskentoihin itsestään päivittyvää `date`-solmua.
- Painike- ja päivitysskriptit toimivat ilman ikkunaa. Ilmoitukset, tiedostot, kalenteri ja muut taustalla toimivat metodit ovat käytettävissä. `ui.*`, valitsimet ja tuntopalaute vaativat Coven avaamisen.

## Ongelmatilanteet

- Widget ilmoittaa, ettei sillä ole näytettävää. Aja `show.py` kerran, muokkaa sitten widgettiä ja valitse uudelleen `water`.
- Napautus ei tee mitään. Painikkeen `script`-polun on osoitettava olemassa olevaan tiedostoon Coven kansiosta käsin. Näet mahdolliset virheet ajamalla päätteessä komennon `python3 water/add.py`.
- `invalid-input` tarkoittaa, että tunnisteessa on muita merkkejä kuin kirjaimia, numeroita, `.`, `_` ja `-` tai että asettelu ylittää jonkin yllä mainituista rajoista. Tarkempi syy näkyy virheviestissä.

## Seuraavat vaiheet

- Kaikki yhdessä tiedostossa. Coven esimerkkien `cove-sdk`-kansiossa on `widget_counter.py`, jonka +1-painike ajaa saman laskuriskriptin. Samassa kansiossa `water_widget.tsx` toteuttaa tämän widgetin yhdessä TSX-tiedostossa. `countdown.mjs` näyttää Live-aktiviteetin.
- Listaa ja poista widgettejä metodeilla [extension.widget.list](../reference/extension.md#extension.widget.list) ja [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Muistuta itseäsi juomaan päivittäisellä ilmoituksella. Katso [Päiväsi yhdessä aamuilmoituksessa](morning-agenda.md).
- Lue lisää ajamisesta ilman ikkunaa kohdasta [Peruskäsitteet](../concepts.md).

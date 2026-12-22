# Un widget con un pulsante per contare i bicchieri d’acqua

Uno script definisce il layout del widget con `extension.widget.set`. Il widget lo mostra sulla schermata Home e il suo pulsante avvia un altro script che aggiunge un bicchiere e ridisegna il widget senza aprire Cove.

## Cosa realizzerai

Un piccolo widget con una goccia, la scritta «5 bicchieri su 8», una barra di avanzamento e un pulsante «+1 bicchiere». Ogni tocco aggiunge un bicchiere. Il conteggio riparte da zero ogni giorno.

## Cosa ti serve

- Cove su iPhone o iPad. I widget funzionano senza autorizzazioni.
- Tre file brevi in una sottocartella `water` della cartella di Cove (Su iPhone › Cove › water).

## Come funzionano i widget con script

- Lo script invia un layout con pile, testo, simboli, una barra di avanzamento e pulsanti. Cove lo salva e il widget «Cove Script» lo visualizza.
- Il widget mostra l’ultimo layout ricevuto finché uno script non chiama di nuovo `set`.
- Ogni pulsante indica uno script. Quando lo tocchi, lo script viene eseguito in background e il widget viene ridisegnato.
- Gli script avviati da un pulsante non possono mostrare elementi sullo schermo. Finestre di dialogo, selettori e altri metodi che richiedono Cove aperto restituiscono `needs-foreground`.

<a id="in-python"></a>

## Gli script in Python

`water/water.py` tiene il conto e disegna il widget:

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

Il pulsante esegue `water/add.py`:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` disegna il widget senza aumentare il conteggio. Eseguilo una volta per creare il widget. La configurazione `refresh` qui sopra lo esegue anche all’incirca ogni ora, così ogni nuovo giorno parte da zero.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Gli script in Node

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

## Gli script in TypeScript con JSX

In un file `.tsx` puoi scrivere il layout in JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` e gli altri componenti provengono da `cove` e creano gli stessi nodi degli esempi precedenti. Per esempio, `<Text size={18}>Hi</Text>` equivale a `{ type: 'text', text: 'Hi', size: 18 }`. L’editor completa le proprietà dei componenti e segnala gli errori.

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

Come funziona JSX in questi esempi:

- La prima riga, `/** @jsxImportSource cove */`, indica a TypeScript e all’editor che il JSX del file descrive layout di widget. Senza questa riga Cove esegue comunque un file `.tsx` che importa `cove` e non fa riferimento a React, ma l’editor segnala errori. Per configurare un’intera cartella, inserisci `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` nel suo `tsconfig.json`.
- Il testo all’interno di `<Text>` è quello visualizzato. Il testo in `<Button>` o `<Link>` è il titolo, mentre gli altri elementi figli ne definiscono l’aspetto.
- Il testo in una pila diventa un nodo di testo. I valori `null`, `false` e `undefined` vengono ignorati, quindi `{done && <Text>Done</Text>}` funziona. Gli elenchi prodotti da `map` vengono appiattiti.
- Puoi creare componenti con funzioni che restituiscono un nodo, come `function Drop() { return <Symbol name="drop.fill" />; }`.
- Puoi combinare JSX e oggetti. Per esempio, un elemento figlio può essere `{ type: 'divider' }`. In un file `.mjs` senza JSX, chiama direttamente i componenti, come in `Text({ children: 'Hi' })`.
- Il nodo `date` si chiama `DateText`, così puoi continuare a usare `Date` di JavaScript. In quel file, `Symbol` nasconde il `Symbol` di JavaScript. Se ti servono entrambi, importa il componente con un altro nome, come in `import { Symbol as Icon } from 'cove'`.

## Aggiungilo alla schermata Home

1. Esegui `water/show.py` (oppure `water/show.mjs`, `water/show.ts`) una volta in Cove. Tocca Esegui oppure digita `python3 water/show.py` nel terminale dalla cartella di Cove.
2. Tieni premuta la schermata Home, tocca Modifica e poi Aggiungi widget. Cerca Cove e scegli **Cove Script**. Seleziona il formato piccolo e aggiungilo.
3. Tieni premuto il nuovo widget e tocca Modifica widget. Scegli **water**.
4. Tocca «+1 glass». Dopo un istante, il numero aumenta.

I percorsi degli script nel layout (`script` di un pulsante, `refresh`) possono essere relativi alla cartella di Cove oppure assoluti.

## Elementi di base del layout

Un nodo è `{"type": ..., ...}`, con `children` nel caso delle pile. I tipi sono `vstack`, `hstack`, `zstack`, `text`, `symbol` (il nome di un simbolo SF), `image` (il percorso di un file che Cove copia e ridimensiona), `spacer`, `divider`, `date` (un conto alla rovescia o un tempo relativo che si aggiorna in tempo reale), `gauge`, `progress`, `button` e `link`. Ogni nodo accetta `padding`, `frame`, `background`, `cornerRadius`, `opacity` e `foreground`. Per i colori usa `#RRGGBB` o nomi come `blue`, `secondary` o `accent`. Un elenco di colori crea una sfumatura.

In JSX i tipi sono componenti con le stesse proprietà: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (per `date`), `Gauge`, `Progress`, `Button` e `Link`.

Per definire layout diversi in base al formato, passa `families` come in `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Un formato senza un nodo dedicato usa `content`. Trovi l’elenco completo in [extension.widget.set](../reference/extension.md#extension.widget.set).

## Limiti

- Ogni widget può contenere al massimo 500 nodi, 24 livelli di profondità, 256 KB di layout e 10 immagini. Se il layout supera questi limiti, viene restituito `invalid-input`.
- Uno script di aggiornamento viene eseguito all’incirca ogni `minutes` minuti, con un intervallo minimo di 15 minuti. iOS decide il momento effettivo, spesso più tardi del previsto.
- Il widget cambia solo quando uno script chiama `set`. Per orologi e conti alla rovescia, usa un nodo `date`, che si aggiorna da solo.
- Gli script dei pulsanti e quelli di aggiornamento vengono eseguiti senza finestra. Notifiche, file, calendario e altri metodi che non richiedono un’interfaccia funzionano. `ui.*`, selettori e feedback aptico non sono disponibili.

## Possibili problemi

- Se il widget dice che non ha nulla da mostrare, esegui `show.py` una volta, poi modifica il widget e scegli di nuovo `water`.
- Se al tocco non succede nulla, verifica che il percorso `script` del pulsante punti a un file esistente e sia relativo alla cartella di Cove. Prova `python3 water/add.py` nel terminale per vedere gli errori.
- `invalid-input` indica che l’identificatore contiene caratteri diversi da lettere, cifre, `.`, `_` e `-` oppure che il layout supera uno dei limiti indicati sopra. Il messaggio specifica il motivo.

## Prossimi passi

- Per le versioni in un solo file, apri la cartella `cove-sdk` negli Esempi di Cove. `widget_counter.py` è un contatore il cui pulsante +1 esegue lo stesso script. `water_widget.tsx` contiene questo widget in un unico file TSX. `countdown.mjs` mostra un’attività in tempo reale.
- Elenca e rimuovi i widget con [extension.widget.list](../reference/extension.md#extension.widget.list) e [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Per ricordarti di bere con una notifica giornaliera, leggi [La tua giornata in una notifica al mattino](morning-agenda.md).
- Per saperne di più sull’esecuzione senza finestra, leggi [Concetti](../concepts.md).

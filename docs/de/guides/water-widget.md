# Ein Trink-Widget mit einer Taste

Ein Skript beschreibt das Layout mit `extension.widget.set`. Das Widget zeigt es auf dem Home-Bildschirm an. Seine Taste startet ein zweites Skript, das ein Glas hinzuzählt und die Anzeige aktualisiert, ohne Cove zu öffnen.

## Was du erstellst

Ein kleines Widget mit einem Wassertropfen, der Anzeige „5 von 8 Gläsern“, einem Fortschrittsbalken und der Taste „+1 glass“. Jedes Antippen zählt ein Glas hinzu. Der Zähler beginnt jeden Tag wieder bei null.

## Was du brauchst

- Cove auf dem iPhone oder iPad. Das Widget braucht keine Berechtigungen.
- Drei kurze Dateien im Unterordner `water` des Cove-Ordners („Auf meinem iPhone › Cove › water“).

## So funktionieren Skript-Widgets

- Dein Skript sendet ein Layout mit Stapeln, Text, Symbolen, einem Fortschrittsbalken und Tasten. Cove speichert es und das Widget „Cove Script“ zeigt es an.
- Das Widget zeigt das zuletzt gespeicherte Layout, bis ein Skript erneut `set` aufruft.
- Eine Taste verweist auf ein Skript. Beim Antippen läuft es im Hintergrund, danach aktualisiert sich die Anzeige.
- Skripte, die über eine Taste starten, laufen ohne Bildschirmausgabe. Dialoge, Auswahlfenster und andere Methoden, die Cove im Vordergrund brauchen, geben `needs-foreground` zurück.

<a id="in-python"></a>

## Die Skripte in Python

`water/water.py` verwaltet den Zählerstand und zeigt das Widget an:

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

Die Taste führt `water/add.py` aus:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` aktualisiert die Anzeige ohne den Zähler zu erhöhen. Führe es einmal aus, um das Widget zu erstellen. Das obige `refresh` startet es ungefähr einmal pro Stunde, damit der Zähler am nächsten Tag wieder bei null beginnt.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Die Skripte in Node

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

## Die Skripte in TypeScript mit JSX

In einer `.tsx`-Datei kannst du das Layout in JSX schreiben. `VStack`, `Symbol`, `Text`, `Progress`, `Button` und die übrigen Komponenten stammen aus `cove` und erzeugen dieselben Knoten wie oben. `<Text size={18}>Hi</Text>` entspricht `{ type: 'text', text: 'Hi', size: 18 }`. Der Editor vervollständigt die Props und markiert Fehler.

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

So funktioniert JSX für Widgets:

- Die erste Zeile, `/** @jsxImportSource cove */`, teilt TypeScript und dem Editor mit, dass das JSX in dieser Datei Widget-Layouts erzeugt. Cove führt auch ohne diese Zeile eine `.tsx`-Datei aus, die `cove` importiert und React nicht erwähnt. Der Editor zeigt dann jedoch Fehler an. Für einen ganzen Ordner trägst du `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` in dessen `tsconfig.json` ein.
- Der Inhalt von `<Text>` ist der angezeigte Text. Text in `<Button>` oder `<Link>` dient als Titel. Andere Kindelemente bestimmen das Aussehen.
- Text in einem Stapel wird zu einem Textknoten. `null`, `false` und `undefined` werden ausgelassen, sodass `{done && <Text>Done</Text>}` funktioniert. Die von `map` erzeugten Listen werden aufgelöst und ihre Elemente direkt eingefügt.
- Eigene Komponenten sind Funktionen, die einen Knoten zurückgeben, etwa `function Drop() { return <Symbol name="drop.fill" />; }`.
- Du kannst JSX und Objekte kombinieren. Ein Kindelement kann etwa `{ type: 'divider' }` sein. In einer `.mjs`-Datei ohne JSX rufst du die Komponenten als Funktionen auf, etwa `Text({ children: 'Hi' })`.
- Der Knoten `date` heißt `DateText`, damit das eingebaute JavaScript-`Date` verfügbar bleibt. `Symbol` verdeckt das eingebaute JavaScript-`Symbol` in dieser Datei. Wenn du beide brauchst, nutze beim Import einen Alias wie `import { Symbol as Icon } from 'cove'`.

## Widget zum Home-Bildschirm hinzufügen

1. Führe `water/show.py` (oder `water/show.mjs`, `water/show.ts`) einmal in Cove aus. Tippe auf „Ausführen“ oder gib im Terminal aus dem Cove-Ordner `python3 water/show.py` ein.
2. Halte den Home-Bildschirm gedrückt, tippe auf „Bearbeiten“ und dann auf „Widget hinzufügen“. Suche nach Cove und wähle **Cove Script**. Wähle die kleine Größe und füge das Widget hinzu.
3. Halte das neue Widget gedrückt und tippe auf „Widget bearbeiten“. Wähle **water**.
4. Tippe auf „+1 glass“. Nach einem Moment steigt der Zählerstand.

Skriptpfade im Layout (`script` einer Taste, `refresh`) sind relativ zum Cove-Ordner oder absolut.

## Grundlagen des Layouts

Ein Knoten ist ein Objekt der Form `{"type": ..., ...}`. Bei Stapeln enthält `children` die Kindelemente. Es gibt `vstack`, `hstack`, `zstack`, `text`, `symbol` (Name eines SF Symbols), `image` (Dateipfad, Cove kopiert und verkleinert das Bild), `spacer`, `divider`, `date` (laufender Countdown oder relative Zeitangabe), `gauge`, `progress`, `button` und `link`. Jeder Knoten unterstützt `padding`, `frame`, `background`, `cornerRadius`, `opacity` und `foreground`. Farben stehen im Format `#RRGGBB` oder als Namen wie `blue`, `secondary` oder `accent`. Eine Farbliste ergibt einen Verlauf.

In JSX entsprechen die Typen Komponenten mit denselben Props: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (für `date`), `Gauge`, `Progress`, `Button` und `Link`.

Gib für unterschiedliche Größen `families` an, etwa `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Größen ohne eigenen Knoten verwenden `content`. Die vollständige Liste findest du unter [extension.widget.set](../reference/extension.md#extension.widget.set).

## Grenzen

- Pro Widget sind höchstens 500 Knoten, 24 Verschachtelungsebenen, 256 KB Layoutdaten und 10 Bilder erlaubt. Größere Layouts führen zu `invalid-input`.
- Ein Skript zum Aktualisieren läuft ungefähr alle `minutes` Minuten (mindestens 15). iOS bestimmt den tatsächlichen Zeitpunkt, der oft später liegt.
- Das Widget ändert sich nur, wenn ein Skript `set` aufruft. Nutze für Uhren und Countdowns einen `date`-Knoten, der sich selbst aktualisiert.
- Skripte für Tasten und Aktualisierungen laufen ohne Fenster. Mitteilungen, Dateien, Kalender und andere Funktionen ohne Bildschirmausgabe stehen zur Verfügung. `ui.*`, Auswahlfenster und Haptik sind nicht verfügbar.

## Fehlerbehebung

- Das Widget meldet, dass es nichts anzeigen kann. Führe `show.py` einmal aus, bearbeite das Widget und wähle erneut `water`.
- Beim Antippen passiert nichts. Der `script`-Pfad der Taste muss relativ zum Cove-Ordner auf eine vorhandene Datei zeigen. Führe `python3 water/add.py` im Terminal aus, um Fehler zu sehen.
- `invalid-input` erscheint, wenn die ID andere Zeichen als Buchstaben, Ziffern, `.`, `_` und `-` enthält oder das Layout eine der oben genannten Grenzen überschreitet. Die Meldung nennt den Grund.

## Nächste Schritte

- Beispiele mit nur einer Datei findest du im Ordner `cove-sdk` in den Cove-Beispielen. `widget_counter.py` ist ein Zähler, dessen +1-Taste dasselbe Skript aufruft. `water_widget.tsx` enthält dieses Widget in einer einzigen TSX-Datei. `countdown.mjs` zeigt eine Live-Aktivität an.
- Widgets auflisten und entfernen mit [extension.widget.list](../reference/extension.md#extension.widget.list) und [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Lass dich täglich ans Trinken erinnern. Siehe [Dein Tag in einer morgendlichen Mitteilung](morning-agenda.md).
- Mehr über die Ausführung ohne Fenster findest du unter [Grundlagen](../concepts.md).

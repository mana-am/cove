# Widżet do liczenia szklanek wody z przyciskiem

Skrypt określa układ widżetu za pomocą `extension.widget.set`. Widżet pokazuje ten układ na ekranie początkowym. Jego przycisk uruchamia drugi skrypt, który dolicza szklankę i odświeża widżet bez otwierania Cove.

## Co zbudujesz

Mały widżet z kroplą, napisem „5 z 8 szklanek”, paskiem postępu i przyciskiem „+1 szklanka”. Każde stuknięcie dodaje szklankę. Licznik zeruje się codziennie.

## Czego potrzebujesz

- Cove na iPhone lub iPad. Widżety nie wymagają uprawnień.
- Trzy krótkie pliki w podfolderze `water` folderu Cove (Na moim iPhonie › Cove › water).

## Jak działają widżety sterowane skryptami

- Skrypt przesyła układ zawierający stosy, tekst, symbole, pasek postępu i przyciski. Cove zapisuje układ, a widżet „Cove Script” go wyświetla.
- Widżet wyświetla ostatni zapisany układ, aż skrypt ponownie wywoła `set`. Samo wyświetlenie widżetu nie uruchamia skryptu.
- Przycisk wskazuje skrypt. Po stuknięciu skrypt uruchamia się w tle, a widżet jest odświeżany.
- Skrypty uruchamiane przyciskiem nie mogą niczego wyświetlać na ekranie. Okna dialogowe, selektory i inne metody wymagające otwartej aplikacji Cove zwracają błąd `needs-foreground`.

<a id="in-python"></a>

## Skrypty w Python

`water/water.py` przechowuje stan licznika i wyświetla widżet:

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

Przycisk uruchamia `water/add.py`:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` wyświetla widżet bez zwiększania licznika. Uruchom go raz, aby utworzyć widżet. Powyższe ustawienie `refresh` uruchamia go też mniej więcej co godzinę, dzięki czemu każdego dnia licznik zaczyna od zera.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Skrypty w Node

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

## Skrypty w TypeScript z JSX

W pliku `.tsx` możesz zapisać układ w JSX. Komponenty `VStack`, `Symbol`, `Text`, `Progress`, `Button` i pozostałe pochodzą z `cove` i tworzą takie same węzły jak wyżej. Na przykład `<Text size={18}>Hi</Text>` odpowiada `{ type: 'text', text: 'Hi', size: 18 }`. Edytor podpowiada właściwości komponentów i zaznacza błędy.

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

Jak działa tu JSX:

- Pierwsza linia, `/** @jsxImportSource cove */`, informuje TypeScript i edytor, że JSX w tym pliku opisuje układ widżetu. Bez tej linii Cove nadal uruchomi plik `.tsx`, który importuje `cove` i nie odwołuje się do React, ale edytor pokaże błędy. Aby ustawić to dla całego folderu, dodaj `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` w jego pliku `tsconfig.json`.
- Tekst wewnątrz `<Text>` to treść komponentu. Tekst w `<Button>` lub `<Link>` jest jego tytułem, a pozostałe elementy podrzędne określają jego wygląd.
- Tekst w stosie staje się węzłem tekstowym. Wartości `null`, `false` i `undefined` są pomijane, więc zapis `{done && <Text>Done</Text>}` działa. Listy zwracane przez `map` są spłaszczane.
- Własny komponent to funkcja zwracająca węzeł, np. `function Drop() { return <Symbol name="drop.fill" />; }`.
- Możesz łączyć JSX z obiektami. Elementem podrzędnym może być `{ type: 'divider' }`. W pliku `.mjs` bez JSX wywołuj komponenty jak funkcje, np. `Text({ children: 'Hi' })`.
- Węzeł `date` ma komponent `DateText`, więc wbudowany `Date` w JavaScript nadal działa. `Symbol` przesłania w tym pliku wbudowany `Symbol` z JavaScript. Jeśli potrzebujesz obu, użyj aliasu przy imporcie: `import { Symbol as Icon } from 'cove'`.

## Dodaj widżet do ekranu początkowego

1. Uruchom raz `water/show.py` (lub `water/show.mjs`, `water/show.ts`) w Cove. Stuknij Uruchom albo wpisz `python3 water/show.py` w terminalu w folderze Cove.
2. Dotknij i przytrzymaj ekran początkowy, stuknij Edytuj, a potem Dodaj widżet. Znajdź Cove i wybierz **Cove Script**. Wybierz mały rozmiar i dodaj widżet.
3. Dotknij i przytrzymaj nowy widżet, a następnie stuknij Edytuj widżet. Wybierz **water**.
4. Stuknij „+1 glass”. Licznik po chwili wzrośnie.

Ścieżki skryptów w układzie (`script` przycisku i `refresh`) są względne wobec folderu Cove lub bezwzględne.

## Podstawy układu

Węzeł ma postać `{"type": ..., ...}`. Stosy zawierają `children`. Dostępne typy to `vstack`, `hstack`, `zstack`, `text`, `symbol` (nazwa symbolu SF), `image` (ścieżka do pliku, który Cove kopiuje i zmniejsza), `spacer`, `divider`, `date` (odliczanie na żywo lub czas względny), `gauge`, `progress`, `button` i `link`. Każdy węzeł przyjmuje `padding`, `frame`, `background`, `cornerRadius`, `opacity` i `foreground`. Kolory zapisuj jako `#RRGGBB` lub za pomocą nazw takich jak `blue`, `secondary` lub `accent`. Lista kolorów tworzy gradient.

W JSX tym typom odpowiadają komponenty z tymi samymi właściwościami: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (dla `date`), `Gauge`, `Progress`, `Button` i `Link`.

Aby przygotować osobne układy dla różnych rozmiarów, podaj `families`: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Rozmiary bez własnego węzła korzystają z `content`. Pełna lista jest w dokumentacji [extension.widget.set](../reference/extension.md#extension.widget.set).

## Limity

- Jeden widżet może mieć do 500 węzłów, 24 poziomów zagnieżdżenia, 256 KB danych układu i 10 obrazów. Większe układy zwracają błąd `invalid-input`.
- Skrypt odświeżania uruchamia się mniej więcej co `minutes` minut (co najmniej 15). Dokładny moment wyznacza iOS, często z opóźnieniem.
- Widżet zmienia się po wywołaniu `set` przez skrypt. Do zegarów i odliczania użyj węzła `date`, który aktualizuje się sam.
- Skrypty przycisków i odświeżania działają bez okna. Mogą korzystać z powiadomień, plików, kalendarza i innych metod działających w tle. `ui.*`, selektory i efekty haptyczne są niedostępne.

## Rozwiązywanie problemów

- Jeśli widżet nie ma nic do wyświetlenia, uruchom raz `show.py`, edytuj widżet i ponownie wybierz `water`.
- Jeśli stuknięcie nic nie robi, sprawdź, czy ścieżka `script` przycisku wskazuje istniejący plik względem folderu Cove. Uruchom `python3 water/add.py` w terminalu, aby zobaczyć błędy.
- Błąd `invalid-input` oznacza, że identyfikator zawiera znaki inne niż litery, cyfry, `.`, `_` i `-` albo układ przekracza któryś z powyższych limitów. Szczegóły znajdziesz w komunikacie.

## Co dalej

- W folderze `cove-sdk` w przykładach Cove znajdziesz wersje jednoplikowe. `widget_counter.py` to licznik, którego przycisk +1 uruchamia ten sam skrypt, a `water_widget.tsx` to ten widżet w jednym pliku TSX. `countdown.mjs` pokazuje wydarzenie na żywo.
- Wyświetl listę widżetów lub usuń widżet za pomocą [extension.widget.list](../reference/extension.md#extension.widget.list) i [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Ustaw codzienne przypomnienie o piciu wody. Zobacz [Twój dzień w jednym porannym powiadomieniu](morning-agenda.md).
- Więcej o uruchamianiu bez okna znajdziesz w sekcji [Podstawowe pojęcia](../concepts.md).

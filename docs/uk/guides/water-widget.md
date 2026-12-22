# Віджет обліку води з кнопкою

Скрипт задає макет через `extension.widget.set`, а віджет показує його на початковому екрані. Кнопка запускає інший скрипт, який додає одну склянку до лічильника й оновлює віджет без відкриття Cove.

## Що ви створите

Невеликий віджет із краплею, написом «5 із 8 склянок», смугою поступу й кнопкою «+1 склянка». Кожне торкання додає склянку. Щодня лічильник починає з нуля.

## Що знадобиться

- Cove на iPhone або iPad. Віджети працюють без додаткових дозволів.
- Три невеликі файли в папці `water` усередині папки Cove («На моєму iPhone» › Cove › water).

## Як працюють віджети зі скриптами

- Скрипт надсилає макет зі стеками, текстом, символами, смугою поступу й кнопками. Cove зберігає макет, а віджет «Cove Script» його відображає.
- Віджет показує останній макет, доки скрипт знову не викличе `set`. Для самого відображення віджет користується збереженим макетом.
- У кнопці вказано скрипт. Після торкання скрипт запускається у фоновому режимі, а віджет оновлюється.
- Скрипти, запущені кнопкою, працюють без доступу до екрана. Діалоги, вікна вибору та інші методи, які потребують відкритої програми Cove, повертають помилку `needs-foreground`.

<a id="in-python"></a>

## Скрипти на Python

`water/water.py` зберігає показник лічильника й відображає віджет.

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

Кнопка запускає `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` відображає віджет без додавання склянки. Запустіть його один раз, щоб створити віджет. Параметр `refresh` вище також запускає його приблизно щогодини, тож із початком нового дня лічильник скидається до нуля.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Скрипти на Node

`water/water.mjs`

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

`water/add.mjs`

```js
import { load, save, show } from './water.mjs';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

`water/show.mjs`

```js
import { load, show } from './water.mjs';

await show(load());
```

<a id="in-tsx"></a>

## Скрипти на TypeScript із JSX

У файлі `.tsx` макет можна записати в JSX. Компоненти `VStack`, `Symbol`, `Text`, `Progress`, `Button` та інші імпортуються з `cove`. Кожен створює такий самий вузол, як у прикладах вище. Наприклад, `<Text size={18}>Hi</Text>` відповідає `{ type: 'text', text: 'Hi', size: 18 }`. Редактор пропонує автодоповнення властивостей і підсвічує помилки.

`water/water.tsx`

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

`water/add.ts`

```ts
import { load, save, show } from './water.tsx';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

`water/show.ts`

```ts
import { load, show } from './water.tsx';

await show(load());
```

Як тут працює JSX

- Перший рядок, `/** @jsxImportSource cove */`, повідомляє TypeScript і редактору, що JSX у цьому файлі описує макет віджета. Без цього рядка Cove все одно запустить файл `.tsx`, якщо той імпортує `cove` і не згадує React, але редактор покаже помилки. Щоб налаштувати всю папку, додайте `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` до її файлу `tsconfig.json`.
- Текст усередині `<Text>` стає вмістом вузла. Текст усередині `<Button>` або `<Link>` стає заголовком, а решта дочірніх елементів визначає вигляд.
- Текст у стеку стає текстовим вузлом. Значення `null`, `false` і `undefined` пропускаються, тож `{done && <Text>Done</Text>}` працює. Списки з `map` розгортаються в один рівень.
- Власний компонент — це функція, яка повертає вузол, наприклад `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX можна поєднувати з об’єктами. Наприклад, дочірнім елементом може бути `{ type: 'divider' }`. У файлі `.mjs` без JSX викликайте компоненти як функції, наприклад `Text({ children: 'Hi' })`.
- Вузол `date` представлено компонентом `DateText`, тож вбудований `Date` у JavaScript залишається доступним. Компонент `Symbol` приховує однойменний вбудований `Symbol` у цьому файлі. Якщо потрібні обидва, імпортуйте компонент під іншим іменем: `import { Symbol as Icon } from 'cove'`.

## Як додати віджет на початковий екран

1. Один раз запустіть у Cove `water/show.py` (або `water/show.mjs`, `water/show.ts`). Торкніть «Запустити» або введіть `python3 water/show.py` в терміналі з папки Cove.
2. Торкніться й утримуйте початковий екран. Торкніть «Редагувати», а потім «Додати віджет». Знайдіть Cove й виберіть **Cove Script**. Виберіть малий розмір і додайте віджет.
3. Торкніться й утримуйте новий віджет, а тоді торкніть «Редагувати віджет». Виберіть **water**.
4. Торкніть «+1 glass». За мить число збільшиться.

Шляхи до скриптів у макеті (параметр кнопки `script` і `refresh`) можуть бути відносними до папки Cove або абсолютними.

## Основи макета

Вузол має вигляд `{"type": ..., ...}`, а стеки мають поле `children`. Доступні типи `vstack`, `hstack`, `zstack`, `text`, `symbol` (назва символу SF Symbols), `image` (шлях до файлу, який Cove копіює та зменшує), `spacer`, `divider`, `date` (автоматичний зворотний відлік або відносний час), `gauge`, `progress`, `button` і `link`. Кожен вузол підтримує `padding`, `frame`, `background`, `cornerRadius`, `opacity` і `foreground`. Колір можна задати як `#RRGGBB` або за назвою, наприклад `blue`, `secondary` чи `accent`. Список кольорів задає градієнт.

У JSX цим типам відповідають компоненти з тими самими властивостями: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (для `date`), `Gauge`, `Progress`, `Button` і `Link`.

Макети для різних розмірів можна задати через `families`, наприклад `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Для розміру без власного вузла використовується `content`. Повний перелік наведено в [extension.widget.set](../reference/extension.md#extension.widget.set).

## Обмеження

- На один віджет припадає щонайбільше 500 вузлів, 24 рівні вкладеності, 256 КБ макета й 10 зображень. Якщо перевищити будь-яке обмеження, виникне `invalid-input`.
- Скрипт оновлення запускається приблизно раз на `minutes` хвилин (щонайменше 15). Фактичний час визначає iOS, і запуск часто відбувається пізніше.
- Макет віджета змінюється лише після виклику `set`. Для годинників і зворотного відліку використовуйте вузол `date`, який оновлюється сам.
- Скрипти кнопок і оновлення працюють без вікна. Доступні сповіщення, файли, календар та інші методи, що не потребують взаємодії. `ui.*`, вікна вибору й тактильний відгук недоступні.

## Як усунути неполадки

- Віджет повідомляє, що йому нічого показати. Один раз запустіть `show.py`, відредагуйте віджет і знову виберіть `water`.
- Після торкання нічого не відбувається. Перевірте, чи шлях `script` у кнопці вказує на наявний файл відносно папки Cove. Щоб побачити помилки, виконайте `python3 water/add.py` в терміналі.
- `invalid-input` означає, що ідентифікатор містить символи, відмінні від літер, цифр, `.`, `_` і `-`, або що макет перевищує одне з наведених обмежень. Повідомлення уточнює причину.

## Що далі

- У папці `cove-sdk` серед прикладів Cove є `widget_counter.py` — лічильник в одному файлі, кнопка +1 якого запускає той самий скрипт. Там само `water_widget.tsx` реалізує цей віджет в одному файлі TSX, а `countdown.mjs` показує Дію наживо.
- Перегляд списку й видалення віджетів доступні через [extension.widget.list](../reference/extension.md#extension.widget.list) і [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Налаштуйте щоденне сповіщення, щоб не забувати пити воду. [Ваш день в одному ранковому сповіщенні](morning-agenda.md)
- Докладніше про запуск без вікна. [Основні поняття](../concepts.md)

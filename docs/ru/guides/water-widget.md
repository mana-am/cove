# Виджет с кнопкой для учёта выпитой воды

Скрипт задаёт разметку через `extension.widget.set`. Виджет показывает её на экране «Домой». Кнопка запускает другой скрипт, который прибавляет стакан и обновляет виджет без открытия Cove.

## Что получится

Небольшой виджет с каплей, надписью «5 из 8 стаканов», полосой прогресса и кнопкой «+1 стакан». Каждое нажатие добавляет стакан. Каждый день отсчёт начинается заново.

## Что понадобится

- Cove на iPhone или iPad. Виджеты работают без разрешений.
- Три небольших файла в папке `water` внутри папки Cove («На iPhone» › Cove › water).

## Как работают виджеты со скриптами

- Скрипт передаёт разметку со стеками, текстом, символами, полосой прогресса и кнопками. Cove сохраняет её, а виджет «Cove Script» отображает.
- Виджет показывает последнюю сохранённую разметку до следующего вызова `set`. Для её отображения запуск скрипта не требуется.
- Для кнопки указывается скрипт. При нажатии он запускается в фоновом режиме, после чего виджет перерисовывается.
- Скрипты, запущенные кнопкой, не могут показывать что-либо на экране. Диалоги, окна выбора и другие методы, требующие открытого Cove, возвращают ошибку `needs-foreground`.

<a id="in-python"></a>

## Скрипты на Python

`water/water.py` хранит счётчик и рисует виджет.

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

Кнопка запускает `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` рисует виджет, не меняя счётчик. Запустите его один раз, чтобы создать виджет. Настройка `refresh` выше запускает его примерно раз в час, чтобы каждый новый день начинался с нуля.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Скрипты для Node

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

## Скрипты на TypeScript с JSX

В файле `.tsx` разметку можно записать на JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` и остальные компоненты берутся из `cove` и создают такие же узлы, как в примерах выше. Например, `<Text size={18}>Hi</Text>` соответствует `{ type: 'text', text: 'Hi', size: 18 }`. Редактор предлагает автодополнение для свойств и подсвечивает ошибки.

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

Как здесь работает JSX

- Первая строка, `/** @jsxImportSource cove */`, сообщает TypeScript и редактору, что JSX в файле задаёт разметку виджета. Без неё Cove всё равно запустит файл `.tsx`, который импортирует `cove` и не упоминает React, но редактор покажет ошибки. Чтобы настроить всю папку, добавьте `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` в её `tsconfig.json`.
- Текст внутри `<Text>` становится содержимым узла. Текст внутри `<Button>` или `<Link>` становится заголовком. Остальные дочерние элементы определяют внешний вид.
- Текст внутри стека становится текстовым узлом. Значения `null`, `false` и `undefined` пропускаются, поэтому `{done && <Text>Done</Text>}` работает. Вложенные списки из `map` разворачиваются в плоский список.
- Свои компоненты можно написать как функции, возвращающие узел, например `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX можно сочетать с объектами. Например, дочерним элементом может быть `{ type: 'divider' }`. В файле `.mjs` без JSX вызывайте компоненты как функции, например `Text({ children: 'Hi' })`.
- Узел `date` называется `DateText`, поэтому встроенный `Date` в JavaScript остаётся доступен. `Symbol` скрывает одноимённый встроенный объект JavaScript в этом файле. Если нужны оба, импортируйте компонент под другим именем, как в `import { Symbol as Icon } from 'cove'`.

## Добавление на экран «Домой»

1. Один раз запустите `water/show.py` (или `water/show.mjs`, `water/show.ts`) в Cove. Нажмите «Запустить» или введите `python3 water/show.py` в терминале из папки Cove.
2. Нажмите и удерживайте экран «Домой», выберите «Изменить», затем «Добавить виджет». Найдите Cove, выберите **Cove Script**, укажите маленький размер и добавьте виджет.
3. Нажмите и удерживайте новый виджет, затем выберите «Изменить виджет». Выберите **water**.
4. Нажмите «+1 glass». Через мгновение число увеличится.

Пути к скриптам в разметке (`script` у кнопки и `refresh`) могут быть абсолютными или относительными к папке Cove.

## Основы разметки

Узел имеет вид `{"type": ..., ...}`. Для стеков используется `children`. Доступные типы: `vstack`, `hstack`, `zstack`, `text`, `symbol` (имя символа SF Symbols), `image` (путь к файлу, который Cove копирует и уменьшает), `spacer`, `divider`, `date` (обновляемый обратный отсчёт или относительное время), `gauge`, `progress`, `button` и `link`. Все узлы принимают `padding`, `frame`, `background`, `cornerRadius`, `opacity` и `foreground`. Цвета задаются в формате `#RRGGBB` или именами вроде `blue`, `secondary` и `accent`. Список цветов задаёт градиент.

В JSX этим типам соответствуют компоненты с теми же свойствами: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (для `date`), `Gauge`, `Progress`, `Button` и `Link`.

Чтобы задать разметку для разных размеров, укажите `families` в виде `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Для размера без собственного узла используется `content`. Полный список приведён в [extension.widget.set](../reference/extension.md#extension.widget.set).

## Ограничения

- На один виджет допускается до 500 узлов, 24 уровней вложенности, 256 КБ разметки и 10 изображений. Превышение лимита вызывает `invalid-input`.
- Скрипт обновления запускается примерно каждые `minutes` минут (минимум 15). Фактическое время определяет iOS, и запуск часто происходит позже.
- Виджет меняется только при вызове `set`. Для часов и обратного отсчёта используйте узел `date`, который обновляется сам.
- Скрипты кнопок и обновления работают без окна. Уведомления, файлы, календарь и другие фоновые методы доступны. `ui.*`, окна выбора и тактильные сигналы требуют открытого Cove.

## Если что-то пошло не так

- Виджет сообщает, что показывать нечего. Запустите `show.py` один раз, затем снова выберите `water` в настройках виджета.
- При нажатии ничего не происходит. Путь `script` у кнопки должен указывать на существующий файл относительно папки Cove. Попробуйте выполнить `python3 water/add.py` в терминале, чтобы увидеть ошибки.
- `invalid-input` означает, что в идентификаторе есть символы, кроме букв, цифр, `.`, `_` и `-`, или превышено одно из ограничений разметки. Подробности указаны в сообщении.

## Что дальше

- В папке `cove-sdk` среди примеров Cove есть однофайловые версии. У счётчика `widget_counter.py` кнопка +1 запускает тот же скрипт, а `water_widget.tsx` содержит этот виджет в одном файле TSX. `countdown.mjs` показывает эфир активности.
- Для просмотра списка и удаления виджетов используйте [extension.widget.list](../reference/extension.md#extension.widget.list) и [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Чтобы получать ежедневное напоминание пить воду, см. [«Ваш день в одном утреннем уведомлении»](morning-agenda.md).
- Подробнее о запуске без окна см. в разделе [«Основные понятия»](../concepts.md).

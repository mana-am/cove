# 버튼이 있는 물 섭취량 위젯

스크립트에서 `extension.widget.set`으로 레이아웃을 정의하면 위젯이 홈 화면에 표시됩니다. 버튼을 탭하면 Cove를 열지 않고도 다른 스크립트가 실행되어 물 한 잔을 더하고 위젯 표시를 갱신합니다.

## 만들 위젯

작은 위젯에 물방울, ‘목표 8잔 중 5잔’이라는 표시, 진행 막대, ‘+1 glass’ 버튼을 넣습니다. 버튼을 탭할 때마다 한 잔씩 추가되고, 매일 0잔부터 다시 시작합니다.

## 준비물

- iPhone 또는 iPad에 설치된 Cove. 위젯에는 별도의 권한이 필요 없습니다.
- Cove 폴더 안의 `water` 폴더(나의 iPhone › Cove › water)에 넣을 짧은 파일 세 개.

## 스크립트 위젯의 동작 방식

- 스크립트는 스택, 텍스트, 기호, 진행 막대, 버튼으로 구성된 레이아웃을 보냅니다. Cove가 이를 저장하면 ‘Cove Script’ 위젯이 화면에 표시합니다.
- 위젯은 마지막으로 저장된 레이아웃을 그대로 표시합니다. 스크립트가 다시 `set`을 호출하면 표시가 바뀝니다.
- 버튼에는 실행할 스크립트를 지정합니다. 버튼을 탭하면 해당 스크립트가 백그라운드에서 실행된 뒤 위젯 표시가 갱신됩니다.
- 버튼으로 실행한 스크립트는 화면에 UI를 표시할 수 없습니다. 대화상자, 선택기처럼 Cove가 화면에 열려 있어야 하는 기능을 호출하면 `needs-foreground` 오류가 발생합니다.

<a id="in-python"></a>

## Python 스크립트

`water/water.py`는 잔 수를 관리하고 위젯을 표시합니다.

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

버튼은 `water/add.py`를 실행합니다.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py`는 잔 수를 늘리지 않고 위젯 표시를 갱신합니다. 위젯을 만들려면 이 파일을 한 번 실행하세요. 위의 `refresh` 설정에 따라 약 한 시간마다 다시 실행되므로 새날이 되면 0잔부터 시작합니다.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node 스크립트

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

## JSX를 사용하는 TypeScript 스크립트

`.tsx` 파일에서는 레이아웃을 JSX로 작성할 수 있습니다. `VStack`, `Symbol`, `Text`, `Progress`, `Button` 등의 컴포넌트는 `cove`에서 가져오며, 위 예제와 동일한 노드를 만듭니다. 예를 들어 `<Text size={18}>Hi</Text>`는 `{ type: 'text', text: 'Hi', size: 18 }`와 같습니다. 편집기는 props를 자동 완성하고 오류를 표시합니다.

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

위젯에서 JSX를 사용하는 방법은 다음과 같습니다.

- 첫 줄의 `/** @jsxImportSource cove */`는 이 파일의 JSX가 위젯 레이아웃을 만든다는 것을 TypeScript와 편집기에 알려 줍니다. 이 줄이 없어도 `cove`를 가져오고 React를 참조하지 않는 `.tsx` 파일은 Cove에서 실행되지만 편집기에는 오류가 표시됩니다. 폴더 전체에 적용하려면 해당 폴더의 `tsconfig.json`에 `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}`를 넣으세요.
- `<Text>` 안의 문자열은 화면에 표시할 텍스트입니다. `<Button>`이나 `<Link>` 안의 문자열은 제목이 되고, 그 밖의 자식 요소는 표시 모양을 결정합니다.
- 스택 안의 문자열은 텍스트 노드가 됩니다. `null`, `false`, `undefined`는 생략되므로 `{done && <Text>Done</Text>}`처럼 쓸 수 있습니다. `map`이 반환한 목록은 펼쳐져 각 항목이 바로 삽입됩니다.
- 직접 만드는 컴포넌트는 노드를 반환하는 함수입니다. 예를 들면 `function Drop() { return <Symbol name="drop.fill" />; }`와 같습니다.
- JSX와 객체를 섞어 쓸 수 있습니다. 자식 요소로 `{ type: 'divider' }`를 넣을 수 있습니다. JSX를 쓰지 않는 `.mjs` 파일에서는 `Text({ children: 'Hi' })`처럼 컴포넌트를 함수로 호출하세요.
- `date` 노드는 `DateText`를 사용하므로 JavaScript 내장 `Date`도 그대로 쓸 수 있습니다. `Symbol`은 해당 파일에서 JavaScript 내장 `Symbol`을 가립니다. 둘 다 필요하면 `import { Symbol as Icon } from 'cove'`처럼 다른 이름으로 가져오세요.

## 홈 화면에 추가하기

1. Cove에서 `water/show.py`(또는 `water/show.mjs`, `water/show.ts`)를 한 번 실행하세요. ‘실행’을 탭하거나 Cove 폴더에서 터미널을 열고 `python3 water/show.py`를 입력하세요.
2. 홈 화면을 길게 누르고 ‘편집’, ‘위젯 추가’를 차례로 탭하세요. Cove를 찾아 **Cove Script**를 선택한 다음 작은 크기로 추가하세요.
3. 새 위젯을 길게 누르고 ‘위젯 편집’을 탭하세요. **water**를 선택하세요.
4. ‘+1 glass’를 탭하세요. 잠시 후 잔 수가 늘어납니다.

레이아웃의 스크립트 경로(버튼의 `script`와 `refresh`)에는 Cove 폴더 기준 상대 경로나 절대 경로를 쓸 수 있습니다.

## 레이아웃 기본 사항

노드는 `{"type": ..., ...}` 형태이며 스택에는 `children`이 있습니다. 유형에는 `vstack`, `hstack`, `zstack`, `text`, `symbol`(SF Symbols의 기호 이름), `image`(파일 경로이며 Cove가 이미지를 복사해 크기를 줄임), `spacer`, `divider`, `date`(실시간 카운트다운 또는 상대 시간), `gauge`, `progress`, `button`, `link`가 있습니다. 모든 노드에 `padding`, `frame`, `background`, `cornerRadius`, `opacity`, `foreground`를 지정할 수 있습니다. 색상은 `#RRGGBB` 형식이나 `blue`, `secondary`, `accent` 같은 이름으로 지정합니다. 색상 목록은 그라디언트로 표시됩니다.

JSX에서는 각 유형에 같은 props를 받는 컴포넌트가 있습니다. `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText`(`date`용), `Gauge`, `Progress`, `Button`, `Link`를 사용할 수 있습니다.

크기별 레이아웃은 `families`에 `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`처럼 지정하세요. 별도 노드가 없는 크기에는 `content`가 사용됩니다. 전체 목록은 [extension.widget.set](../reference/extension.md#extension.widget.set)에서 확인할 수 있습니다.

## 제한 사항

- 위젯 하나에 노드는 최대 500개, 중첩 깊이는 최대 24단계, 레이아웃은 최대 256 KB, 이미지는 최대 10개까지 허용됩니다. 한도를 넘으면 `invalid-input` 오류가 발생합니다.
- 새로 고침 스크립트는 약 `minutes`분마다 실행됩니다(최소 15분). 실제 실행 시점은 iOS가 결정하므로 더 늦어지는 경우가 많습니다.
- 위젯은 스크립트가 `set`을 호출할 때만 바뀝니다. 시계와 카운트다운은 스스로 갱신되는 `date` 노드를 사용하세요.
- 버튼과 새로 고침 스크립트는 창 없이 실행됩니다. 알림, 파일, 캘린더처럼 별도 창이 필요 없는 기능은 동작합니다. `ui.*`, 선택기, 햅틱은 사용할 수 없습니다.

## 문제 해결

- 위젯에 표시할 내용이 없다고 나옵니다. `show.py`를 한 번 실행한 다음 위젯을 편집하고 `water`를 다시 선택하세요.
- 버튼을 탭해도 반응이 없습니다. 버튼의 `script` 경로는 Cove 폴더를 기준으로 실제로 존재하는 파일을 가리켜야 합니다. 터미널에서 `python3 water/add.py`를 실행해 오류를 확인하세요.
- `invalid-input` 오류가 표시됩니다. ID에 영문자, 숫자, `.`, `_`, `-` 이외의 문자가 있거나 레이아웃이 위의 한도를 넘었습니다. 오류 메시지에서 원인을 확인하세요.

## 다음 단계

- 파일 하나로 구성된 예제는 Cove의 예제에 있는 `cove-sdk` 폴더에서 찾아볼 수 있습니다. `widget_counter.py`는 +1 버튼이 같은 스크립트를 실행하는 카운터입니다. `water_widget.tsx`는 이 위젯을 TSX 파일 하나로 구현한 예제입니다. `countdown.mjs`는 실시간 현황을 표시합니다.
- 위젯을 나열하거나 삭제하려면 [extension.widget.list](../reference/extension.md#extension.widget.list)와 [extension.widget.remove](../reference/extension.md#extension.widget.remove)를 사용하세요.
- 매일 물 마실 시간을 알림으로 받아 보세요. [아침 알림 하나로 오늘 일정 확인하기](morning-agenda.md)를 참고하세요.
- 창 없이 스크립트를 실행하는 방법은 [기본 개념](../concepts.md)에서 자세히 알아보세요.

# 有按鈕的飲水小工具

指令稿透過 `extension.widget.set` 定義小工具的版面，小工具會在主畫面顯示。點一下按鈕，就會執行另一支指令稿，把杯數加一並重新繪製小工具，過程中無須開啟 Cove。

## 你會做出什麼

一個小型小工具，顯示水滴、「目標 8 杯，已喝 5 杯」、進度列和「+1 glass」（加一杯）按鈕。每點一下就加一杯，每天重新計算。

## 準備事項

- iPhone 或 iPad 上的 Cove。小工具不需要任何權限。
- 在 Cove 資料夾下建立 `water` 資料夾（我的 iPhone › Cove › water），並在裡面放三個簡短的檔案。

## 指令稿小工具的運作方式

- 指令稿會送出版面配置，其中包含堆疊、文字、符號、進度列和按鈕。Cove 會儲存版面，再由「Cove Script」小工具繪製。
- 小工具繪製時不會執行你的指令稿。它會持續顯示上次設定的版面，直到指令稿再次呼叫 `set`。
- 按鈕會指定一支指令稿。點一下按鈕，指令稿就會在背景執行，接著小工具會重新繪製。
- 由按鈕執行的指令稿無法在螢幕上顯示任何內容。對話框、選擇器和其他需要開啟 Cove 的方法都會傳回 `needs-foreground` 錯誤。

<a id="in-python"></a>

## Python 指令稿

`water/water.py` 負責記錄杯數並繪製小工具。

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

`water/add.py` 是按鈕執行的指令稿。

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` 會繪製小工具，但不會增加杯數。先執行一次來建立小工具。上面設定的 `refresh` 也會大約每小時執行一次，讓新的一天從零開始。

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node 指令稿

`water/water.mjs`：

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

`water/add.mjs`：

```js
import { load, save, show } from './water.mjs';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

`water/show.mjs`：

```js
import { load, show } from './water.mjs';

await show(load());
```

<a id="in-tsx"></a>

## 使用 JSX 的 TypeScript 指令稿

你可以在 `.tsx` 檔案中用 JSX 撰寫版面。`VStack`、`Symbol`、`Text`、`Progress`、`Button` 等元件來自 `cove`，各自產生與前面相同的節點。例如，`<Text size={18}>Hi</Text>` 就是 `{ type: 'text', text: 'Hi', size: 18 }`。編輯器會自動補全元件的 props，並標示錯誤。

`water/water.tsx`：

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

`water/add.ts`：

```ts
import { load, save, show } from './water.tsx';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

`water/show.ts`：

```ts
import { load, show } from './water.tsx';

await show(load());
```

這裡的 JSX 運作方式：

- 第一行 `/** @jsxImportSource cove */` 會告訴 TypeScript 和編輯器，這個檔案中的 JSX 用來建立小工具版面。即使省略這一行，只要 `.tsx` 檔案匯入了 `cove` 且未提及 React，Cove 還是能執行，但編輯器會顯示錯誤。若要套用到整個資料夾，請在該資料夾的 `tsconfig.json` 加入 `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}`。
- `<Text>` 裡的文字就是它顯示的內容。`<Button>` 或 `<Link>` 裡的文字是標題，其他子項目則決定外觀。
- 堆疊中的文字會變成文字節點。`null`、`false` 和 `undefined` 會被略過，因此可以使用 `{done && <Text>Done</Text>}`。`map` 產生的清單會展平成一層。
- 自訂元件是傳回節點的函式，例如 `function Drop() { return <Symbol name="drop.fill" />; }`。
- JSX 可以和物件混用，子項目也可以是 `{ type: 'divider' }`。在沒有 JSX 的 `.mjs` 檔案中，可直接呼叫元件，例如 `Text({ children: 'Hi' })`。
- `date` 節點使用 `DateText`，所以 JavaScript 內建的 `Date` 仍可使用。`Symbol` 會在這個檔案中遮蔽 JavaScript 內建的 `Symbol`。如果兩者都需要，可以用別名匯入，例如 `import { Symbol as Icon } from 'cove'`。

## 加到主畫面

1. 在 Cove 執行一次 `water/show.py`（或 `water/show.mjs`、`water/show.ts`）。你可以點一下「執行」，或在終端機中切換到 Cove 資料夾後輸入 `python3 water/show.py`。
2. 按住主畫面，點一下「編輯」，再點一下「加入小工具」。找到 Cove，選擇 **Cove Script**，然後選取小尺寸並加入。
3. 按住剛加入的小工具，點一下「編輯小工具」，選擇 **water**。
4. 點一下「+1 glass」，稍等片刻，杯數就會增加。

版面中的指令稿路徑（按鈕的 `script` 和 `refresh`）可以是相對於 Cove 資料夾的路徑，也可以是絕對路徑。

## 版面配置基礎

節點的格式是 `{"type": ..., ...}`，堆疊節點用 `children` 指定子項目。類型包括 `vstack`、`hstack`、`zstack`、`text`、`symbol`（SF Symbol 的名稱）、`image`（檔案路徑，Cove 會複製並縮小圖片）、`spacer`、`divider`、`date`（即時倒數或相對時間）、`gauge`、`progress`、`button` 和 `link`。每個節點都接受 `padding`、`frame`、`background`、`cornerRadius`、`opacity` 和 `foreground`。顏色可以用 `#RRGGBB`，也可以用 `blue`、`secondary` 或 `accent` 等名稱。提供一組顏色就會產生漸層。

在 JSX 中，這些類型對應到使用相同 props 的元件：`VStack`、`HStack`、`ZStack`、`Text`、`Symbol`、`Image`、`Spacer`、`Divider`、`DateText`（對應 `date`）、`Gauge`、`Progress`、`Button` 和 `Link`。

若要針對不同尺寸設定版面，請提供 `families`，例如 `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`。未指定節點的尺寸會使用 `content`。完整清單請見 [extension.widget.set](../reference/extension.md#extension.widget.set)。

## 限制

- 每個小工具最多可有 500 個節點、24 層深度、256 KB 的版面資料和 10 張圖片。超出限制會傳回 `invalid-input`。
- 更新指令稿大約每隔 `minutes` 分鐘執行一次（最短 15 分鐘）。實際時間由 iOS 決定，通常會晚一些。
- 只有指令稿呼叫 `set` 時，小工具才會變更。時鐘和倒數計時請使用會自行更新的 `date` 節點。
- 按鈕和更新指令稿都沒有視窗。通知、檔案、行事曆等不需介面的方法可以使用。`ui.*`、選擇器和觸覺回饋則無法使用。

## 常見問題

- 小工具顯示沒有內容：執行一次 `show.py`，接著編輯小工具並重新選擇 `water`。
- 點按鈕沒有反應：按鈕的 `script` 路徑必須指向實際存在的檔案，並以 Cove 資料夾為基準。試著在終端機執行 `python3 water/add.py` 查看錯誤。
- `invalid-input`：id 含有英文字母、數字、`.`、`_` 和 `-` 以外的字元，或版面超出上述限制。錯誤訊息會指出原因。

## 接下來可以做什麼

- 單檔版：Cove 範例的 `cove-sdk` 資料夾中，`widget_counter.py` 是一個按下 +1 就會執行同一支指令稿的計數器，`water_widget.tsx` 則把這個小工具寫在一個 TSX 檔案裡。`countdown.mjs` 會顯示即時動態。
- 列出及移除小工具：[extension.widget.list](../reference/extension.md#extension.widget.list) 和 [extension.widget.remove](../reference/extension.md#extension.widget.remove)。
- 用每日通知提醒自己喝水：請見[每天早上一則通知，掌握今日行程](morning-agenda.md)。
- 進一步瞭解如何在沒有視窗時執行指令稿：請見[基本概念](../concepts.md)。

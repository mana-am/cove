# 带按钮的喝水小组件

脚本通过 `extension.widget.set` 描述布局，小组件会在主屏幕上显示它。点击小组件的按钮会运行另一个脚本，记上一杯水并重新绘制小组件，无需打开 Cove。

## 成品是什么样

这是一个小号小组件，有水滴图标、“已喝 5 杯，目标 8 杯”、进度条和“+1 杯”按钮。每点一次就加一杯，每天重新计数。

## 准备工作

- 装有 Cove 的 iPhone 或 iPad。小组件无需权限。
- 在 Cove 的文件夹里建一个 `water` 文件夹（我的 iPhone › Cove › water），里面放三个简短的文件。

## 脚本小组件如何工作

- 脚本会发送包含堆叠、文本、符号、进度条和按钮的布局。Cove 保存布局，由“Cove Script”小组件绘制。
- 小组件会一直显示上次提交的布局，直到脚本再次调用 `set`。
- 按钮指定要运行的脚本。点击后，脚本会在后台运行，随后小组件会重新绘制。
- 按钮触发的脚本无法在屏幕上显示界面。调用对话框、选择器或其他需要打开 Cove 的方法时，会返回 `needs-foreground`。

<a id="in-python"></a>

## Python 脚本

`water/water.py` 保存杯数并绘制小组件：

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

点击按钮会运行 `water/add.py`：

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` 只绘制小组件。手动运行一次即可创建小组件。上面的 `refresh` 设置还会大约每小时运行一次这个脚本，让新的一天从零开始。

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node 脚本

`water/water.mjs`：

```js
import { readFileSync, writeFileSync } from 'node:fs';
import { extension } from 'cove';

const GOAL = 8;
const STATE = new URL('./count.json', import.meta.url);
const today = () => new Date().toISOString().slice(0, 10);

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

## 使用 JSX 的 TypeScript 脚本

在 `.tsx` 文件中，可以用 JSX 编写布局。`VStack`、`Symbol`、`Text`、`Progress`、`Button` 等组件来自 `cove`，生成的节点和前面的写法一样。例如，`<Text size={18}>Hi</Text>` 等同于 `{ type: 'text', text: 'Hi', size: 18 }`。编辑器会自动补全组件属性并标出错误。

`water/water.tsx`：

```tsx
/** @jsxImportSource cove */
import { readFileSync, writeFileSync } from 'node:fs';
import { extension, VStack, Symbol, Text, Progress, Button } from 'cove';

const GOAL = 8;
const STATE = new URL('./count.json', import.meta.url);
const today = () => new Date().toISOString().slice(0, 10);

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

这里的 JSX 用法：

- 首行的 `/** @jsxImportSource cove */` 告诉 TypeScript 和编辑器，此文件的 JSX 用来生成小组件布局。省略它时，只要 `.tsx` 文件导入了 `cove` 且未引用 React，Cove 仍能运行该文件，但编辑器会报错。要为整个文件夹设置此选项，可将 `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` 写入该文件夹的 `tsconfig.json`。
- `<Text>` 内的文字就是它显示的文本。`<Button>` 或 `<Link>` 内的文字会成为标题，其他子元素决定其外观。
- 堆叠中的文字会变成文本节点。`null`、`false` 和 `undefined` 会被略过，因此可以用 `{done && <Text>Done</Text>}`。`map` 生成的列表会被展平。
- 自定义组件就是返回一个节点的函数，例如 `function Drop() { return <Symbol name="drop.fill" />; }`。
- JSX 可以和对象混用，例如用 `{ type: 'divider' }` 作为子节点。不使用 JSX 的 `.mjs` 文件可以直接调用组件，例如 `Text({ children: 'Hi' })`。
- `date` 节点对应 `DateText`，因此仍可使用 JavaScript 自带的 `Date`。`Symbol` 会遮蔽该文件中 JavaScript 自带的 `Symbol`。如果两个都要用，可以给导入的组件换个名称，例如 `import { Symbol as Icon } from 'cove'`。

## 添加到主屏幕

1. 在 Cove 中运行一次 `water/show.py`（或 `water/show.mjs`、`water/show.ts`）。点击“运行”，或在终端中进入 Cove 的文件夹并输入 `python3 water/show.py`。
2. 按住主屏幕，轻点“编辑”，再轻点“添加小组件”。找到 Cove，选择 **Cove Script**，选取小号并添加。
3. 按住新小组件，轻点“编辑小组件”，选择 **water**。
4. 轻点“+1 glass”，稍等片刻，杯数就会增加。

布局中的脚本路径（按钮的 `script` 和 `refresh`）可以是相对于 Cove 文件夹的路径，也可以是绝对路径。

## 布局基础

节点采用 `{"type": ..., ...}` 格式，堆叠节点使用 `children`。可用类型包括 `vstack`、`hstack`、`zstack`、`text`、`symbol`（SF Symbol 名称）、`image`（文件路径，Cove 会复制并缩小图片）、`spacer`、`divider`、`date`（实时倒计时或相对时间）、`gauge`、`progress`、`button` 和 `link`。所有节点都可设置 `padding`、`frame`、`background`、`cornerRadius`、`opacity` 和 `foreground`。颜色可用 `#RRGGBB` 或 `blue`、`secondary`、`accent` 等名称。传入颜色列表可生成渐变。

在 JSX 中，这些类型对应具有相同属性的组件，包括 `VStack`、`HStack`、`ZStack`、`Text`、`Symbol`、`Image`、`Spacer`、`Divider`、`DateText`（对应 `date`）、`Gauge`、`Progress`、`Button` 和 `Link`。

可通过 `families` 为不同尺寸指定布局，例如 `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`。没有单独指定节点的尺寸会使用 `content`。完整列表见 [extension.widget.set](../reference/extension.md#extension.widget.set)。

## 使用限制

- 每个小组件最多 500 个节点、24 层嵌套、256 KB 布局数据和 10 张图片。超出限制会返回 `invalid-input`。
- 刷新脚本大约每隔 `minutes` 分钟运行一次，最短间隔为 15 分钟。实际运行时间由 iOS 决定，通常会晚一些。
- 小组件的布局只在脚本调用 `set` 时更新。时钟和倒计时可以用 `date` 节点，它会自动更新。
- 按钮和刷新脚本没有窗口，可以发送通知、访问文件和日历，或调用其他无需界面的方法。`ui.*`、选择器和触感反馈无法使用。

## 常见问题

- 小组件提示没有内容可显示。运行一次 `show.py`，再编辑小组件并重新选择 `water`。
- 点击按钮没有反应。按钮的 `script` 路径必须指向现有文件，并以 Cove 的文件夹为起点。可以在终端中运行 `python3 water/add.py` 查看错误。
- 出现 `invalid-input`。ID 中可能含有字母、数字、`.`、`_` 和 `-` 之外的字符，也可能是布局超出了上述限制。错误消息会说明原因。

## 接下来可以做什么

- 试试单文件版本。Cove“示例”的 `cove-sdk` 文件夹中，`widget_counter.py` 是一个计数器，“+1”按钮会运行同一个脚本。`water_widget.tsx` 将本指南的小组件写在一个 TSX 文件中。`countdown.mjs` 展示了实时活动。
- 列出或移除小组件可用 [extension.widget.list](../reference/extension.md#extension.widget.list) 和 [extension.widget.remove](../reference/extension.md#extension.widget.remove)。
- 用每日通知提醒自己喝水，参见[早上一条通知看完全天日程](morning-agenda.md)。
- 了解如何在没有窗口时运行脚本，参见[基本概念](../concepts.md)。

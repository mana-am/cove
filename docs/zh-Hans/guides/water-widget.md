# 带按钮的喝水小组件

脚本通过 `extension.widget.set` 描述小组件的布局；小组件会将其显示在主屏幕上，点击按钮即可运行另一个脚本来记录一杯水并重新绘制小组件，无需打开 Cove。

## 你将构建的内容

一个小号小组件：一滴水图标、“5 of 8 glasses”、进度条以及一个“+1 glass”按钮。每点一次就增加一杯。计数每天重新开始。

## 你需要准备

- 在 iPhone 或 iPad 上安装 Cove。无需任何权限：小组件不需要权限。
- 在 Cove 文件夹（我的 iPhone › Cove › water）中创建 `water` 文件夹并放入三个简短的文件。

## 脚本小组件的工作原理

- 你的脚本发送一个布局：堆栈、文本、符号、进度条、按钮。Cove 会将其保存下来，并由“Cove Script”小组件负责渲染。
- 小组件在绘制自身时不会运行你的脚本。它会一直显示上一次的布局，直到脚本再次调用 `set`。
- 按钮会指定一个脚本。点击按钮会在后台运行该脚本，然后重新绘制小组件。
- 通过按钮运行的脚本无法在屏幕上显示任何内容：对话框、选择器以及其他仅限打开 Cove 时使用的方法会以 `needs-foreground` 失败。

<a id="in-python"></a>

## Python 版本脚本

`water/water.py` 负责保存计数并绘制小组件：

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

`water/add.py` 是按钮运行时执行的脚本：

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` 仅绘制小组件而不增加计数。先运行它一次以创建小组件；上面的 `refresh` 也会大约每小时运行它一次，这样新的一天就会从零开始。

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node 版本脚本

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

## 使用 TypeScript 和 JSX 的脚本

在 `.tsx` 文件中，你可以用 JSX 来编写布局。`VStack`、`Symbol`、`Text`、`Progress`、`Button` 等组件均来自 `cove`，每个组件生成的节点都与上面相同：`<Text size={18}>Hi</Text>` 等同于 `{ type: 'text', text: 'Hi', size: 18 }`。编辑器会自动补全它们的属性并标记错误。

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

这里的 JSX 工作方式：

- 第一行 `/** @jsxImportSource cove */` 告诉 TypeScript 和编辑器该文件中的 JSX 用于生成小组件布局。即使没有这一行，Cove 仍然可以运行导入了 `cove` 且未提及 React 的 `.tsx` 文件，但编辑器会报错。如果要应用于整个文件夹，请在其 `tsconfig.json` 中加入 `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}`。
- `<Text>` 内的文本就是它的内容。`<Button>` 或 `<Link>` 内的文本是它的标题；其他子元素则决定它的外观。
- 堆栈中的文本会变成文本节点。`null`、`false` 和 `undefined` 会被忽略，因此 `{done && <Text>Done</Text>}` 可以正常工作。通过 `map` 生成的列表会被展平。
- 你可以把自定义组件写成返回节点的函数：`function Drop() { return <Symbol name="drop.fill" />; }`。
- JSX 可以与对象混用：子元素可以是 `{ type: 'divider' }`。在不使用 JSX 的 `.mjs` 文件中，可以直接调用组件：`Text({ children: 'Hi' })`。
- `date` 节点对应 `DateText`，这样 JavaScript 原生的 `Date` 仍然可以正常使用。`Symbol` 会遮蔽该文件中 JavaScript 原生的 `Symbol`；如果同时需要两者，可以用别名导入：`import { Symbol as Icon } from 'cove'`。

## 添加到主屏幕

1. 在 Cove 中运行一次 `water/show.py`（或 `water/show.mjs`、`water/show.ts`）：点按运行，或在 Cove 文件夹的终端中输入 `python3 water/show.py`。
2. 长按主屏幕，点按“编辑”，然后选择“添加小组件”。找到 Cove 并选择 **Cove Script**。选择小号尺寸并添加。
3. 长按新建的小组件并点按“编辑小组件”，选择 **water**。
4. 点按“+1 glass”。片刻后数字就会增加。

布局中的脚本路径（按钮的 `script`、`refresh`）可以是相对于 Cove 文件夹的路径，也可以是绝对路径。

## 布局基础

节点格式为 `{"type": ..., ...}`，堆栈使用 `children`。除了核心节点（`vstack`、`hstack`、`zstack`、`text`、`symbol`、`image`、`spacer`、`divider`、`date`、`gauge`、`progress`、`button`、`link`），Cove 的 SwiftUI 小组件渲染器支持 28 个组件——包括 `Container`、`Grid`、`LazyVGrid`、形状（`Circle`、`Rectangle`、`RoundedRectangle`、`Capsule`）、渐变（`LinearGradient`、`AngularGradient`、`RadialGradient`）以及图表（`BarChart`、`LineChart`、`AreaChart`、`PieChart`、`Chart`）。每个节点都支持 `padding`、`frame`、`background`、`cornerRadius`、`opacity` 和 `foreground`。颜色可以是 `#RRGGBB` 或 `blue`、`secondary`、`accent` 等名称；颜色列表表示渐变。

在 JSX 中，可以从 `'cove'` 或 `'@mana-sdk/widget'` 导入这 28 个组件中的任意一个（命名为 `*.widget.tsx` 的文件会自动启用小组件 JSX）。你也可以使用 `DataSource` 构建器（`calendar`、`reminders`、`weather`、`health`、`location`、`battery`、`network`、`contacts`、`clipboard`、`deviceInfo`、`storage`、`keychain`、`appGroup`、`fetch`、`static`、`timer`）以及 `validateWidgetSpec`。

如需适配不同尺寸，可以在 `spec` 上传递 `small`、`medium`、`large` 和 `containerBackground`（或使用 `families`：`{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`）。未单独指定节点的尺寸会使用 `content`。完整列表见 [extension.widget.set](../reference/extension.md#extension.widget.set)。

## 限制

- 每个小组件最多 500 个节点、24 层嵌套、256 KB 布局和 10 张图片。超出限制的布局会以 `invalid-input` 失败。
- 刷新脚本大约每隔 `minutes` 分钟运行一次（至少 15 分钟）。实际运行时间由 iOS 决定，通常会更晚一些。
- 只有在脚本调用 `set` 时小组件才会更新。时钟和倒计时请使用 `date` 节点：它会自动更新。
- 按钮和刷新脚本没有窗口。通知、文件、日历等后台方法可以正常使用；`ui.*`、选择器和触感反馈不可用。

## 常见问题

- 小组件提示没有内容可显示：先运行一次 `show.py`，然后编辑小组件并重新选择 `water`。
- 点击后没有反应：按钮的 `script` 路径必须指向相对于 Cove 文件夹的现有文件。可以在终端中尝试运行 `python3 water/add.py` 来查看错误信息。
- `invalid-input`：id 包含除字母、数字、`.`、`_` 和 `-` 以外的字符，或布局超出了上述限制。错误信息会说明具体原因。

## 后续步骤

- 多尺寸仪表盘与单文件示例：查看 Cove 示例中 `cove-sdk` 文件夹里的 `dashboard.widget.tsx`（渐变、`Gauge`、`BarChart`、`small` + `medium` 布局）、`widget_counter.py`、`water_widget.tsx` 和 `countdown.mjs`（实时活动）。
- 配合小组件构建全屏交互式应用：参阅[交互式 React 网页应用](web-apps.md)。
- 列出和移除小组件：[extension.widget.list](../reference/extension.md#extension.widget.list) 和 [extension.widget.remove](../reference/extension.md#extension.widget.remove)。
- 用每日通知提醒自己喝水：[用一条晨间通知汇总你的一天](morning-agenda.md)。
- 了解更多关于无窗口运行的信息：[概念](../concepts.md)。

# ボタン付きの水分補給ウィジェット

スクリプトで`extension.widget.set`を使ってレイアウトを指定すると、ホーム画面にウィジェットが表示されます。ボタンをタップすると、Coveを開かずに別のスクリプトが実行され、杯数を1つ増やしてウィジェットを描画し直します。

## 作るもの

水滴と「目標8杯のうち5杯」という表示、進捗バー、「+1 glass」（1杯追加）ボタンがある小さなウィジェットです。タップするたびに1杯増え、日が変わると杯数がリセットされます。

## 用意するもの

- iPhoneまたはiPadのCove。ウィジェットにアクセス許可は不要です。
- Coveのフォルダ内にある`water`フォルダ（このiPhone内 › Cove › water）に、短いファイルを3つ用意します。

## スクリプトウィジェットの仕組み

- スクリプトはスタック、テキスト、シンボル、進捗バー、ボタンなどのレイアウトを渡します。Coveが保存し、「Cove Script」ウィジェットが描画します。
- ウィジェットの描画時にスクリプトは実行されません。スクリプトが次に`set`を呼び出すまで、最後に渡されたレイアウトが表示されます。
- ボタンには実行するスクリプトを指定します。タップするとバックグラウンドで実行され、その後ウィジェットが描画し直されます。
- ボタンから実行されるスクリプトは画面に何も表示できません。ダイアログやピッカーなど、Coveを開いているときだけ使えるメソッドは`needs-foreground`エラーになります。

<a id="in-python"></a>

## Pythonのスクリプト

`water/water.py`は杯数を記録し、ウィジェットを描画します。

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

ボタンをタップすると`water/add.py`が実行されます。

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py`は杯数を増やさずにウィジェットを描画します。最初に一度実行してウィジェットを作成します。上の`refresh`の設定でも約1時間ごとに実行され、日が変わると杯数がゼロになります。

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Nodeのスクリプト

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

## TypeScriptとJSXのスクリプト

`.tsx`ファイルでは、レイアウトをJSXで書けます。`VStack`、`Symbol`、`Text`、`Progress`、`Button`などは`cove`から読み込み、それぞれ上の例と同じノードを作ります。たとえば`<Text size={18}>Hi</Text>`は`{ type: 'text', text: 'Hi', size: 18 }`になります。エディタではpropsの補完が効き、誤りには印が付きます。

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

ここでのJSXの仕組みは次のとおりです。

- 先頭の`/** @jsxImportSource cove */`は、このファイルのJSXでウィジェットのレイアウトを作ることをTypeScriptとエディタに伝えます。この行がなくても、`cove`をインポートし、Reactへの参照がない`.tsx`ファイルはCoveで実行できますが、エディタにはエラーが表示されます。フォルダ全体に適用するなら、フォルダ内の`tsconfig.json`に`{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}`を書きます。
- `<Text>`の中の文字列は表示テキストです。`<Button>`や`<Link>`の中の文字列はタイトルになり、それ以外の子要素は外観を決めます。
- スタック内の文字列はテキストノードになります。`null`、`false`、`undefined`は省かれるので、`{done && <Text>Done</Text>}`と書けます。`map`でできたリストは平坦化されます。
- 独自のコンポーネントはノードを返す関数です。たとえば`function Drop() { return <Symbol name="drop.fill" />; }`と書けます。
- JSXとオブジェクトは混在できます。たとえば子要素に`{ type: 'divider' }`を指定できます。JSXを使わない`.mjs`ファイルでは、`Text({ children: 'Hi' })`のようにコンポーネントを呼び出します。
- `date`ノードには`DateText`を使うため、JavaScript組み込みの`Date`はそのまま使えます。`Symbol`を読み込むと、そのファイルではJavaScript組み込みの`Symbol`が隠れます。両方必要なら、`import { Symbol as Icon } from 'cove'`のように別名でインポートします。

## ホーム画面に追加する

1. Coveで`water/show.py`（または`water/show.mjs`、`water/show.ts`）を一度実行します。「実行」をタップするか、ターミナルでCoveのフォルダから`python3 water/show.py`を実行します。
2. ホーム画面を長押しし、「編集」から「ウィジェットを追加」をタップします。Coveを探して **Cove Script** を選び、小サイズで追加します。
3. 追加したウィジェットを長押しし、「ウィジェットを編集」をタップして **water** を選びます。
4. 「+1 glass」をタップすると、少し待ってから杯数が増えます。

レイアウト内のスクリプトのパス（ボタンの`script`と`refresh`）は、Coveのフォルダを基準にした相対パスか、絶対パスで指定します。

## レイアウトの基本

ノードは`{"type": ..., ...}`の形式で、スタックには`children`を指定します。種類は`vstack`、`hstack`、`zstack`、`text`、`symbol`（SF Symbolの名前）、`image`（ファイルのパス。Coveが画像をコピーして縮小します）、`spacer`、`divider`、`date`（随時更新されるカウントダウンや相対時刻）、`gauge`、`progress`、`button`、`link`です。すべてのノードで`padding`、`frame`、`background`、`cornerRadius`、`opacity`、`foreground`を使えます。色は`#RRGGBB`や、`blue`、`secondary`、`accent`などの名前で指定します。色のリストを渡すとグラデーションになります。

JSXでは、各種類に同じpropsを持つコンポーネントがあります。`VStack`、`HStack`、`ZStack`、`Text`、`Symbol`、`Image`、`Spacer`、`Divider`、`DateText`（`date`用）、`Gauge`、`Progress`、`Button`、`Link`です。

サイズごとに別のレイアウトを使うには、`families`に`{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`のように指定します。専用のノードを指定していないサイズでは`content`が使われます。全サイズは[extension.widget.set](../reference/extension.md#extension.widget.set)で確認できます。

## 制限

- ウィジェット1つにつき、最大500ノード、深さ24階層、レイアウト256 KB、画像10枚までです。上限を超えると`invalid-input`エラーになります。
- 更新スクリプトはおよそ`minutes`分ごと（最短15分）に実行されます。実際の時刻はiOSが決めるため、予定より遅れることもよくあります。
- ウィジェットの表示が変わるのはスクリプトが`set`を呼び出したときです。時計やカウントダウンには、自動で更新される`date`ノードを使います。
- ボタンや更新から実行するスクリプトにはウインドウがありません。通知やファイル、カレンダーなど、画面表示を伴わないメソッドは使えます。`ui.*`、ピッカー、触覚フィードバックは使えません。

## うまくいかないとき

- ウィジェットに表示する内容がないと表示される場合は、`show.py`を一度実行し、ウィジェットを編集して`water`を選び直します。
- タップしても何も起きない場合は、ボタンの`script`に、Coveのフォルダから見て実在するファイルへのパスを指定します。ターミナルで`python3 water/add.py`を実行するとエラーを確認できます。
- `invalid-input`が出る場合、idに英字、数字、`.`、`_`、`-`以外の文字があるか、レイアウトが上記の制限を超えています。原因はエラーメッセージに表示されます。

## 次に試すこと

- 1ファイル版を試す。Coveのサンプル内の`cove-sdk`フォルダには、+1ボタンから同じスクリプトを実行するカウンター`widget_counter.py`と、このウィジェットを1つのTSXファイルにまとめた`water_widget.tsx`があります。`countdown.mjs`ではライブアクティビティを表示できます。
- ウィジェットの一覧を取得したり削除したりする。[extension.widget.list](../reference/extension.md#extension.widget.list)と[extension.widget.remove](../reference/extension.md#extension.widget.remove)を使います。
- 毎日の通知で水分補給を思い出せるようにする。[毎朝ひとつの通知で今日の予定を確認する](morning-agenda.md)を参照してください。
- ウインドウなしでの実行について詳しく知る。[基本概念](../concepts.md)を参照してください。

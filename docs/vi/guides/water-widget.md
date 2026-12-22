# Tiện ích theo dõi lượng nước uống có nút bấm

Một tập lệnh dùng `extension.widget.set` để mô tả bố cục tiện ích trên Màn hình chính. Khi bạn chạm nút, một tập lệnh khác ghi thêm một ly nước và vẽ lại tiện ích mà không cần mở Cove.

## Bạn sẽ tạo gì

Một tiện ích nhỏ có hình giọt nước, dòng chữ “5 trên 8 ly”, thanh tiến độ và nút “+1 ly”. Mỗi lần chạm, số đếm tăng thêm một ly. Số đếm về 0 mỗi ngày.

## Bạn cần gì

- Cove trên iPhone hoặc iPad. Tiện ích không cần cấp quyền.
- Ba tệp ngắn trong thư mục `water` thuộc thư mục Cove (Trên iPhone của tôi › Cove › water).

## Cách tiện ích tập lệnh hoạt động

- Tập lệnh gửi bố cục gồm các nhóm xếp chồng, văn bản, biểu tượng, thanh tiến độ và nút. Cove lưu bố cục và tiện ích “Cove Script” hiển thị bố cục đó.
- Tiện ích hiển thị bố cục gần nhất cho đến khi một tập lệnh gọi lại `set`.
- Mỗi nút chỉ định một tập lệnh. Khi bạn chạm nút, tập lệnh chạy trong nền, sau đó tiện ích được vẽ lại.
- Tập lệnh chạy từ nút không thể hiển thị nội dung trên màn hình. Hộp thoại, bộ chọn và các phương thức cần mở Cove sẽ báo lỗi `needs-foreground`.

<a id="in-python"></a>

## Tập lệnh Python

`water/water.py` lưu số đếm và vẽ tiện ích.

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

Khi chạm nút, tiện ích chạy `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` vẽ tiện ích mà không tăng số đếm. Chạy tệp này một lần để tạo tiện ích. Thiết lập `refresh` ở trên cũng chạy tệp khoảng mỗi giờ để số đếm về 0 khi sang ngày mới.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Tập lệnh Node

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

## Tập lệnh TypeScript dùng JSX

Trong tệp `.tsx`, bạn có thể viết bố cục bằng JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` và các thành phần khác đến từ `cove`. Mỗi thành phần tạo một nút bố cục như trên. Chẳng hạn, `<Text size={18}>Hi</Text>` tương đương với `{ type: 'text', text: 'Hi', size: 18 }`. Trình soạn thảo tự hoàn thành các thuộc tính và đánh dấu lỗi.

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

Cách JSX hoạt động trong ví dụ này.

- Dòng đầu tiên, `/** @jsxImportSource cove */`, cho TypeScript và trình soạn thảo biết JSX trong tệp dùng để tạo bố cục tiện ích. Thiếu dòng này, Cove vẫn chạy tệp `.tsx` có nhập `cove` và không nhắc đến React, nhưng trình soạn thảo sẽ báo lỗi. Để áp dụng cho toàn thư mục, thêm `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` vào `tsconfig.json`.
- Văn bản trong `<Text>` là nội dung hiển thị. Văn bản trong `<Button>` hoặc `<Link>` là tiêu đề, còn các phần tử con khác quyết định giao diện.
- Văn bản trong nhóm xếp chồng trở thành nút văn bản. `null`, `false` và `undefined` được bỏ qua, nên `{done && <Text>Done</Text>}` hoạt động. Danh sách từ `map` được làm phẳng.
- Thành phần tự viết là hàm trả về một nút, chẳng hạn `function Drop() { return <Symbol name="drop.fill" />; }`.
- Có thể kết hợp JSX với đối tượng, ví dụ dùng `{ type: 'divider' }` làm phần tử con. Trong tệp `.mjs` không có JSX, hãy gọi trực tiếp thành phần, chẳng hạn `Text({ children: 'Hi' })`.
- Nút `date` dùng tên `DateText` để `Date` gốc của JavaScript vẫn hoạt động. `Symbol` che khuất `Symbol` gốc của JavaScript trong tệp đó. Nếu cần dùng cả hai, hãy nhập với tên khác bằng `import { Symbol as Icon } from 'cove'`.

## Thêm tiện ích vào Màn hình chính

1. Chạy `water/show.py` (hoặc `water/show.mjs`, `water/show.ts`) một lần trong Cove. Chạm Run hoặc nhập `python3 water/show.py` trong terminal từ thư mục Cove.
2. Chạm và giữ Màn hình chính, chạm Sửa rồi chạm Thêm tiện ích. Tìm Cove, chọn **Cove Script**, chọn kích thước nhỏ và thêm tiện ích.
3. Chạm và giữ tiện ích mới, rồi chạm Sửa tiện ích. Chọn **water**.
4. Chạm “+1 glass”. Số đếm sẽ tăng sau giây lát.

Đường dẫn tập lệnh trong bố cục (`script` của nút, `refresh`) có thể là đường dẫn tương đối tính từ thư mục Cove hoặc đường dẫn tuyệt đối.

## Kiến thức cơ bản về bố cục

Một nút có dạng `{"type": ..., ...}`, với `children` cho các nhóm xếp chồng. Các kiểu gồm `vstack`, `hstack`, `zstack`, `text`, `symbol` (tên SF Symbol), `image` (đường dẫn tệp mà Cove sao chép và thu nhỏ), `spacer`, `divider`, `date` (đếm ngược trực tiếp hoặc thời gian tương đối), `gauge`, `progress`, `button` và `link`. Mọi nút đều nhận `padding`, `frame`, `background`, `cornerRadius`, `opacity` và `foreground`. Màu có dạng `#RRGGBB` hoặc tên như `blue`, `secondary` hoặc `accent`. Danh sách màu tạo dải chuyển màu.

Trong JSX, các kiểu là những thành phần có cùng thuộc tính, gồm `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (cho `date`), `Gauge`, `Progress`, `Button` và `Link`.

Dùng `families` để chỉ định bố cục theo kích thước, chẳng hạn `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Kích thước nào không có nút riêng sẽ dùng `content`. Xem danh sách đầy đủ tại [extension.widget.set](../reference/extension.md#extension.widget.set).

## Giới hạn

- Mỗi tiện ích có tối đa 500 nút, 24 cấp lồng nhau, 256 KB dữ liệu bố cục và 10 ảnh. Bố cục vượt giới hạn sẽ báo `invalid-input`.
- Tập lệnh làm mới chạy sau khoảng `minutes` phút (tối thiểu 15). iOS quyết định thời điểm thực tế, thường muộn hơn.
- Tiện ích đổi bố cục khi một tập lệnh gọi `set`. Dùng nút `date` cho đồng hồ và bộ đếm ngược để thời gian tự cập nhật.
- Tập lệnh của nút và tập lệnh làm mới đều chạy không có cửa sổ. Thông báo, tệp, lịch và các phương thức chạy nền khác vẫn hoạt động. `ui.*`, bộ chọn và phản hồi cảm ứng không hoạt động.

## Xử lý sự cố

- Tiện ích báo chưa có nội dung. Chạy `show.py` một lần rồi sửa tiện ích và chọn lại `water`.
- Chạm nút mà không thấy gì xảy ra. Đường dẫn `script` của nút phải trỏ đến tệp hiện có, tính từ thư mục Cove. Thử chạy `python3 water/add.py` trong terminal để xem lỗi.
- Gặp `invalid-input`. ID có ký tự ngoài chữ cái, chữ số, `.`, `_` và `-`, hoặc bố cục vượt giới hạn nêu trên. Thông báo lỗi cho biết nguyên nhân.

## Bước tiếp theo

- Với phiên bản một tệp, xem `widget_counter.py` trong thư mục `cove-sdk` thuộc Examples của Cove. Nút +1 chạy lại chính tập lệnh đếm đó. Cùng thư mục có `water_widget.tsx`, phiên bản một tệp TSX của tiện ích này, và `countdown.mjs` minh họa Hoạt động trực tiếp.
- Liệt kê và xóa tiện ích bằng [extension.widget.list](../reference/extension.md#extension.widget.list) và [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Đặt thông báo nhắc uống nước hằng ngày theo hướng dẫn [Lịch trong ngày qua một thông báo buổi sáng](morning-agenda.md).
- Tìm hiểu cách chạy tập lệnh không có cửa sổ trong [Khái niệm](../concepts.md).

# ວິດເຈັດນັບຈອກນ້ຳທີ່ມີປຸ່ມ

ສະຄຣິບກຳນົດໂຄງຮ່າງວິດເຈັດດ້ວຍ `extension.widget.set`. ວິດເຈັດສະແດງໂຄງຮ່າງນັ້ນເທິງໜ້າຈໍຫຼັກ. ປຸ່ມຈະເອີ້ນອີກສະຄຣິບໜຶ່ງເພື່ອນັບເພີ່ມໜຶ່ງຈອກແລະສະແດງວິດເຈັດຄືນໃໝ່ ໂດຍບໍ່ຕ້ອງເປີດ Cove.

## ສິ່ງທີ່ຈະສ້າງ

ວິດເຈັດນ້ອຍໆ ມີຮູບຢອດນ້ຳ, ຂໍ້ຄວາມ “5 ຈາກ 8 ຈອກ”, ແຖບຄວາມຄືບໜ້າ ແລະປຸ່ມ “+1 ຈອກ”. ແຕະແຕ່ລະຄັ້ງຈະເພີ່ມໜຶ່ງຈອກ. ເລີ່ມນັບໃໝ່ທຸກມື້.

## ສິ່ງທີ່ຕ້ອງມີ

- Cove ໃນ iPhone ຫຼື iPad. ວິດເຈັດໃຊ້ໄດ້ໂດຍບໍ່ຕ້ອງຂໍສິດ.
- ໄຟລ໌ສັ້ນໆ ສາມໄຟລ໌ໃນໂຟນເດີ `water` ພາຍໃນໂຟນເດີ Cove (On My iPhone › Cove › water).

## ວິດເຈັດສະຄຣິບເຮັດວຽກແນວໃດ

- ສະຄຣິບສົ່ງໂຄງຮ່າງທີ່ມີກຸ່ມອົງປະກອບ, ຂໍ້ຄວາມ, ສັນຍາລັກ, ແຖບຄວາມຄືບໜ້າ ແລະປຸ່ມ. Cove ເກັບໂຄງຮ່າງໄວ້ ແລະວິດເຈັດ “Cove Script” ສະແດງມັນ.
- ວິດເຈັດສະແດງໂຄງຮ່າງລ່າສຸດຈົນກວ່າສະຄຣິບຈະເອີ້ນ `set` ອີກຄັ້ງ. ການສະແດງຜົນບໍ່ຕ້ອງແລ່ນສະຄຣິບ.
- ປຸ່ມລະບຸສະຄຣິບທີ່ຈະແລ່ນ. ເມື່ອແຕະ, ສະຄຣິບຈະແລ່ນຢູ່ເບື້ອງຫຼັງ ແລ້ວວິດເຈັດຈະສະແດງຜົນຄືນໃໝ່.
- ສະຄຣິບທີ່ເອີ້ນຈາກປຸ່ມສະແດງຫຍັງເທິງໜ້າຈໍບໍ່ໄດ້. ກ່ອງໂຕ້ຕອບ, ຕົວເລືອກ ແລະເມທອດອື່ນທີ່ຕ້ອງເປີດ Cove ຈະແຈ້ງ `needs-foreground`.

<a id="in-python"></a>

## ສະຄຣິບ Python

`water/water.py` ເກັບຈຳນວນຈອກແລະສະແດງວິດເຈັດ.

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

ປຸ່ມຈະແລ່ນ `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` ສະແດງວິດເຈັດໂດຍບໍ່ເພີ່ມຈຳນວນ. ແລ່ນມັນໜຶ່ງຄັ້ງເພື່ອສ້າງວິດເຈັດ. `refresh` ຂ້າງເທິງຈະແລ່ນມັນປະມານທຸກຊົ່ວໂມງ ເພື່ອໃຫ້ມື້ໃໝ່ເລີ່ມຈາກສູນ.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## ສະຄຣິບ Node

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

## ສະຄຣິບ TypeScript ກັບ JSX

ໃນໄຟລ໌ `.tsx` ທ່ານຂຽນໂຄງຮ່າງເປັນ JSX ໄດ້. `VStack`, `Symbol`, `Text`, `Progress`, `Button` ແລະອົງປະກອບອື່ນມາຈາກ `cove`. ແຕ່ລະອັນສ້າງໂນດຄືກັບຕົວຢ່າງດ້ານເທິງ. `<Text size={18}>Hi</Text>` ເທົ່າກັບ `{ type: 'text', text: 'Hi', size: 18 }`. ຕົວແກ້ໄຂຊ່ວຍເຕີມ props ແລະໝາຍຈຸດທີ່ຂຽນຜິດ.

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

ວິທີໃຊ້ JSX ໃນຕົວຢ່າງນີ້

- ແຖວທຳອິດ `/** @jsxImportSource cove */` ບອກ TypeScript ແລະຕົວແກ້ໄຂວ່າ JSX ໃນໄຟລ໌ນີ້ໃຊ້ສ້າງໂຄງຮ່າງວິດເຈັດ. ຖ້າຂາດແຖວນີ້ Cove ຍັງແລ່ນໄຟລ໌ `.tsx` ທີ່ນຳເຂົ້າ `cove` ແລະບໍ່ອ້າງເຖິງ React ໄດ້ ແຕ່ຕົວແກ້ໄຂຈະສະແດງຂໍ້ຜິດພາດ. ຖ້າຈະຕັ້ງຄ່າທັງໂຟນເດີ ໃຫ້ໃສ່ `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` ໃນ `tsconfig.json`.
- ຂໍ້ຄວາມໃນ `<Text>` ແມ່ນເນື້ອໃນ. ຂໍ້ຄວາມໃນ `<Button>` ຫຼື `<Link>` ແມ່ນຊື່ທີ່ສະແດງ. ອົງປະກອບລູກອື່ນໆ ກຳນົດຮູບລັກສະນະ.
- ຂໍ້ຄວາມໃນກຸ່ມຈະກາຍເປັນໂນດຂໍ້ຄວາມ. ຄ່າ `null`, `false` ແລະ `undefined` ຈະຖືກຂ້າມ ດັ່ງນັ້ນ `{done && <Text>Done</Text>}` ຈຶ່ງໃຊ້ໄດ້. ລາຍການຈາກ `map` ຈະຖືກຮວມເປັນລາຍການຊັ້ນດຽວ.
- ອົງປະກອບທີ່ຂຽນເອງແມ່ນຟັງຊັນທີ່ສົ່ງໂນດກັບຄືນ ເຊັ່ນ `function Drop() { return <Symbol name="drop.fill" />; }`.
- ໃຊ້ JSX ແລະອອບເຈັກປົນກັນໄດ້. ອົງປະກອບລູກອາດເປັນ `{ type: 'divider' }`. ໃນໄຟລ໌ `.mjs` ທີ່ບໍ່ມີ JSX ໃຫ້ເອີ້ນອົງປະກອບດ້ວຍ `Text({ children: 'Hi' })`.
- ໂນດ `date` ໃຊ້ຊື່ `DateText` ເພື່ອໃຫ້ `Date` ຂອງ JavaScript ຍັງໃຊ້ໄດ້. `Symbol` ຈະບັງ `Symbol` ຂອງ JavaScript ໃນໄຟລ໌ນັ້ນ. ຖ້າຕ້ອງໃຊ້ທັງສອງ ໃຫ້ນຳເຂົ້າດ້ວຍຊື່ອື່ນ ເຊັ່ນ `import { Symbol as Icon } from 'cove'`.

## ເພີ່ມລົງໃນໜ້າຈໍຫຼັກ

1. ແລ່ນ `water/show.py` (ຫຼື `water/show.mjs`, `water/show.ts`) ໜຶ່ງຄັ້ງໃນ Cove. ແຕະ Run ຫຼືພິມ `python3 water/show.py` ໃນເທີມິນັລຈາກໂຟນເດີ Cove.
2. ແຕະໜ້າຈໍຫຼັກຄ້າງໄວ້, ແຕະ Edit ແລ້ວແຕະ Add Widget. ຊອກຫາ Cove ແລະເລືອກ **Cove Script**. ເລືອກຂະໜາດນ້ອຍແລ້ວເພີ່ມວິດເຈັດ.
3. ແຕະວິດເຈັດໃໝ່ຄ້າງໄວ້ ແລ້ວແຕະ Edit Widget. ເລືອກ **water**.
4. ແຕະ “+1 glass”. ຕົວເລກຈະເພີ່ມຂຶ້ນໃນອີກບຶດໜຶ່ງ.

ເສັ້ນທາງສະຄຣິບໃນໂຄງຮ່າງ (`script` ຂອງປຸ່ມ ແລະ `refresh`) ອາດອ້າງອີງຈາກໂຟນເດີ Cove ຫຼືເປັນເສັ້ນທາງເຕັມ.

## ພື້ນຖານຂອງໂຄງຮ່າງ

ໂນດມີຮູບແບບ `{"type": ..., ...}`. ໂນດແບບກຸ່ມມີ `children`. ປະເພດທີ່ຮອງຮັບມີ `vstack`, `hstack`, `zstack`, `text`, `symbol` (ຊື່ SF Symbol), `image` (ເສັ້ນທາງໄຟລ໌ທີ່ Cove ຈະຄັດລອກແລະຫຍໍ້ຂະໜາດ), `spacer`, `divider`, `date` (ເວລານັບຖອຍຫຼັງຫຼືເວລາທຽບກັບປັດຈຸບັນ), `gauge`, `progress`, `button` ແລະ `link`. ທຸກໂນດຮັບ `padding`, `frame`, `background`, `cornerRadius`, `opacity` ແລະ `foreground`. ລະບຸສີດ້ວຍ `#RRGGBB` ຫຼືຊື່ເຊັ່ນ `blue`, `secondary` ຫຼື `accent`. ລາຍການຫຼາຍສີຈະສ້າງການໄລ່ສີ.

ໃນ JSX ແຕ່ລະປະເພດເປັນອົງປະກອບທີ່ຮັບ props ດຽວກັນ ຄື `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (ສຳລັບ `date`), `Gauge`, `Progress`, `Button` ແລະ `Link`.

ເພື່ອກຳນົດໂຄງຮ່າງຕາມຂະໜາດ ໃຫ້ລະບຸ `families` ເຊັ່ນ `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. ຂະໜາດທີ່ບໍ່ມີໂນດສະເພາະຈະໃຊ້ `content`. ເບິ່ງລາຍການຄົບຖ້ວນໃນ [extension.widget.set](../reference/extension.md#extension.widget.set).

## ຂໍ້ຈຳກັດ

- ວິດເຈັດໜຶ່ງມີໄດ້ສູງສຸດ 500 ໂນດ, ຊ້ອນກັນເລິກ 24 ຊັ້ນ, ໂຄງຮ່າງ 256 KB ແລະ 10 ຮູບ. ເມື່ອເກີນຂີດຈຳກັດຈະແຈ້ງ `invalid-input`.
- ສະຄຣິບອັບເດດຈະແລ່ນປະມານທຸກ `minutes` ນາທີ (ຢ່າງໜ້ອຍ 15). iOS ກຳນົດເວລາຈິງ ເຊິ່ງມັກຈະຊ້າກວ່າເວລາທີ່ລະບຸ.
- ວິດເຈັດຈະປ່ຽນເມື່ອສະຄຣິບເອີ້ນ `set` ເທົ່ານັ້ນ. ໃຊ້ໂນດ `date` ສຳລັບໂມງແລະການນັບຖອຍຫຼັງ ເພາະມັນອັບເດດເອງ.
- ສະຄຣິບຈາກປຸ່ມແລະສະຄຣິບອັບເດດແລ່ນໂດຍບໍ່ມີໜ້າຕ່າງ. ການແຈ້ງເຕືອນ, ໄຟລ໌, ປະຕິທິນ ແລະເມທອດອື່ນທີ່ບໍ່ຕ້ອງໂຕ້ຕອບຍັງໃຊ້ໄດ້. `ui.*`, ຕົວເລືອກ ແລະການສັ່ນຕອບສະໜອງໃຊ້ບໍ່ໄດ້.

## ບັນຫາທີ່ອາດພົບ

- ຖ້າວິດເຈັດບອກວ່າບໍ່ມີຫຍັງໃຫ້ສະແດງ ໃຫ້ແລ່ນ `show.py` ໜຶ່ງຄັ້ງ ແລ້ວແກ້ໄຂວິດເຈັດເພື່ອເລືອກ `water` ອີກຄັ້ງ.
- ຖ້າແຕະແລ້ວບໍ່ມີຫຍັງເກີດຂຶ້ນ ໃຫ້ກວດວ່າເສັ້ນທາງ `script` ຂອງປຸ່ມຊີ້ໄປຫາໄຟລ໌ທີ່ມີຢູ່ຈິງ ໂດຍອ້າງອີງຈາກໂຟນເດີ Cove. ລອງແລ່ນ `python3 water/add.py` ໃນເທີມິນັລເພື່ອເບິ່ງຂໍ້ຜິດພາດ.
- `invalid-input` ເກີດເມື່ອ ID ມີອັກຂະລະອື່ນນອກຈາກຕົວອັກສອນ, ຕົວເລກ, `.`, `_` ແລະ `-` ຫຼືເມື່ອໂຄງຮ່າງເກີນຂີດຈຳກັດຂ້າງເທິງ. ຂໍ້ຄວາມຈະລະບຸສາເຫດ.

## ຂັ້ນຕອນຕໍ່ໄປ

- ສະບັບໄຟລ໌ດຽວຢູ່ໃນໂຟນເດີ `cove-sdk` ຂອງ Examples ໃນ Cove. `widget_counter.py` ເປັນຕົວນັບທີ່ປຸ່ມ +1 ແລ່ນສະຄຣິບດຽວກັນ. `water_widget.tsx` ແມ່ນວິດເຈັດນີ້ໃນໄຟລ໌ TSX ດຽວ. `countdown.mjs` ສະແດງ Live Activity.
- ເບິ່ງແລະລຶບວິດເຈັດດ້ວຍ [extension.widget.list](../reference/extension.md#extension.widget.list) ແລະ [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- ຕັ້ງການແຈ້ງເຕືອນດື່ມນ້ຳທຸກມື້. ເບິ່ງ [ຕາຕະລາງມື້ນີ້ໃນການແຈ້ງເຕືອນຕອນເຊົ້າຄັ້ງດຽວ](morning-agenda.md).
- ອ່ານເລື່ອງການແລ່ນສະຄຣິບໂດຍບໍ່ເປີດໜ້າຕ່າງໃນ [ແນວຄິດພື້ນຖານ](../concepts.md).

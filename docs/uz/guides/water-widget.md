# Suv ichishni kuzatuvchi tugmali vidjet

Skript vidjet maketini `extension.widget.set` orqali belgilaydi. Vidjet uni bosh ekranda ko‘rsatadi. Tugma esa Cove ilovasini ochmasdan hisobga bir stakan qo‘shadigan va vidjetni qayta chizadigan boshqa skriptni ishga tushiradi.

## Nima yaratasiz

Kichik vidjetda suv tomchisi, “8 stakandan 5 tasi” yozuvi, jarayon indikatori va “+1 stakan” tugmasi bo‘ladi. Har bosganda hisobga bir stakan qo‘shiladi. Hisob har kuni noldan boshlanadi.

## Nimalar kerak

- iPhone yoki iPad qurilmangizda Cove. Vidjetga ruxsatlar kerak emas.
- Cove jildi ichidagi `water` jildida uchta qisqa fayl (On My iPhone › Cove › water).

## Skript vidjetlari qanday ishlaydi

- Skriptingiz maketni yuboradi. Unda elementlar guruhlari, matn, belgilar, jarayon indikatori va tugmalar bo‘lishi mumkin. Cove uni saqlaydi, “Cove Script” vidjeti esa chizadi.
- Vidjetni chizish uchun skript ishga tushirilmaydi. Skript yana `set` ni chaqirguncha oxirgi maket ko‘rsatiladi.
- Tugmada skript ko‘rsatiladi. Tugma bosilganda skript fonda ishlaydi, so‘ng vidjet qayta chiziladi.
- Tugma orqali ishlaydigan skriptlar ekranda hech narsa ko‘rsata olmaydi. Dialoglar, tanlash oynalari va Cove ochiq bo‘lishini talab qiladigan boshqa metodlar `needs-foreground` xatosini qaytaradi.

<a id="in-python"></a>

## Python skriptlari

`water/water.py` hisobni saqlaydi va vidjetni chizadi.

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

Tugma `water/add.py` skriptini ishga tushiradi.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` vidjetni hisobga stakan qo‘shmasdan chizadi. Vidjetni yaratish uchun uni bir marta ishga tushiring. Yuqoridagi `refresh` sozlamasi skriptni taxminan har soatda ishga tushiradi, shunda yangi kun noldan boshlanadi.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node skriptlari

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

## TypeScript va JSX skriptlari

`.tsx` faylida maketni JSX shaklida yozishingiz mumkin. `VStack`, `Symbol`, `Text`, `Progress`, `Button` va boshqa komponentlar `cove` dan olinadi. Ularning har biri yuqoridagi bilan bir xil tugun yaratadi. Masalan, `<Text size={18}>Hi</Text>` — `{ type: 'text', text: 'Hi', size: 18 }` bilan bir xil. Muharrir komponent xossalarini to‘ldirishga yordam beradi va xatolarni belgilaydi.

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

Bu yerda JSX quyidagicha ishlaydi.

- Birinchi qator, `/** @jsxImportSource cove */`, TypeScript va muharrirga fayldagi JSX vidjet maketlarini yaratishini bildiradi. Bu qatorsiz ham Cove `cove` ni import qiladigan va React ishlatilmagan `.tsx` faylini bajaradi, lekin muharrir xatolarni ko‘rsatadi. Butun jildga tatbiq qilish uchun uning `tsconfig.json` fayliga `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` ni yozing.
- `<Text>` ichidagi yozuv uning matni bo‘ladi. `<Button>` yoki `<Link>` ichidagi matn uning sarlavhasi bo‘ladi, qolgan ichki elementlar esa ko‘rinishini belgilaydi.
- Elementlar guruhi ichidagi matn matn tuguniga aylanadi. `null`, `false` va `undefined` tashlab ketiladi, shuning uchun `{done && <Text>Done</Text>}` ishlaydi. `map` qaytargan ro‘yxatlar bitta darajaga keltiriladi.
- O‘z komponentlaringiz tugun qaytaradigan funksiyalardir. Masalan, `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX va obyektlarni aralashtirish mumkin. Ichki element `{ type: 'divider' }` bo‘lishi mumkin. JSX ishlatilmaydigan `.mjs` faylida komponentni funksiya sifatida chaqiring, masalan, `Text({ children: 'Hi' })`.
- JavaScript’ning o‘zidagi `Date` ishlayverishi uchun `date` tuguniga `DateText` mos keladi. `Symbol` shu faylda JavaScript’ning o‘zidagi `Symbol` ni yashiradi. Ikkalasi ham kerak bo‘lsa, komponentni boshqa nom bilan import qiling: `import { Symbol as Icon } from 'cove'`.

## Vidjetni bosh ekranga qo‘shish

1. Cove’da `water/show.py` (yoki `water/show.mjs`, `water/show.ts`) ni bir marta ishga tushiring. Run tugmasini bosing yoki terminalda Cove jildidan `python3 water/show.py` buyrug‘ini bajaring.
2. Bosh ekranni bosib turing, Edit, so‘ng Add Widget tugmasini bosing. Cove’ni topib, **Cove Script** vidjetini tanlang. Kichik o‘lchamni tanlab, vidjetni qo‘shing.
3. Yangi vidjetni bosib turing va Edit Widget tugmasini bosing. **water** ni tanlang.
4. “+1 glass” tugmasini bosing. Bir ozdan keyin hisob ortadi.

Maketdagi skript yo‘llari (tugmaning `script` qiymati, `refresh`) Cove jildiga nisbatan yoki mutlaq yo‘l sifatida beriladi.

## Maket asoslari

Tugun `{"type": ..., ...}` shaklida yoziladi, guruhlar esa `children` orqali ichki elementlarni oladi. Turlari quyidagilar: `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbols belgisi nomi), `image` (fayl yo‘li, Cove uni nusxalab kichraytiradi), `spacer`, `divider`, `date` (jonli teskari sanoq yoki nisbiy vaqt), `gauge`, `progress`, `button` va `link`. Har bir tugun `padding`, `frame`, `background`, `cornerRadius`, `opacity` va `foreground` qiymatlarini qabul qiladi. Ranglar `#RRGGBB` shaklida yoki `blue`, `secondary`, `accent` kabi nom bilan beriladi. Ranglar ro‘yxati gradiyent hosil qiladi.

JSX’da turlar bir xil xossalarga ega komponentlardir: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date` uchun), `Gauge`, `Progress`, `Button` va `Link`.

Turli o‘lchamlar uchun `families` ni bering: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Alohida tuguni yo‘q o‘lcham `content` dan foydalanadi. To‘liq ro‘yxat [extension.widget.set](../reference/extension.md#extension.widget.set) sahifasida.

## Cheklovlar

- Har bir vidjetda ko‘pi bilan 500 ta tugun, 24 daraja chuqurlik, 256 KB maket va 10 ta rasm bo‘lishi mumkin. Chegaradan oshgan maket `invalid-input` xatosini qaytaradi.
- Yangilash skripti taxminan har `minutes` daqiqada (kamida 15) ishlaydi. Aniq vaqtni iOS belgilaydi va u ko‘pincha kechroq bo‘ladi.
- Vidjet faqat skript `set` ni chaqirganda o‘zgaradi. Soat va teskari sanoq uchun o‘zi yangilanadigan `date` tugunidan foydalaning.
- Tugma va yangilash skriptlarining oynasi bo‘lmaydi. Bildirishnomalar, fayllar, taqvim va oynasiz ishlaydigan boshqa metodlardan foydalanish mumkin. `ui.*`, tanlash oynalari va taktil javob ishlamaydi.

## Muammo yuz bersa

- Vidjet ko‘rsatadigan ma’lumot yo‘qligini bildirsa, `show.py` ni bir marta ishga tushiring, keyin vidjetni tahrirlab, `water` ni qayta tanlang.
- Tugma bosilganda hech narsa bo‘lmasa, tugmaning `script` yo‘li Cove jildiga nisbatan mavjud faylni ko‘rsatishini tekshiring. Xatolarni ko‘rish uchun terminalda `python3 water/add.py` ni sinab ko‘ring.
- `invalid-input` chiqsa, identifikatorda harf, raqam, `.`, `_` va `-` dan boshqa belgilar bor yoki maket yuqoridagi cheklovlardan birini buzgan. Xabarda qaysi biri ekani aytiladi.

## Keyingi qadamlar

- Bitta faylli variantlar. Cove’ning Examples bo‘limidagi `cove-sdk` jildida `widget_counter.py` bor. U +1 tugmasi aynan shu skriptni ishga tushiradigan hisoblagich. Shu jilddagi `water_widget.tsx` bu vidjetning bitta TSX fayldagi varianti. `countdown.mjs` esa Live Activity ko‘rsatadi.
- Vidjetlarni ro‘yxatlash va olib tashlash uchun [extension.widget.list](../reference/extension.md#extension.widget.list) va [extension.widget.remove](../reference/extension.md#extension.widget.remove) sahifalarini ko‘ring.
- Har kuni suv ichishni eslatadigan bildirishnoma uchun [Kuningiz bitta ertalabki bildirishnomada](morning-agenda.md) qo‘llanmasini ko‘ring.
- Oynasiz ishlash haqida batafsil [Asosiy tushunchalar](../concepts.md) bo‘limida.

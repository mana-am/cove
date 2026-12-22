# Widget minum air dengan butang

Skrip menetapkan reka letak widget dengan `extension.widget.set`. Widget memaparkannya pada skrin utama. Butangnya menjalankan skrip lain untuk menambah kiraan satu gelas dan melukis semula widget tanpa membuka Cove.

## Apa yang akan anda bina

Widget kecil dengan simbol titisan air, teks "5 of 8 glasses" (5 daripada 8 gelas), bar kemajuan dan butang "+1 glass". Setiap ketikan menambah satu gelas. Kiraan bermula semula setiap hari.

## Apa yang anda perlukan

- Cove pada iPhone atau iPad. Widget tidak memerlukan kebenaran.
- Tiga fail ringkas dalam folder `water` di dalam folder Cove (Pada iPhone Saya › Cove › water).

## Cara widget skrip berfungsi

- Skrip menghantar reka letak yang mengandungi tindanan, teks, simbol, bar kemajuan dan butang. Cove menyimpannya dan widget "Cove Script" melukisnya.
- Widget memaparkan reka letak terakhir sehingga skrip memanggil `set` semula. Ia tidak menjalankan skrip untuk melukis dirinya sendiri.
- Setiap butang menentukan skrip yang akan dijalankan. Apabila anda mengetik butang, skrip dijalankan di latar belakang, kemudian widget dilukis semula.
- Skrip yang dijalankan melalui butang tidak boleh memaparkan apa-apa pada skrin. Dialog, pemilih dan kaedah lain yang memerlukan Cove dibuka gagal dengan `needs-foreground`.

<a id="in-python"></a>

## Skrip dalam Python

`water/water.py` menyimpan kiraan dan melukis widget.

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

Butang menjalankan `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` melukis widget tanpa menambah kiraan. Jalankannya sekali untuk mencipta widget. Tetapan `refresh` di atas turut menjalankannya kira-kira setiap jam supaya kiraan bermula daripada sifar pada hari baharu.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Skrip dalam Node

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

## Skrip dalam TypeScript dengan JSX

Dalam fail `.tsx`, anda boleh menulis reka letak dalam JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` dan komponen lain datang daripada `cove`. Setiap komponen menghasilkan nod seperti dalam contoh di atas. Sebagai contoh, `<Text size={18}>Hi</Text>` bersamaan dengan `{ type: 'text', text: 'Hi', size: 18 }`. Editor melengkapkan prop dan menandakan ralat.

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

Cara JSX berfungsi di sini

- Baris pertama, `/** @jsxImportSource cove */`, memberitahu TypeScript dan editor bahawa JSX dalam fail ini membina reka letak widget. Tanpa baris ini, Cove masih menjalankan fail `.tsx` yang mengimport `cove` dan tidak merujuk React, tetapi editor memaparkan ralat. Untuk menggunakannya pada seluruh folder, masukkan `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` dalam `tsconfig.json` folder itu.
- Teks dalam `<Text>` menjadi kandungan teksnya. Teks dalam `<Button>` atau `<Link>` menjadi tajuknya, manakala elemen anak yang lain menentukan rupanya.
- Teks dalam tindanan menjadi nod teks. `null`, `false` dan `undefined` dilangkau, jadi `{done && <Text>Done</Text>}` berfungsi. Senarai yang dihasilkan oleh `map` diratakan.
- Komponen anda sendiri ialah fungsi yang mengembalikan nod, contohnya `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX dan objek boleh digabungkan. Contohnya, elemen anak boleh berupa `{ type: 'divider' }`. Dalam fail `.mjs` tanpa JSX, panggil komponen seperti `Text({ children: 'Hi' })`.
- Nod `date` menggunakan `DateText` supaya `Date` terbina dalam JavaScript kekal berfungsi. `Symbol` melindungi nama `Symbol` terbina dalam JavaScript dalam fail itu. Jika anda perlukan kedua-duanya, import dengan nama lain melalui `import { Symbol as Icon } from 'cove'`.

## Tambahkan pada skrin utama

1. Jalankan `water/show.py` (atau `water/show.mjs`, `water/show.ts`) sekali dalam Cove. Ketik Run atau taip `python3 water/show.py` dalam terminal dari folder Cove.
2. Sentuh dan tahan skrin utama, ketik Edit, kemudian Tambah Widget. Cari Cove dan pilih **Cove Script**. Pilih saiz kecil dan tambah widget.
3. Sentuh dan tahan widget baharu, kemudian ketik Edit Widget. Pilih **water**.
4. Ketik "+1 glass". Kiraan bertambah seketika kemudian.

Laluan skrip dalam reka letak (`script` bagi butang, `refresh`) boleh menggunakan laluan relatif kepada folder Cove atau laluan mutlak.

## Asas reka letak

Nod ditulis sebagai `{"type": ..., ...}` dengan `children` untuk tindanan. Jenis yang tersedia ialah `vstack`, `hstack`, `zstack`, `text`, `symbol` (nama SF Symbol), `image` (laluan fail yang disalin dan dikecilkan oleh Cove), `spacer`, `divider`, `date` (kira detik langsung atau masa relatif), `gauge`, `progress`, `button` dan `link`. Setiap nod menerima `padding`, `frame`, `background`, `cornerRadius`, `opacity` dan `foreground`. Warna boleh dinyatakan sebagai `#RRGGBB` atau dengan nama seperti `blue`, `secondary` atau `accent`. Senarai warna menghasilkan kecerunan.

Dalam JSX, jenis ini ialah komponen dengan prop yang sama, iaitu `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (untuk `date`), `Gauge`, `Progress`, `Button` dan `Link`.

Untuk saiz berbeza, tetapkan `families` seperti `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Saiz yang tiada nod tersendiri menggunakan `content`. Senarai lengkap tersedia dalam [extension.widget.set](../reference/extension.md#extension.widget.set).

## Had

- Setiap widget menyokong sehingga 500 nod, 24 aras kedalaman, 256 KB data reka letak dan 10 imej. Reka letak yang melebihi had gagal dengan `invalid-input`.
- Skrip muat semula berjalan pada selang kira-kira `minutes` minit (sekurang-kurangnya 15). iOS menentukan masa sebenar, selalunya lebih lewat.
- Widget berubah hanya apabila skrip memanggil `set`. Gunakan nod `date` untuk jam dan kira detik supaya paparan dikemas kini secara automatik.
- Skrip butang dan skrip muat semula berjalan tanpa tetingkap. Pemberitahuan, fail, kalendar dan kaedah lain yang berjalan senyap berfungsi, manakala `ui.*`, pemilih dan haptik tidak tersedia.

## Jika ada masalah

- Jika widget tiada apa-apa untuk dipaparkan, jalankan `show.py` sekali, kemudian edit widget dan pilih `water` semula.
- Jika tiada apa berlaku apabila butang diketuk, pastikan laluan `script` butang merujuk kepada fail yang wujud, relatif kepada folder Cove. Cuba `python3 water/add.py` dalam terminal untuk melihat ralat.
- Jika `invalid-input` muncul, ID mengandungi aksara selain huruf, digit, `.`, `_` dan `-`, atau reka letak melebihi had. Mesej ralat menyatakan puncanya.

## Langkah seterusnya

- Cuba versi satu fail. Dalam folder `cove-sdk` pada bahagian Contoh dalam Cove, `widget_counter.py` ialah pembilang yang menjalankan skrip sama apabila butang +1 diketuk, `water_widget.tsx` ialah widget ini dalam satu fail TSX, dan `countdown.mjs` memaparkan Aktiviti Langsung.
- Untuk menyenaraikan dan membuang widget, lihat [extension.widget.list](../reference/extension.md#extension.widget.list) dan [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Untuk mengingatkan diri supaya minum air melalui pemberitahuan harian, lihat [Jadual harian anda dalam satu pemberitahuan pagi](morning-agenda.md).
- Untuk mengetahui lebih lanjut tentang cara skrip berjalan tanpa tetingkap, lihat [Konsep](../concepts.md).

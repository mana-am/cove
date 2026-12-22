# Widget pencatat air minum dengan tombol

Skrip menentukan tata letak widget di Layar Utama dengan `extension.widget.set`. Saat diketuk, tombol widget menjalankan skrip lain untuk mencatat satu gelas dan menggambar ulang widget tanpa membuka Cove.

## Yang akan Anda buat

Widget kecil berisi ikon tetes air, tulisan “5 dari 8 gelas”, bar kemajuan, dan tombol “+1 gelas”. Setiap ketukan menambah hitungan satu gelas. Hitungan kembali ke nol setiap hari.

## Yang Anda perlukan

- Cove di iPhone atau iPad. Widget tidak memerlukan izin.
- Tiga file pendek dalam folder `water` di folder Cove (Di iPhone Saya › Cove › water).

## Cara kerja widget skrip

- Skrip mengirim tata letak yang berisi tumpukan, teks, simbol, bar kemajuan, dan tombol. Cove menyimpannya dan widget “Cove Script” menampilkannya.
- Widget menampilkan tata letak terakhir yang disimpan hingga sebuah skrip kembali memanggil `set`.
- Tombol menentukan skrip yang akan dijalankan di latar belakang saat diketuk. Setelah itu, widget digambar ulang.
- Skrip yang dijalankan dari tombol tidak bisa menampilkan apa pun di layar. Dialog, pemilih, dan metode lain yang mengharuskan Cove terbuka menghasilkan galat `needs-foreground`.

<a id="in-python"></a>

## Skrip Python

`water/water.py` menyimpan hitungan dan menggambar widget.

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

Tombol menjalankan `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` menggambar widget tanpa menambah hitungan. Jalankan sekali untuk membuat widget. Opsi `refresh` di atas juga menjalankannya sekitar sekali setiap jam agar hitungan kembali ke nol saat hari berganti.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Skrip Node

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

## Skrip TypeScript dengan JSX

Dalam file `.tsx`, Anda bisa menulis tata letak dalam JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button`, dan komponen lainnya berasal dari `cove`. Setiap komponen menghasilkan simpul seperti pada contoh sebelumnya. Misalnya, `<Text size={18}>Hi</Text>` setara dengan `{ type: 'text', text: 'Hi', size: 18 }`. Editor melengkapi properti komponen dan menandai kesalahan.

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

Cara kerja JSX di sini.

- Baris pertama, `/** @jsxImportSource cove */`, memberi tahu TypeScript dan editor bahwa JSX dalam file ini membuat tata letak widget. Tanpa baris itu, Cove tetap menjalankan file `.tsx` yang mengimpor `cove` dan tidak menyebut React, tetapi editor menampilkan galat. Untuk menerapkannya ke seluruh folder, tambahkan `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` ke `tsconfig.json`.
- Teks di dalam `<Text>` menjadi teks yang ditampilkan. Teks di dalam `<Button>` atau `<Link>` menjadi judulnya, dan elemen anak lainnya menentukan tampilannya.
- Teks dalam tumpukan menjadi simpul teks. `null`, `false`, dan `undefined` diabaikan, sehingga `{done && <Text>Done</Text>}` berfungsi. Daftar dari `map` diratakan.
- Komponen buatan Anda adalah fungsi yang mengembalikan simpul, misalnya `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX bisa dipadukan dengan objek. Elemen anak bisa berupa `{ type: 'divider' }`. Di file `.mjs` tanpa JSX, panggil komponennya langsung, misalnya `Text({ children: 'Hi' })`.
- Simpul `date` bernama `DateText` agar `Date` bawaan JavaScript tetap berfungsi. `Symbol` menutupi `Symbol` bawaan JavaScript dalam file tersebut. Jika perlu keduanya, gunakan nama lain saat mengimpor, misalnya `import { Symbol as Icon } from 'cove'`.

## Tambahkan widget ke Layar Utama

1. Jalankan `water/show.py` (atau `water/show.mjs`, `water/show.ts`) sekali di Cove. Ketuk Run atau ketik `python3 water/show.py` di terminal dari folder Cove.
2. Sentuh dan tahan Layar Utama, ketuk Edit, lalu Tambah Widget. Cari Cove dan pilih **Cove Script**. Pilih ukuran kecil dan tambahkan.
3. Sentuh dan tahan widget baru, lalu ketuk Edit Widget. Pilih **water**.
4. Ketuk “+1 glass”. Angkanya bertambah sesaat kemudian.

Jalur skrip dalam tata letak (`script` pada tombol, `refresh`) bisa relatif terhadap folder Cove atau berupa jalur absolut.

## Dasar-dasar tata letak

Simpul berbentuk `{"type": ..., ...}`, dengan `children` untuk tumpukan. Jenisnya meliputi `vstack`, `hstack`, `zstack`, `text`, `symbol` (nama SF Symbol), `image` (jalur file yang disalin dan diperkecil oleh Cove), `spacer`, `divider`, `date` (hitung mundur langsung atau waktu relatif), `gauge`, `progress`, `button`, dan `link`. Setiap simpul menerima `padding`, `frame`, `background`, `cornerRadius`, `opacity`, dan `foreground`. Warna bisa ditulis sebagai `#RRGGBB` atau dengan nama seperti `blue`, `secondary`, atau `accent`. Daftar warna membentuk gradien.

Di JSX, jenis tersebut berupa komponen dengan properti yang sama, yaitu `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (untuk `date`), `Gauge`, `Progress`, `Button`, dan `Link`.

Untuk ukuran berbeda, gunakan `families`, misalnya `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Ukuran tanpa simpul sendiri memakai `content`. Daftar lengkapnya tersedia di [extension.widget.set](../reference/extension.md#extension.widget.set).

## Batasan

- Setiap widget mendukung hingga 500 simpul, 24 tingkat kedalaman, 256 KB tata letak, dan 10 gambar. Tata letak yang melebihi batas menghasilkan galat `invalid-input`.
- Skrip penyegaran berjalan kira-kira setiap `minutes` menit (minimal 15). iOS menentukan waktu yang sebenarnya, dan sering kali skrip berjalan lebih lambat dari jadwal.
- Widget berubah hanya saat skrip memanggil `set`. Gunakan simpul `date` untuk jam dan hitung mundur agar waktunya diperbarui secara otomatis.
- Skrip tombol dan penyegaran berjalan tanpa jendela. Pemberitahuan, file, kalender, dan metode latar belakang lain tetap berfungsi. `ui.*`, pemilih, dan haptik tidak tersedia.

## Pemecahan masalah

- Widget tidak punya konten untuk ditampilkan. Jalankan `show.py` sekali, lalu edit widget dan pilih kembali `water`.
- Tidak terjadi apa-apa saat tombol diketuk. Jalur `script` pada tombol harus mengarah ke file yang ada, relatif terhadap folder Cove. Coba jalankan `python3 water/add.py` di terminal untuk melihat galatnya.
- Galat `invalid-input` muncul jika ID memuat karakter selain huruf, angka, `.`, `_`, dan `-`, atau jika tata letak melampaui batas di atas. Pesan galat menunjukkan penyebabnya.

## Langkah berikutnya

- Untuk contoh satu file, lihat `widget_counter.py` di folder `cove-sdk` dalam Examples di Cove. Tombol +1 pada penghitung ini menjalankan skrip yang sama. Di folder itu juga ada `water_widget.tsx`, versi satu file TSX dari widget ini, dan `countdown.mjs`, contoh Aktivitas Langsung.
- Lihat daftar widget dan hapus widget dengan [extension.widget.list](../reference/extension.md#extension.widget.list) dan [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Buat pengingat minum harian dengan panduan [Jadwal harian dalam satu pemberitahuan pagi](morning-agenda.md).
- Pelajari cara menjalankan skrip tanpa jendela di [Konsep](../concepts.md).

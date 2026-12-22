# Düğmeli su takip aracı

Bir betik, araç takımının yerleşimini `extension.widget.set` ile tanımlar. Araç takımı bu yerleşimi Ana Ekran’da gösterir. Düğmesine dokununca Cove açılmadan başka bir betik çalışır, sayaca bir bardak ekler ve araç takımını yeniler.

## Ne yapacaksınız?

Su damlası, “8 bardaktan 5’i” yazısı, ilerleme çubuğu ve “+1 bardak” düğmesi olan küçük bir araç takımı yapacaksınız. Her dokunuş bir bardak ekler. Sayaç her gün sıfırlanır.

## Gerekenler

- iPhone veya iPad’de Cove. Araç takımı izin gerektirmez.
- Cove klasöründeki `water` klasöründe üç kısa dosya (iPhone’umda › Cove › water).

## Betikle çalışan araç takımları nasıl çalışır?

- Betiğiniz yığınlar, metin, semboller, ilerleme çubuğu ve düğmelerden oluşan bir yerleşim gönderir. Cove bu yerleşimi saklar ve “Cove Script” araç takımı ekranda gösterir.
- Araç takımı son kaydedilen yerleşimi, bir betik yeniden `set` çağırana kadar gösterir. Yerleşimi göstermek için betiği çalıştırması gerekmez.
- Düğme bir betiği işaret eder. Düğmeye dokununca betik arka planda çalışır ve ardından araç takımı yenilenir.
- Düğmeden çalışan betikler ekranda bir şey gösteremez. İletişim kutuları, seçiciler ve Cove’un açık olmasını gerektiren diğer yöntemler `needs-foreground` hatası verir.

<a id="in-python"></a>

## Python betikleri

`water/water.py` sayacı saklar ve araç takımını ekrana çizer:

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

Düğme `water/add.py` betiğini çalıştırır:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` sayacı artırmadan araç takımını çizer. Araç takımını oluşturmak için bu betiği bir kez çalıştırın. Yukarıdaki `refresh` ayarı da betiği yaklaşık saatte bir çalıştırır, böylece sayaç her yeni güne sıfırdan başlar.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node betikleri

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

## JSX kullanan TypeScript betikleri

Bir `.tsx` dosyasında yerleşimi JSX ile yazabilirsiniz. `VStack`, `Symbol`, `Text`, `Progress`, `Button` ve diğer bileşenler `cove` paketinden gelir ve yukarıdakiyle aynı düğümleri oluşturur. Örneğin `<Text size={18}>Hi</Text>` ile `{ type: 'text', text: 'Hi', size: 18 }` aynı düğümü oluşturur. Düzenleyici bileşen özelliklerini tamamlar ve hataları işaretler.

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

Bu örnekte JSX şöyle çalışır:

- İlk satırdaki `/** @jsxImportSource cove */`, TypeScript’e ve düzenleyiciye dosyadaki JSX’in araç takımı yerleşimi oluşturduğunu bildirir. Bu satır olmasa da Cove, `cove` paketini içe aktaran ve React’e başvurmayan bir `.tsx` dosyasını çalıştırır. Düzenleyici ise hata gösterir. Ayarı klasörün tamamına uygulamak için klasörün `tsconfig.json` dosyasına `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` ekleyin.
- `<Text>` içindeki yazı, bileşenin metnidir. `<Button>` veya `<Link>` içindeki yazı başlıktır. Diğer alt öğeler görünümü belirler.
- Yığın içindeki yazı bir metin düğümüne dönüşür. `null`, `false` ve `undefined` atlandığı için `{done && <Text>Done</Text>}` kullanılabilir. `map` ile üretilen listeler düzleştirilir.
- Kendi bileşenlerinizi düğüm döndüren işlevler olarak yazabilirsiniz. Örneğin `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX ve nesneleri birlikte kullanabilirsiniz. Bir alt öğe `{ type: 'divider' }` olabilir. JSX içermeyen `.mjs` dosyalarında bileşenleri işlev gibi çağırın: `Text({ children: 'Hi' })`.
- `date` düğümünün bileşeni `DateText` olduğu için JavaScript’in kendi `Date` nesnesi çalışmaya devam eder. `Symbol` bu dosyada JavaScript’in yerleşik `Symbol` adını gölgeler. İkisine de ihtiyacınız varsa bileşeni başka bir adla içe aktarın: `import { Symbol as Icon } from 'cove'`.

## Ana Ekran’a ekleyin

1. Cove’da `water/show.py` (veya `water/show.mjs`, `water/show.ts`) betiğini bir kez çalıştırın. Çalıştır’a dokunun veya Cove klasöründeyken terminale `python3 water/show.py` yazın.
2. Ana Ekran’ı basılı tutup Düzenle’ye, ardından Araç Takımı Ekle’ye dokunun. Cove’u bulun ve **Cove Script**’i seçin. Küçük boyutu seçip ekleyin.
3. Yeni araç takımını basılı tutup Araç Takımını Düzenle’ye dokunun. **water**’ı seçin.
4. “+1 glass” düğmesine dokunun. Sayı kısa süre sonra artar.

Yerleşimdeki betik yolları (düğmenin `script` alanı ve `refresh`) Cove klasörüne göreli veya mutlak olabilir.

## Yerleşimin temelleri

Düğüm, `{"type": ..., ...}` biçimindedir. Yığınlarda `children` bulunur. Türler şunlardır: `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbols adı), `image` (Cove’un kopyalayıp küçülttüğü bir dosyanın yolu), `spacer`, `divider`, `date` (canlı geri sayım veya göreli zaman), `gauge`, `progress`, `button` ve `link`. Her düğüm `padding`, `frame`, `background`, `cornerRadius`, `opacity` ve `foreground` alabilir. Renkleri `#RRGGBB` biçiminde veya `blue`, `secondary` ya da `accent` gibi adlarla yazabilirsiniz. Renk listesi bir geçiş oluşturur.

JSX’te türler aynı özellikleri alan bileşenlerdir: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date` için), `Gauge`, `Progress`, `Button` ve `Link`.

Farklı boyutlar için `families` belirtin: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Kendi düğümü olmayan boyutlar `content` kullanır. Tam liste [extension.widget.set](../reference/extension.md#extension.widget.set) sayfasında.

## Sınırlar

- Araç takımı başına en çok 500 düğüm, 24 iç içe düzey, 256 KB yerleşim verisi ve 10 görsel kullanılabilir. Sınır aşıldığında `invalid-input` hatası alınır.
- Yenileme betiği yaklaşık her `minutes` dakikada bir çalışır (en az 15 dakika). Çalışma zamanını iOS belirler ve yenileme genellikle daha geç olur.
- Bir betik `set` çağırdığında araç takımı güncellenir. Saat ve geri sayım için kendiliğinden güncellenen `date` düğümünü kullanın.
- Düğme ve yenileme betikleri pencere açmadan çalışır. Bildirimler, dosyalar, takvim ve arka planda çalışan diğer yöntemler kullanılabilir. `ui.*`, seçiciler ve dokunuş geri bildirimi kullanılamaz.

## Sorun giderme

- Araç takımı gösterecek bir şey olmadığını söylüyorsa `show.py` betiğini bir kez çalıştırın. Ardından araç takımını düzenleyip tekrar `water` seçin.
- Düğmeye dokununca bir şey olmuyorsa `script` yolunun Cove klasörüne göre mevcut bir dosyayı gösterdiğini kontrol edin. Hataları görmek için terminalde `python3 water/add.py` çalıştırın.
- `invalid-input` hatası, kimlikte harf, rakam, `.`, `_` ve `-` dışında karakter olduğunu veya yerleşimin yukarıdaki sınırlardan birini aştığını gösterir. Ayrıntıyı hata mesajında bulabilirsiniz.

## Sonraki adımlar

- Cove’un Örnekler bölümündeki `cove-sdk` klasöründe tek dosyalı sürümler var. `widget_counter.py`, +1 düğmesi aynı betiği çalıştıran bir sayaçtır. `water_widget.tsx` bu araç takımını tek bir TSX dosyasında sunar. `countdown.mjs` ise bir Canlı Etkinlik gösterir.
- Araç takımlarını listelemek ve kaldırmak için [extension.widget.list](../reference/extension.md#extension.widget.list) ve [extension.widget.remove](../reference/extension.md#extension.widget.remove) yöntemlerine bakın.
- Su içmeyi günlük bildirimle hatırlamak için [Gününüz tek sabah bildiriminde](morning-agenda.md) sayfasına bakın.
- Pencere açmadan betik çalıştırma hakkında daha fazla bilgi [Temel kavramlar](../concepts.md) sayfasında.

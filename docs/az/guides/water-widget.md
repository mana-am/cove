# Düyməli su sayğacı vidceti

Skript `extension.widget.set` ilə vidcetin tərtibatını təsvir edir və vidcet onu əsas ekranda göstərir. Düyməyə toxunduqda başqa bir skript sayğaca bir stəkan əlavə edir və Cove-u açmadan vidceti yenidən göstərir.

## Nə yaradacaqsınız

Kiçik vidcetdə su damcısı, «8 stəkandan 5-i», irəliləyiş zolağı və «+1 stəkan» düyməsi görünür. Hər toxunuşda say bir vahid artır. Sayğac hər gün sıfırlanır.

## Nə lazımdır

- iPhone və ya iPad-də Cove. Vidcetlər icazə tələb etmir.
- Cove qovluğundakı `water` qovluğunda üç qısa fayl (iPhone-umda › Cove › water).

## Skript vidcetləri necə işləyir

- Skript düzüm qruplarından, mətndən, simvollardan, irəliləyiş zolağından və düymələrdən ibarət tərtibat göndərir. Cove onu saxlayır, «Cove Script» vidceti isə göstərir.
- Vidcet özünü göstərmək üçün skript işlətmir. Skript yenidən `set` çağırana qədər son tərtibat görünür.
- Düymə üçün skript göstərilir. Düyməyə toxunduqda həmin skript fonda işləyir və vidcet yenidən göstərilir.
- Düymədən işə düşən skriptlər ekranda heç nə göstərə bilmir. Dialoqlar, seçim pəncərələri və Cove-un açıq olmasını tələb edən digər metodlar `needs-foreground` xətası verir.

<a id="in-python"></a>

## Python skriptləri

`water/water.py` stəkanların sayını saxlayır və vidceti göstərir.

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

Düymə `water/add.py` skriptini işə salır.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` sayğacı artırmadan vidceti göstərir. Vidceti yaratmaq üçün skripti bir dəfə işə salın. Yuxarıdakı `refresh` onu təxminən hər saat işə salır, beləliklə yeni gün sıfırdan başlayır.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node skriptləri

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

## JSX ilə TypeScript skriptləri

`.tsx` faylında tərtibatı JSX ilə yaza bilərsiniz. `VStack`, `Symbol`, `Text`, `Progress`, `Button` və digər komponentlər `cove` modulundan gəlir. Hər biri yuxarıdakı kimi düyün yaradır. Məsələn, `<Text size={18}>Hi</Text>` ifadəsi `{ type: 'text', text: 'Hi', size: 18 }` düyününü yaradır. Redaktor komponent xassələrini avtomatik tamamlayır və xətaları işarələyir.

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

Burada JSX belə işləyir.

- İlk sətir, `/** @jsxImportSource cove */`, TypeScript-ə və redaktora bu fayldakı JSX-in vidcet tərtibatı yaratdığını bildirir. Bu sətir olmasa da, Cove `cove` modulunu idxal edən və React-ə istinad etməyən `.tsx` faylını işlədir, amma redaktor xəta göstərir. Parametri bütün qovluğa tətbiq etmək üçün `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` sətrini həmin qovluğun `tsconfig.json` faylına əlavə edin.
- `<Text>` daxilindəki yazı komponentin mətnidir. `<Button>` və ya `<Link>` daxilindəki yazı başlıq, digər alt elementlər isə görünüşü müəyyən edir.
- Düzüm qrupundakı mətn mətn düyününə çevrilir. `null`, `false` və `undefined` nəzərə alınmır, ona görə `{done && <Text>Done</Text>}` işləyir. `map` ilə alınan siyahılar bir səviyyəyə açılır.
- Öz komponentləriniz düyün qaytaran funksiyalardır. Məsələn, `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX və obyektləri bir yerdə istifadə edə bilərsiniz. Alt element `{ type: 'divider' }` ola bilər. JSX olmayan `.mjs` faylında komponenti funksiya kimi çağırın. Məsələn, `Text({ children: 'Hi' })`.
- JavaScript-in öz `Date` obyekti işləməyə davam etsin deyə `date` düyününün komponenti `DateText` adlanır. `Symbol` həmin faylda JavaScript-in öz `Symbol` adını kölgələyir. Hər ikisi lazımdırsa, komponenti başqa adla idxal edin. Məsələn, `import { Symbol as Icon } from 'cove'`.

## Əsas ekrana əlavə edin

1. Cove-da `water/show.py` (və ya `water/show.mjs`, `water/show.ts`) skriptini bir dəfə işə salın. «İşə sal» düyməsinə toxunun və ya terminalda Cove qovluğundan `python3 water/show.py` əmrini işlədin.
2. Əsas ekrana toxunub saxlayın, «Redaktə et», sonra «Vidcet əlavə et» seçin. Cove-u tapıb **Cove Script** seçin. Kiçik ölçünü seçib vidceti əlavə edin.
3. Yeni vidcetə toxunub saxlayın və «Vidceti redaktə et» seçin. **water** seçin.
4. Nümunədəki «+1 glass» düyməsinə toxunun. Bir az sonra say artacaq.

Tərtibatdakı skript yolları (düymənin `script` dəyəri və `refresh`) Cove qovluğuna nəzərən və ya mütləq yol kimi göstərilir.

## Tərtibatın əsasları

Düyün `{"type": ..., ...}` şəklində yazılır. Düzüm qruplarında `children` sahəsi də olur. Növlər bunlardır: `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbols simvolunun adı), `image` (fayl yolu, Cove şəkli köçürüb kiçildir), `spacer`, `divider`, `date` (canlı geri sayım və ya nisbi vaxt), `gauge`, `progress`, `button` və `link`. Hər düyün `padding`, `frame`, `background`, `cornerRadius`, `opacity` və `foreground` qəbul edir. Rəngləri `#RRGGBB` formatında və ya `blue`, `secondary`, `accent` kimi adlarla yazın. Rəng siyahısı qradiyent yaradır.

JSX-də növlər eyni xassələrə malik komponentlərdir: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date` üçün), `Gauge`, `Progress`, `Button` və `Link`.

Fərqli ölçülər üçün `families` verin: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Öz düyünü olmayan ölçü `content` dəyərindən istifadə edir. Tam siyahı [extension.widget.set](../reference/extension.md#extension.widget.set) bölməsindədir.

## Məhdudiyyətlər

- Hər vidcetdə ən çox 500 düyün, 24 dərinlik səviyyəsi, 256 KB tərtibat və 10 şəkil ola bilər. Həddi aşan tərtibatlar `invalid-input` xətası verir.
- Yeniləmə skripti təxminən hər `minutes` dəqiqədən bir (ən azı 15 dəqiqə) işləyir. Dəqiq vaxtı iOS müəyyən edir və çox vaxt daha gec işə salır.
- Vidcet yalnız skript `set` çağıranda dəyişir. Saat və geri sayım üçün özü yenilənən `date` düyünündən istifadə edin.
- Düymə və yeniləmə skriptlərinin pəncərəsi olmur. Bildirişlər, fayllar, təqvim və ekran tələb etməyən başqa metodlar işləyir. `ui.*`, seçim pəncərələri və toxunma reaksiyası işləmir.

## Problemlərin həlli

- Vidcet göstərəcək heç nə olmadığını bildirir. `show.py` skriptini bir dəfə işə salın, sonra vidceti redaktə edib yenidən `water` seçin.
- Düyməyə toxunduqda heç nə baş vermir. Düymənin `script` dəyəri Cove qovluğuna nəzərən mövcud fayla işarə etməlidir. Xətaları görmək üçün terminalda `python3 water/add.py` əmrini yoxlayın.
- `invalid-input` — identifikatorda hərf, rəqəm, `.`, `_` və `-` xaricində simvol var və ya tərtibat yuxarıdakı hədlərdən birini aşıb. Xəta mesajında səbəb göstərilir.

## Növbəti addımlar

- Tək fayllıq nümunələr Cove-un Nümunələr bölməsindəki `cove-sdk` qovluğundadır. `widget_counter.py` skriptindəki +1 düyməsi eyni skripti işə salır. `water_widget.tsx` bu vidcetin bir TSX faylındakı versiyasıdır. `countdown.mjs` Canlı fəaliyyət göstərir.
- Vidcetləri siyahıya almaq və silmək üçün [extension.widget.list](../reference/extension.md#extension.widget.list) və [extension.widget.remove](../reference/extension.md#extension.widget.remove) metodlarına baxın.
- Hər gün su içməyi bildirişlə xatırlayın. [Gününüz bir səhər bildirişində](morning-agenda.md).
- Skriptlərin pəncərəsiz işləməsi barədə [Əsas anlayışlar](../concepts.md).

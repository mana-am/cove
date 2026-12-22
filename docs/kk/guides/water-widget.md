# Түймесі бар су есептегіш виджет

Скрипт `extension.widget.set` арқылы виджет элементтерінің орналасуын сипаттайды. Виджет сол сызбаны басты экранда көрсетеді. Түймесін түрткенде, басқа скрипт Cove қолданбасын ашпай есепке бір стақан қосып, виджетті қайта көрсетеді.

## Не жасайсыз

Шағын виджетте су тамшысы, «8 стақанның 5-еуі» деген мәтін, орындалу жолағы және «+1 стақан» түймесі болады. Әр түрткенде бір стақан қосылады. Есеп күн сайын нөлден басталады.

## Не қажет

- iPhone немесе iPad құрылғысындағы Cove. Виджеттерге рұқсат қажет емес.
- Cove ішіндегі `water` қалтасында үш шағын файл (Менің iPhone құрылғымда › Cove › water).

## Скрипт виджеттері қалай жұмыс істейді

- Скрипт элемент топтары, мәтін, таңбалар, орындалу жолағы мен түймелер бар сызбаны жібереді. Cove оны сақтайды, ал «Cove Script» виджеті экранға шығарады.
- Виджет өзін көрсету үшін скриптті іске қоспайды. Скрипт `set` әдісін қайта шақырғанша, соңғы сызба көрсетіледі.
- Түймеге скрипт тағайындалады. Түймені түрткенде, сол скрипт фондық режимде орындалып, виджет қайта көрсетіледі.
- Түйме арқылы іске қосылатын скрипттер экранға ештеңе шығара алмайды. Диалогтар, таңдау терезелері және Cove ашық болуын қажет ететін басқа әдістер `needs-foreground` қатесін қайтарады.

<a id="in-python"></a>

## Python скрипттері

`water/water.py` стақан санын сақтап, виджетті көрсетеді.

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

Түйме `water/add.py` скриптін іске қосады.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` есепті өзгертпей, виджетті көрсетеді. Виджетті жасау үшін скриптті бір рет іске қосыңыз. Жоғарыдағы `refresh` параметрі оны шамамен сағат сайын іске қосып отырады, сондықтан жаңа күннің есебі нөлден басталады.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node скрипттері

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

## JSX қолданатын TypeScript скрипттері

`.tsx` файлында орналасу сызбасын JSX тілінде жаза аласыз. `VStack`, `Symbol`, `Text`, `Progress`, `Button` және басқа компоненттер `cove` модулінен алынады. Әрқайсысы жоғарыдағыдай түйін жасайды. Мысалы, `<Text size={18}>Hi</Text>` жазбасы `{ type: 'text', text: 'Hi', size: 18 }` түйініне сәйкес келеді. Редактор компонент қасиеттерін автоматты түрде толықтырып, қателерді белгілейді.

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

Мұнда JSX былай жұмыс істейді.

- Бірінші жолдағы `/** @jsxImportSource cove */` белгісі TypeScript пен редакторға осы файлдағы JSX виджеттің орналасу сызбасын жасайтынын білдіреді. Бұл жол болмаса да, Cove `cove` модулін импорттайтын және React қолданбайтын `.tsx` файлын орындайды, бірақ редактор қате көрсетеді. Параметрді бүкіл қалтаға қолдану үшін сол қалтадағы `tsconfig.json` файлына `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` қосыңыз.
- `<Text>` ішіндегі жазу компоненттің мәтіні болады. `<Button>` немесе `<Link>` ішіндегі мәтін оның атауы болады, ал қалған ішкі элементтер көрінісін анықтайды.
- Топтағы мәтін мәтін түйініне айналады. `null`, `false` және `undefined` ескерілмейді, сондықтан `{done && <Text>Done</Text>}` жұмыс істейді. `map` қайтарған тізімдер бір деңгейге жазылады.
- Өз компоненттеріңізді түйін қайтаратын функция ретінде жазыңыз. Мысалы, `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX пен объектілерді араластыра аласыз. Мысалы, ішкі элемент `{ type: 'divider' }` бола алады. JSX қолданылмайтын `.mjs` файлында компонентті функция ретінде шақырыңыз. Мысалы, `Text({ children: 'Hi' })`.
- JavaScript-тің өз `Date` объектісі жұмыс істей беруі үшін `date` түйінінің компоненті `DateText` деп аталады. `Symbol` сол файлда JavaScript-тің өз `Symbol` атауын көлегейлейді. Екеуі де қажет болса, компонентті басқа атаумен импорттаңыз. Мысалы, `import { Symbol as Icon } from 'cove'`.

## Басты экранға қосу

1. Cove-та `water/show.py` (`water/show.mjs` немесе `water/show.ts`) скриптін бір рет іске қосыңыз. «Іске қосу» түймесін түртіңіз немесе терминалда Cove қалтасынан `python3 water/show.py` пәрменін орындаңыз.
2. Басты экранды басып тұрып, «Өңдеу», содан кейін «Виджет қосу» түймесін түртіңіз. Cove-ты тауып, **Cove Script** виджетін таңдаңыз. Шағын өлшемді таңдап, қосыңыз.
3. Жаңа виджетті басып тұрып, «Виджетті өңдеу» түймесін түртіңіз. **water** нұсқасын таңдаңыз.
4. Мысалдағы «+1 glass» түймесін түртіңіз. Сан сәлден кейін өседі.

Орналасу сызбасындағы скрипт жолдары (түйменің `script` мәні және `refresh`) Cove қалтасына қатысты немесе абсолют жол ретінде көрсетіледі.

## Орналасу негіздері

Түйін `{"type": ..., ...}` түрінде беріледі. Топтарда `children` өрісі болады. Түйін түрлері: `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbols таңбасының атауы), `image` (файл жолы, Cove суретті көшіріп, кішірейтеді), `spacer`, `divider`, `date` (өздігінен жаңаратын кері санақ немесе салыстырмалы уақыт), `gauge`, `progress`, `button` және `link`. Әр түйін `padding`, `frame`, `background`, `cornerRadius`, `opacity` және `foreground` параметрлерін қабылдайды. Түстерді `#RRGGBB` пішімінде немесе `blue`, `secondary`, `accent` сияқты атаулармен жазыңыз. Түстер тізімі градиент жасайды.

JSX тілінде түрлер қасиеттері бірдей компоненттер ретінде беріледі: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date` үшін), `Gauge`, `Progress`, `Button` және `Link`.

Әр өлшемге бөлек сызба беру үшін `families` параметрін қолданыңыз: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Өз түйіні жоқ өлшемге `content` қолданылады. Толық тізім [extension.widget.set](../reference/extension.md#extension.widget.set) бөлімінде.

## Шектеулер

- Бір виджетте 500 түйінге, 24 қабат тереңдікке, 256 КБ сызба дерегіне және 10 суретке дейін болады. Шектен асса, `invalid-input` қатесі шығады.
- Жаңарту скрипті шамамен әр `minutes` минут сайын (кемінде 15 минут) іске қосылады. Нақты уақытты iOS белгілейді, көбіне кешірек іске қосады.
- Скрипт `set` шақырғанда ғана виджет өзгереді. Сағат пен кері санаққа өздігінен жаңаратын `date` түйінін қолданыңыз.
- Түйме мен жаңарту скрипттерінің терезесі болмайды. Хабарландыру, файл, күнтізбе және экранды қажет етпейтін басқа әдістер жұмыс істейді. `ui.*`, таңдау терезелері және діріл арқылы кері байланыс қолжетімсіз.

## Ақауларды шешу

- Виджет көрсететін мазмұн жоқ дейді. `show.py` скриптін бір рет іске қосып, виджетті өңдеңіз де, `water` нұсқасын қайта таңдаңыз.
- Түймені түрткенде ештеңе болмайды. Түйменің `script` жолы Cove қалтасына қатысты жазылып, бар файлды көрсетуі керек. Қателерді көру үшін терминалда `python3 water/add.py` пәрменін орындап көріңіз.
- `invalid-input` — идентификаторда әріп, цифр, `.`, `_` және `-` таңбаларынан өзге таңба бар немесе сызба жоғарыдағы шектердің бірінен асқан. Нақты себебі хабарда көрсетіледі.

## Келесі қадамдар

- Cove мысалдарындағы `cove-sdk` қалтасында бір файлдық нұсқалар бар. `widget_counter.py` есептегішіндегі +1 түймесі сол скриптті қайта іске қосады. `water_widget.tsx` осы виджетті бір TSX файлында жасайды. `countdown.mjs` тікелей әрекетті көрсетеді.
- Виджеттер тізімін көру және оларды жою үшін [extension.widget.list](../reference/extension.md#extension.widget.list) және [extension.widget.remove](../reference/extension.md#extension.widget.remove) әдістерін қолданыңыз.
- Су ішуді күн сайын хабарландыру арқылы еске түсіріңіз. [Бір таңғы хабарландырудағы күн жоспары](morning-agenda.md).
- Скрипттерді терезесіз іске қосу туралы [Негізгі ұғымдар](../concepts.md) бөлімін қараңыз.

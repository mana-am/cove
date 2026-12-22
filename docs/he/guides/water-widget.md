# וידג׳ט למעקב אחר שתיית מים עם כפתור

סקריפט מגדיר את פריסת הווידג׳ט באמצעות `extension.widget.set`. הווידג׳ט מציג אותה במסך הבית, והכפתור שלו מפעיל סקריפט נוסף שמוסיף כוס לספירה ומעדכן את התצוגה בלי לפתוח את Cove.

## מה בונים

וידג׳ט קטן עם טיפה, הטקסט ״5 מתוך 8 כוסות״, מד התקדמות וכפתור ״עוד כוס״. כל הקשה מוסיפה כוס. הספירה מתאפסת בכל יום.

## מה צריך

- Cove ב‑iPhone או ב‑iPad. וידג׳טים אינם דורשים הרשאות.
- שלושה קבצים קצרים בתיקייה `water` שבתיקייה של Cove (ב‑iPhone שלי › Cove › water).

## איך וידג׳טים של סקריפטים עובדים

- הסקריפט שולח פריסה הכוללת ערימות, טקסט, סמלים, מד התקדמות וכפתורים. Cove שומר אותה והווידג׳ט ״Cove Script״ מציג אותה.
- הווידג׳ט מציג את הפריסה האחרונה שנשמרה עד שסקריפט קורא שוב ל‑`set`.
- כל כפתור מציין סקריפט. הקשה עליו מריצה את הסקריפט ברקע, ואז הווידג׳ט מוצג מחדש.
- סקריפט שמופעל מכפתור אינו יכול להציג דבר על המסך. תיבות דו־שיח, בוררים ושיטות אחרות שדורשות ש‑Cove יהיה פתוח נכשלות עם `needs-foreground`.

<a id="in-python"></a>

## הסקריפטים ב‑Python

`water/water.py` שומר את הספירה ומגדיר את תצוגת הווידג׳ט.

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

הכפתור מריץ את `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` מעדכן את התצוגה בלי להוסיף כוס לספירה. מריצים אותו פעם אחת ליצירת הווידג׳ט. הגדרת `refresh` שלמעלה מריצה אותו גם בערך פעם בשעה, כך שכל יום חדש מתחיל מאפס.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## הסקריפטים ב‑Node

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

## הסקריפטים ב‑TypeScript עם JSX

בקובץ `.tsx` אפשר לכתוב את הפריסה ב‑JSX. הרכיבים `VStack`, `Symbol`, `Text`, `Progress`, `Button` והשאר מגיעים מ‑`cove` ויוצרים את אותם צמתים כמו למעלה. למשל, `<Text size={18}>Hi</Text>` שקול ל‑`{ type: 'text', text: 'Hi', size: 18 }`. העורך משלים את מאפייני הרכיבים ומסמן שגיאות.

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

כך עובד JSX כאן:

- השורה הראשונה, `/** @jsxImportSource cove */`, מורה ל‑TypeScript ולעורך שה‑JSX בקובץ יוצר פריסות לווידג׳טים. בלעדיה, Cove עדיין מריץ קובץ `.tsx` שמייבא את `cove` ואינו מזכיר את React, אבל העורך מציג שגיאות. כדי להחיל את ההגדרה על תיקייה שלמה, מוסיפים `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` לקובץ `tsconfig.json` שלה.
- הטקסט בתוך `<Text>` הוא תוכן הרכיב. הטקסט בתוך `<Button>` או `<Link>` הוא הכותרת שלו, ורכיבי צאצא אחרים מגדירים את המראה שלו.
- טקסט בתוך ערימה הופך לצומת טקסט. הערכים `null`, `false` ו‑`undefined` מושמטים, כך ש‑`{done && <Text>Done</Text>}` עובד. רשימות שמגיעות מ‑`map` משוטחות.
- רכיבים משלכם הם פונקציות שמחזירות צומת, למשל `function Drop() { return <Symbol name="drop.fill" />; }`.
- אפשר לשלב JSX ואובייקטים. לדוגמה, רכיב צאצא יכול להיות `{ type: 'divider' }`. בקובץ `.mjs` ללא JSX קוראים לרכיבים כפונקציות, למשל `Text({ children: 'Hi' })`.
- הצומת `date` נקרא `DateText`, כדי שאפשר יהיה להמשיך להשתמש ב‑`Date` של JavaScript. הרכיב `Symbol` מסתיר את `Symbol` של JavaScript באותו קובץ. אם צריך את שניהם, מייבאים אותו בשם אחר: `import { Symbol as Icon } from 'cove'`.

## הוספה למסך הבית

1. מריצים פעם אחת את `water/show.py` (או `water/show.mjs`, `water/show.ts`) בתוך Cove. מקישים על ״הפעלה״ או מקלידים `python3 water/show.py` במסוף מתוך התיקייה של Cove.
2. נוגעים במסך הבית ומחזיקים, מקישים על ״עריכה״ ואז על ״הוספת וידג׳ט״. מוצאים את Cove ובוחרים **Cove Script**. בוחרים בגודל הקטן ומוסיפים אותו.
3. נוגעים בווידג׳ט החדש ומחזיקים, ומקישים על ״עריכת הווידג׳ט״. בוחרים **water**.
4. מקישים על ״עוד כוס״ (+1 glass). אחרי רגע המספר עולה.

נתיבי סקריפטים בפריסה (`script` של כפתור, `refresh`) הם נתיבים יחסיים לתיקייה של Cove או נתיבים מוחלטים.

## יסודות הפריסה

צומת הוא `{"type": ..., ...}`, ובערימות הוא כולל גם `children`. הסוגים הם `vstack`, `hstack`, `zstack`, `text`, `symbol` (שם של SF Symbol), `image` (נתיב לקובץ ש‑Cove מעתיק ומקטין), `spacer`, `divider`, `date` (ספירה לאחור שמתעדכנת או זמן יחסי), `gauge`, `progress`, `button` ו‑`link`. כל צומת מקבל `padding`, `frame`, `background`, `cornerRadius`, `opacity` ו‑`foreground`. צבעים נכתבים כ‑`#RRGGBB` או כשמות כמו `blue`, `secondary` או `accent`. רשימת צבעים יוצרת מעבר צבע.

ב‑JSX הסוגים הם רכיבים עם אותם מאפיינים: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (עבור `date`), `Gauge`, `Progress`, `Button` ו‑`Link`.

כדי להגדיר פריסות לגדלים שונים, מספקים `families`: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. גודל שאין לו צומת משלו משתמש ב‑`content`. הרשימה המלאה נמצאת ב‑[extension.widget.set](../reference/extension.md#extension.widget.set).

## מגבלות

- עד 500 צמתים, עומק של 24 רמות, פריסה בנפח 256 KB ו‑10 תמונות לכל וידג׳ט. פריסות גדולות יותר נכשלות עם `invalid-input`.
- סקריפט רענון רץ בערך בכל מספר הדקות שנקבע ב‑`minutes` (לפחות 15). iOS קובע את מועד ההרצה בפועל, לרוב מאוחר יותר.
- הווידג׳ט משתנה כשסקריפט קורא ל‑`set`. לשעונים ולספירה לאחור משתמשים בצומת `date`, שמתעדכן מעצמו.
- לסקריפטים של כפתורים ורענון אין חלון. פעולות רקע כמו עדכונים, קבצים ולוח שנה זמינות. `ui.*`, בוררים ומשוב רטט דורשים חלון.

## מה יכול להשתבש

- אם הווידג׳ט מודיע שאין מה להציג, מריצים פעם אחת את `show.py`, ואז עורכים את הווידג׳ט ובוחרים שוב `water`.
- אם הקשה על הכפתור לא עושה דבר, מוודאים שנתיב ה‑`script` מצביע על קובץ קיים ביחס לתיקייה של Cove. אפשר להריץ `python3 water/add.py` במסוף כדי לראות שגיאות.
- `invalid-input` מופיעה כשהמזהה כולל תווים מלבד אותיות, ספרות, `.`, `_` ו‑`-`, או כשהפריסה חורגת מאחת המגבלות שלמעלה. ההודעה מפרטת את הסיבה.

## צעדים נוספים

- לגרסה בקובץ אחד, פותחים את `widget_counter.py` בתיקייה `cove-sdk` שבדוגמאות של Cove. זהו מונה שכפתור ה‑‎+1 שלו מריץ את אותו הסקריפט. באותה תיקייה, `water_widget.tsx` מממש את הווידג׳ט הזה בקובץ TSX אחד, ו‑`countdown.mjs` מדגים פעילות בזמן אמת.
- להצגת רשימת וידג׳טים ולהסרתם, משתמשים ב‑[extension.widget.list](../reference/extension.md#extension.widget.list) וב‑[extension.widget.remove](../reference/extension.md#extension.widget.remove).
- לתזכורת יומית לשתות, ראו [היום שלכם בעדכון בוקר אחד](morning-agenda.md).
- למידע על הרצה ללא חלון, ראו [מושגים](../concepts.md).

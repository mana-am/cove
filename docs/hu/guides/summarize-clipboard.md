# A vágólap szövegének összefoglalása a készüléken futó modellel

Az `ai.local.generate` az Apple készüléken futó modelljével válaszol a kérésedre. Így egy szkript elolvashatja a vágólapra másolt szöveget, összefoglalhatja, majd visszateheti az összefoglalót a vágólapra. Minden a készüléken történik, internetkapcsolat nélkül.

## Mit készítesz?

Másolj ki egy cikket vagy egy hosszú üzenetet, majd futtasd a szkriptet. Egy párbeszédablakban megjelenik az összefoglaló három mondatban. Ha a Másolás gombra koppintasz, az összefoglaló felülírja a vágólap tartalmát.

## Mire lesz szükséged?

- iOS vagy iPadOS 26 vagy újabb rendszer, az Apple Intelligence funkciót támogató készülék, valamint az Apple Intelligence bekapcsolása a Beállításokban.
- A Cove legyen nyitva a képernyőn, hogy olvashassa a vágólapot és megjeleníthesse a párbeszédablakot.
- Hálózati kapcsolat és API-kulcs nélkül működik. Semmi sem hagyja el a készüléket.

A kis méretű modell jól használható összefoglalásra, átfogalmazásra és részletek kiemelésére. A megadott szövegen túli tényismeretet igénylő kérdésekben kevésbé megbízható.

## Ellenőrizd, hogy elérhető-e a modell

```python
import cove

print(cove.ai.local.get_status())
```

Ha a modell használható, az `available` értéke igaz. Ha nem használható, a `reason` jelzi az okot: `os` (26-osnál régebbi rendszer) vagy `device`. A `detail` további részleteket adhat, például `appleIntelligenceNotEnabled` vagy `modelNotReady` (a letöltés még tart). A `message` egy megjeleníthető mondat.

<a id="in-python"></a>

## A szkript Pythonban

Mentsd el `Scripts/summarize.py` néven.

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- A `cove.paste()` a `cove.data.clipboard.read()`, a `cove.copy()` pedig a `cove.data.clipboard.write()` rövidített neve.
- A `ui.alert` a megérintett gomb indexét adja vissza, így a 0 a Másolás gombot jelenti. Ha választás nélkül zárod be az ablakot, az eredmény `None`.
- A szkript a szöveg első 12 000 karakterét használja. A modell egyszerre korlátozott mennyiségű szöveget tud feldolgozni, ezért a túl hosszú szövegek hibát okoznak.

<a id="in-node"></a>

## A szkript Node-ban

Mentsd el `Scripts/summarize.mjs` néven.

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## Futtatás

Másolj ki egy szöveget, válts át a Cove-ra, majd koppints a Futtatás gombra, vagy írd be a terminálba a következőt.

```sh
python3 Scripts/summarize.py
```

A rendszer megkérdezheti, hogy a Cove beilleszthet-e másik appból származó tartalmat. Koppints a Beillesztés engedélyezése gombra.

## Strukturált válaszok

Az `ai.local.generate_object` (Node-ban `ai.local.generateObject`) JSON Schema szerinti adatokat ad vissza szöveg helyett. Így például kigyűjtheted egy üzenetből a teendőket.

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

A válasz mindig követi a megadott szerkezetet. Az egyes tulajdonságok `description` mezője útmutatást ad a modellnek.

## Mi okozhat gondot?

- `capability-unavailable` – A modell itt nem használható. Az `ai.local.getStatus()` megadja az okot.
- `needs-foreground` – A vágólap olvasásához és a párbeszédablakhoz a Cove-nak nyitva kell lennie a képernyőn, így ez a szkript nem futtatható widgetgombból vagy háttérben futó parancsból. Add át a szöveget a parancs bemeneteként, az összefoglalót pedig küldd el értesítésben.
- `invalid-input` – A kérés és a válasz túl hosszú a modellnek, vagy a szöveg nyelve nem támogatott. Az elérhető nyelveket a `status["languages"]` sorolja fel.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Következő lépések

- Futtatásra kész példák a Cove `cove-sdk` mappájában: `web_summary.mjs` (összefoglal egy weboldalt, vagy jelzi, miért nem érhető el a modell) és `clipboard.mjs` (rendbe teszi a másolt szöveget).
- Fordítsd le az összefoglalót offline az [ai.translate.translate](../reference/ai.md#ai.translate.translate) metódussal.
- Olvastasd fel az összefoglalót a `cove.speak(text=summary)` hívással.
- Foglalj össze weboldalakat a [Weboldal mentése Markdownként](save-web-page.md) útmutató alapján.

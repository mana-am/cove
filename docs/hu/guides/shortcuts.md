# Szkriptek futtatása a Parancsokból és linkekről

A Cove műveletei a Parancsok appban a Cove megnyitása nélkül futtatják a Python-, Node- és shellszkriptjeidet. A `shortcuts.getInput` bemeneti szöveget olvas, a `shortcuts.setOutput` eredményt ad vissza, a `shortcuts.run` szkriptből indít egy parancsot, a `cove://run` linkekkel pedig bárhonnan elindíthatsz egy szkriptet.

## A Cove műveletei a Parancsokban

| Művelet | Mit csinál? |
| --- | --- |
| **Python-kód futtatása** | A beírt kódot a Cove Python futtatja a Cove megnyitása nélkül. Az argumentumok a `sys.argv[1:]` alatt érhetők el. A művelet visszaadja, amit a kód kiírt. |
| **Python-szkript futtatása** | Egy `.py` fájlt futtat a Cove mappájából, például a `Scripts/report.py` fájlt, a Cove megnyitása nélkül. Az argumentumok a `sys.argv[1:]` alatt érhetők el. |
| **Shellparancs futtatása** | A Cove Linux-környezetében, a Cove mappájából futtat egy parancsot az app megnyitása nélkül. A megadott bemenet a szabványos bemenetre kerül. Használhatod Node-hoz (`node Scripts/tool.mjs`), Bashhez és más nyelvekhez. |
| **Parancs futtatása a Cove-ban** | Megnyitja a Cove-ot, és új terminálban futtatja a parancsot. A kimenet a terminálban látható. |

Mindegyik művelet működik személyes automatizálásokban és Sirivel is. Az első háromnál bekapcsolhatod a leállítást hiba esetén, így a parancs megszakad, ha a szkript hibával lép ki.

## Bemenet és kimenet

A `shortcuts.getInput()` a **Shellparancs futtatása** művelet Bemenet mezőjéből kapott szöveget adja vissza. Ha a futtatást nem a Parancsok indította, `None` (Node-ban `null`) értéket ad. A Python-műveleteknél a szöveget az Argumentumok mezőben add meg, és a `sys.argv` változóból olvasd ki.

A `shortcuts.setOutput` segítségével megadhatod, hogy a művelet mit adjon vissza a szkript teljes kiírt kimenete helyett. A szöveg változatlanul, a listák és objektumok JSON-szövegként érkeznek vissza. A metódus hamis értéket ad, ha a futtatást nem a Parancsok indította.

Az alábbi Python-szkriptet a **Shellparancs futtatása** művelettel próbálhatod ki. Add meg a `python3 Scripts/words.py` parancsot és egy tetszőleges szöveget bemenetként.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

A parancs a `{"words": 12, "characters": 64}` eredményt kapja. Az értékeket a Szótár lekérése a bemenetből művelettel olvashatod ki.

Ugyanez Node-ban, a `node Scripts/words.mjs` paranccsal futtatva.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bashből így hívhatod meg a terminálparancsot.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Mi működik ablak nélkül?

A fenti műveletek, a widgetgombok és az x-callback-url linkek a Cove megnyitása nélkül futtatják a szkriptet. Ilyenkor az alábbiakra számíthatsz.

- Az ablakot nem igénylő funkciók működnek. Ilyenek az értesítések, a naptár, az emlékeztetők, a kontaktok, a fájlok, a Kulcskarika, az iCloud, a `web.evaluate`, a készüléken futó modell és a widgetek.
- A képernyőn megjelenő vagy a Cove megnyitását igénylő műveletek `needs-foreground` hibát adnak. Ide tartozik a `ui.*`, a választóablakok, a kamera, a megosztási lap, a vágólap olvasása, az aktuális helyzet lekérése, a haptikus visszajelzés és a `shortcuts.run`.
- Engedélykérés csak akkor jelenik meg, ha a Cove nyitva van. Futtasd egyszer a szkriptet a Cove-ban, válaszolj a kérdésekre, majd állítsd be az automatizálást.
- A háttérben futó appok kevesebb memóriát kapnak. A rendszer leállíthatja a sok memóriát igénylő szkripteket, például ha nagy NumPy-tömbökkel vagy Pandas-táblákkal dolgoznak. Ezekhez használd a **Parancs futtatása a Cove-ban** műveletet.

Futtatás előtt is ellenőrizheted az elérhetőséget. Ha nincs ablak, a `cove.app.capabilities.get()["methods"]["ui.alert"]` értéke `{"available": false, "reason": "needs-foreground"}`.

## Parancs futtatása szkriptből

A `shortcuts.run` megnyitja a Parancsok appot, pontos név alapján futtatja a megadott parancsot, majd visszatér a Cove-ba, és szövegként adja vissza a parancs kimenetét. A Cove-nak nyitva kell lennie a képernyőn.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Ha a parancs nem adott kimenetet, vagy leállítottad, a metódus `None` (`null`) értéket ad. Ha a Parancsok nem tér vissza, `timeout` hibát jelez a `timeout` paraméterben megadott másodperc elteltével. Az alapérték 300 másodperc. A `shortcuts.open(name="Log Water")` csak megjeleníti a parancsot.

## Szkript indítása linkkel

Bármely app, weboldal vagy parancs (URL-ek megnyitása) elindíthat egy szkriptet a Cove mappájából.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- A `script` értéke abszolút vagy a Cove mappájához viszonyított útvonal. Python-, Node- (`.js`, `.mjs`, `.ts`), PHP-, Ruby- és shellszkriptek futtathatók.
- Minden `arg` egy külön argumentum lesz (`sys.argv[1:]`, `process.argv.slice(2)`).
- Az `input=` után megadott szöveget a szkript a `cove.context["input"]` alatt találja.
- A Cove megnyílik, és új terminálban futtatja a szkriptet. Első alkalommal három lehetőséget kínál: Futtatás, Mindig engedélyezés vagy Mégse. Ilyen linket bármely weboldal megnyithat, ezért csak megbízható szkripteknél engedélyezd ezt.

Az x-callback-url formátummal terminál megnyitása nélkül futtathatod a szkriptet, és visszakaphatod a kimenetét.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Ha a szkript 0-s állapotkóddal lép ki, a Cove megnyitja az `x-success` címet a `result=<what it printed>` értékkel. Egyébként az `x-error` címet nyitja meg az `errorMessage` és az `errorCode` értékével.

## Honnan indult a szkript?

A `cove.context` (Python) és a `context` (Node) megadja, hogyan indult a szkript. Kézi futtatásnál és a Parancsok műveleteinél az értéke `{}`. A Parancsok bemenetét a `shortcuts.getInput()` segítségével olvashatod ki.

| `source` | Mi indította? | További adatok |
| --- | --- | --- |
| `link` | `cove://run` link | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run` link | `url`, `input` |
| `notification` | Koppintás egy `run` segítségével küldött értesítésre | `notification`: `{id, action}` (`open` vagy a gomb azonosítója) |
| `widget` | A widget gombja vagy frissítő szkriptje | `widget` (a widget azonosítója), `action` (`button` vagy `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

Ezek az adatok JSON-ként a `COVE_CONTEXT` környezeti változóban is elérhetők, így shellszkriptekből és más nyelvekből is kiolvashatod őket.

## Mi okozhat gondot?

- Ha a művelet nem ad vissza semmit, a szkript nem írt ki semmit, és a `setOutput` metódust sem hívta meg. Nézd meg a Cove legutóbbi futtatásait. Ezek widgetként is elérhetők.
- `needs-foreground` – A szkript olyan metódust hívott, amelyhez a Cove-nak nyitva kell lennie a képernyőn. Lásd a fenti listát.
- `permission-denied` – Egy engedélykérést elutasítottál. Az engedélyt a Beállítások › Appok › Cove alatt kapcsolhatod be.
- Ha a link nem csinál semmit, a `script` útvonal nem létezik a Cove mappájában, vagy a Mégse gombra koppintottál.

## Következő lépések

- Futtatásra kész példák a Cove `cove-sdk` mappájában: `shortcuts_io.sh` (bemenet és kimenet a Shellparancs futtatása műveletben) és `run_from_link.py` (indítás `cove://run` linkkel vagy Spotlight-elemmel, valamint a `cove.context` tartalma).
- [A napi program egyetlen reggeli értesítésben](morning-agenda.md) minden reggel egy automatizálással fut.
- A [Weboldal mentése Markdownként](save-web-page.md) szkriptet egy parancs futtatja a Safari megosztási menüjéből.
- Az [Alapfogalmak](../concepts.md) részletesen bemutatja az engedélyeket, a háttérben futtatást és a hibákat.

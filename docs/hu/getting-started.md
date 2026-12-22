# Kezdő lépések

Az első Cove SDK-szkripted pár perc alatt elkészül: küld egy értesítést, és hangosan köszön. Csak a Cove-ra van szükséged, semmi másra: a `cove` modul (a Cove azon része, amellyel a szkriptjeid kommunikálnak) beépített, így nincs mit telepíteni.

## Python

Hozz létre egy `hello.py` nevű fájlt bármelyik mappában, amelyet megnyitottál a Cove-ban:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Nyomd meg a ▶ (Futtatás) gombot a szerkesztő jobb felső sarkában, vagy írd be a `python3 hello.py` parancsot a Cove termináljába. Az első alkalommal az iOS megkérdezi, hogy a Cove küldhet-e értesítéseket: koppints az Engedélyezés gombra. Ezután megjelenik az értesítés, és a készüléked kimondja: „Hello from Cove”.

Pythonban minden hívás megvárja a befejezést, és visszaadja az eredményt. A nevek alulvonást használnak, és minden paraméter (a hívásnak átadott érték) névvel van ellátva: `title="..."`.

### Cove Python és Linux Python

A Cove két Python-környezetet tartalmaz, és a `cove` modul mindkettőben működik:

- **Cove Python (`python3`, `pip`, a ▶ Futtatás gomb, jegyzetfüzetek és Parancsok)**: Python 3.14 natívan az alkalmazáson belül futtatva. Ezredmásodpercek alatt indul, offline is működik a beépített NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` és `apple_fm_sdk` csomagokkal, és a `pip install` segítségével tiszta Python-csomagokat is telepíthetsz.
- **Linux Python (`python3-linux`, `pip-linux` vagy `COVE_PYTHON_DISABLE=1`)**: a teljes Linux Python a Cove terminálkörnyezetén belül. Akkor használd, ha egy csomag natív C/Rust fordítást vagy Linux rendszerkönyvtárakat igényel, illetve ha a Cove mappáin kívüli fájlokkal dolgozol.

## JavaScript és TypeScript

Hozz létre egy `hello.mjs` nevű fájlt:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Nyomd meg a ▶ (Futtatás) gombot, vagy írd be a `node hello.mjs` parancsot a terminálba. Node-ban minden hívás egy Promise-szal tér vissza: a JavaScript így jelzi, hogy „a válasz egy kicsit később érkezik”. Írj `await` kulcsszót a hívás elé, hogy megvárd. A paraméterek egyetlen objektumban vannak: `{ title: '...' }`. Az `.mjs` kiterjesztés lehetővé teszi, hogy az `await` kulcsszót a fájl legfelső szintjén használd. Egy `.js` fájlban használd a `const { notify } = require('cove')` kifejezést egy `async` függvényen belül. A TypeScriptet preferálod? Nevezd el a fájlt `hello.ts`-nek: a Cove változtatás nélkül futtatja, a szerkesztő pedig ismeri minden metódus típusát.

## A terminál

A Cove termináljában bármely program használhatja az SDK-t a `cove call` segítségével, így Bash, PHP, Ruby és Linux programokból is működik:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

A `cove call` megkapja a metódus teljes nevét és a paramétereit JSON formátumban (szövegként leírt adat, például `{"text":"Hi"}`), majd JSON-ként kiírja az eredményt. Ha nincs eredmény (`null`, például a Mégse gomb megnyomása után), nem ír ki semmit. A `cove methods` felsorolja az összes metódust, és jelzi, hogy jelenleg használható-e.

## Kérdés feltevése

A párbeszédablakok ugyanígy működnek. Ez a szkript megkérdezi a nevedet, és üdvözöl:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

Ha a Mégse gombra koppintasz, a hívás Pythonban `None`, Node-ban pedig `null` értékkel tér vissza. Ez nem hiba.

## Ha valami rosszul sül el

A sikertelen hívás egy hibát dob egy kóddal, amely megmondja az okát:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

A leggyakoribb kódok: `permission-denied` (megtagadtál egy engedélyt; a Beállítások › Alkalmazások › Cove menüpontban módosíthatod) és `needs-foreground` (a metódus megjelenít valamit a képernyőn, ezért a Cove-nak nyitva kell lennie). Minden kód érthetően és a teendőkkel együtt: [Ha valami rosszul sül el](troubleshooting.md).

## Azonnal futtatható példák

A Cove rövid példaszkripteket tartalmaz az SDK minden részéhez. Válaszd a **File › Open Examples** menüpontot a Cove-ban (vagy tartsd lenyomva a Cove ikonját, és válaszd az **Examples & Courses** lehetőséget), nyisd meg a `cove-sdk` mappát, nyiss meg egy fájlt, és nyomd meg a ▶ gombot. A [Példák](examples.md) oldal felsorolja az összeset, leírva, mit csinál mindegyik, és milyen engedélyt kérhet.

- `hello_device.py`: a fenti szkriptek egyetlen fájlban: készülékinformációk, érezhető rezgés, hangosan kimondott mondat.
- `dialogs.py`: szövegmezők, listák, dátumok, figyelmeztetések és értesítési sávok.
- `notifications.py`: értesítés gombokkal, amely rákoppintáskor újra lefuttatja a szkriptet.
- `device_status.sh`: ugyanez bash-ből, a `cove call` és a `jq` segítségével.

Minden példa egy rövid üzenettel kezeli, ha a készülék nem rendelkezik egy adott funkcióval (például a szimulátorban nincs kamera), így mindegyiket lefuttathatod.

## Következő lépések

- Készíts főképernyő-widgetet: [Vízfogyasztás widget](guides/water-widget.md).
- Kérd le a mai eseményeket minden reggel: [Reggeli napirend](guides/morning-agenda.md).
- Futtass szkriptet a Parancsokból vagy Sirivel: [Parancsok](guides/shortcuts.md).
- Beszélgess az Apple eszközön futó modelljével az Apple saját Python-csomagján keresztül, ugyanazzal a kóddal, mint Macen: [Az Apple Python-csomagja (apple_fm_sdk)](apple-foundation-models.md).
- Írass szkripteket egy AI-asszisztenssel: futtasd a **Cove SDK: Add Instructions for AI to This Project** parancsot a Command Palette-ből, vagy nézd meg a [Használat AI-asszisztensekkel](ai-assistants.md) oldalt.
- Nyisd meg ezt a dokumentációt a Cove-ból: futtasd a **Cove SDK: Open Documentation** parancsot a Command Palette-ből vagy a Help menüből. Ez megnyitja a webhelyen a saját nyelveden, vagy ha offline vagy, a Cove-ba beépített angol példányt.
- Nézd meg az összes metódust: [Referencia](reference/index.md).

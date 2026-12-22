# Byrjun

Fyrsta Cove SDK skriftan þín tekur aðeins nokkrar mínútur: hún sendir tilkynningu og segir halló upphátt. Þú þarft Cove og ekkert annað: einingin `cove` (sá hluti Cove sem skrifturnar þínar tala við) er innbyggð, svo það þarf ekkert að setja upp.

## Python

Búðu til skrá sem heitir `hello.py` í hvaða möppu sem er sem þú hefur opna í Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Ýttu á ▶ (Keyra) efst til hægri í ritlinum, eða skrifaðu `python3 hello.py` í skipanalínu Cove. Í fyrsta skipti spyr iOS hvort Cove megi senda tilkynningar: pikkaðu á Leyfa. Þá birtist tilkynningin og tækið þitt segir „Hello from Cove“.

Í Python bíður hvert kall þangað til því er lokið og skilar niðurstöðunni. Nöfn nota undirstrik og hvert viðfang (gildi sem þú gefur kallinu) er nefnt: `title="..."`.

### Cove Python og Linux Python

Cove inniheldur tvö Python umhverfi og `cove` einingin virkar í báðum:

- **Cove Python (`python3`, `pip`, ▶ Keyra hnappurinn, minnisbækur og Flýtileiðir)**: Python 3.14 sem keyrir beint inni í appinu. Það ræsist á millisekúndum, virkar án nettengingar með NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` og `apple_fm_sdk` þegar innbyggt, og leyfir þér að setja upp hreina Python pakka með `pip install`.
- **Linux Python (`python3-linux`, `pip-linux`, eða `COVE_PYTHON_DISABLE=1`)**: fullt Linux Python inni í skipanalínuumhverfi Cove. Notaðu það þegar pakki þarf innfædda C/Rust þýðingu eða Linux kerfissöfn, eða þegar unnið er með skrár utan mappa Cove.

## JavaScript og TypeScript

Búðu til skrá sem heitir `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Ýttu á ▶ (Keyra), eða skrifaðu `node hello.mjs` í skipanalínunni. Í Node skilar hvert kall Promise: leið JavaScript til að segja „svarið kemur aðeins seinna“. Skrifaðu `await` fyrir framan kallið til að bíða eftir því. Viðföngin eru einn hlutur, `{ title: '...' }`. Endingin `.mjs` leyfir þér að nota `await` efst í skránni. Í `.js` skrá skaltu nota `const { notify } = require('cove')` inni í `async` falli. Viltu frekar TypeScript? Kallaðu skrána `hello.ts`: Cove keyrir hana eins og hún er og ritillinn þekkir tegundir allra aðferða.

## Skipanalínan

Hvaða forrit sem er í skipanalínu Cove getur notað SDK með `cove call`, svo það virkar líka úr Bash, PHP, Ruby og Linux forritum:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` tekur fullt nafn aðferðarinnar og viðföng hennar sem JSON (gögn skrifuð sem texti, eins og `{"text":"Hi"}`), og prentar niðurstöðuna sem JSON. Þegar engin niðurstaða er til staðar (`null`, til dæmis eftir Hætta við), prentar það ekkert. `cove methods` telur upp hverja aðferð og hvort hægt sé að nota hana núna.

## Spyrja spurningar

Gluggar virka á sama hátt. Þessi skrifta spyr um nafnið þitt og heilsar þér:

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

Þegar þú pikkar á Hætta við skilar kallið `None` í Python og `null` í Node. Það er ekki villa.

## Þegar eitthvað fer úrskeiðis

Kall sem virkar ekki veldur villu með kóða sem segir hvers vegna:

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

Algengustu kóðarnir: `permission-denied` (þú sagðir nei við heimild; breyttu því í Stillingar › Öpp › Cove) og `needs-foreground` (aðferðin sýnir eitthvað á skjánum, svo Cove verður að vera opið). Allir kóðar, á mannamáli og með því hvað á að gera: [Þegar eitthvað fer úrskeiðis](troubleshooting.md).

## Tilbúin dæmi

Cove kemur með stuttum dæmaskriftum fyrir hvern hluta SDK. Veldu **File › Open Examples** í Cove (eða snertu og haltu inni tákni Cove og veldu **Examples & Courses**), opnaðu `cove-sdk` möppuna, opnaðu skrá og ýttu á ▶. [Dæmi](examples.md) telur þau öll upp, með því hvað hvert þeirra gerir og hvaða heimild það gæti beðið um.

- `hello_device.py`: skrifturnar hér að ofan í einni skrá: upplýsingar um tækið, snerting sem þú finnur fyrir, setning upphátt.
- `dialogs.py`: textareitir, listar, dagsetningar, tilkynningar og borðar.
- `notifications.py`: tilkynning með hnöppum sem keyrir skriftuna aftur þegar þú pikkar á hana.
- `device_status.sh`: það sama úr bash, með `cove call` og `jq`.

Hvert dæmi meðhöndlar eiginleika sem tækið hefur ekki (hermir hefur enga myndavél) með stuttum skilaboðum, svo þú getur keyrt þau öll.

## Næstu skref

- Búðu til heimaskjásgræju: [Vatnsgræja](guides/water-widget.md).
- Fáðu viðburði dagsins á hverjum morgni: [Morgundagskrá](guides/morning-agenda.md).
- Keyrðu skriftu úr Flýtileiðum eða Siri: [Flýtileiðir](guides/shortcuts.md).
- Talaðu við innbyggða líkan Apple með eigin Python pakka Apple, sama kóða og á Mac: [Python pakki Apple (apple_fm_sdk)](apple-foundation-models.md).
- Láttu gervigreindaraðstoðarmann skrifa skriftur fyrir þig: keyrðu **Cove SDK: Add Instructions for AI to This Project** úr skipanaspjaldinu, eða skoðaðu [Notkun með gervigreindaraðstoðarmönnum](ai-assistants.md).
- Opnaðu þessi skjöl úr Cove: keyrðu **Cove SDK: Open Documentation** úr skipanaspjaldinu eða Hjálparvalmyndinni. Það opnar þau á vefsíðunni á þínu tungumáli, eða enska eintakið sem er innbyggt í Cove þegar þú ert án nettengingar.
- Sjáðu allar aðferðir: [Tilvísun](reference/index.md).

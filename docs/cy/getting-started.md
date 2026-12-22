# Dechrau arni

Mae eich sgript Cove SDK gyntaf yn cymryd ychydig funudau: mae'n anfon hysbysiad ac yn dweud helo yn uchel. Dim ond Cove sydd ei angen arnoch: mae'r modiwl `cove` (y rhan o Cove y mae eich sgriptiau'n siarad â hi) wedi'i adeiladu i mewn, felly nid oes dim i'w osod.

## Python

Crëwch ffeil o'r enw `hello.py` mewn unrhyw ffolder sydd ar agor gennych yn Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Pwyswch ▶ (Rhedeg) ar dop y golygydd ar y dde, neu teipiwch `python3 hello.py` yn nherfynell Cove. Y tro cyntaf, bydd iOS yn gofyn a gaiff Cove anfon hysbysiadau: tapiwch Caniatáu. Yna bydd yr hysbysiad yn ymddangos, a bydd eich dyfais yn dweud "Hello from Cove".

Mewn Python, mae pob galwad yn aros nes ei bod wedi'i chwblhau ac yn rhoi'r canlyniad yn ôl. Mae enwau'n defnyddio tanlinellau, ac mae gan bob paramedr (gwerth rydych chi'n ei roi i'r alwad) enw: `title="..."`.

### Cove Python a Linux Python

Mae Cove yn cynnwys dau amgylchedd Python, ac mae'r modiwl `cove` yn gweithio yn y ddau:

- **Cove Python (`python3`, `pip`, y botwm ▶ Rhedeg, llyfrau nodiadau a Llwybrau Byr)**: Python 3.14 yn rhedeg yn frodorol y tu mewn i'r ap. Mae'n cychwyn mewn milieiliadau, yn gweithio all-lein gyda NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` ac `apple_fm_sdk` eisoes wedi'u hadeiladu i mewn, ac yn gadael i chi osod pecynnau Python pur gyda `pip install`.
- **Linux Python (`python3-linux`, `pip-linux`, neu `COVE_PYTHON_DISABLE=1`)**: y Linux Python llawn y tu mewn i amgylchedd terfynell Cove. Defnyddiwch ef pan fydd angen crynhoad C/Rust brodorol neu lyfrgelloedd system Linux ar becyn, neu wrth weithio gyda ffeiliau y tu allan i ffolderi Cove.

## JavaScript a TypeScript

Crëwch ffeil o'r enw `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Pwyswch ▶ (Rhedeg), neu teipiwch `node hello.mjs` yn y derfynell. Yn Node, mae pob galwad yn dychwelyd Promise: ffordd JavaScript o ddweud "daw'r ateb ychydig yn ddiweddarach". Ysgrifennwch `await` o flaen yr alwad i aros amdani. Mae'r paramedrau yn un gwrthrych, `{ title: '...' }`. Mae'r terfyniad `.mjs` yn gadael i chi ddefnyddio `await` ar frig y ffeil. Mewn ffeil `.js`, defnyddiwch `const { notify } = require('cove')` y tu mewn i ffwythiant `async`. Yn well gennych TypeScript? Galwch y ffeil yn `hello.ts`: mae Cove yn ei rhedeg fel y mae, ac mae'r golygydd yn gwybod mathau pob dull.

## Y derfynell

Gall unrhyw raglen yn nherfynell Cove ddefnyddio'r SDK gyda `cove call`, felly mae'n gweithio o raglenni Bash, PHP, Ruby a Linux hefyd:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

Mae `cove call` yn cymryd enw llawn y dull a'i baramedrau fel JSON (data wedi'i ysgrifennu fel testun, megis `{"text":"Hi"}`), ac yn argraffu'r canlyniad fel JSON. Pan nad oes canlyniad (`null`, er enghraifft ar ôl Canslo), nid yw'n argraffu dim. Mae `cove methods` yn rhestru pob dull ac a ellir ei ddefnyddio ar hyn o bryd.

## Gofyn cwestiwn

Mae dialogau'n gweithio yn yr un ffordd. Mae'r sgript hon yn gofyn am eich enw ac yn eich cyfarch:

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

Pan fyddwch yn tapio Canslo, mae'r alwad yn dychwelyd `None` yn Python a `null` yn Node. Nid yw hynny'n wall.

## Pan aiff rhywbeth o'i le

Mae galwad nad yw'n gweithio yn codi gwall gyda chod sy'n dweud pam:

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

Y codau mwyaf cyffredin: `permission-denied` (dywedoch na wrth ganiatâd; newidiwch ef yn Gosodiadau › Apiau › Cove) a `needs-foreground` (mae'r dull yn dangos rhywbeth ar y sgrin, felly rhaid i Cove fod ar agor). Pob cod, mewn geiriau plaen a beth i'w wneud: [Pan aiff rhywbeth o'i le](troubleshooting.md).

## Enghreifftiau parod i'w rhedeg

Daw Cove gyda sgriptiau enghreifftiol byr ar gyfer pob rhan o'r SDK. Dewiswch **File › Open Examples** yn Cove (neu cyffyrddwch a daliwch eicon Cove a dewis **Examples & Courses**), agorwch y ffolder `cove-sdk`, agorwch ffeil a gwasgwch ▶. Mae [Enghreifftiau](examples.md) yn eu rhestru i gyd, gyda beth mae pob un yn ei wneud a'r caniatâd y gallai ei ofyn.

- `hello_device.py`: y sgriptiau uchod mewn un ffeil: gwybodaeth dyfais, tap y gallwch ei deimlo, brawddeg yn uchel.
- `dialogs.py`: meysydd testun, rhestrau, dyddiadau, rhybuddion a baneri.
- `notifications.py`: hysbysiad gyda botymau sy'n rhedeg y sgript eto pan fyddwch yn ei dapio.
- `device_status.sh`: yr un peth o bash, gyda `cove call` a `jq`.

Mae pob enghraifft yn trin nodwedd nad oes gan y ddyfais (nid oes gan efelychydd gamera) gyda neges fer, felly gallwch eu rhedeg i gyd.

## Camau nesaf

- Gwnewch declyn sgrin gartref: [Teclyn dŵr](guides/water-widget.md).
- Cael digwyddiadau heddiw bob bore: [Agenda'r bore](guides/morning-agenda.md).
- Rhedeg sgript o Llwybrau Byr neu Siri: [Llwybrau Byr](guides/shortcuts.md).
- Siaradwch â model ar-ddyfais Apple gyda phecyn Python Apple ei hun, yr un cod ag ar Mac: [Pecyn Python Apple (apple_fm_sdk)](apple-foundation-models.md).
- Gadewch i gynorthwyydd AI ysgrifennu sgriptiau i chi: rhedwch **Cove SDK: Add Instructions for AI to This Project** o'r Palet Gorchmynion, neu gweler [Defnyddio gyda chynorthwywyr AI](ai-assistants.md).
- Agorwch y dogfennau hyn o Cove: rhedwch **Cove SDK: Open Documentation** o'r Palet Gorchmynion neu'r ddewislen Help. Mae'n eu hagor ar y wefan yn eich iaith, neu'r copi Saesneg sydd wedi'i adeiladu i mewn i Cove pan fyddwch all-lein.
- Gweler pob dull: [Cyfeirnod](reference/index.md).

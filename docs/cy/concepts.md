# Cysyniadau

Mae'r dudalen hon yn esbonio sut mae SDK Cove yn gweithio: sut mae galwad yn teithio, beth all fynd o'i le, pa ganiatâd sydd ei angen, beth sy'n gweithio yn y cefndir, a lle mae ffeiliau'n mynd. Darllenwch hi unwaith; mae'r canllawiau a'r cyfeirnod yn adeiladu arni.

## Sut mae galwad yn gweithio

Mae gan bob dull un enw llawn, fel `pim.calendar.getEvents`. Mae Cove yn cadw un tabl o'r dulliau hyn. Mae Python, Node a'r derfynell i gyd yn cyrraedd yr un tabl, felly mae'r un dull yn ymddwyn yn yr un ffordd ym mhobman.

- **Python** (Cove Python: `python3` yn nherfynell Cove, y botwm Run, llyfrau nodiadau, gweithredoedd Shortcuts): `import cove`. Mae galwad yn aros nes iddi orffen ac yn dychwelyd y canlyniad. Mae enwau'n defnyddio tanlinellau (`cove.pim.calendar.get_events`) ac mae pob paramedr wedi'i enwi (`start_date="2026-12-15"`). Tra bo galwad yn aros, mae edafedd Python eraill yn parhau i redeg.
- **Node** (Cove Node: `node` yn nherfynell Cove a'r botwm Run): `import { pim } from 'cove'` neu `const { pim } = require('cove')`. Mae galwad yn dychwelyd Promise. Mae enwau'n defnyddio camelCase ac mae'r paramedrau'n un gwrthrych (`{ startDate: '2026-12-15' }`).
- **Y derfynell**: mae `cove call <method> '<json>'` yn argraffu'r canlyniad fel JSON, yn barod ar gyfer `jq`; pan fydd y canlyniad yn null (Canslo, dim byd wedi'i ganfod) nid yw'n argraffu dim, felly mae `[ -z "$answer" ]` yn dweud wrthych. Mae'n gweithio o unrhyw iaith ac unrhyw raglen Linux. Mae'n gadael gyda 0 pan weithiodd yr alwad, 1 pan fethodd, 2 pan fo enw'r dull neu'r paramedrau'n anghywir, a 130 ar ôl Ctrl+C. Dau orchymyn byr: `cove notify "Title" "Text"` a `cove methods`.

Mae paramedrau a chanlyniadau yn JSON, ffordd syml o ysgrifennu data fel testun: testun, rhifau, gwir a gau, rhestrau a gwrthrychau. Mae dyddiadau yn destun ISO 8601, fel `2026-12-15` neu `2026-12-15T09:30` (amser lleol heb barth).

Mae gan y dulliau a ddefnyddir amlaf enwau byr yn Python a Node: `cove.notify`, `cove.speak`, `cove.copy` a `cove.paste`.

Daw'r modiwl `cove` gyda Cove ac mae bob amser yn cyfateb i'r ap. Peidiwch â `pip install` na `npm install` pecyn o'r enw `cove`; mae un Cove ei hun yn cael ei ganfod gyntaf beth bynnag. Os yw eich Cove yn fwy newydd na dull sydd ei angen arnoch yn y modiwl, galwch ef wrth ei enw: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` yn Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` yn Node.

Mae'r modiwl yn gweithio dim ond y tu mewn i Cove ar iPhone ac iPad (`python3`, `python3-linux` a Cove `node`). Ar gyfrifiadur, neu yn y `node-linux` Linux, mae'n codi'r gwall `needs-app`. Gall rhaglenni Linux eraill ddefnyddio `cove call`.

<a id="errors"></a>

## Gwallau

Mae galwad nad yw'n gweithio yn codi `cove.CoveError` yn Python a `CoveError` yn Node. Yn y derfynell, mae `cove call` yn argraffu `cove: <code>: <message>`. Mae gan y gwall `code`, neges, a `retryable`, sy'n dweud a allai rhoi cynnig arall arni'n hwyrach weithio.

| Cod | Beth ddigwyddodd | Gellir ailgynnig |
| --- | --- | --- |
| `permission-denied` | Ni chaniataodd y defnyddiwr ef (caniatâd system, neu fynediad derfynell). | na |
| `needs-foreground` | Mae angen Cove ar agor ar y sgrin, ac nid yw Cove ar agor (botwm teclyn, rhediad Shortcuts yn y cefndir). | ie |
| `capability-unavailable` | Ni all y ddyfais neu'r system hon ei wneud: dim camera, iOS hŷn, Apple Intelligence i ffwrdd, dim rhwydwaith. | na |
| `invalid-input` | Mae paramedr ar goll, mae ganddo'r math anghywir, neu werth na all ei gymryd. | na |
| `busy` | Mae rhywbeth arall yn ei ddefnyddio ar hyn o bryd. | ie |
| `timeout` | Cymerodd yn hirach nag y mae'r dull yn ei ganiatáu. Ataliodd Cove ef. | ie |
| `cancelled` | Ataliodd y rhaglen ef: Ctrl+C, neu ddaeth y rhaglen i ben yn gyntaf. | na |
| `unknown-method` | Dim dull o'r fath yn y Cove hwn. Diweddarwch Cove, neu gwiriwch yr enw. | na |
| `native-error` | Adroddodd iOS wall. Mae'r neges yn dweud beth ydoedd. | na |
| `needs-app` | Mae'r modiwl yn rhedeg y tu allan i Cove. | na |

Beth i'w wneud am bob un, mewn geiriau plaen: [Pan aiff rhywbeth o'i le](troubleshooting.md).

Nid yw defnyddiwr sy'n canslo yn wall. Pan fydd rhywun yn tapio Canslo mewn deialog, yn cau dewiswr neu ddalen rannu, mae'r alwad yn dychwelyd `None` yn Python a `null` yn Node. Gwiriwch amdano bob amser.

```python
import cove

try:
    photo = cove.media.photo_picker.pick_single()
    if photo is None:
        print("No photo chosen.")
except cove.CoveError as error:
    if error.code == "needs-foreground":
        print("Open Cove and run this again.")
    else:
        raise
```

## Canslo gyda Ctrl+C

Pwyswch Ctrl+C yn y derfynell tra bo galwad yn aros, ac mae'r alwad yn cael ei chanslo hefyd: mae deialog agored yn cau, mae lleferydd yn stopio, mae tudalen we yn stopio llwytho. Yn Python rydych chi'n cael y `KeyboardInterrupt` arferol. Mae `cove call` yn gadael gyda 130. Pan ddaw rhaglen Node i ben, mae ei galwadau anorffenedig yn cael eu canslo.

Mae gan bob dull derfyn amser hefyd. Pan ddaw i ben, mae Cove yn canslo'r alwad ac mae'n methu gyda `timeout`. Mae deialogau a dewiswyr yn aros hyd at ddeg munud; y rhan fwyaf o alwadau eraill 30 eiliad. Mae'r cyfeirnod yn rhestru terfyn pob dull.

## Caniatâd

Mae dulliau sy'n darllen data personol neu'n defnyddio caledwedd angen caniatâd y system y tro cyntaf: Calendrau, Nodiadau Atgoffa, Cysylltiadau, Lleoliad, Lluniau, Camera, Meicroffon, Adnabod Lleferydd, Hysbysiadau, Symudiad a Ffitrwydd, Bluetooth, Iechyd a Larymau. Mae'r cyfeirnod yn dweud pa ganiatâd sydd ei angen ar bob dull.

- Mae'r alwad gyntaf yn dangos anogwr y system. Gwnewch yr alwad gyntaf honno gyda Cove ar agor ar y sgrin, er enghraifft trwy redeg y sgript unwaith o'r golygydd.
- Os yw'r defnyddiwr yn dweud na, mae galwadau'n methu gyda `permission-denied`. Mae'r defnyddiwr yn ei newid yn Settings › Apps › Cove.
- Mae gan rai meysydd ddull sydd ond yn gofyn, fel `pim.calendar.requestAccess`. Nid oes ei angen arnoch: mae unrhyw alwad yn gofyn pan fo angen.

Eich rhai chi yw sgriptiau yn Cove, felly nid yw Cove yn gofyn eto am bob sgript. Mae iOS yn penderfynu unwaith ar gyfer Cove gyfan.

### Cymeradwyaeth untro'r derfynell

Gall unrhyw raglen Linux redeg yn nherfynell Cove, gan gynnwys pecynnau rydych chi wedi'u gosod. Felly y tro cyntaf y bydd rhaglen derfynell (`cove call` neu raglen sy'n ei rhedeg) yn darllen un math o ddata personol, fel eich calendr neu'ch lleoliad, mae Cove yn gofyn i chi: "Allow terminal programs to use calendar?". Mae eich ateb yn cael ei gadw ar gyfer y math hwnnw o ddata.

- Nid oes angen hyn ar raglenni yn Cove Python a Cove Node (`python3`, `node`, y botwm Run); dim ond rhaglenni derfynell eraill sydd ei angen.
- Gweld eich atebion gyda `cove call app.terminalAccess.list`. Eu hanghofio gyda `cove call app.terminalAccess.reset`, fel y gofynnir i chi eto.
- Os dywedoch chi na, mae'r alwad yn methu gyda `permission-denied`. Mae'r cwestiwn angen Cove ar y sgrin; hebddo mae'r alwad yn methu gyda `needs-foreground`.

<a id="foreground-and-background"></a>

## Blaendir a chefndir

Mae rhai dulliau'n dangos rhywbeth ar y sgrin: deialogau, rhestrau, dewiswyr, y ddalen rannu, y camera, rhagolygon ffeiliau. Mae angen Cove ar y sgrin ar rai am resymau eraill, fel y lleoliad presennol. Maent yn gweithio dim ond tra bo Cove ar agor ar y sgrin.

Gall sgriptiau hefyd redeg heb ffenestr: o weithred Shortcuts nad yw'n agor Cove, o fotwm ar declyn sgrin gartref, o sgript adnewyddu teclyn. Yno, mae'r dulliau hynny'n methu gyda `needs-foreground`. Mae popeth arall yn gweithio: hysbysiadau, y calendr (unwaith y caniateir), ysgrifennu'r clipfwrdd, Keychain, ffeiliau, tudalennau we allan o'r golwg, teclynnau.

Gwiriwch cyn i chi alw. Mae `app.capabilities.get` yn dychwelyd, ar gyfer pob dull, a ellir ei ddefnyddio yma a nawr a pham ddim:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Y rheswm yw `device` (nid oes gan y ddyfais hon ef), `os` (mae angen iOS mwy newydd), `needs-foreground` (nid yw Cove ar y sgrin) neu `entry` (ni all y ffordd hon o redeg ei ddefnyddio). O'r derfynell, mae `cove methods` yn dangos yr un rhestr.

<a id="files-and-paths"></a>

## Ffeiliau a llwybrau

Mae ffeiliau y mae'r SDK yn eu gwneud i chi yn mynd i `~/Cove SDK/<kind>`: ffolder Cove SDK ym mhrif ffolder y derfynell (`~`), sydd gan Linux bob amser, pa ffolder bynnag sydd gan y golygydd ar agor. Mae y tu mewn i'r ap, felly nid yw'r ap Files yn ei dangos: i gadw ffeil, symudwch hi i ffolder Cove neu brosiect, neu gadewch i'r defnyddiwr ei chadw gyda `data.fileExport.save`. Er enghraifft:

- `Photos`: lluniau a ddewisoch, neu'r rhai mwyaf newydd o'ch llyfrgell.
- `Camera`: lluniau a fideos a gymeroch.
- `Scans`: tudalennau dogfennau wedi'u sganio.
- `Imports`: ffeiliau a ddewisoch gyda dewiswr ffeiliau'r system.
- `Clipboard`: delweddau o'r clipfwrdd.
- `Recordings`: sain a recordioch.

Mae sgrinluniau o dudalennau we (`web.screenshot`) yn cael ffolder yno hefyd. Mae dulliau'n dychwelyd llwybr llawn pob ffeil. Mae'r un llwybr yn gweithio yn Cove Python, Cove Node a'r derfynell, pa ffolder bynnag sydd gennych ar agor. Symudwch neu dilëwch y ffeiliau hyn pan nad oes eu hangen arnoch mwyach.

Pan roddwch lwybr ffeil i ddull:

- Llwybrau llawn yw'r rhai mwyaf diogel: `os.path.abspath("notes.txt")` yn Python, `path.resolve('notes.txt')` yn Node.
- Mae paramedrau y mae eu math yn `path` yn y cyfeirnod yn cymryd llwybr cymharol fel un sy'n gymharol â ffolder bresennol y rhaglen (ffolder bresennol y derfynell ar gyfer `cove call`).
- Mae paramedrau ffeil eraill yn darllen llwybr cymharol fel un sy'n gymharol â ffolder Cove (Documents), fel `Scripts/water.py`. Mae sgriptiau a enwir gan fotwm teclyn, hysbysiad neu ddolen `cove://run` yn gweithio yn yr un ffordd.
- O'r derfynell, rhaid i'r ffeil fod mewn ffolder a agorodd Cove (fel ffolder Cove ei hun neu brosiect a agoroch), nid dim ond y tu mewn i Linux (fel `/tmp`). Mae'r brif ffolder `~` yn gweithio hefyd, sef lle mae'r ffeiliau uchod.

## O ble daeth rhediad

Gall eich sgriptiau ddechrau o'r tu allan i'r golygydd: dolen, botwm teclyn sgrin gartref, hysbysiad wedi'i dapio, neu Shortcuts. Mae'r sgript yn darganfod sut y dechreuodd yn `cove.context` (Python) neu `context` (Node). Mae'n cael ei ddarllen o'r newidyn amgylchedd `COVE_CONTEXT`, felly gall rhaglenni mewn ieithoedd eraill ei ddarllen hefyd. Pan rydych chi'n rhedeg sgript â llaw, mae'n wag.

| `source` | Dechreuwyd gan | Meysydd eraill |
| --- | --- | --- |
| `link` | dolen `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | dolen `cove://x-callback-url/run?script=...` o ap arall | `url`, `input` |
| `notification` | tapio hysbysiad a anfonwyd gyda `run` | `notification`: `{ id, action }` |
| `widget` | botwm teclyn, neu ei sgript adnewyddu | `widget`, `action` (`button` neu `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Dolenni:

- Mae `cove://run?script=Scripts/report.py&arg=today` yn rhedeg y sgript mewn derfynell newydd, felly rydych chi'n gweld ei hallbwn. Ailadroddwch `arg` am fwy o ddadleuon; maent yn cyrraedd fel `sys.argv[1:]` neu `process.argv.slice(2)`.
- Mae `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` yn ei rhedeg heb ffenestr ac yn agor `x-success` gyda `result=<output>` (`x-error` gyda `errorMessage=` pan fetha). Gall apiau sy'n siarad x-callback-url ei ddefnyddio.
- Y tro cyntaf y bydd dolen yn enwi sgript, mae Cove yn gofyn a ddylid ei rhedeg. Mae "Always Allow" yn cofio'r sgript honno.

O Shortcuts, mae gweithredoedd Cove Run Shell Command, Run Python Code a Run Python Script yn dechrau eich sgript heb agor Cove. Mae'r sgript yn darllen mewnbwn y llwybr byr gyda `shortcuts.getInput` ac yn gosod canlyniad y weithred gyda `shortcuts.setOutput`. Gweler y [canllaw Shortcuts](guides/shortcuts.md).

## Gwirio beth sy'n gweithio

- Mae `cove methods` yn y derfynell yn rhestru pob dull ac a ellir ei ddefnyddio nawr.
- Mae `app.capabilities.get` yn rhoi'r un peth mewn sgript, gyda fersiwn yr SDK a fersiwn y system.
- Mae cofnod cyfeirnod pob dull yn dweud lle mae'n gweithio, pa ganiatâd sydd ei angen arno, ei derfyn amser, a'r fersiwn o Cove a'i hychwanegodd.

Ar gyfer pobl sy'n gweithio ar Cove ei hun: mae gan yr SDK hunan-brawf yn `sdk/tests` o god ffynhonnell Cove. Mae'n rhedeg pob dull y gall yn Python, Node a'r derfynell, mewn efelychydd, ac yn rhestru'r gwiriadau y gall dim ond person eu gwneud.

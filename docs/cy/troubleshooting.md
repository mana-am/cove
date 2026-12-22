# Pan aiff rhywbeth o'i le

Dewch o hyd i'r neges a welsoch isod. Mae pob rhan yn esbonio beth mae'n ei olygu mewn geiriau plaen a beth i'w wneud yn ei chylch.

## Gwallau ar gip

Pan nad yw galwad yn gweithio, mae eich sgript yn stopio gyda gwall sydd â chod byr. Mae Python a Node yn dangos `CoveError`, ac mae'r derfynell yn argraffu `cove: <code>: <message>`.

| Cod | Beth mae'n ei olygu | Beth i'w wneud |
| --- | --- | --- |
| `permission-denied` | Fe wnaethoch chi (neu'r person sy'n defnyddio'r sgript) wrthod caniatâd. | Trowch ef ymlaen yn Gosodiadau › Apiau › Cove. [Mwy](#permission-denied) |
| `needs-foreground` | Mae'r dull yn dangos rhywbeth ar y sgrin, ond nid yw Cove ar agor. | Agorwch Cove a'i redeg yno. [Mwy](#needs-foreground) |
| `capability-unavailable` | Ni all y ddyfais hon na'r fersiwn hwn o iOS ei wneud. | Gwiriwch gyda `cove methods`. [Mwy](#capability-unavailable) |
| `timeout` | Cymerodd gormod o amser, felly fe wnaeth Cove ei stopio. | Rhowch gynnig arall arni, neu rhowch fwy o amser iddo. [Mwy](#timeout) |
| `invalid-input` | Mae gwerth a roesoch ar goll, wedi'i sillafu'n anghywir neu o'r math anghywir. | Cymharwch â thudalen y dull yn y cyfeirlyfr. [Mwy](#invalid-input) |
| `busy` | Mae rhywbeth arall yn ei ddefnyddio ar hyn o bryd. | Arhoswch eiliad a rhowch gynnig arall arni. |
| `cancelled` | Fe wnaeth y rhaglen stopio'r alwad: Ctrl+C, neu fe ddaeth i ben yn gyntaf. | Yn Node, defnyddiwch `await` ar bob galwad. |
| `unknown-method` | Nid oes gan y Cove hwn y dull hwnnw. | Gwiriwch y sillafiad, neu diweddarwch Cove. |
| `native-error` | Adroddodd iOS broblem. | Darllenwch y neges: mae'n dweud beth ddywedodd iOS. |
| `needs-app` | Mae'r sgript yn rhedeg y tu allan i Cove. | Rhedwch hi yn Cove. [Mwy](#needs-app) |

Nid yw tapio Canslo mewn deialog neu ddewiswr yn wall. Mae'r alwad yn dychwelyd `None` yn Python a `null` yn Node, felly gwiriwch amdano.

<a id="permission-denied"></a>

## `permission-denied`: gwnaethoch chi wrthod

Mae iOS yn gofyn unwaith cyn y caiff Cove ddefnyddio pethau preifat: eich calendrau, atgofion, cysylltiadau, lluniau, lleoliad, camera, meicroffon ac ati. Os gwnaethoch dapio Peidio â Chaniatáu, mae pob galwad ddiweddarach yn methu gyda `permission-denied`, ac nid yw iOS yn gofyn eto.

I'w drwsio, agorwch yr ap Gosodiadau, ewch i **Apiau › Cove**, a throwch y caniatâd ymlaen. Yna rhedwch y sgript eto.

> Gofynnir am ganiatâd dim ond tra bod Cove ar agor ar y sgrin. Rhedwch sgript newydd unwaith yn Cove ac atebwch y cwestiynau cyn i chi ei dechrau o declyn neu lwybr byr.

<a id="terminal-approval"></a>

## Mae'r derfynell yn gofyn "Caniatáu i raglenni terfynell ddefnyddio …?"

Gall unrhyw raglen Linux redeg yn nherfynell Cove, gan gynnwys rhaglenni a osodwyd gennych. Felly y tro cyntaf y bydd rhaglen derfynell yn darllen un math o ddata preifat gyda `cove call`, fel eich calendr, mae Cove yn gofyn i chi unwaith. Cedwir eich ateb ar gyfer y math hwnnw o ddata.

- Nid yw sgriptiau Python a Node yn Cove (`python3`, `node`, y botwm Rhedeg) yn gofyn. Dim ond rhaglenni terfynell eraill sy'n gwneud hynny.
- Gweld eich atebion: `cove call app.terminalAccess.list`.
- Newid eich meddwl: mae `cove call app.terminalAccess.reset` yn anghofio pob ateb, felly gofynnir i chi eto y tro nesaf. Mae `cove call app.terminalAccess.reset '{"kind":"calendar"}'` yn anghofio dim ond un.

Os gwnaethoch ddweud na, mae'r alwad yn methu gyda `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: nid yw Cove ar y sgrin

Mae rhai dulliau'n dangos rhywbeth: rhybuddion, rhestrau, dewiswyr, y camera, y ddalen rannu. Mae angen Cove ar y sgrin ar rai am resymau eraill, fel eich lleoliad presennol neu ddarllen y clipfwrdd. Maent yn gweithio dim ond tra bod Cove ar agor.

Mae sgriptiau a ddechreuwyd o fotwm teclyn, sgript adnewyddu teclyn neu weithred Llwybrau Byr nad yw'n agor Cove yn rhedeg heb ffenestr. Yno mae'r dulliau hyn yn methu gyda `needs-foreground`.

- Rhedwch y sgript yn Cove yn lle hynny, gyda ▶ neu yn y derfynell.
- Yn Llwybrau Byr, defnyddiwch **Rhedeg Gorchymyn yn Cove**: mae'n agor Cove yn gyntaf.
- Neu gwiriwch yn gyntaf a gwnewch rywbeth tawelach, fel hysbysiad. Mae `app.capabilities.get` yn dweud wrthych beth sy'n gweithio ar hyn o bryd. Gweler [Blaendir a chefndir](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: ni all y ddyfais hon ei wneud

Mae'r dull yn bodoli, ond ni all y ddyfais hon na'r fersiwn hwn o iOS ei wneud. Rhesymau cyffredin:

- Mae diffyg caledwedd ar y ddyfais: ni all iPad ddarllen tagiau NFC na chwarae patrymau haptig, ac nid oes camera gan yr efelychydd.
- Mae iOS yn rhy hen: mae angen iOS 26 neu ddiweddarach ar AI ar y ddyfais (`ai.local`), cyfieithu (`ai.translate`) a larymau (`pim.alarm`).
- Mae gosodiad i ffwrdd: mae angen i Apple Intelligence fod ymlaen yn Gosodiadau ar gyfer AI ar y ddyfais.
- Nid oes rhyngrwyd: mae angen rhyngrwyd ar y tywydd a mapiau.

Teipiwch `cove methods` yn y derfynell i weld pob dull ac a yw'n gweithio ar y ddyfais hon ar hyn o bryd. Mewn sgript, mae `app.capabilities.get` yn rhoi'r un rhestr, gyda'r rheswm. Mae'r [enghreifftiau](examples.md) yn hepgor nodwedd sydd ar goll gyda neges fer, felly gallwch gopïo sut maent yn ei wneud.

<a id="timeout"></a>

## `timeout`: cymerodd gormod o amser

Mae gan bob dull derfyn amser, fel nad yw sgript byth yn aros am byth. Mae rhybuddion a dewiswyr yn aros hyd at ddeg munud amdanoch chi; mae'r rhan fwyaf o alwadau eraill yn aros 30 eiliad. Mae tudalen pob dull yn y cyfeirlyfr yn nodi ei derfyn.

- Rhowch gynnig arall arni: rhwydwaith araf neu ddyfais brysur yw'r rheswm yn aml.
- Mae tudalennau gwe (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` a lawrlwythiadau iCloud yn cymryd paramedr `timeout`: rhowch fwy o eiliadau iddynt.

<a id="invalid-input"></a>

## `invalid-input`: mae gwerth yn anghywir

Mae paramedr ar goll, wedi'i sillafu'n anghywir, neu o'r math anghywir (testun lle mae angen rhif). Gwiriwch y rhain yn gyntaf:

- Enwau: mae Python yn defnyddio tanlinellau (`start_date`), mae Node yn defnyddio camelCase mewn un gwrthrych (`{ startDate }`), ac mae'r derfynell yn defnyddio'r un enwau â Node, mewn JSON.
- Mae dyddiadau yn destun fel `2026-12-15` neu `2026-12-15T09:30`.
- Yn y derfynell, rhowch y JSON mewn dyfynodau sengl: `cove call ui.toast '{"text":"Hi"}'`.

Mae'r neges wall yn enwi'r paramedr. Mae tudalen pob dull yn y [cyfeirlyfr](reference/index.md) yn rhestru ei baramedrau.

## Nid yw hysbysiadau yn ymddangos

- Efallai bod hysbysiadau i ffwrdd ar gyfer Cove. Gwiriwch Gosodiadau › Apiau › Cove › Hysbysiadau, neu rhedwch `cove call extension.notification.getStatus`.
- Efallai bod Ffocws, fel Peidio ag Aflonydddu neu Gwsg, yn eu cuddio.
- Mae hysbysiad gyda `delay` neu `date` yn cyrraedd yn ddiweddarach. Mae `extension.notification.getPending` yn rhestru'r rhai sy'n dal i aros.
- Mae anfon eto gyda'r un `id` yn disodli'r un cynharach yn lle ychwanegu un arall.

<a id="files"></a>

## Ble mae fy ffeiliau?

Mae ffeiliau y mae'r SDK yn eu creu i chi, fel lluniau a ddewiswyd gennych, sganiau, recordiadau a sgrinluniau o dudalennau gwe, yn mynd i ffolder o'r enw `Cove SDK` ym mhrif ffolder y derfynell: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` ac ati. Mae dulliau'n dychwelyd llwybr llawn pob ffeil, ac mae'r llwybr hwnnw'n gweithio yn Python, Node a'r derfynell.

Nid yw'r ap Ffeiliau yn dangos y ffolder hon. I gadw ffeil, symudwch hi i ffolder Cove neu brosiect, neu gadewch i'r person ei chadw gyda `data.fileExport.save`. Dilëwch ffeiliau nad oes eu hangen arnoch mwyach.

Pan roddwch lwybr ffeil i ddull, llwybr llawn yw'r mwyaf diogel. Esbonnir llwybrau cymharol yn [Ffeiliau a llwybrau](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, neu "No module named cove"

Mae'r modiwl `cove` yn gweithio dim ond y tu mewn i Cove ar iPhone ac iPad.

- Ar gyfrifiadur, ni all weithio: nid oes dyfais i siarad â hi. Ysgrifennwch y sgript ar y cyfrifiadur, yna rhedwch hi yn Cove.
- Peidiwch â rhedeg `pip install cove` na `npm install cove`. Pecynnau pobl eraill gyda'r un enw yw'r rheini. Mae modiwl Cove ei hun eisoes yno.
- Yn nherfynell Cove, nid yw `node-linux` Linux yn ei gynnwys (mae `python3-linux` yn ei gynnwys). Defnyddiwch `python3` neu `node` Cove, neu `cove call` o unrhyw raglen Linux arall.

## Dal yn sownd?

- Rhedwch `cove methods` a `cove call app.capabilities.get` ac edrychwch ar beth maent yn ei ddweud am y dull.
- Rhowch gynnig ar yr [enghraifft](examples.md) gyfatebol. Os yw'n gweithio, cymharwch hi â'ch sgript.
- Gofynnwch i ni: [Cymorth](https://coveide.app/support/).

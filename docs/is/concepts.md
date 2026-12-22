# Hugtök

Þessi síða útskýrir hvernig Cove SDK virkar: hvernig kall ferðast, hvað getur farið úrskeiðis, hvaða heimildir þarf, hvað virkar í bakgrunni og hvar skrár enda. Lestu hana einu sinni; leiðbeiningarnar og uppflettiritið byggja á henni.

## Hvernig kall virkar

Sérhver aðferð á sér eitt fullt nafn, eins og `pim.calendar.getEvents`. Cove heldur utan um eina töflu yfir þessar aðferðir. Python, Node og skjáhermirinn nálgast öll sömu töfluna, þannig að sama aðferðin hagar sér eins alls staðar.

- **Python** (Cove Python: `python3` í skjáhermi Cove, Run-hnappurinn, minnisbækur, aðgerðir í Flýtileiðum): `import cove`. Kall bíður þar til því er lokið og skilar niðurstöðunni. Nöfn nota undirstrik (`cove.pim.calendar.get_events`) og sérhver breyta er nefnd (`start_date="2026-12-15"`). Á meðan kall bíður halda aðrir þræðir í Python áfram að keyra.
- **Node** (Cove Node: `node` í skjáhermi Cove og Run-hnappurinn): `import { pim } from 'cove'` eða `const { pim } = require('cove')`. Kall skilar Promise. Nöfn nota camelCase og breyturnar eru einn hlutur (`{ startDate: '2026-12-15' }`).
- **Skjáhermirinn**: `cove call <method> '<json>'` prentar niðurstöðuna sem JSON, tilbúna fyrir `jq`; þegar niðurstaðan er null (hætt við, ekkert fannst) prentar hann ekkert, þannig að `[ -z "$answer" ]` segir þér það. Þetta virkar úr hvaða forritunarmáli og hvaða Linux-forriti sem er. Hann hættir með 0 þegar kallið tókst, 1 þegar það mistókst, 2 þegar aðferðarheitið eða breyturnar eru rangar, og 130 eftir Ctrl+C. Tvær stuttar skipanir: `cove notify "Title" "Text"` og `cove methods`.

Breyturnar og niðurstöðurnar eru JSON, einföld leið til að skrifa gögn sem texta: texti, tölur, true og false, listar og hlutir. Dagsetningar eru ISO 8601-texti, eins og `2026-12-15` eða `2026-12-15T09:30` (staðartími án tímabeltis).

Mest notuðu aðferðirnar eiga sér stutt nöfn í Python og Node: `cove.notify`, `cove.speak`, `cove.copy` og `cove.paste`.

Einingin `cove` fylgir með Cove og passar alltaf við appið. Ekki nota `pip install` eða `npm install` fyrir pakka sem heitir `cove`; eining Cove sjálfs finnst hvort eð er fyrst. Ef Cove hjá þér er nýrra en aðferð sem þú þarft í einingunni skaltu kalla í hana með nafni: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` í Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` í Node.

Einingin virkar aðeins innan Cove á iPhone og iPad (`python3`, `python3-linux` og Cove `node`). Á tölvu, eða í Linux `node-linux`, gefur hún villuna `needs-app`. Önnur Linux-forrit geta notað `cove call`.

<a id="errors"></a>

## Villur

Kall sem tekst ekki gefur `cove.CoveError` í Python og `CoveError` í Node. Í skjáherminum prentar `cove call` `cove: <code>: <message>`. Villan hefur `code`, skilaboð og `retryable`, sem segir til um hvort það gæti virkað að reyna aftur síðar.

| Kóði | Hvað gerðist | Má reyna aftur |
| --- | --- | --- |
| `permission-denied` | Notandinn leyfði það ekki (kerfisheimild eða aðgangur að skjáhermi). | nei |
| `needs-foreground` | Það þarf að Cove sé opið á skjánum, og Cove er það ekki (hnappur á græju, keyrsla í Flýtileiðum í bakgrunni). | já |
| `capability-unavailable` | Þetta tæki eða kerfi getur þetta ekki: engin myndavél, eldra iOS, slökkt á Apple Intelligence, ekkert net. | nei |
| `invalid-input` | Breyta vantar, er af rangri gerð eða með gildi sem hún getur ekki tekið. | nei |
| `busy` | Eitthvað annað er að nota þetta akkúrat núna. | já |
| `timeout` | Þetta tók lengri tíma en aðferðin leyfir. Cove stöðvaði það. | já |
| `cancelled` | Forritið stöðvaði það: Ctrl+C, eða forritið hætti fyrst. | nei |
| `unknown-method` | Engin slík aðferð í þessu Cove. Uppfærðu Cove eða athugaðu nafnið. | nei |
| `native-error` | iOS tilkynnti um villu. Skilaboðin segja hvað það var. | nei |
| `needs-app` | Einingin keyrir utan Cove. | nei |

Hvað á að gera við hverja villu á mannamáli: [Þegar eitthvað fer úrskeiðis](troubleshooting.md).

Notandi sem hættir við er ekki villa. Þegar einhver pikkar á Hætta við í glugga, lokar veljara eða deiliblaði skilar kallið `None` í Python og `null` í Node. Athugaðu það alltaf.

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

## Að hætta við með Ctrl+C

Ýttu á Ctrl+C í skjáherminum á meðan kall bíður og þá er hætt við kallið líka: opinn gluggi lokast, tal stöðvast, vefsíða hættir að hlaðast. Í Python færðu venjulega `KeyboardInterrupt`. `cove call` hættir með 130. Þegar Node-forrit endar er hætt við ókláruð köll þess.

Sérhver aðferð hefur líka tímamörk. Þegar þau renna út hættir Cove við kallið og það mistekst með `timeout`. Gluggar og veljarar bíða í allt að tíu mínútur; flest önnur köll í 30 sekúndur. Uppflettiritið telur upp tímamörk hverrar aðferðar.

## Heimildir

Aðferðir sem lesa persónuleg gögn eða nota vélbúnað þurfa kerfisheimild í fyrsta skipti: Dagatöl, Áminningar, Tengiliðir, Staðsetning, Myndir, Myndavél, Hljóðnemi, Talgreining, Tilkynningar, Hreyfing og líkamsrækt, Bluetooth, Heilsa og Vekjaraklukkur. Uppflettiritið segir hvaða heimild hver aðferð þarf.

- Fyrsta kallið birtir kerfisbeiðnina. Gerðu það fyrsta kall með Cove opið á skjánum, til dæmis með því að keyra skriftuna einu sinni úr ritlinum.
- Ef notandinn segir nei mistakast köll með `permission-denied`. Notandinn breytir því í Stillingar › Forrit › Cove.
- Sum svæði eru með aðferð sem biður aðeins um heimild, eins og `pim.calendar.requestAccess`. Þú þarft hana ekki: sérhvert kall biður um heimild þegar þörf krefur.

Skriftur í Cove eru þínar, þannig að Cove spyr ekki aftur fyrir hverja skriftu. iOS ákveður einu sinni fyrir allt Cove.

### Einskiptissamþykki skjáhermisins

Hvaða Linux-forrit sem er getur keyrt í skjáhermi Cove, þar á meðal pakkar sem þú settir upp. Því spyr Cove þig í fyrsta skipti sem skjáhermisforrit (`cove call` eða forrit sem keyrir það) les eina tegund persónulegra gagna, eins og dagatalið þitt eða staðsetninguna: „Allow terminal programs to use calendar?“. Svarið þitt er geymt fyrir þá tegund gagna.

- Forrit í Cove Python og Cove Node (`python3`, `node`, Run-hnappurinn) þurfa þetta ekki; aðeins önnur skjáhermisforrit þurfa þetta.
- Skoðaðu svörin þín með `cove call app.terminalAccess.list`. Gleymdu þeim með `cove call app.terminalAccess.reset`, svo þú verðir spurður aftur.
- Ef þú sagðir nei mistekst kallið með `permission-denied`. Spurningin þarf að Cove sé á skjánum; án þess mistekst kallið með `needs-foreground`.

<a id="foreground-and-background"></a>

## Forgrunnur og bakgrunnur

Sumar aðferðir sýna eitthvað á skjánum: glugga, lista, veljara, deiliblaðið, myndavélina, forskoðun skráa. Sumar þurfa Cove á skjánum af öðrum ástæðum, eins og núverandi staðsetningu. Þær virka aðeins á meðan Cove er opið á skjánum.

Skriftur geta líka keyrt án glugga: frá aðgerð í Flýtileiðum sem opnar ekki Cove, frá hnappi á græju á heimaskjánum, frá endurnýjunarskriftu græju. Þar mistakast þessar aðferðir með `needs-foreground`. Allt annað virkar: tilkynningar, dagatalið (þegar búið er að leyfa), skrif á klippiborð, Lykilkippa, skrár, vefsíður utan sjónsviðs, græjur.

Athugaðu áður en þú kallar. `app.capabilities.get` skilar, fyrir sérhverja aðferð, hvort hægt sé að nota hana hér og nú og hvers vegna ekki:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Ástæðan er `device` (þetta tæki hefur þetta ekki), `os` (þetta þarf nýrra iOS), `needs-foreground` (Cove er ekki á skjánum) eða `entry` (þessi keyrsluleið getur ekki notað þetta). Úr skjáherminum sýnir `cove methods` sama listann.

<a id="files-and-paths"></a>

## Skrár og slóðir

Skrár sem SDK býr til fyrir þig fara í `~/Cove SDK/<kind>`: möppuna Cove SDK í heimamöppu skjáhermisins (`~`), sem Linux er alltaf með, sama hvaða möppu ritillinn er með opna. Hún er inni í appinu, þannig að Skrár-appið sýnir hana ekki: til að geyma skrá skaltu færa hana í möppu Cove eða verkefni, eða leyfa notandanum að vista hana með `data.fileExport.save`. Til dæmis:

- `Photos`: myndir sem þú valdir, eða þær nýjustu úr myndasafninu þínu.
- `Camera`: myndir og myndbönd sem þú tókst.
- `Scans`: skannaðar skjalasíður.
- `Imports`: skrár sem þú valdir með skráarveljara kerfisins.
- `Clipboard`: myndir af klippiborðinu.
- `Recordings`: hljóð sem þú tókst upp.

Skjámyndir af vefsíðum (`web.screenshot`) fá möppu þar líka. Aðferðir skila fullri slóð hverrar skráar. Sama slóðin virkar í Cove Python, Cove Node og skjáherminum, sama hvaða möppu þú ert með opna. Færðu þessar skrár eða eyddu þeim þegar þú þarft ekki á þeim að halda lengur.

Þegar þú gefur aðferð skráarslóð:

- Fullar slóðir eru öruggastar: `os.path.abspath("notes.txt")` í Python, `path.resolve('notes.txt')` í Node.
- Breyturnar sem eru af gerðinni `path` í uppflettiritinu taka afstæða slóð sem afstæða miðað við núverandi möppu forritsins (núverandi möppu skjáhermisins fyrir `cove call`).
- Aðrar skráarbreytur lesa afstæða slóð sem afstæða miðað við möppu Cove (Documents), eins og `Scripts/water.py`. Skriftur sem nefndar eru af hnappi á græju, tilkynningu eða `cove://run` tengli virka á sama hátt.
- Úr skjáherminum verður skráin að vera í möppu sem Cove opnaði (eins og eigin möppu Cove eða verkefni sem þú opnaðir), ekki bara inni í Linux (eins og `/tmp`). Heimamappan `~` virkar líka, en þar eru skrárnar hér að ofan.

## Hvaðan keyrsla kom

Skriftur þínar geta ræst utan ritilsins: frá tengli, hnappi á græju á heimaskjánum, tilkynningu sem pikkað var á eða Flýtileiðum. Skriftan kemst að því hvernig hún ræstist í `cove.context` (Python) eða `context` (Node). Það er lesið úr umhverfisbreytunni `COVE_CONTEXT`, þannig að forrit í öðrum málum geta lesið það líka. Þegar þú keyrir skriftu handvirkt er það tómt.

| `source` | Ræst af | Aðrir reitir |
| --- | --- | --- |
| `link` | `cove://run?script=...` tengli | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run?script=...` tengli úr öðru appi | `url`, `input` |
| `notification` | að pikka á tilkynningu sem send var með `run` | `notification`: `{ id, action }` |
| `widget` | hnappi á græju, eða endurnýjunarskriftu hennar | `widget`, `action` (`button` eða `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Tenglar:

- `cove://run?script=Scripts/report.py&arg=today` keyrir skriftuna í nýjum skjáhermi, svo þú sjáir úttak hennar. Endurtaktu `arg` fyrir fleiri viðföng; þau berast sem `sys.argv[1:]` eða `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` keyrir hana án glugga og opnar `x-success` með `result=<output>` (`x-error` með `errorMessage=` þegar hún mistekst). Öpp sem tala x-callback-url geta notað þetta.
- Í fyrsta skipti sem tengill nefnir skriftu spyr Cove hvort keyra eigi hana. „Always Allow“ man þá skriftu.

Úr Flýtileiðum ræsa aðgerðir Cove, Run Shell Command, Run Python Code og Run Python Script, skriftuna þína án þess að opna Cove. Skriftan les inntak flýtileiðarinnar með `shortcuts.getInput` og stillir niðurstöðu aðgerðarinnar með `shortcuts.setOutput`. Sjá [leiðbeiningar um Flýtileiðir](guides/shortcuts.md).

## Að athuga hvað virkar

- `cove methods` í skjáherminum telur upp sérhverja aðferð og hvort hægt sé að nota hana núna.
- `app.capabilities.get` gefur það sama í skriftu, ásamt útgáfu SDK og útgáfu kerfisins.
- Sérhver færsla í uppflettiritinu segir hvar aðferðin virkar, hvaða heimild hún þarf, tímamörk hennar og hvaða útgáfa af Cove bætti henni við.

Fyrir fólk sem vinnur við Cove sjálft: SDK er með sjálfspróf í `sdk/tests` í frumkóða Cove. Það keyrir hverja aðferð sem það getur í Python, Node og skjáherminum, í hermi, og telur upp þær athuganir sem aðeins manneskja getur gert.

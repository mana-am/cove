# Coincheapa

Mínítear ar an leathanach seo conas a oibríonn SDK Cove: conas a théann glao tríd, cad is féidir a dhul amú, cé na ceadanna a theastaíonn uaidh, cad a oibríonn sa chúlra, agus cá dtéann comhaid. Léigh é uair amháin; tógann na treoracha agus an tagairt air.

## Conas a oibríonn glao

Tá ainm iomlán amháin ar gach modh, mar shampla `pim.calendar.getEvents`. Coinníonn Cove tábla amháin de na modhanna seo. Sroicheann Python, Node agus an teirminéal an tábla céanna, mar sin feidhmíonn an modh céanna ar an mbealach céanna i ngach áit.

- **Python** (Cove Python: `python3` i dteirminéal Cove, an cnaipe Rith, leabhair nótaí, gníomhartha Aicearraí): `import cove`. Fanann glao go dtí go mbíonn sé críochnaithe agus tugann sé an toradh ar ais. Úsáideann ainmneacha fostríoc (`cove.pim.calendar.get_events`) agus tá ainm ar gach paraiméadar (`start_date="2026-12-15"`). Cé go bhfuil glao ag fanacht, leanann snáitheanna eile Python ag rith.
- **Node** (Cove Node: `node` i dteirminéal Cove agus an cnaipe Rith): `import { pim } from 'cove'` nó `const { pim } = require('cove')`. Tugann glao Promise ar ais. Úsáideann ainmneacha camelCase agus is réad amháin iad na paraiméadair (`{ startDate: '2026-12-15' }`).
- **An teirminéal**: priontálann `cove call <method> '<json>'` an toradh mar JSON, réidh le haghaidh `jq`; nuair is null an toradh (Cealú, gan aon rud aimsithe) ní phriontálann sé aon rud, mar sin insíonn `[ -z "$answer" ]` duit. Oibríonn sé ó aon teanga agus ó aon chlár Linux. Scoireann sé le 0 nuair a d'oibrigh an glao, 1 nuair a theip air, 2 nuair atá ainm an mhodha nó na paraiméadair mícheart, agus 130 tar éis Ctrl+C. Dhá ordú ghearra: `cove notify "Title" "Text"` agus `cove methods`.

Is JSON iad na paraiméadair agus na torthaí, bealach simplí chun sonraí a scríobh mar théacs: téacs, uimhreacha, fíor agus bréagach, liostaí agus réada. Is téacs ISO 8601 iad dátaí, mar shampla `2026-12-15` nó `2026-12-15T09:30` (am áitiúil gan chrios).

Tá ainmneacha gearra ag na modhanna is mó a úsáidtear i Python agus i Node: `cove.notify`, `cove.speak`, `cove.copy` agus `cove.paste`.

Tagann an modúl `cove` le Cove agus meaitseálann sé an aip i gcónaí. Ná déan `pip install` ná `npm install` ar phacáiste dar teideal `cove`; aimsítear ceann Cove féin ar dtús ar aon nós. Má tá do Cove níos nuaí ná modh atá uait sa mhodúl, glaoigh air de réir ainm: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` i Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` i Node.

Ní oibríonn an modúl ach laistigh de Cove ar iPhone agus iPad (`python3`, `python3-linux` agus Cove `node`). Ar ríomhaire, nó sa Linux `node-linux`, ardaíonn sé an earráid `needs-app`. Is féidir le cláir Linux eile `cove call` a úsáid.

<a id="errors"></a>

## Earráidí

Ardaíonn glao nach n-oibríonn `cove.CoveError` i Python agus `CoveError` i Node. Sa teirminéal, priontálann `cove call` `cove: <code>: <message>`. Tá `code`, teachtaireacht, agus `retryable` ag an earráid, a deir an bhféadfadh sé oibriú má dhéantar iarracht arís níos déanaí.

| Cód | Cad a tharla | In-atriailte |
| --- | --- | --- |
| `permission-denied` | Níor cheadaigh an t-úsáideoir é (cead córais, nó rochtain teirminéil). | níl |
| `needs-foreground` | Teastaíonn Cove oscailte ar an scáileán uaidh, agus níl Cove (cnaipe giúirléide, rith Aicearraí sa chúlra). | tá |
| `capability-unavailable` | Ní féidir leis an ngléas nó leis an gcóras seo é a dhéanamh: gan cheamara, iOS níos sine, Apple Intelligence múchta, gan líonra. | níl |
| `invalid-input` | Tá paraiméadar ar iarraidh, tá an cineál mícheart aige, nó luach nach féidir leis a ghlacadh. | níl |
| `busy` | Tá rud éigin eile á úsáid faoi láthair. | tá |
| `timeout` | Thóg sé níos faide ná mar a cheadaíonn an modh. Stop Cove é. | tá |
| `cancelled` | Stop an clár é: Ctrl+C, nó chríochnaigh an clár ar dtús. | níl |
| `unknown-method` | Níl a leithéid de mhodh sa Cove seo. Nuashonraigh Cove, nó seiceáil an t-ainm. | níl |
| `native-error` | Thuairiscigh iOS earráid. Deir an teachtaireacht cad a bhí ann. | níl |
| `needs-app` | Ritheann an modúl lasmuigh de Cove. | níl |

Cad atá le déanamh faoi gach ceann, i bhfocail shimplí: [Nuair a théann rud éigin amú](troubleshooting.md).

Ní earráid é úsáideoir a chealaíonn. Nuair a thapálann duine Cealaigh i ndialóg, nuair a dhúnann sé roghnóir nó bileog chomhroinnte, tugann an glao `None` ar ais i Python agus `null` i Node. Seiceáil dó i gcónaí.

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

## Cealú le Ctrl+C

Brúigh Ctrl+C sa teirminéal fad a bhíonn glao ag fanacht, agus cealaítear an glao freisin: dúnann dialóg oscailte, stopann caint, stopann leathanach gréasáin ag lódáil. I Python faigheann tú an gnáth-`KeyboardInterrupt`. Scoireann `cove call` le 130. Nuair a chríochnaíonn clár Node, cealaítear a ghlaonna neamhchríochnaithe.

Tá teorainn ama ag gach modh freisin. Nuair a ritheann sé amach, cealaíonn Cove an glao agus teipeann air le `timeout`. Fanann dialóga agus roghnóirí suas le deich nóiméad; an chuid is mó de na glaonna eile 30 soicind. Liostaíonn an tagairt teorainn gach modha.

## Ceadanna

Teastaíonn cead an chórais den chéad uair ó mhodhanna a léann sonraí pearsanta nó a úsáideann crua-earraí: Féilirí, Meabhrúcháin, Teagmhálaithe, Suíomh, Grianghraif, Ceamara, Micreafón, Aithint Urlabhra, Fógraí, Gluaiseacht & Aclaíocht, Bluetooth, Sláinte agus Aláraim. Deir an tagairt cén cead a theastaíonn ó gach modh.

- Taispeánann an chéad ghlao leid an chórais. Déan an chéad ghlao sin le Cove oscailte ar an scáileán, mar shampla tríd an script a rith uair amháin ón eagarthóir.
- Má deir an t-úsáideoir níl, teipeann ar ghlaonna le `permission-denied`. Athraíonn an t-úsáideoir é i Socruithe › Aipeanna › Cove.
- Tá modh ag roinnt réimsí nach ndéanann ach fiafraí, mar shampla `pim.calendar.requestAccess`. Níl sé uait: fiafraíonn aon ghlao nuair is gá.

Is leatsa na scripteanna i Cove, mar sin ní fhiafraíonn Cove arís do gach script. Socraíonn iOS uair amháin do Cove ar fad.

### Cead aonuaire an teirminéil

Is féidir le haon chlár Linux rith i dteirminéal Cove, lena n-áirítear pacáistí a shuiteáil tú. Mar sin an chéad uair a léann clár teirminéil (`cove call` nó clár a ritheann é) cineál amháin sonraí pearsanta, mar shampla d'fhéilire nó do shuíomh, fiafraíonn Cove díot: "An gceadaítear do chláir teirminéil an féilire a úsáid?". Coinnítear do fhreagra don chineál sin sonraí.

- Ní theastaíonn sé seo ó chláir i Cove Python agus i Cove Node (`python3`, `node`, an cnaipe Rith); ní theastaíonn sé ach ó chláir teirminéil eile.
- Féach ar do chuid freagraí le `cove call app.terminalAccess.list`. Déan dearmad orthu le `cove call app.terminalAccess.reset`, ionas go bhfiafrófar díot arís.
- Má dúirt tú níl, teipeann ar an nglao le `permission-denied`. Teastaíonn Cove ar an scáileán don cheist; dá éagmais teipeann ar an nglao le `needs-foreground`.

<a id="foreground-and-background"></a>

## Tulra agus cúlra

Taispeánann roinnt modhanna rud éigin ar an scáileán: dialóga, liostaí, roghnóirí, an bhileog chomhroinnte, an ceamara, réamhamhairc comhaid. Teastaíonn Cove ar an scáileán ó chuid eile ar chúiseanna eile, mar shampla an suíomh reatha. Ní oibríonn siad ach fad a bhíonn Cove oscailte ar an scáileán.

Is féidir le scripteanna rith gan fhuinneog freisin: ó ghníomh Aicearraí nach n-osclaíonn Cove, ó chnaipe ar ghiúirléid scáileáin baile, ó script athnuachana giúirléide. Ansin, teipeann ar na modhanna sin le `needs-foreground`. Oibríonn gach rud eile: fógraí, an féilire (nuair a cheadaítear é), scríobh chuig an ngearrthaisce, an Fáinne Eochracha, comhaid, leathanaigh ghréasáin as radharc, giúirléidí.

Seiceáil sula nglaonn tú. Tugann `app.capabilities.get` ar ais, do gach modh, an féidir é a úsáid anseo agus anois agus cén fáth nach féidir:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Is é an chúis ná `device` (níl sé ag an ngléas seo), `os` (teastaíonn iOS níos nuaí uaidh), `needs-foreground` (níl Cove ar an scáileán) nó `entry` (ní féidir leis an mbealach rith seo é a úsáid). Ón teirminéal, taispeánann `cove methods` an liosta céanna.

<a id="files-and-paths"></a>

## Comhaid agus cosáin

Téann comhaid a dhéanann an SDK duit chuig `~/Cove SDK/<kind>`: fillteán Cove SDK i bhfillteán baile an teirminéil (`~`), a bhíonn ag Linux i gcónaí, cibé fillteán atá oscailte ag an eagarthóir. Tá sé laistigh den aip, mar sin ní thaispeánann an aip Comhaid é: chun comhad a choinneáil, bog chuig fillteán Cove nó chuig tionscadal é, nó lig don úsáideoir é a shábháil le `data.fileExport.save`. Mar shampla:

- `Photos`: grianghraif a roghnaigh tú, nó na cinn is nuaí ó do leabharlann.
- `Camera`: grianghraif agus físeáin a thóg tú.
- `Scans`: leathanaigh doiciméid scanta.
- `Imports`: comhaid a roghnaigh tú le roghnóir comhad an chórais.
- `Clipboard`: íomhánna ón ngearrthaisce.
- `Recordings`: fuaim a thaifead tú.

Faigheann seatanna scáileáin de leathanaigh ghréasáin (`web.screenshot`) fillteán ansin freisin. Tugann modhanna cosán iomlán gach comhaid ar ais. Oibríonn an cosán céanna i Cove Python, i Cove Node agus sa teirminéal, cibé fillteán atá oscailte agat. Bog nó scrios na comhaid seo nuair nach bhfuil siad uait a thuilleadh.

Nuair a thugann tú cosán comhaid do mhodh:

- Is iad cosáin iomlána is sábháilte: `os.path.abspath("notes.txt")` i Python, `path.resolve('notes.txt')` i Node.
- Glacann paraiméadair arb é `path` a gcineál sa tagairt le cosán coibhneasta mar chosán coibhneasta le fillteán reatha an chláir (fillteán reatha an teirminéil do `cove call`).
- Léann paraiméadair chomhaid eile cosán coibhneasta mar chosán coibhneasta le fillteán Cove (Documents), mar shampla `Scripts/water.py`. Oibríonn scripteanna a ainmnítear le cnaipe giúirléide, fógra nó nasc `cove://run` ar an mbealach céanna.
- Ón teirminéal, ní mór don chomhad a bheith i bhfillteán a d'oscail Cove (mar shampla fillteán Cove féin nó tionscadal a d'oscail tú), ní hamháin laistigh de Linux (mar shampla `/tmp`). Oibríonn an fillteán baile `~` freisin, áit a bhfuil na comhaid thuas.

## Cén áit ar tháinig rith as

Is féidir le do chuid scripteanna tosú lasmuigh den eagarthóir: nasc, cnaipe giúirléide scáileáin baile, fógra ar tapáladh é, nó Aicearraí. Faigheann an script amach conas a thosaigh sé i `cove.context` (Python) nó i `context` (Node). Léitear é ón athróg timpeallachta `COVE_CONTEXT`, ionas gur féidir le cláir i dteangacha eile é a léamh freisin. Nuair a ritheann tú script de láimh, bíonn sé folamh.

| `source` | Tosaithe ag | Réimsí eile |
| --- | --- | --- |
| `link` | nasc `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | nasc `cove://x-callback-url/run?script=...` ó aip eile | `url`, `input` |
| `notification` | tapáil ar fhógra a seoladh le `run` | `notification`: `{ id, action }` |
| `widget` | cnaipe giúirléide, nó a script athnuachana | `widget`, `action` (`button` nó `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Naisc:

- Ritheann `cove://run?script=Scripts/report.py&arg=today` an script i dteirminéal nua, ionas go bhfeiceann tú a haschur. Déan `arg` arís le haghaidh tuilleadh argóintí; tagann siad mar `sys.argv[1:]` nó `process.argv.slice(2)`.
- Ritheann `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` é gan fhuinneog agus osclaíonn sé `x-success` le `result=<output>` (`x-error` le `errorMessage=` nuair a theipeann air). Is féidir le haipeanna a labhraíonn x-callback-url é a úsáid.
- An chéad uair a ainmníonn nasc script, fiafraíonn Cove an rithfear í. Cuimhníonn "Ceadaigh i gcónaí" an script sin.

Ó Aicearraí, tosaíonn gníomhartha Cove Run Shell Command, Run Python Code agus Run Python Script do script gan Cove a oscailt. Léann an script ionchur an aicearra le `shortcuts.getInput` agus socraíonn sí toradh an ghnímh le `shortcuts.setOutput`. Féach ar an [treoir Aicearraí](guides/shortcuts.md).

## Seiceáil cad a oibríonn

- Liostaíonn `cove methods` sa teirminéal gach modh agus an féidir é a úsáid anois.
- Tugann `app.capabilities.get` an rud céanna i script, le leagan an SDK agus leagan an chórais.
- Deir iontráil tagartha gach modha cá n-oibríonn sé, cén cead a theastaíonn uaidh, a theorainn ama, agus an leagan Cove a chuir leis é.

Do dhaoine atá ag obair ar Cove féin: tá féintástáil ag an SDK in `sdk/tests` de chód foinse Cove. Ritheann sé gach modh is féidir leis i Python, Node agus sa teirminéal, in insamhlóir, agus liostaíonn sé na seiceálacha nach féidir ach le duine a dhéanamh.

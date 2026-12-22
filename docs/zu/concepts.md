# Imiqondo

Leli khasi lichaza ukuthi i-Cove SDK isebenza kanjani: ukufona kuhamba kanjani, yini engahamba kabi, yiziphi izimvume ezidingekayo, yini esebenza ngemuva, nokuthi amafayela aya kuphi. Lifunde kanye; iziqondiso nereferensi zakhela phezu kwalo.

## Ukuthi ukufona kusebenza kanjani

Indlela ngayinye inegama elilodwa eliphelele, njengokuthi `pim.calendar.getEvents`. I-Cove igcina ithebula elilodwa lalezi zindlela. I-Python, i-Node netheminali zonke zifinyelela kuleli thebula elifanayo, ngakho-ke indlela efanayo isebenza ngendlela efanayo yonke indawo.

- **I-Python** (Cove Python: `python3` kutheminali ye-Cove, inkinobho ye-Run, ama-notebook, izenzo ze-Shortcuts): `import cove`. Ukufona kulinda kuze kuphele bese kubuyisela umphumela. Amagama asebenzisa ama-underscore (`cove.pim.calendar.get_events`) futhi ipharamitha ngayinye inegama (`start_date="2026-12-15"`). Ngenkathi ukufona kulindile, ezinye izintambo ze-Python ziyaqhubeka nokusebenza.
- **I-Node** (Cove Node: `node` kutheminali ye-Cove nenkinobho ye-Run): `import { pim } from 'cove'` noma `const { pim } = require('cove')`. Ukufona kubuyisela i-Promise. Amagama asebenzisa i-camelCase futhi amapharamitha ayinto eyodwa (`{ startDate: '2026-12-15' }`).
- **Itheminali**: `cove call <method> '<json>'` iphrinta umphumela njenge-JSON, ilungele i-`jq`; uma umphumela ungenalutho (ukukhansela, akukho okutholakele) ayiphrinti lutho, ngakho-ke `[ -z "$answer" ]` iyakutshela. Isebenza kunoma yiluphi ulimi nanoma yiluphi uhlelo lwe-Linux. Iphuma ngo-0 uma ukufona kuphumelele, u-1 uma kuhlulekile, u-2 uma igama lendlela noma amapharamitha engalungile, no-130 ngemva kwe-Ctrl+C. Imiyalo emibili emifushane: `cove notify "Title" "Text"` kanye ne-`cove methods`.

Amapharamitha nemiphumela kuyi-JSON, indlela elula yokubhala idatha njengombhalo: umbhalo, izinombolo, iqiniso namanga, uhlu nezinto. Izinsuku zingumbhalo we-ISO 8601, njengokuthi `2026-12-15` noma `2026-12-15T09:30` (isikhathi sendawo ngaphandle kwesizinda).

Izindlela ezisetshenziswa kakhulu zinamagama amafushane ku-Python naku-Node: `cove.notify`, `cove.speak`, `cove.copy` kanye ne-`cove.paste`.

Imojuli ye-`cove` iza ne-Cove futhi ihlala ifana nohlelo lokusebenza. Ungafaki nge-`pip install` noma `npm install` iphakheji ebizwa nge-`cove`; eyakhe i-Cove itholakala kuqala noma kunjalo. Uma i-Cove yakho iyintsha kunendlela oyidingayo kumojuli, yibize ngegama: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` ku-Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` ku-Node.

Imojuli isebenza kuphela ngaphakathi kwe-Cove ku-iPhone naku-iPad (`python3`, `python3-linux` ne-Cove `node`). Kukhompyutha, noma ku-`node-linux` ye-Linux, iphakamisa iphutha elithi `needs-app`. Ezinye izinhlelo ze-Linux zingasebenzisa i-`cove call`.

<a id="errors"></a>

## Amaphutha

Ukufona okungasebenzi kuphakamisa i-`cove.CoveError` ku-Python ne-`CoveError` ku-Node. Kutheminali, i-`cove call` iphrinta `cove: <code>: <message>`. Iphutha line-`code`, umlayezo, ne-`retryable`, esho ukuthi ukuzama futhi kamuva kungasebenza yini.

| Ikhodi | Okwenzekile | Kungazanywa futhi |
| --- | --- | --- |
| `permission-denied` | Umsebenzisi akakuvumelanga (imvume yesistimu, noma ukufinyelela kutheminali). | cha |
| `needs-foreground` | Idinga i-Cove ivuleke esikrinini, kanti i-Cove ayivulekile (inkinobho ye-widget, i-Shortcuts esebenza ngemuva). | yebo |
| `capability-unavailable` | Le divayisi noma isistimu ayikwazi ukukwenza: ayikho ikhamera, i-iOS endala, i-Apple Intelligence ivaliwe, ayikho inethiwekhi. | cha |
| `invalid-input` | Ipharamitha iyashoda, inohlobo olungalungile, noma inani elingeke ilithathe. | cha |
| `busy` | Okunye kuyisebenzisa njengamanje. | yebo |
| `timeout` | Kuthathe isikhathi eside kunaleso indlela esivumelayo. I-Cove ikumisile. | yebo |
| `cancelled` | Uhlelo lukumisile: i-Ctrl+C, noma uhlelo luphele kuqala. | cha |
| `unknown-method` | Ayikho leyo ndlela kule Cove. Buyekeza i-Cove, noma hlola igama. | cha |
| `native-error` | I-iOS ibike iphutha. Umlayezo usho ukuthi bekuyini. | cha |
| `needs-app` | Imojuli isebenza ngaphandle kwe-Cove. | cha |

Ongakwenza ngalinye lawo, ngamazwi alula: [Uma okuthile kuhamba kabi](troubleshooting.md).

Umsebenzisi okhanselayo akulona iphutha. Uma umuntu ethepha u-Cancel ebhokisini lengxoxo, evala isikhethi noma ishidi lokwabelana, ukufona kubuyisela u-`None` ku-Python no-`null` ku-Node. Hlola njalo lokho.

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

## Ukukhansela nge-Ctrl+C

Cindezela u-Ctrl+C kutheminali ngenkathi ukufona kulindile, futhi ukufona kuyakhanselwa nakho: ibhokisi lengxoxo elivuliwe liyavala, ukukhuluma kuyama, ikhasi lewebhu liyama ukulayisha. Ku-Python uthola i-`KeyboardInterrupt` evamile. I-`cove call` iphuma ngo-130. Uma uhlelo lwe-Node luphela, ukufona kwalo okungakaqedwa kuyakhanselwa.

Indlela ngayinye inomkhawulo wesikhathi futhi. Uma uphela, i-Cove ikhansela ukufona bese kuhluleka nge-`timeout`. Amabhokisi engxoxo nezikhethi zilinda kuze kube yimizuzu eyishumi; okunye ukufona okuningi amasekhondi angu-30. Ireferensi ibala umkhawulo wendlela ngayinye.

## Izimvume

Izindlela ezifunda idatha yomuntu siqu noma ezisebenzisa i-hardware zidinga imvume yesistimu okokuqala ngqa: Amakhalenda, Izikhumbuzo, Oxhumana nabo, Indawo, Izithombe, Ikhamera, Imakrofoni, Ukuqaphela Inkulumo, Izaziso, Ukunyakaza Nokufaneleka, i-Bluetooth, Impilo nama-Alamu. Ireferensi isho ukuthi iyiphi imvume edingwa yindlela ngayinye.

- Ukufona kokuqala kubonisa umyalo wesistimu. Yenza lokho kufona kokuqala i-Cove ivulekile esikrinini, isibonelo ngokusebenzisa iskripthi kanye kusuka kumhleli.
- Uma umsebenzisi ethi cha, ukufona kuhluleka nge-`permission-denied`. Umsebenzisi uyakushintsha ku-Settings › Apps › Cove.
- Ezinye izindawo zinendlela ebuza kuphela, njengokuthi `pim.calendar.requestAccess`. Awuyidingi: noma yikuphi ukufona kuyabuza uma kudingeka.

Izikripthi ku-Cove zingezakho, ngakho-ke i-Cove ayibuzi futhi ngesikripthi ngasinye. I-iOS inquma kanye kuyo yonke i-Cove.

### Ukuvunywa kwetheminali okukanye

Noma yiluphi uhlelo lwe-Linux lungasebenza kutheminali ye-Cove, kuhlanganise namaphakheji owafakile. Ngakho-ke okokuqala ngqa lapho uhlelo lwetheminali (`cove call` noma uhlelo olulusebenzisayo) lufunda uhlobo olulodwa lwedatha yomuntu siqu, njengekhalenda lakho noma indawo yakho, i-Cove iyakubuza: "Allow terminal programs to use calendar?". Impendulo yakho igcinwa kulolo hlobo lwedatha.

- Izinhlelo ku-Cove Python naku-Cove Node (`python3`, `node`, inkinobho ye-Run) azikudingi lokhu; ezinye izinhlelo zetheminali kuphela ezikudingayo.
- Bona izimpendulo zakho nge-`cove call app.terminalAccess.list`. Zikhohlwe nge-`cove call app.terminalAccess.reset`, ukuze ubuzwe futhi.
- Uma uthe cha, ukufona kuhluleka nge-`permission-denied`. Umbuzo udinga i-Cove esikrinini; ngaphandle kwayo ukufona kuhluleka nge-`needs-foreground`.

<a id="foreground-and-background"></a>

## Ngaphambili nangemuva

Ezinye izindlela zibonisa okuthile esikrinini: amabhokisi engxoxo, uhlu, izikhethi, ishidi lokwabelana, ikhamera, ukubuka kuqala kwefayela. Ezinye zidinga i-Cove esikrinini ngenxa yezinye izizathu, njengendawo yamanje. Zisebenza kuphela ngenkathi i-Cove ivulekile esikrinini.

Izikripthi zingasebenza futhi ngaphandle kwewindi: kusuka esenzweni se-Shortcuts esingavuli i-Cove, kusuka enkinobhweni ku-widget yesikrini sasekhaya, kusuka kuskripthi sokuvuselela se-widget. Lapho, lezo zindlela zihluleka nge-`needs-foreground`. Konke okunye kuyasebenza: izaziso, ikhalenda (uma selivunyelwe), ukubhala kwebhodi lokunameka, i-Keychain, amafayela, amakhasi ewebhu angabonakali, ama-widget.

Hlola ngaphambi kokuba ufone. I-`app.capabilities.get` ibuyisela, kuyo yonke indlela, ukuthi ingasetshenziswa yini lapha namanje nokuthi kungani cha:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Isizathu yi-`device` (le divayisi ayinakho), i-`os` (idinga i-iOS entsha), i-`needs-foreground` (i-Cove ayikho esikrinini) noma i-`entry` (le ndlela yokusebenzisa ayikwazi ukuyisebenzisa). Kusuka kutheminali, i-`cove methods` ibonisa uhlu olufanayo.

<a id="files-and-paths"></a>

## Amafayela nezindlela

Amafayela i-SDK ekwenzela wona aya ku-`~/Cove SDK/<kind>`: ifolda ye-Cove SDK kufolda yasekhaya yetheminali (`~`), i-Linux ehlala inayo, noma ngabe umhleli uvule yiphi ifolda. Ingaphakathi kohlelo lokusebenza, ngakho-ke uhlelo lokusebenza lwe-Files aluyibonisi: ukuze ugcine ifayela, lihambise kufolda ye-Cove noma iphrojekthi, noma vumela umsebenzisi aligcine nge-`data.fileExport.save`. Isibonelo:

- `Photos`: izithombe ozikhethile, noma ezintsha kakhulu kusuka kumtapo wakho wezincwadi.
- `Camera`: izithombe namavidiyo owathathile.
- `Scans`: amakhasi edokhumenti askeniwe.
- `Imports`: amafayela owakhethile ngesikhethi sefayela sesistimu.
- `Clipboard`: izithombe ezivela ebhodini lokunameka.
- `Recordings`: umsindo owurekhodile.

Izithombe-skrini zamakhasi ewebhu (`web.screenshot`) zithola ifolda lapho futhi. Izindlela zibuyisela indlela ephelele yefayela ngalinye. Indlela efanayo isebenza ku-Cove Python, Cove Node netheminali, noma ngabe uvule yiphi ifolda. Hambisa noma susa la mafayela uma ungasawadingi.

Uma unika indlela indlela yefayela:

- Izindlela eziphelele ziphephe kakhulu: `os.path.abspath("notes.txt")` ku-Python, `path.resolve('notes.txt')` ku-Node.
- Amapharamitha uhlobo lwawo oluyi-`path` kureferensi athatha indlela ehlobene njengehlobene nefolda yamanje yohlelo (ifolda yamanje yetheminali ye-`cove call`).
- Amanye amapharamitha efayela afunda indlela ehlobene njengehlobene nefolda ye-Cove (Documents), njengokuthi `Scripts/water.py`. Izikripthi ezibizwe ngenkinobho ye-widget, isaziso noma isixhumanisi se-`cove://run` zisebenza ngendlela efanayo.
- Kusuka kutheminali, ifayela kumele libe kufolda evulwe yi-Cove (njengefolda ye-Cove uqobo noma iphrojekthi oyivulile), hhayi kuphela ngaphakathi kwe-Linux (njenge-`/tmp`). Ifolda yasekhaya `~` iyasebenza nayo, okuyilapho amafayela angenhla ekhona.

## Lapho ukusebenza kuvele khona

Izikripthi zakho zingaqala ngaphandle komhleli: isixhumanisi, inkinobho ye-widget yesikrini sasekhaya, isaziso esithephiwe, noma i-Shortcuts. Iskripthi sithola ukuthi siqale kanjani ku-`cove.context` (Python) noma `context` (Node). Sifundwa kusuka ku-environment variable ethi `COVE_CONTEXT`, ngakho-ke izinhlelo ngezinye izilimi zingasifunda futhi. Uma usebenzisa iskripthi ngesandla, asinalutho.

| `source` | Kuqalwe ngu | Ezinye izinkambu |
| --- | --- | --- |
| `link` | isixhumanisi se-`cove://run?script=...` | `url`, `input` |
| `x-callback-url` | isixhumanisi se-`cove://x-callback-url/run?script=...` esivela kolunye uhlelo lokusebenza | `url`, `input` |
| `notification` | ukuthepha isaziso esithunyelwe nge-`run` | `notification`: `{ id, action }` |
| `widget` | inkinobho ye-widget, noma iskripthi sayo sokuvuselela | `widget`, `action` (`button` noma `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Izixhumanisi:

- `cove://run?script=Scripts/report.py&arg=today` isebenzisa iskripthi kutheminali entsha, ukuze ubone umphumela waso. Phinda u-`arg` ukuze uthole izimpikiswano ezengeziwe; zifika njenge-`sys.argv[1:]` noma `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` isisebenzisa ngaphandle kwewindi futhi ivula i-`x-success` nge-`result=<output>` (`x-error` nge-`errorMessage=` uma ihluleka). Izinhlelo ezikhuluma i-x-callback-url zingayisebenzisa.
- Okokuqala ngqa lapho isixhumanisi sibiza iskripthi, i-Cove ibuza ukuthi isisebenzise yini. U-"Always Allow" ukhumbula leso sikripthi.

Kusuka ku-Shortcuts, izenzo ze-Cove ezithi Run Shell Command, Run Python Code ne-Run Python Script ziqala iskripthi sakho ngaphandle kokuvula i-Cove. Iskripthi sifunda okokufaka kwe-shortcut nge-`shortcuts.getInput` futhi sisetha umphumela wesenzo nge-`shortcuts.setOutput`. Bheka [isiqondiso se-Shortcuts](guides/shortcuts.md).

## Ukuhlola okusebenzayo

- `cove methods` kutheminali ibala yonke indlela nokuthi ingasetshenziswa yini manje.
- `app.capabilities.get` inikeza okufanayo kuskripthi, ngenguqulo ye-SDK nenguqulo yesistimu.
- Okufakiwe kwereferensi yendlela ngayinye kusho lapho isebenza khona, iyiphi imvume eyidingayo, umkhawulo wayo wesikhathi, nenguqulo ye-Cove eyengezile.

Kubantu abasebenza ku-Cove uqobo: i-SDK inokuzihlola ku-`sdk/tests` yekhodi yomthombo ye-Cove. Isebenzisa yonke indlela engakwazi ku-Python, Node netheminali, ku-simulator, futhi ibala amasheke angenziwa ngumuntu kuphela.

# Kontzeptuak

Orri honek Cove SDK-k nola funtzionatzen duen azaltzen du: nola bidaltzen den dei bat, zer gerta daitekeen gaizki, zein baimen behar dituen, zer dabilen atzeko planoan eta nora joaten diren fitxategiak. Irakurri behin; gidak eta erreferentzia honetan oinarritzen dira.

## Nola funtzionatzen duen dei batek

Metodo bakoitzak izen oso bat du, adibidez `pim.calendar.getEvents`. Cove-k metodo horien taula bakarra gordetzen du. Python, Node eta terminala taula berera iristen dira, beraz metodo berak berdin funtzionatzen du leku guztietan.

- **Python** (Cove Python: `python3` Cove-ren terminalean, Exekutatu botoia, koadernoak, Lasterbideak ekintzak): `import cove`. Dei batek bukatu arte itxaroten du eta emaitza itzultzen du. Izenek azpimarrak erabiltzen dituzte (`cove.pim.calendar.get_events`) eta parametro bakoitzak izena du (`start_date="2026-12-15"`). Dei bat itxaroten ari den bitartean, Python-eko beste hariek exekutatzen jarraitzen dute.
- **Node** (Cove Node: `node` Cove-ren terminalean eta Exekutatu botoian): `import { pim } from 'cove'` edo `const { pim } = require('cove')`. Dei batek Promise bat itzultzen du. Izenek camelCase erabiltzen dute eta parametroak objektu bakarra dira (`{ startDate: '2026-12-15' }`).
- **Terminala**: `cove call <method> '<json>'` komandoak emaitza JSON gisa inprimatzen du, `jq`-rako prest; emaitza nulua denean (Utzi bat, ezer aurkitu ez denean) ez du ezer inprimatzen, beraz `[ -z "$answer" ]` komandoak esaten dizu. Edozein hizkuntzatatik eta edozein Linux programatatik funtzionatzen du. 0 kodearekin bukatzen du deiak funtzionatu duenean, 1 huts egin duenean, 2 metodoaren izena edo parametroak okerrak direnean, eta 130 Ctrl+C sakatu ondoren. Bi komando labur: `cove notify "Title" "Text"` eta `cove methods`.

Parametroak eta emaitzak JSON dira, datuak testu gisa idazteko modu sinple bat: testua, zenbakiak, egia eta gezurra, zerrendak eta objektuak. Datak ISO 8601 testua dira, adibidez `2026-12-15` edo `2026-12-15T09:30` (tokiko ordua, ordu-eremurik gabe).

Gehien erabiltzen diren metodoek izen laburrak dituzte Python eta Node-n: `cove.notify`, `cove.speak`, `cove.copy` eta `cove.paste`.

`cove` modulua Cove-rekin dator eta beti dator bat aplikazioarekin. Ez egin `pip install` edo `npm install` `cove` izeneko pakete batekin; Cove-rena aurkitzen da lehenengo hala ere. Zure Cove moduluan behar duzun metodo bat baino berriagoa bada, deitu izenez: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` Python-en, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` Node-n.

Moduluak Cove barruan bakarrik funtzionatzen du iPhone eta iPad-en (`python3`, `python3-linux` eta Cove `node`). Ordenagailu batean, edo Linux-eko `node-linux`-en, `needs-app` errorea sortzen du. Beste Linux programek `cove call` erabil dezakete.

<a id="errors"></a>

## Erroreak

Funtzionatzen ez duen dei batek `cove.CoveError` sortzen du Python-en eta `CoveError` Node-n. Terminalean, `cove call`-ek `cove: <code>: <message>` inprimatzen du. Erroreak `code` bat, mezu bat eta `retryable` ditu, geroago berriro saiatzeak funtziona dezakeen esaten duena.

| Kodea | Zer gertatu den | Berriro saiatu daiteke |
| --- | --- | --- |
| `permission-denied` | Erabiltzaileak ez du baimendu (sistemaren baimen bat, edo terminalerako sarbidea). | ez |
| `needs-foreground` | Cove pantailan irekita egotea behar du, eta ez dago (widget botoi bat, atzeko planoan exekutatutako Lasterbide bat). | bai |
| `capability-unavailable` | Gailu edo sistema honek ezin du egin: kamerarik ez, iOS zaharragoa, Apple Intelligence itzalita, sarerik ez. | ez |
| `invalid-input` | Parametro bat falta da, mota okerra du, edo ezin duen balio bat du. | ez |
| `busy` | Beste zerbait ari da erabiltzen une honetan. | bai |
| `timeout` | Metodoak onartzen duena baino denbora gehiago hartu du. Cove-k gelditu egin du. | bai |
| `cancelled` | Programak gelditu du: Ctrl+C, edo programa lehenago bukatu da. | ez |
| `unknown-method` | Ez dago horrelako metodorik Cove honetan. Eguneratu Cove, edo egiaztatu izena. | ez |
| `native-error` | iOS-ek errore baten berri eman du. Mezuak esaten du zer izan den. | ez |
| `needs-app` | Modulua Cove-tik kanpo exekutatzen ari da. | ez |

Bakoitzarekin zer egin, hitz arruntetan: [Zerbait gaizki doanean](troubleshooting.md).

Erabiltzaileak uztea ez da errore bat. Norbaitek elkarrizketa-koadro batean Utzi sakatzen duenean, hautatzaile bat edo partekatzeko orri bat ixten duenean, deiak `None` itzultzen du Python-en eta `null` Node-n. Egiaztatu beti.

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

## Ctrl+C-rekin bertan behera uztea

Sakatu Ctrl+C terminalean dei bat itxaroten ari den bitartean, eta deia ere bertan behera geratuko da: irekitako elkarrizketa-koadro bat itxi egiten da, ahotsa gelditu egiten da, webgune bat kargatzeari uzten dio. Python-en ohiko `KeyboardInterrupt` jasotzen duzu. `cove call` 130 kodearekin bukatzen da. Node programa bat bukatzen denean, amaitu gabeko deiak bertan behera geratzen dira.

Metodo bakoitzak denbora-muga bat ere badu. Agortzen denean, Cove-k deia bertan behera uzten du eta `timeout`-ekin huts egiten du. Elkarrizketa-koadroek eta hautatzaileek hamar minutu arte itxaroten dute; beste dei gehienek 30 segundo. Erreferentziak metodo bakoitzaren muga zerrendatzen du.

## Baimenak

Datu pertsonalak irakurtzen edo hardwarea erabiltzen duten metodoek sistemaren baimena behar dute lehenengo aldian: Egutegiak, Oroigarriak, Kontaktuak, Kokapena, Argazkiak, Kamera, Mikrofonoa, Ahots-ezagutza, Jakinarazpenak, Mugimendua eta Sasoi Fisikoa, Bluetooth, Osasuna eta Alarmak. Erreferentziak esaten du metodo bakoitzak zein baimen behar duen.

- Lehenengo deiak sistemaren galdera erakusten du. Egin lehenengo dei hori Cove pantailan irekita dagoela, adibidez scripta editoretik behin exekutatuz.
- Erabiltzaileak ezezkoa ematen badu, deiek `permission-denied`-ekin huts egiten dute. Erabiltzaileak Ezarpenak › Aplikazioak › Cove atalean aldatzen du.
- Arlo batzuek galdetu bakarrik egiten duen metodo bat dute, adibidez `pim.calendar.requestAccess`. Ez duzu behar: edozein deik galdetzen du behar denean.

Cove-ko scriptak zureak dira, beraz Cove-k ez du berriro galdetzen script bakoitzerako. iOS-ek behin erabakitzen du Cove osorako.

### Terminalaren behin bakarrik emateko baimena

Edozein Linux programa exekutatu daiteke Cove-ren terminalean, instalatu dituzun paketeak barne. Beraz, terminaleko programa batek (`cove call` edo hori exekutatzen duen programa batek) datu pertsonal mota bat irakurtzen duen lehenengo aldian, hala nola zure egutegia edo kokapena, Cove-k galdetzen dizu: "Baimendu terminaleko programei egutegia erabiltzea?". Zure erantzuna datu mota horretarako gordetzen da.

- Cove Python eta Cove Node-ko programek (`python3`, `node`, Exekutatu botoia) ez dute hau behar; terminaleko beste programek bakarrik behar dute.
- Ikusi zure erantzunak `cove call app.terminalAccess.list` komandoarekin. Ahaztu itzazu `cove call app.terminalAccess.reset` komandoarekin, berriro galde diezazuten.
- Ezezkoa eman baduzu, deiak `permission-denied`-ekin huts egiten du. Galderak Cove pantailan egotea behar du; hori gabe deiak `needs-foreground`-ekin huts egiten du.

<a id="foreground-and-background"></a>

## Aurreko eta atzeko planoa

Metodo batzuek zerbait erakusten dute pantailan: elkarrizketa-koadroak, zerrendak, hautatzaileak, partekatzeko orria, kamera, fitxategien aurrebistak. Batzuek Cove pantailan behar dute beste arrazoi batzuengatik, hala nola uneko kokapena. Cove pantailan irekita dagoen bitartean bakarrik funtzionatzen dute.

Scriptak leihorik gabe ere exekutatu daitezke: Cove irekitzen ez duen Lasterbideak ekintza batetik, hasierako pantailako widget baten botoi batetik, widget baten freskatze-script batetik. Hor, metodo horiek `needs-foreground`-ekin huts egiten dute. Gainontzeko guztiak funtzionatzen du: jakinarazpenak, egutegia (behin baimenduta), arbelean idaztea, Giltzatakoa, fitxategiak, bistatik kanpoko webguneak, widgetak.

Egiaztatu deitu aurretik. `app.capabilities.get`-ek metodo bakoitzerako itzultzen du hemen eta orain erabil daitekeen eta zergatik ez:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Arrazoia `device` (gailu honek ez du), `os` (iOS berriagoa behar du), `needs-foreground` (Cove ez dago pantailan) edo `entry` (exekutatzeko modu honek ezin du erabili) da. Terminaletik, `cove methods`-ek zerrenda bera erakusten du.

<a id="files-and-paths"></a>

## Fitxategiak eta bide-izenak

SDK-k zuretzat sortzen dituen fitxategiak `~/Cove SDK/<kind>` karpetara joaten dira: terminalaren hasierako karpetako (`~`) Cove SDK karpetara, Linux-ek beti duena, editoreak edozein karpeta irekita duela ere. Aplikazioaren barruan dago, beraz Fitxategiak aplikazioak ez du erakusten: fitxategi bat gordetzeko, mugitu Cove-ren karpetara edo proiektu batera, edo utzi erabiltzaileari `data.fileExport.save`-rekin gordetzen. Adibidez:

- `Photos`: hautatu dituzun argazkiak, edo zure liburutegiko berrienak.
- `Camera`: atera dituzun argazkiak eta bideoak.
- `Scans`: eskaneatutako dokumentu-orriak.
- `Imports`: sistemaren fitxategi-hautatzailearekin hautatu dituzun fitxategiak.
- `Clipboard`: arbeleko irudiak.
- `Recordings`: grabatu duzun soinua.

Webguneen pantaila-argazkiek (`web.screenshot`) ere karpeta bat lortzen dute hor. Metodoek fitxategi bakoitzaren bide-izen osoa itzultzen dute. Bide-izen berak funtzionatzen du Cove Python, Cove Node eta terminalean, edozein karpeta irekita duzula ere. Mugitu edo ezabatu fitxategi hauek behar ez dituzunean.

Metodo bati fitxategi-bide-izen bat ematen diozunean:

- Bide-izen osoak dira seguruenak: `os.path.abspath("notes.txt")` Python-en, `path.resolve('notes.txt')` Node-n.
- Erreferentzian `path` mota duten parametroek bide-izen erlatiboa programaren uneko karpetarekiko hartzen dute (terminalaren uneko karpeta `cove call`-erako).
- Beste fitxategi-parametro batzuek bide-izen erlatiboa Cove-ren karpetarekiko (Documents) irakurtzen dute, adibidez `Scripts/water.py`. Widget botoi batek, jakinarazpen batek edo `cove://run` esteka batek izendatutako scriptek berdin funtzionatzen dute.
- Terminaletik, fitxategiak Cove-k irekitako karpeta batean egon behar du (hala nola Cove-ren beraren karpeta edo ireki duzun proiektu bat), ez Linux barruan bakarrik (hala nola `/tmp`). Hasierako karpetak `~` ere funtzionatzen du, hor baitaude goiko fitxategiak.

## Nondik etorri den exekuzio bat

Zure scriptak editoretik kanpotik has daitezke: esteka batetik, hasierako pantailako widget baten botoi batetik, sakatutako jakinarazpen batetik edo Lasterbideak aplikaziotik. Scriptak nola hasi den jakiten du `cove.context` (Python) edo `context` (Node) bidez. `COVE_CONTEXT` ingurune-aldagaitik irakurtzen da, beraz beste hizkuntza batzuetako programek ere irakur dezakete. Script bat eskuz exekutatzen duzunean, hutsik dago.

| `source` | Nork hasi duen | Beste eremu batzuk |
| --- | --- | --- |
| `link` | `cove://run?script=...` esteka batek | `url`, `input` |
| `x-callback-url` | beste aplikazio bateko `cove://x-callback-url/run?script=...` esteka batek | `url`, `input` |
| `notification` | `run`-ekin bidalitako jakinarazpen bat sakatzeak | `notification`: `{ id, action }` |
| `widget` | widget baten botoiak, edo bere freskatze-scriptak | `widget`, `action` (`button` edo `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Estekak:

- `cove://run?script=Scripts/report.py&arg=today` estekak scripta terminal berri batean exekutatzen du, bere irteera ikus dezazun. Errepikatu `arg` argumentu gehiagorako; `sys.argv[1:]` edo `process.argv.slice(2)` gisa iristen dira.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` estekak leihorik gabe exekutatzen du eta `x-success` irekitzen du `result=<output>`-ekin (`x-error` `errorMessage=`-ekin huts egiten duenean). x-callback-url ulertzen duten aplikazioek erabil dezakete.
- Esteka batek script bat izendatzen duen lehenengo aldian, Cove-k galdetzen du exekutatu ala ez. "Baimendu beti" aukerak script hori gogoratzen du.

Lasterbideak aplikaziotik, Cove-ren Run Shell Command, Run Python Code eta Run Python Script ekintzek zure scripta hasten dute Cove ireki gabe. Scriptak lasterbidearen sarrera `shortcuts.getInput`-ekin irakurtzen du eta ekintzaren emaitza `shortcuts.setOutput`-ekin ezartzen du. Ikusi [Lasterbideak gida](guides/shortcuts.md).

## Zer funtzionatzen duen egiaztatzea

- `cove methods` terminalean metodo guztiak eta orain erabil daitezkeen zerrendatzen ditu.
- `app.capabilities.get`-ek gauza bera ematen du script batean, SDK bertsioarekin eta sistemaren bertsioarekin.
- Metodo bakoitzaren erreferentzia-sarrerak esaten du non funtzionatzen duen, zein baimen behar duen, bere denbora-muga, eta zein Cove bertsiok gehitu zuen.

Cove-n bertan lan egiten duen jendearentzat: SDK-k auto-proba bat du Cove-ren iturburu-kodeko `sdk/tests` karpetan. Ahal duen metodo guztiak exekutatzen ditu Python, Node eta terminalean, simulagailu batean, eta pertsona batek bakarrik egin ditzakeen egiaztapenak zerrendatzen ditu.

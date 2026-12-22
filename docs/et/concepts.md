# Põhimõtted

See leht selgitab, kuidas Cove SDK töötab: kuidas kutse liigub, mis võib valesti minna, milliseid lubasid see vajab, mis töötab taustal ja kuhu failid salvestatakse. Loe see üks kord läbi; juhendid ja teatmik tuginevad sellele.

## Kuidas kutse töötab

Igal meetodil on üks täisnimi, näiteks `pim.calendar.getEvents`. Cove hoiab neid meetodeid ühes tabelis. Python, Node ja terminal pöörduvad kõik sama tabeli poole, seega käitub sama meetod igal pool ühtemoodi.

- **Python** (Cove Python: `python3` Cove'i terminalis, nupp Run, märkmikud, Otseteede toimingud): `import cove`. Kutse ootab, kuni see on lõpetatud, ja tagastab tulemuse. Nimedes kasutatakse alakriipse (`cove.pim.calendar.get_events`) ja iga parameeter on nimeline (`start_date="2026-12-15"`). Sel ajal kui kutse ootab, jätkavad teised Pythoni lõimed tööd.
- **Node** (Cove Node: `node` Cove'i terminalis ja nupp Run): `import { pim } from 'cove'` või `const { pim } = require('cove')`. Kutse tagastab Promise'i. Nimed kasutavad camelCase'i ja parameetrid antakse ühe objektina (`{ startDate: '2026-12-15' }`).
- **Terminal**: `cove call <method> '<json>'` prindib tulemuse JSON-ina, mis on kohe valmis töötlemiseks käsuga `jq`; kui tulemus on null (tühistamine, midagi ei leitud), ei prindi see midagi, nii et `[ -z "$answer" ]` annab sellest märku. See töötab igast keelest ja igast Linuxi programmist. See lõpetab koodiga 0, kui kutse õnnestus, 1, kui see ebaõnnestus, 2, kui meetodi nimi või parameetrid on valed, ja 130 pärast Ctrl+C vajutamist. Kaks lühikest käsku: `cove notify "Title" "Text"` ja `cove methods`.

Parameetrid ja tulemused on JSON-vormingus, mis on lihtne viis andmete tekstina esitamiseks: tekst, arvud, true ja false, loendid ja objektid. Kuupäevad on ISO 8601 tekstina, näiteks `2026-12-15` või `2026-12-15T09:30` (kohalik aeg ilma ajavööndita).

Kõige enam kasutatavatel meetoditel on Pythonis ja Node'is lühinimed: `cove.notify`, `cove.speak`, `cove.copy` ja `cove.paste`.

Moodul `cove` on Cove'iga kaasas ja vastab alati rakenduse versioonile. Ära kasuta käsku `pip install` ega `npm install` paketi `cove` paigaldamiseks; nagunii leitakse esimesena Cove'i enda oma. Kui sinu Cove on uuem kui moodulis olev vajalik meetod, kutsu seda nime järgi: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` Pythonis, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` Node'is.

Moodul töötab ainult Cove'i sees iPhone'is ja iPadis (`python3`, `python3-linux` ja Cove `node`). Arvutis või Linuxi `node-linux` keskkonnas annab see vea `needs-app`. Teised Linuxi programmid saavad kasutada käsku `cove call`.

<a id="errors"></a>

## Vead

Ebaõnnestunud kutse tekitab Pythonis erindi `cove.CoveError` ja Node'is `CoveError`. Terminalis prindib `cove call` teate `cove: <code>: <message>`. Veal on `code`, teade ja `retryable`, mis näitab, kas hiljem uuesti proovimine võib õnnestuda.

| Kood | Mis juhtus | Uuesti proovitav |
| --- | --- | --- |
| `permission-denied` | Kasutaja ei andnud luba (süsteemi luba või terminali ligipääs). | ei |
| `needs-foreground` | See vajab, et Cove oleks ekraanil avatud, kuid Cove ei ole (vidina nupp, taustal käivitatud Otseteed). | jah |
| `capability-unavailable` | See seade või süsteem ei saa seda teha: kaamera puudub, vanem iOS, Apple Intelligence on välja lülitatud, võrguühendus puudub. | ei |
| `invalid-input` | Parameeter puudub, on vale tüübiga või väärtusega, mida see ei saa vastu võtta. | ei |
| `busy` | Miski muu kasutab seda praegu. | jah |
| `timeout` | See võttis kauem aega, kui meetod lubab. Cove peatas selle. | jah |
| `cancelled` | Programm peatas selle: Ctrl+C või programm lõpetas töö esimesena. | ei |
| `unknown-method` | Sellist meetodit selles Cove'is ei ole. Uuenda Cove'i või kontrolli nime. | ei |
| `native-error` | iOS teatas veast. Teade ütleb, mis juhtus. | ei |
| `needs-app` | Moodul töötab väljaspool Cove'i. | ei |

Mida igaühega ette võtta, lihtsas keeles: [Kui midagi läheb valesti](troubleshooting.md).

Kasutaja poolt tühistamine ei ole viga. Kui keegi puudutab dialoogis Tühista, sulgeb valija või jagamislehe, tagastab kutse Pythonis `None` ja Node'is `null`. Kontrolli seda alati.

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

## Tühistamine klahvikombinatsiooniga Ctrl+C

Vajuta terminalis kutse ootamise ajal Ctrl+C ja ka kutse tühistatakse: avatud dialoog sulgub, kõne peatub, veebilehe laadimine peatub. Pythonis saad tavapärase `KeyboardInterrupt` erindi. `cove call` väljub koodiga 130. Kui Node'i programm lõpetab töö, tühistatakse selle lõpetamata kutsed.

Igal meetodil on ka ajapiirang. Kui see saab täis, tühistab Cove kutse ja see ebaõnnestub veaga `timeout`. Dialoogid ja valijad ootavad kuni kümme minutit; enamik teisi kutseid 30 sekundit. Teatmik loetleb iga meetodi piirangu.

## Load

Meetodid, mis loevad isikuandmeid või kasutavad riistvara, vajavad esimesel korral süsteemi luba: Kalendrid, Meeldetuletused, Kontaktid, Asukoht, Fotod, Kaamera, Mikrofon, Kõnetuvastus, Märguanded, Liikumine ja treening, Bluetooth, Tervis ja Äratused. Teatmik ütleb, millist luba iga meetod vajab.

- Esimene kutse kuvab süsteemi kinnitusküsimuse. Tee see esimene kutse nii, et Cove on ekraanil avatud, näiteks käivitades skripti ühe korra redaktorist.
- Kui kasutaja keeldub, ebaõnnestuvad kutsed veaga `permission-denied`. Kasutaja saab seda muuta kohas Sätted › Rakendused › Cove.
- Mõnes valdkonnas on meetod, mis ainult küsib luba, näiteks `pim.calendar.requestAccess`. Sa ei vaja seda: iga kutse küsib luba siis, kui seda on vaja.

Cove'i skriptid on sinu omad, seega ei küsi Cove iga skripti jaoks uuesti. iOS otsustab ühe korra kogu Cove'i jaoks.

### Terminali ühekordne luba

Cove'i terminalis saab käivitada mis tahes Linuxi programmi, sealhulgas sinu paigaldatud pakette. Seega esimesel korral, kui terminali programm (`cove call` või seda käivitav programm) loeb teatud tüüpi isikuandmeid, näiteks sinu kalendrit või asukohta, küsib Cove sinult: "Kas lubada terminali programmidel kasutada kalendrit?". Sinu vastus jäetakse selle andmetüübi jaoks meelde.

- Cove Pythoni ja Cove Node'i programmid (`python3`, `node`, nupp Run) ei vaja seda; seda vajavad ainult teised terminali programmid.
- Vaata oma vastuseid käsuga `cove call app.terminalAccess.list`. Unusta need käsuga `cove call app.terminalAccess.reset`, et sinult uuesti küsitaks.
- Kui sa keeldusid, ebaõnnestub kutse veaga `permission-denied`. Küsimuse kuvamiseks peab Cove olema ekraanil; ilma selleta ebaõnnestub kutse veaga `needs-foreground`.

<a id="foreground-and-background"></a>

## Esiplaan ja taust

Mõned meetodid kuvavad midagi ekraanil: dialoogid, loendid, valijad, jagamisleht, kaamera, failide eelvaated. Mõned vajavad Cove'i ekraanil olemist muudel põhjustel, näiteks praeguse asukoha määramiseks. Need töötavad ainult siis, kui Cove on ekraanil avatud.

Skriptid saavad töötada ka ilma aknata: Otseteede toimingust, mis ei ava Cove'i, avaekraani vidina nupust või vidina värskendusskriptist. Seal ebaõnnestuvad need meetodid veaga `needs-foreground`. Kõik muu töötab: märguanded, kalender (kui luba on antud), lõikelauale kirjutamine, Võtmehoidja, failid, nähtamatud veebilehed, vidinad.

Kontrolli enne kutsumist. `app.capabilities.get` tagastab iga meetodi kohta, kas seda saab siin ja praegu kasutada ning miks mitte:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Põhjus on `device` (sellel seadmel see puudub), `os` (see vajab uuemat iOS-i), `needs-foreground` (Cove ei ole ekraanil) või `entry` (see käivitusviis ei saa seda kasutada). Terminalist näitab sama loendit `cove methods`.

<a id="files-and-paths"></a>

## Failid ja teed

Failid, mille SDK sinu jaoks loob, lähevad kausta `~/Cove SDK/<kind>`: Cove SDK kausta terminali kodukaustas (`~`), mis on Linuxis alati olemas, sõltumata sellest, milline kaust on redaktoris avatud. See asub rakenduse sees, nii et rakendus Failid seda ei näita: faili alles hoidmiseks teisalda see Cove'i kausta või projekti või lase kasutajal see salvestada meetodiga `data.fileExport.save`. Näiteks:

- `Photos`: sinu valitud fotod või uusimad fotod sinu teegist.
- `Camera`: sinu tehtud fotod ja videod.
- `Scans`: skannitud dokumendilehed.
- `Imports`: failid, mille valisid süsteemi failivalijaga.
- `Clipboard`: pildid lõikelaualt.
- `Recordings`: sinu salvestatud heli.

Veebilehtede kuvatõmmised (`web.screenshot`) saavad sinna samuti oma kausta. Meetodid tagastavad iga faili täistee. Sama tee töötab Cove Pythonis, Cove Node'is ja terminalis, sõltumata sellest, milline kaust sul avatud on. Teisalda või kustuta need failid, kui sa neid enam ei vaja.

Kui annad meetodile failitee:

- Täisteed on kõige kindlamad: `os.path.abspath("notes.txt")` Pythonis, `path.resolve('notes.txt')` Node'is.
- Parameetrid, mille tüüp teatmikust vaadates on `path`, võtavad suhtelist teed programmi praeguse kausta suhtes (terminali praegune kaust käsu `cove call` puhul).
- Teised failiparameetrid loevad suhtelist teed Cove'i kausta (Documents) suhtes, näiteks `Scripts/water.py`. Vidina nupu, märguande või `cove://run` lingi kaudu käivitatud skriptid töötavad samamoodi.
- Terminalist peab fail asuma kaustas, mille Cove on avanud (näiteks Cove'i enda kaust või sinu avatud projekt), mitte ainult Linuxi sees (näiteks `/tmp`). Kodukaust `~` töötab samuti, seal asuvad ka ülalmainitud failid.

## Kust käivitus tuli

Sinu skriptid võivad käivituda väljastpoolt redaktorit: lingist, avaekraani vidina nupust, puudutatud märguandest või Otseteedest. Skript saab teada, kuidas see käivitus, muutujast `cove.context` (Python) või `context` (Node). Seda loetakse keskkonnamuutujast `COVE_CONTEXT`, nii et ka teistes keeltes programmid saavad seda lugeda. Kui käivitad skripti käsitsi, on see tühi.

| `source` | Käivitas | Teised väljad |
| --- | --- | --- |
| `link` | link `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | link `cove://x-callback-url/run?script=...` teisest rakendusest | `url`, `input` |
| `notification` | parameetriga `run` saadetud märguande puudutamine | `notification`: `{ id, action }` |
| `widget` | vidina nupp või selle värskendusskript | `widget`, `action` (`button` või `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Lingid:

- `cove://run?script=Scripts/report.py&arg=today` käivitab skripti uues terminalis, nii et näed selle väljundit. Rohkemate argumentide jaoks korda parameetrit `arg`; need jõuavad kohale kujul `sys.argv[1:]` või `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` käivitab selle ilma aknata ja avab `x-success` parameetriga `result=<output>` (`x-error` parameetriga `errorMessage=`, kui see ebaõnnestub). Rakendused, mis toetavad x-callback-url-i, saavad seda kasutada.
- Esimesel korral, kui link nimetab skripti, küsib Cove, kas seda käivitada. "Always Allow" jätab selle skripti meelde.

Otseteedest käivitavad Cove'i toimingud Run Shell Command, Run Python Code ja Run Python Script sinu skripti ilma Cove'i avamata. Skript loeb otsetee sisendit meetodiga `shortcuts.getInput` ja määrab toimingu tulemuse meetodiga `shortcuts.setOutput`. Vaata [Otseteede juhendit](guides/shortcuts.md).

## Kontrollimine, mis töötab

- `cove methods` terminalis loetleb iga meetodi ja näitab, kas seda saab praegu kasutada.
- `app.capabilities.get` annab skriptis sama teabe koos SDK versiooni ja süsteemi versiooniga.
- Iga meetodi teatmiku kirje ütleb, kus see töötab, millist luba see vajab, milline on selle ajapiirang ja milline Cove'i versioon selle lisas.

Inimestele, kes töötavad Cove'i enda kallal: SDK-l on enesetest Cove'i lähtekoodi kaustas `sdk/tests`. See käivitab simulaatoris iga meetodi, mida saab käivitada Pythonis, Node'is ja terminalis, ning loetleb kontrollid, mida saab teha ainult inimene.

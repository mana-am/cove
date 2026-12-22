# Konceptet

Kjo faqe shpjegon si funksionon Cove SDK: si udhëton një thirrje, çfarë mund të shkojë keq, cilat leje i duhen, çfarë punon në sfond dhe ku shkojnë skedarët. Lexojeni një herë; udhëzuesit dhe referenca bazohen mbi të.

## Si funksionon një thirrje

Çdo metodë ka një emër të plotë, si `pim.calendar.getEvents`. Cove mban një tabelë të vetme për këto metoda. Python, Node dhe terminali arrijnë të gjithë te e njëjta tabelë, kështu që e njëjta metodë sillet njësoj kudo.

- **Python** (Cove Python: `python3` në terminalin e Cove, butoni Run, fletoret, veprimet e Shortcuts): `import cove`. Një thirrje pret derisa të përfundojë dhe kthen rezultatin. Emrat përdorin nënvizime (`cove.pim.calendar.get_events`) dhe çdo parametër emërtohet (`start_date="2026-12-15"`). Ndërsa një thirrje pret, fijet e tjera të Python vazhdojnë të punojnë.
- **Node** (Cove Node: `node` në terminalin e Cove dhe butoni Run): `import { pim } from 'cove'` ose `const { pim } = require('cove')`. Një thirrje kthen një Promise. Emrat përdorin camelCase dhe parametrat janë një objekt i vetëm (`{ startDate: '2026-12-15' }`).
- **Terminali**: `cove call <method> '<json>'` printon rezultatin si JSON, gati për `jq`; kur rezultati është null (një Cancel, asgjë e gjetur) nuk printon asgjë, kështu që `[ -z "$answer" ]` ju tregon. Punon nga çdo gjuhë dhe çdo program Linux. Del me 0 kur thirrja funksionoi, 1 kur dështoi, 2 kur emri i metodës ose parametrat janë gabim, dhe 130 pas Ctrl+C. Dy komanda të shkurtra: `cove notify "Title" "Text"` dhe `cove methods`.

Parametrat dhe rezultatet janë JSON, një mënyrë e thjeshtë për të shkruar të dhëna si tekst: tekst, numra, e vërtetë dhe e rreme, lista dhe objekte. Datat janë tekst ISO 8601, si `2026-12-15` ose `2026-12-15T09:30` (ora lokale pa zonë).

Metodat më të përdorura kanë emra të shkurtër në Python dhe Node: `cove.notify`, `cove.speak`, `cove.copy` dhe `cove.paste`.

Moduli `cove` vjen me Cove dhe gjithmonë përputhet me aplikacionin. Mos bëni `pip install` ose `npm install` për një paketë të quajtur `cove`; ai i vetë Cove gjendet i pari gjithsesi. Nëse Cove juaj është më i ri se një metodë që ju nevojitet në modul, thirreni me emër: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` në Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` në Node.

Moduli punon vetëm brenda Cove në iPhone dhe iPad (`python3`, `python3-linux` dhe Cove `node`). Në një kompjuter, ose në `node-linux` të Linux, ai ngre gabimin `needs-app`. Programet e tjera Linux mund të përdorin `cove call`.

<a id="errors"></a>

## Gabimet

Një thirrje që nuk funksionon ngre `cove.CoveError` në Python dhe `CoveError` në Node. Në terminal, `cove call` printon `cove: <code>: <message>`. Gabimi ka një `code`, një mesazh dhe `retryable`, që tregon nëse provimi përsëri më vonë mund të funksionojë.

| Kodi | Çfarë ndodhi | E riprovueshme |
| --- | --- | --- |
| `permission-denied` | Përdoruesi nuk e lejoi (një leje sistemi ose qasje në terminal). | jo |
| `needs-foreground` | I duhet Cove i hapur në ekran, dhe Cove nuk është (një buton widget-i, një ekzekutim Shortcuts në sfond). | po |
| `capability-unavailable` | Kjo pajisje ose sistem nuk mund ta bëjë: pa kamerë, një iOS më i vjetër, Apple Intelligence i fikur, pa rrjet. | jo |
| `invalid-input` | Një parametër mungon, ka llojin e gabuar ose një vlerë që nuk mund ta marrë. | jo |
| `busy` | Diçka tjetër po e përdor tani. | po |
| `timeout` | Zgjati më shumë se sa lejon metoda. Cove e ndaloi. | po |
| `cancelled` | Programi e ndaloi: Ctrl+C, ose programi mbaroi i pari. | jo |
| `unknown-method` | Nuk ka një metodë të tillë në këtë Cove. Përditësoni Cove, ose kontrolloni emrin. | jo |
| `native-error` | iOS raportoi një gabim. Mesazhi thotë se çfarë ishte. | jo |
| `needs-app` | Moduli ekzekutohet jashtë Cove. | jo |

Çfarë të bëni për secilin, me fjalë të thjeshta: [Kur diçka shkon keq](troubleshooting.md).

Një përdorues që anulon nuk është gabim. Kur dikush prek Cancel në një dialog, mbyll një zgjedhës ose një fletë ndarjeje, thirrja kthen `None` në Python dhe `null` në Node. Gjithmonë kontrolloni për të.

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

## Anulimi me Ctrl+C

Shtypni Ctrl+C në terminal ndërsa një thirrje pret, dhe thirrja anulohet gjithashtu: një dialog i hapur mbyllet, të folurit ndalon, një faqe uebi ndalon së ngarkuari. Në Python merrni `KeyboardInterrupt` të zakonshëm. `cove call` del me 130. Kur një program Node mbaron, thirrjet e tij të papërfunduara anulohen.

Çdo metodë ka gjithashtu një kufi kohor. Kur mbaron, Cove e anulon thirrjen dhe ajo dështon me `timeout`. Dialogët dhe zgjedhësit presin deri në dhjetë minuta; shumica e thirrjeve të tjera 30 sekonda. Referenca liston kufirin e çdo metode.

## Lejet

Metodat që lexojnë të dhëna personale ose përdorin harduerin kanë nevojë për lejen e sistemit herën e parë: Calendars, Reminders, Contacts, Location, Photos, Camera, Microphone, Speech Recognition, Notifications, Motion & Fitness, Bluetooth, Health dhe Alarms. Referenca tregon se cilën leje i duhet secilës metodë.

- Thirrja e parë shfaq kërkesën e sistemit. Bëjeni atë thirrje të parë me Cove të hapur në ekran, për shembull duke e ekzekutuar skriptin një herë nga redaktori.
- Nëse përdoruesi thotë jo, thirrjet dështojnë me `permission-denied`. Përdoruesi e ndryshon atë në Cilësimet › Aplikacionet › Cove.
- Disa zona kanë një metodë që vetëm pyet, si `pim.calendar.requestAccess`. Nuk ju nevojitet: çdo thirrje pyet kur duhet.

Skriptet në Cove janë tuajat, kështu që Cove nuk pyet përsëri për çdo skript. iOS vendos një herë për të gjithë Cove.

### Miratimi njëherësh i terminalit

Çdo program Linux mund të ekzekutohet në terminalin e Cove, përfshirë paketat që keni instaluar. Kështu që herën e parë që një program terminali (`cove call` ose një program që e ekzekuton atë) lexon një lloj të dhënash personale, si kalendarin ose vendndodhjen tuaj, Cove ju pyet: "Allow terminal programs to use calendar?". Përgjigjja juaj ruhet për atë lloj të dhënash.

- Programet në Cove Python dhe Cove Node (`python3`, `node`, butoni Run) nuk kanë nevojë për këtë; vetëm programet e tjera të terminalit kanë.
- Shihni përgjigjet tuaja me `cove call app.terminalAccess.list`. Harrojini me `cove call app.terminalAccess.reset`, kështu që të pyeteni përsëri.
- Nëse keni thënë jo, thirrja dështon me `permission-denied`. Pyetja ka nevojë për Cove në ekran; pa të thirrja dështon me `needs-foreground`.

<a id="foreground-and-background"></a>

## Plani i parë dhe sfondi

Disa metoda shfaqin diçka në ekran: dialogë, lista, zgjedhës, fletën e ndarjes, kamerën, pamjet paraprake të skedarëve. Disa kanë nevojë për Cove në ekran për arsye të tjera, si vendndodhja aktuale. Ato punojnë vetëm ndërsa Cove është i hapur në ekran.

Skriptet mund të ekzekutohen edhe pa dritare: nga një veprim i Shortcuts që nuk e hap Cove, nga një buton në një widget të ekranit kryesor, nga skripti i rifreskimit të një widget-i. Atje, ato metoda dështojnë me `needs-foreground`. Çdo gjë tjetër punon: njoftimet, kalendari (pasi të lejohet), shkrimet në kujtesën e fragmenteve, Keychain, skedarët, faqet e uebit jashtë syve, widget-et.

Kontrolloni para se të thërrisni. `app.capabilities.get` kthen, për çdo metodë, nëse mund të përdoret këtu dhe tani dhe pse jo:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Arsyeja është `device` (kjo pajisje nuk e ka), `os` (i duhet një iOS më i ri), `needs-foreground` (Cove nuk është në ekran) ose `entry` (kjo mënyrë ekzekutimi nuk mund ta përdorë). Nga terminali, `cove methods` shfaq të njëjtën listë.

<a id="files-and-paths"></a>

## Skedarët dhe shtigjet

Skedarët që SDK krijon për ju shkojnë në `~/Cove SDK/<kind>`: dosja Cove SDK në dosjen kryesore të terminalit (`~`), të cilën Linux e ka gjithmonë, cilado dosje të ketë të hapur redaktori. Ajo është brenda aplikacionit, kështu që aplikacioni Skedarët nuk e shfaq: për të mbajtur një skedar, zhvendoseni në dosjen e Cove ose në një projekt, ose lëreni përdoruesin ta ruajë me `data.fileExport.save`. Për shembull:

- `Photos`: fotografitë që zgjodhët, ose më të rejat nga biblioteka juaj.
- `Camera`: fotografitë dhe videot që bëtë.
- `Scans`: faqet e dokumenteve të skanuara.
- `Imports`: skedarët që zgjodhët me zgjedhësin e skedarëve të sistemit.
- `Clipboard`: imazhet nga kujtesa e fragmenteve.
- `Recordings`: tingulli që regjistruat.

Pamjet e ekranit të faqeve të uebit (`web.screenshot`) marrin një dosje atje gjithashtu. Metodat kthejnë shtegun e plotë të çdo skedari. I njëjti shteg punon në Cove Python, Cove Node dhe terminal, cilëndo dosje të keni hapur. Zhvendosni ose fshini këta skedarë kur nuk ju nevojiten më.

Kur i jepni një metode një shteg skedari:

- Shtigjet e plota janë më të sigurtat: `os.path.abspath("notes.txt")` në Python, `path.resolve('notes.txt')` në Node.
- Parametrat lloji i të cilëve është `path` në referencë marrin një shteg relativ si relativ ndaj dosjes aktuale të programit (dosja aktuale e terminalit për `cove call`).
- Parametrat e tjerë të skedarëve lexojnë një shteg relativ si relativ ndaj dosjes së Cove (Documents), si `Scripts/water.py`. Skriptet e emërtuara nga një buton widget-i, një njoftim ose një lidhje `cove://run` punojnë në të njëjtën mënyrë.
- Nga terminali, skedari duhet të jetë në një dosje që Cove e ka hapur (si dosja e vetë Cove ose një projekt që keni hapur), jo vetëm brenda Linux (si `/tmp`). Dosja kryesore `~` punon gjithashtu, ku ndodhen skedarët e mësipërm.

## Nga erdhi një ekzekutim

Skriptet tuaja mund të nisen nga jashtë redaktorit: një lidhje, butoni i një widget-i të ekranit kryesor, një njoftim i prekur ose Shortcuts. Skripti zbulon si u nis në `cove.context` (Python) ose `context` (Node). Lexohet nga variabla e mjedisit `COVE_CONTEXT`, kështu që programet në gjuhë të tjera mund ta lexojnë gjithashtu. Kur e ekzekutoni një skript me dorë, ai është bosh.

| `source` | Nisur nga | Fusha të tjera |
| --- | --- | --- |
| `link` | një lidhje `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | një lidhje `cove://x-callback-url/run?script=...` nga një aplikacion tjetër | `url`, `input` |
| `notification` | prekja e një njoftimi të dërguar me `run` | `notification`: `{ id, action }` |
| `widget` | butoni i një widget-i, ose skripti i tij i rifreskimit | `widget`, `action` (`button` ose `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Lidhjet:

- `cove://run?script=Scripts/report.py&arg=today` ekzekuton skriptin në një terminal të ri, kështu që ju shihni daljen e tij. Përsëritni `arg` për më shumë argumente; ato arrijnë si `sys.argv[1:]` ose `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` e ekzekuton pa dritare dhe hap `x-success` me `result=<output>` (`x-error` me `errorMessage=` kur dështon). Aplikacionet që flasin x-callback-url mund ta përdorin.
- Herën e parë që një lidhje emërton një skript, Cove pyet nëse duhet ta ekzekutojë. "Always Allow" e mban mend atë skript.

Nga Shortcuts, veprimet e Cove Run Shell Command, Run Python Code dhe Run Python Script nisin skriptin tuaj pa hapur Cove. Skripti lexon hyrjen e shkurtores me `shortcuts.getInput` dhe cakton rezultatin e veprimit me `shortcuts.setOutput`. Shihni [udhëzuesin e Shortcuts](guides/shortcuts.md).

## Kontrollimi se çfarë punon

- `cove methods` në terminal liston çdo metodë dhe nëse mund të përdoret tani.
- `app.capabilities.get` jep të njëjtën gjë në një skript, me versionin e SDK dhe versionin e sistemit.
- Çdo hyrje reference e metodës tregon ku punon, cilën leje i duhet, kufirin e saj kohor dhe versionin e Cove që e shtoi.

Për njerëzit që punojnë në vetë Cove: SDK ka një vetë-testim në `sdk/tests` të kodit burimor të Cove. Ai ekzekuton çdo metodë që mundet në Python, Node dhe terminal, në një simulator, dhe liston kontrollet që vetëm një person mund t'i bëjë.

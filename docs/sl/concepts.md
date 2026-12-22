# Koncepti

Ta stran pojasnjuje, kako deluje Cove SDK: kako potuje klic, kaj gre lahko narobe, katera dovoljenja potrebuje, kaj deluje v ozadju in kam gredo datoteke. Preberite jo enkrat; vodniki in referenca gradijo na njej.

## Kako deluje klic

Vsaka metoda ima eno polno ime, na primer `pim.calendar.getEvents`. Cove hrani eno tabelo teh metod. Python, Node in terminal vsi dostopajo do iste tabele, zato se ista metoda povsod obnaša enako.

- **Python** (Cove Python: `python3` v terminalu Cove, gumb Run, beležke, dejanja Bližnjic): `import cove`. Klic počaka, da se konča, in vrne rezultat. Imena uporabljajo podčrtaje (`cove.pim.calendar.get_events`), vsak parameter pa je poimenovan (`start_date="2026-12-15"`). Medtem ko klic čaka, druge niti v Pythonu tečejo naprej.
- **Node** (Cove Node: `node` v terminalu Cove in gumb Run): `import { pim } from 'cove'` ali `const { pim } = require('cove')`. Klic vrne Promise. Imena uporabljajo camelCase, parametri pa so en objekt (`{ startDate: '2026-12-15' }`).
- **Terminal**: `cove call <method> '<json>'` izpiše rezultat kot JSON, pripravljen za `jq`; kadar je rezultat null (preklic, nič najdenega), ne izpiše ničesar, zato vam `[ -z "$answer" ]` pove vse. Deluje iz katerega koli jezika in katerega koli programa Linux. Konča se z 0, ko klic uspe, 1, ko ne uspe, 2, ko sta ime metode ali parametri napačni, in 130 po Ctrl+C. Dva kratka ukaza: `cove notify "Title" "Text"` in `cove methods`.

Parametri in rezultati so JSON, preprost način za zapis podatkov kot besedilo: besedilo, števila, true in false, seznami ter objekti. Datumi so besedilo ISO 8601, na primer `2026-12-15` ali `2026-12-15T09:30` (lokalni čas brez časovnega pasu).

Najpogosteje uporabljene metode imajo v Pythonu in Node kratka imena: `cove.notify`, `cove.speak`, `cove.copy` in `cove.paste`.

Modul `cove` je priložen aplikaciji Cove in se vedno ujema z njo. Ne nameščajte paketa `cove` z `pip install` ali `npm install`; Cove-jev lastni modul je tako ali tako najden prvi. Če je vaš Cove novejši od metode, ki jo potrebujete v modulu, jo pokličite po imenu: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` v Pythonu, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` v Node.

Modul deluje samo znotraj aplikacije Cove na iPhonu in iPadu (`python3`, `python3-linux` in Cove `node`). Na računalniku ali v Linuxovem `node-linux` sproži napako `needs-app`. Drugi programi Linux lahko uporabljajo `cove call`.

<a id="errors"></a>

## Napake

Klic, ki ne uspe, sproži `cove.CoveError` v Pythonu in `CoveError` v Node. V terminalu `cove call` izpiše `cove: <code>: <message>`. Napaka ima `code`, sporočilo in `retryable`, ki pove, ali bi ponovni poskus pozneje lahko uspel.

| Koda | Kaj se je zgodilo | Ponovljivo |
| --- | --- | --- |
| `permission-denied` | Uporabnik tega ni dovolil (sistemsko dovoljenje ali dostop iz terminala). | ne |
| `needs-foreground` | Potrebuje odprt Cove na zaslonu, pa ni odprt (gumb gradnika, zagon Bližnjic v ozadju). | da |
| `capability-unavailable` | Ta naprava ali sistem tega ne zmore: ni kamere, starejši iOS, izklopljena Apple Intelligence, ni omrežja. | ne |
| `invalid-input` | Parameter manjka, ima napačno vrsto ali vrednost, ki je ne more sprejeti. | ne |
| `busy` | Nekaj drugega ga trenutno uporablja. | da |
| `timeout` | Trajalo je dlje, kot metoda dovoljuje. Cove je klic ustavil. | da |
| `cancelled` | Program ga je ustavil: Ctrl+C ali pa se je program prej končal. | ne |
| `unknown-method` | V tem Cove ni take metode. Posodobite Cove ali preverite ime. | ne |
| `native-error` | iOS je sporočil napako. Sporočilo pove, kaj je bilo narobe. | ne |
| `needs-app` | Modul teče zunaj aplikacije Cove. | ne |

Kaj storiti pri vsaki od njih, po domače: [Ko gre kaj narobe](troubleshooting.md).

Uporabnik, ki prekliče, ni napaka. Ko nekdo tapne Prekliči v pogovornem oknu, zapre izbirnik ali list za deljenje, klic vrne `None` v Pythonu in `null` v Node. Vedno preverite to vrednost.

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

## Preklic s Ctrl+C

Pritisnite Ctrl+C v terminalu, medtem ko klic čaka, in klic se prav tako prekliče: odprto pogovorno okno se zapre, govor se ustavi, spletna stran se neha nalagati. V Pythonu dobite običajen `KeyboardInterrupt`. `cove call` se konča s 130. Ko se program Node konča, se njegovi nedokončani klici prekličejo.

Vsaka metoda ima tudi časovno omejitev. Ko poteče, Cove prekliče klic in ta ne uspe z napako `timeout`. Pogovorna okna in izbirniki čakajo do deset minut; večina drugih klicev 30 sekund. Referenca navaja omejitev za vsako metodo.

## Dovoljenja

Metode, ki berejo osebne podatke ali uporabljajo strojno opremo, prvič potrebujejo sistemsko dovoljenje: Koledarji, Opomniki, Stiki, Lokacija, Fotografije, Kamera, Mikrofon, Prepoznavanje govora, Obvestila, Gibanje in telesna pripravljenost, Bluetooth, Zdravje in Alarmi. Referenca pove, katero dovoljenje potrebuje posamezna metoda.

- Prvi klic prikaže sistemsko vprašanje. Ta prvi klic izvedite z odprtim Cove na zaslonu, na primer tako, da skript enkrat zaženete iz urejevalnika.
- Če uporabnik reče ne, klici ne uspejo z `permission-denied`. Uporabnik to spremeni v Nastavitve › Aplikacije › Cove.
- Nekatera področja imajo metodo, ki samo vpraša, na primer `pim.calendar.requestAccess`. Ne potrebujete je: vsak klic vpraša, ko je treba.

Skripti v Cove so vaši, zato Cove ne sprašuje znova za vsak skript. iOS se odloči enkrat za ves Cove.

### Enkratna odobritev terminala

V terminalu Cove lahko teče kateri koli program Linux, vključno s paketi, ki ste jih namestili. Zato vas Cove prvič, ko program v terminalu (`cove call` ali program, ki ga zažene) prebere eno vrsto osebnih podatkov, na primer vaš koledar ali lokacijo, vpraša: "Allow terminal programs to use calendar?". Vaš odgovor se shrani za to vrsto podatkov.

- Programi v Cove Python in Cove Node (`python3`, `node`, gumb Run) tega ne potrebujejo; potrebujejo ga le drugi programi v terminalu.
- Svoje odgovore si oglejte z `cove call app.terminalAccess.list`. Pozabite jih z `cove call app.terminalAccess.reset`, da vas bo znova vprašalo.
- Če ste rekli ne, klic ne uspe z `permission-denied`. Vprašanje potrebuje Cove na zaslonu; brez njega klic ne uspe z `needs-foreground`.

<a id="foreground-and-background"></a>

## Ospredje in ozadje

Nekatere metode nekaj prikažejo na zaslonu: pogovorna okna, sezname, izbirnike, list za deljenje, kamero, predoglede datotek. Nekatere potrebujejo Cove na zaslonu iz drugih razlogov, na primer za trenutno lokacijo. Delujejo le, dokler je Cove odprt na zaslonu.

Skripti lahko tečejo tudi brez okna: iz dejanja Bližnjic, ki ne odpre Cove, iz gumba na gradniku na začetnem zaslonu, iz skripta za osvežitev gradnika. Tam te metode ne uspejo z `needs-foreground`. Vse drugo deluje: obvestila, koledar (ko je dovoljen), pisanje v odložišče, Veriga ključev, datoteke, spletne strani zunaj pogleda, gradniki.

Preverite pred klicem. `app.capabilities.get` za vsako metodo vrne, ali jo je mogoče uporabiti tukaj in zdaj ter zakaj ne:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Razlog je `device` (ta naprava tega nima), `os` (potrebuje novejši iOS), `needs-foreground` (Cove ni na zaslonu) ali `entry` (ta način zagona tega ne more uporabiti). Iz terminala `cove methods` prikaže isti seznam.

<a id="files-and-paths"></a>

## Datoteke in poti

Datoteke, ki jih SDK ustvari za vas, gredo v `~/Cove SDK/<kind>`: mapo Cove SDK v domači mapi terminala (`~`), ki jo Linux vedno ima, ne glede na to, katero mapo ima odprto urejevalnik. Je znotraj aplikacije, zato je aplikacija Datoteke ne prikaže: če želite datoteko obdržati, jo premaknite v mapo Cove ali v projekt ali pa dovolite uporabniku, da jo shrani z `data.fileExport.save`. Na primer:

- `Photos`: fotografije, ki ste jih izbrali, ali najnovejše iz vaše knjižnice.
- `Camera`: fotografije in videoposnetki, ki ste jih posneli.
- `Scans`: optično prebrane strani dokumentov.
- `Imports`: datoteke, ki ste jih izbrali s sistemskim izbirnikom datotek.
- `Clipboard`: slike iz odložišča.
- `Recordings`: zvok, ki ste ga posneli.

Posnetki zaslona spletnih strani (`web.screenshot`) tam prav tako dobijo mapo. Metode vrnejo polno pot vsake datoteke. Ista pot deluje v Cove Python, Cove Node in terminalu, ne glede na to, katero mapo imate odprto. Te datoteke premaknite ali izbrišite, ko jih ne potrebujete več.

Ko metodi podate pot do datoteke:

- Najvarnejše so polne poti: `os.path.abspath("notes.txt")` v Pythonu, `path.resolve('notes.txt')` v Node.
- Parametri, katerih vrsta je v referenci `path`, jemljejo relativno pot glede na trenutno mapo programa (trenutno mapo terminala za `cove call`).
- Drugi parametri za datoteke berejo relativno pot glede na mapo Cove (Dokumenti), na primer `Scripts/water.py`. Skripti, poimenovani z gumbom gradnika, obvestilom ali povezavo `cove://run`, delujejo na enak način.
- Iz terminala mora biti datoteka v mapi, ki jo je odprl Cove (na primer lastna mapa Cove ali projekt, ki ste ga odprli), ne le znotraj Linuxa (na primer `/tmp`). Domača mapa `~` prav tako deluje, kjer so zgornje datoteke.

## Od kod je prišel zagon

Vaši skripti se lahko zaženejo zunaj urejevalnika: s povezave, gumba gradnika na začetnem zaslonu, tapnjenega obvestila ali Bližnjic. Skript izve, kako se je začel, v `cove.context` (Python) ali `context` (Node). Prebere se iz spremenljivke okolja `COVE_CONTEXT`, zato jo lahko berejo tudi programi v drugih jezikih. Ko skript zaženete ročno, je prazna.

| `source` | Začeto z | Druga polja |
| --- | --- | --- |
| `link` | povezavo `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | povezavo `cove://x-callback-url/run?script=...` iz druge aplikacije | `url`, `input` |
| `notification` | tapom na obvestilo, poslano z `run` | `notification`: `{ id, action }` |
| `widget` | gumbom gradnika ali njegovim skriptom za osvežitev | `widget`, `action` (`button` ali `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Povezave:

- `cove://run?script=Scripts/report.py&arg=today` zažene skript v novem terminalu, da vidite njegov izhod. Ponovite `arg` za več argumentov; prispejo kot `sys.argv[1:]` ali `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` ga zažene brez okna in odpre `x-success` z `result=<output>` (`x-error` z `errorMessage=`, ko ne uspe). Uporabljajo ga lahko aplikacije, ki podpirajo x-callback-url.
- Ko povezava prvič poimenuje skript, Cove vpraša, ali naj ga zažene. "Vedno dovoli" si ta skript zapomni.

Iz Bližnjic dejanja aplikacije Cove Run Shell Command, Run Python Code in Run Python Script zaženejo vaš skript brez odpiranja Cove. Skript prebere vhod bližnjice s `shortcuts.getInput` in nastavi rezultat dejanja s `shortcuts.setOutput`. Glejte [vodnik za Bližnjice](guides/shortcuts.md).

## Preverjanje, kaj deluje

- `cove methods` v terminalu našteje vsako metodo in ali jo je mogoče uporabiti zdaj.
- `app.capabilities.get` poda enako v skriptu, skupaj z različico SDK in različico sistema.
- Vsak vnos v referenci metode pove, kje deluje, katero dovoljenje potrebuje, kakšna je časovna omejitev in katera različica Cove jo je dodala.

Za ljudi, ki delajo na samem Cove: SDK ima samopreverjanje v `sdk/tests` izvorne kode Cove. V simulatorju zažene vsako metodo, ki jo lahko, v Pythonu, Node in terminalu ter našteje preverjanja, ki jih lahko opravi le človek.

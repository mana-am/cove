# Koncepti

Ova stranica objašnjava kako Cove SDK radi: kako poziv putuje, što može poći po zlu, koje su dozvole potrebne, što radi u pozadini i gdje idu datoteke. Pročitajte je jednom; vodiči i referenca nadovezuju se na nju.

## Kako poziv radi

Svaka metoda ima jedno puno ime, kao što je `pim.calendar.getEvents`. Cove čuva jednu tablicu tih metoda. Python, Node i terminal pristupaju istoj tablici, pa se ista metoda svugdje ponaša na isti način.

- **Python** (Cove Python: `python3` u Coveovu terminalu, gumb Pokreni, bilježnice, radnje u Prečacima): `import cove`. Poziv čeka dok ne završi i vraća rezultat. Imena koriste donje crte (`cove.pim.calendar.get_events`), a svaki je parametar imenovan (`start_date="2026-12-15"`). Dok poziv čeka, druge Python niti nastavljaju s radom.
- **Node** (Cove Node: `node` u Coveovu terminalu i gumb Pokreni): `import { pim } from 'cove'` ili `const { pim } = require('cove')`. Poziv vraća Promise. Imena koriste camelCase, a parametri su jedan objekt (`{ startDate: '2026-12-15' }`).
- **Terminal**: `cove call <method> '<json>'` ispisuje rezultat kao JSON, spreman za `jq`; kada je rezultat null (odustajanje, ništa nije pronađeno), ne ispisuje ništa, pa vam `[ -z "$answer" ]` to pokazuje. Radi iz bilo kojeg jezika i bilo kojeg Linux programa. Završava s 0 kada je poziv uspio, 1 kada nije uspio, 2 kada su naziv metode ili parametri pogrešni i 130 nakon Ctrl+C. Dvije kratke naredbe: `cove notify "Title" "Text"` i `cove methods`.

Parametri i rezultati su JSON, jednostavan način zapisivanja podataka kao teksta: tekst, brojevi, true i false, popisi i objekti. Datumi su tekst u formatu ISO 8601, kao što je `2026-12-15` ili `2026-12-15T09:30` (lokalno vrijeme bez vremenske zone).

Najčešće korištene metode imaju kratka imena u Pythonu i Nodeu: `cove.notify`, `cove.speak`, `cove.copy` i `cove.paste`.

Modul `cove` dolazi uz Cove i uvijek odgovara aplikaciji. Nemojte pokretati `pip install` ili `npm install` za paket pod nazivom `cove`; Coveov vlastiti modul ionako se prvi pronalazi. Ako je vaš Cove noviji od metode koja vam treba u modulu, pozovite je po imenu: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` u Pythonu, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` u Nodeu.

Modul radi samo unutar aplikacije Cove na iPhoneu i iPadu (`python3`, `python3-linux` i Cove `node`). Na računalu ili u Linuxovom `node-linux` pokreće grešku `needs-app`. Ostali Linux programi mogu koristiti `cove call`.

<a id="errors"></a>

## Greške

Poziv koji ne uspije pokreće `cove.CoveError` u Pythonu i `CoveError` u Nodeu. U terminalu `cove call` ispisuje `cove: <code>: <message>`. Greška ima `code`, poruku i `retryable`, što govori može li ponovni pokušaj kasnije uspjeti.

| Kod | Što se dogodilo | Ponovljivo |
| --- | --- | --- |
| `permission-denied` | Korisnik to nije dopustio (dozvola sustava ili pristup terminalu). | ne |
| `needs-foreground` | Potrebno je da Cove bude otvoren na zaslonu, a nije (gumb widgeta, pokretanje Prečaca u pozadini). | da |
| `capability-unavailable` | Ovaj uređaj ili sustav to ne može: nema kamere, stariji iOS, Apple Intelligence isključen, nema mreže. | ne |
| `invalid-input` | Nedostaje parametar, ima pogrešan tip ili vrijednost koju ne može prihvatiti. | ne |
| `busy` | Nešto drugo to trenutačno koristi. | da |
| `timeout` | Trajalo je dulje nego što metoda dopušta. Cove je zaustavio poziv. | da |
| `cancelled` | Program je zaustavio poziv: Ctrl+C ili je program prvi završio. | ne |
| `unknown-method` | Nema takve metode u ovoj verziji aplikacije Cove. Ažurirajte Cove ili provjerite naziv. | ne |
| `native-error` | iOS je prijavio grešku. Poruka govori o čemu se radi. | ne |
| `needs-app` | Modul se izvodi izvan aplikacije Cove. | ne |

Što učiniti za svaku od njih, jednostavnim riječima: [Kada nešto pođe po zlu](troubleshooting.md).

Korisnik koji odustane nije greška. Kada netko dodirne Odustani u dijaloškom okviru, zatvori birač ili list za dijeljenje, poziv vraća `None` u Pythonu i `null` u Nodeu. Uvijek to provjerite.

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

## Odustajanje pomoću Ctrl+C

Pritisnite Ctrl+C u terminalu dok poziv čeka i poziv se također otkazuje: otvoreni dijaloški okvir se zatvara, govor se zaustavlja, web-stranica se prestaje učitavati. U Pythonu dobivate uobičajeni `KeyboardInterrupt`. `cove call` završava s 130. Kada Node program završi, njegovi nedovršeni pozivi se otkazuju.

Svaka metoda ima i vremensko ograničenje. Kada istekne, Cove otkazuje poziv i on ne uspijeva s greškom `timeout`. Dijaloški okviri i birači čekaju do deset minuta; većina drugih poziva 30 sekundi. Referenca navodi ograničenje za svaku metodu.

## Dozvole

Metode koje čitaju osobne podatke ili koriste hardver trebaju dozvolu sustava pri prvom pokretanju: Kalendari, Podsjetnici, Kontakti, Lokacija, Fotografije, Kamera, Mikrofon, Prepoznavanje govora, Obavijesti, Kretanje i kondicija, Bluetooth, Zdravlje i Alarmi. Referenca navodi koju dozvolu svaka metoda treba.

- Prvi poziv prikazuje upit sustava. Taj prvi poziv izvršite dok je Cove otvoren na zaslonu, na primjer tako da skriptu jednom pokrenete iz uređivača.
- Ako korisnik odbije, pozivi ne uspijevaju s greškom `permission-denied`. Korisnik to mijenja u Postavke › Aplikacije › Cove.
- Neka područja imaju metodu koja samo traži dozvolu, kao što je `pim.calendar.requestAccess`. Ne treba vam: svaki poziv pita kada je potrebno.

Skripte u aplikaciji Cove su vaše, pa Cove ne pita ponovno za svaku skriptu. iOS odlučuje jednom za cijeli Cove.

### Jednokratno odobrenje terminala

Bilo koji Linux program može se izvoditi u Coveovu terminalu, uključujući pakete koje ste instalirali. Zato prvi put kada terminalski program (`cove call` ili program koji ga pokreće) čita jednu vrstu osobnih podataka, kao što su vaš kalendar ili vaša lokacija, Cove vas pita: "Allow terminal programs to use calendar?". Vaš se odgovor sprema za tu vrstu podataka.

- Programi u Cove Pythonu i Cove Nodeu (`python3`, `node`, gumb Pokreni) to ne trebaju; trebaju samo drugi terminalski programi.
- Pogledajte svoje odgovore pomoću `cove call app.terminalAccess.list`. Zaboravite ih pomoću `cove call app.terminalAccess.reset` kako bi vas ponovno pitalo.
- Ako ste odbili, poziv ne uspijeva s greškom `permission-denied`. Pitanje zahtijeva da Cove bude na zaslonu; bez toga poziv ne uspijeva s greškom `needs-foreground`.

<a id="foreground-and-background"></a>

## Prednji i pozadinski rad

Neke metode prikazuju nešto na zaslonu: dijaloške okvire, popise, birače, list za dijeljenje, kameru, preglede datoteka. Nekima je Cove potreban na zaslonu iz drugih razloga, kao što je trenutačna lokacija. One rade samo dok je Cove otvoren na zaslonu.

Skripte se mogu izvoditi i bez prozora: iz radnje u Prečacima koja ne otvara Cove, s gumba na widgetu početnog zaslona, iz skripte za osvježavanje widgeta. Ondje te metode ne uspijevaju s greškom `needs-foreground`. Sve ostalo radi: obavijesti, kalendar (nakon što je dopušten), pisanje u međuspremnik, Privjesak ključeva, datoteke, web-stranice izvan pogleda, widgeti.

Provjerite prije poziva. `app.capabilities.get` za svaku metodu vraća može li se koristiti ovdje i sada te zašto ne:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Razlog je `device` (ovaj uređaj to nema), `os` (potreban je noviji iOS), `needs-foreground` (Cove nije na zaslonu) ili `entry` (ovaj način pokretanja to ne može koristiti). Iz terminala `cove methods` prikazuje isti popis.

<a id="files-and-paths"></a>

## Datoteke i putanje

Datoteke koje SDK stvara za vas idu u `~/Cove SDK/<kind>`: mapu Cove SDK u početnoj mapi terminala (`~`), koju Linux uvijek ima, bez obzira na to koja je mapa otvorena u uređivaču. Nalazi se unutar aplikacije, pa je aplikacija Datoteke ne prikazuje: da biste sačuvali datoteku, premjestite je u mapu aplikacije Cove ili projekt ili dopustite korisniku da je spremi pomoću `data.fileExport.save`. Na primjer:

- `Photos`: fotografije koje ste odabrali ili najnovije iz vaše medijateke.
- `Camera`: fotografije i videozapisi koje ste snimili.
- `Scans`: skenirane stranice dokumenata.
- `Imports`: datoteke koje ste odabrali putem birača datoteka sustava.
- `Clipboard`: slike iz međuspremnika.
- `Recordings`: zvuk koji ste snimili.

Snimke zaslona web-stranica (`web.screenshot`) također dobivaju svoju mapu ondje. Metode vraćaju punu putanju svake datoteke. Ista putanja radi u Cove Pythonu, Cove Nodeu i terminalu, bez obzira na to koju ste mapu otvorili. Premjestite ili izbrišite te datoteke kada vam više ne trebaju.

Kada metodi dajete putanju datoteke:

- Pune putanje su najsigurnije: `os.path.abspath("notes.txt")` u Pythonu, `path.resolve('notes.txt')` u Nodeu.
- Parametri čiji je tip `path` u referenci uzimaju relativnu putanju kao relativnu u odnosu na trenutačnu mapu programa (trenutačnu mapu terminala za `cove call`).
- Ostali parametri datoteka čitaju relativnu putanju kao relativnu u odnosu na mapu aplikacije Cove (Documents), kao što je `Scripts/water.py`. Skripte imenovane gumbom widgeta, obavijesti ili poveznicom `cove://run` rade na isti način.
- Iz terminala datoteka mora biti u mapi koju je Cove otvorio (kao što je vlastita mapa aplikacije Cove ili projekt koji ste otvorili), a ne samo unutar Linuxa (kao što je `/tmp`). Početna mapa `~` također radi, a ondje se nalaze gore navedene datoteke.

## Odakle je pokretanje došlo

Vaše skripte mogu se pokrenuti izvan uređivača: putem poveznice, gumba widgeta na početnom zaslonu, dodirnute obavijesti ili Prečaca. Skripta saznaje kako je pokrenuta u `cove.context` (Python) ili `context` (Node). Čita se iz varijable okruženja `COVE_CONTEXT`, pa je mogu čitati i programi u drugim jezicima. Kada skriptu pokrenete ručno, prazna je.

| `source` | Pokrenuto pomoću | Ostala polja |
| --- | --- | --- |
| `link` | poveznice `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | poveznice `cove://x-callback-url/run?script=...` iz druge aplikacije | `url`, `input` |
| `notification` | dodirivanja obavijesti poslane s `run` | `notification`: `{ id, action }` |
| `widget` | gumba widgeta ili njegove skripte za osvježavanje | `widget`, `action` (`button` ili `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Poveznice:

- `cove://run?script=Scripts/report.py&arg=today` pokreće skriptu u novom terminalu, pa vidite njezin izlaz. Ponovite `arg` za više argumenata; stižu kao `sys.argv[1:]` ili `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` pokreće je bez prozora i otvara `x-success` s `result=<output>` (`x-error` s `errorMessage=` kada ne uspije). Aplikacije koje podržavaju x-callback-url mogu je koristiti.
- Prvi put kada poveznica imenuje skriptu, Cove pita treba li je pokrenuti. "Always Allow" pamti tu skriptu.

Iz Prečaca, Coveove radnje Pokreni naredbu ljuske, Pokreni Python kod i Pokreni Python skriptu pokreću vašu skriptu bez otvaranja aplikacije Cove. Skripta čita ulaz prečaca pomoću `shortcuts.getInput` i postavlja rezultat radnje pomoću `shortcuts.setOutput`. Pogledajte [vodič za Prečace](guides/shortcuts.md).

## Provjera što radi

- `cove methods` u terminalu navodi svaku metodu i može li se sada koristiti.
- `app.capabilities.get` daje isto u skripti, s verzijom SDK-a i verzijom sustava.
- Svaki unos u referenci metode navodi gdje radi, koju dozvolu treba, vremensko ograničenje i verziju aplikacije Cove koja ju je dodala.

Za one koji rade na samoj aplikaciji Cove: SDK ima samoprovjeru u `sdk/tests` izvornog koda aplikacije Cove. Pokreće svaku metodu koju može u Pythonu, Nodeu i terminalu, u simulatoru, i navodi provjere koje može obaviti samo osoba.

# Koncepti

Ova stranica objašnjava kako Cove SDK radi: kako poziv putuje, šta može poći po zlu, koje dozvole su mu potrebne, šta radi u pozadini i gdje idu datoteke. Pročitajte je jednom; vodiči i referenca se nadovezuju na nju.

## Kako poziv radi

Svaka metoda ima jedno puno ime, kao što je `pim.calendar.getEvents`. Cove čuva jednu tabelu ovih metoda. Python, Node i terminal svi pristupaju istoj tabeli, tako da se ista metoda svuda ponaša na isti način.

- **Python** (Cove Python: `python3` u Coveovom terminalu, dugme Pokreni, bilježnice, radnje Prečica): `import cove`. Poziv čeka dok se ne završi i vraća rezultat. Imena koriste donje crte (`cove.pim.calendar.get_events`) i svaki parametar je imenovan (`start_date="2026-12-15"`). Dok poziv čeka, druge Python niti nastavljaju raditi.
- **Node** (Cove Node: `node` u Coveovom terminalu i dugme Pokreni): `import { pim } from 'cove'` ili `const { pim } = require('cove')`. Poziv vraća Promise. Imena koriste camelCase, a parametri su jedan objekat (`{ startDate: '2026-12-15' }`).
- **Terminal**: `cove call <method> '<json>'` ispisuje rezultat kao JSON, spreman za `jq`; kada je rezultat null (Otkaži, ništa nije pronađeno), ne ispisuje ništa, tako da vam `[ -z "$answer" ]` to pokazuje. Radi iz bilo kojeg jezika i bilo kojeg Linux programa. Završava sa 0 kada je poziv uspio, 1 kada nije uspio, 2 kada su ime metode ili parametri pogrešni, i 130 nakon Ctrl+C. Dvije kratke naredbe: `cove notify "Title" "Text"` i `cove methods`.

Parametri i rezultati su JSON, jednostavan način za pisanje podataka kao teksta: tekst, brojevi, true i false, liste i objekti. Datumi su ISO 8601 tekst, kao što je `2026-12-15` ili `2026-12-15T09:30` (lokalno vrijeme bez zone).

Najčešće korištene metode imaju kratka imena u Pythonu i Nodeu: `cove.notify`, `cove.speak`, `cove.copy` i `cove.paste`.

Modul `cove` dolazi uz Cove i uvijek odgovara aplikaciji. Nemojte raditi `pip install` ili `npm install` za paket pod nazivom `cove`; Coveov vlastiti se ionako prvi pronalazi. Ako je vaš Cove noviji od metode koja vam treba u modulu, pozovite je po imenu: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` u Pythonu, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` u Nodeu.

Modul radi samo unutar Covea na iPhoneu i iPadu (`python3`, `python3-linux` i Cove `node`). Na računaru, ili u Linuxovom `node-linux`, podiže grešku `needs-app`. Drugi Linux programi mogu koristiti `cove call`.

<a id="errors"></a>

## Greške

Poziv koji ne uspije podiže `cove.CoveError` u Pythonu i `CoveError` u Nodeu. U terminalu, `cove call` ispisuje `cove: <code>: <message>`. Greška ima `code`, poruku i `retryable`, što govori da li bi ponovni pokušaj kasnije mogao uspjeti.

| Kod | Šta se desilo | Ponovljivo |
| --- | --- | --- |
| `permission-denied` | Korisnik to nije dozvolio (sistemska dozvola ili pristup terminalu). | ne |
| `needs-foreground` | Zahtijeva da Cove bude otvoren na ekranu, a nije (dugme widgeta, pokretanje Prečica u pozadini). | da |
| `capability-unavailable` | Ovaj uređaj ili sistem to ne može uraditi: nema kamere, stariji iOS, Apple Intelligence isključen, nema mreže. | ne |
| `invalid-input` | Parametar nedostaje, ima pogrešan tip ili vrijednost koju ne može prihvatiti. | ne |
| `busy` | Nešto drugo ga trenutno koristi. | da |
| `timeout` | Trajalo je duže nego što metoda dozvoljava. Cove je zaustavio poziv. | da |
| `cancelled` | Program ga je zaustavio: Ctrl+C, ili se program prvi završio. | ne |
| `unknown-method` | Nema takve metode u ovom Coveu. Ažurirajte Cove ili provjerite ime. | ne |
| `native-error` | iOS je prijavio grešku. Poruka kaže o čemu se radi. | ne |
| `needs-app` | Modul se pokreće izvan Covea. | ne |

Šta uraditi za svaku od njih, jednostavnim riječima: [Kada nešto pođe po zlu](troubleshooting.md).

Korisnik koji otkaže nije greška. Kada neko dodirne Otkaži u dijalogu, zatvori birač ili list za dijeljenje, poziv vraća `None` u Pythonu i `null` u Nodeu. Uvijek to provjerite.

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

## Otkazivanje pomoću Ctrl+C

Pritisnite Ctrl+C u terminalu dok poziv čeka, i poziv se također otkazuje: otvoreni dijalog se zatvara, govor se zaustavlja, web stranica se prestaje učitavati. U Pythonu dobijate uobičajeni `KeyboardInterrupt`. `cove call` završava sa 130. Kada se Node program završi, njegovi nedovršeni pozivi se otkazuju.

Svaka metoda također ima vremensko ograničenje. Kada istekne, Cove otkazuje poziv i on ne uspijeva sa `timeout`. Dijalozi i birači čekaju do deset minuta; većina drugih poziva 30 sekundi. Referenca navodi ograničenje svake metode.

## Dozvole

Metode koje čitaju lične podatke ili koriste hardver trebaju sistemsku dozvolu prvi put: Kalendari, Podsjetnici, Kontakti, Lokacija, Fotografije, Kamera, Mikrofon, Prepoznavanje govora, Obavijesti, Kretanje i kondicija, Bluetooth, Zdravlje i Alarmi. Referenca kaže koja dozvola je potrebna svakoj metodi.

- Prvi poziv prikazuje sistemski upit. Napravite taj prvi poziv dok je Cove otvoren na ekranu, na primjer tako što ćete jednom pokrenuti skriptu iz uređivača.
- Ako korisnik kaže ne, pozivi ne uspijevaju sa `permission-denied`. Korisnik to mijenja u Postavke › Aplikacije › Cove.
- Neke oblasti imaju metodu koja samo pita, kao što je `pim.calendar.requestAccess`. Ne treba vam: svaki poziv pita kada je potrebno.

Skripte u Coveu su vaše, tako da Cove ne pita ponovo za svaku skriptu. iOS odlučuje jednom za cijeli Cove.

### Jednokratno odobrenje terminala

Bilo koji Linux program može raditi u Coveovom terminalu, uključujući pakete koje ste instalirali. Zato prvi put kada terminalski program (`cove call` ili program koji ga pokreće) čita jednu vrstu ličnih podataka, kao što su vaš kalendar ili vaša lokacija, Cove vas pita: "Allow terminal programs to use calendar?". Vaš odgovor se čuva za tu vrstu podataka.

- Programi u Cove Pythonu i Cove Nodeu (`python3`, `node`, dugme Pokreni) ne trebaju ovo; samo drugi terminalski programi trebaju.
- Pogledajte svoje odgovore pomoću `cove call app.terminalAccess.list`. Zaboravite ih pomoću `cove call app.terminalAccess.reset`, tako da vas ponovo pita.
- Ako ste rekli ne, poziv ne uspijeva sa `permission-denied`. Pitanje zahtijeva Cove na ekranu; bez njega poziv ne uspijeva sa `needs-foreground`.

<a id="foreground-and-background"></a>

## Prednji plan i pozadina

Neke metode prikazuju nešto na ekranu: dijaloge, liste, birače, list za dijeljenje, kameru, preglede datoteka. Nekima je Cove potreban na ekranu iz drugih razloga, kao što je trenutna lokacija. One rade samo dok je Cove otvoren na ekranu.

Skripte se također mogu pokretati bez prozora: iz radnje Prečica koja ne otvara Cove, sa dugmeta na widgetu početnog ekrana, iz skripte za osvježavanje widgeta. Tamo te metode ne uspijevaju sa `needs-foreground`. Sve ostalo radi: obavijesti, kalendar (jednom kada je dozvoljen), pisanje u međumemoriju, Privjesak ključeva, datoteke, web stranice izvan vidokruga, widgeti.

Provjerite prije nego što pozovete. `app.capabilities.get` vraća, za svaku metodu, da li se može koristiti ovdje i sada i zašto ne:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Razlog je `device` (ovaj uređaj to nema), `os` (zahtijeva noviji iOS), `needs-foreground` (Cove nije na ekranu) ili `entry` (ovaj način pokretanja to ne može koristiti). Iz terminala, `cove methods` prikazuje istu listu.

<a id="files-and-paths"></a>

## Datoteke i putanje

Datoteke koje SDK pravi za vas idu u `~/Cove SDK/<kind>`: folder Cove SDK u početnom folderu terminala (`~`), koji Linux uvijek ima, bez obzira koji folder uređivač ima otvoren. Nalazi se unutar aplikacije, tako da ga aplikacija Datoteke ne prikazuje: da biste sačuvali datoteku, premjestite je u Coveov folder ili projekat, ili pustite korisnika da je sačuva pomoću `data.fileExport.save`. Na primjer:

- `Photos`: fotografije koje ste odabrali, ili najnovije iz vaše biblioteke.
- `Camera`: fotografije i videozapisi koje ste snimili.
- `Scans`: skenirane stranice dokumenata.
- `Imports`: datoteke koje ste odabrali sistemskim biračem datoteka.
- `Clipboard`: slike iz međumemorije.
- `Recordings`: zvuk koji ste snimili.

Snimci ekrana web stranica (`web.screenshot`) također dobijaju folder tamo. Metode vraćaju punu putanju svake datoteke. Ista putanja radi u Cove Pythonu, Cove Nodeu i terminalu, bez obzira koji folder imate otvoren. Premjestite ili izbrišite ove datoteke kada vam više ne budu potrebne.

Kada metodi dajete putanju datoteke:

- Pune putanje su najsigurnije: `os.path.abspath("notes.txt")` u Pythonu, `path.resolve('notes.txt')` u Nodeu.
- Parametri čiji je tip `path` u referenci uzimaju relativnu putanju kao relativnu u odnosu na trenutni folder programa (trenutni folder terminala za `cove call`).
- Ostali parametri datoteka čitaju relativnu putanju kao relativnu u odnosu na Coveov folder (Documents), kao što je `Scripts/water.py`. Skripte imenovane dugmetom widgeta, obavijesti ili `cove://run` linkom rade na isti način.
- Iz terminala, datoteka mora biti u folderu koji je Cove otvorio (kao što je Coveov vlastiti folder ili projekat koji ste otvorili), a ne samo unutar Linuxa (kao što je `/tmp`). Početni folder `~` također radi, gdje se i nalaze gore navedene datoteke.

## Odakle je pokretanje došlo

Vaše skripte se mogu pokrenuti izvan uređivača: link, dugme widgeta na početnom ekranu, dodirnuta obavijest ili Prečice. Skripta saznaje kako je pokrenuta u `cove.context` (Python) ili `context` (Node). Čita se iz varijable okruženja `COVE_CONTEXT`, tako da je mogu čitati i programi u drugim jezicima. Kada skriptu pokrenete ručno, ona je prazna.

| `source` | Pokrenuto pomoću | Ostala polja |
| --- | --- | --- |
| `link` | `cove://run?script=...` linka | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run?script=...` linka iz druge aplikacije | `url`, `input` |
| `notification` | dodira na obavijest poslanu sa `run` | `notification`: `{ id, action }` |
| `widget` | dugmeta widgeta, ili njegove skripte za osvježavanje | `widget`, `action` (`button` ili `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Linkovi:

- `cove://run?script=Scripts/report.py&arg=today` pokreće skriptu u novom terminalu, tako da vidite njen izlaz. Ponovite `arg` za više argumenata; oni stižu kao `sys.argv[1:]` ili `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` pokreće je bez prozora i otvara `x-success` sa `result=<output>` (`x-error` sa `errorMessage=` kada ne uspije). Aplikacije koje podržavaju x-callback-url mogu to koristiti.
- Prvi put kada link imenuje skriptu, Cove pita da li da je pokrene. "Always Allow" pamti tu skriptu.

Iz Prečica, Coveove radnje Pokreni Shell naredbu, Pokreni Python kod i Pokreni Python skriptu pokreću vašu skriptu bez otvaranja Covea. Skripta čita ulaz prečice pomoću `shortcuts.getInput` i postavlja rezultat radnje pomoću `shortcuts.setOutput`. Pogledajte [vodič za Prečice](guides/shortcuts.md).

## Provjera šta radi

- `cove methods` u terminalu navodi svaku metodu i da li se sada može koristiti.
- `app.capabilities.get` daje isto u skripti, sa verzijom SDK-a i verzijom sistema.
- Svaki unos u referenci metode kaže gdje radi, koju dozvolu treba, svoje vremensko ograničenje i verziju Covea koja ga je dodala.

Za ljude koji rade na samom Coveu: SDK ima samotestiranje u `sdk/tests` Coveovog izvornog koda. Pokreće svaku metodu koju može u Pythonu, Nodeu i terminalu, u simulatoru, i navodi provjere koje samo osoba može napraviti.

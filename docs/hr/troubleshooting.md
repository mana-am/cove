# Kad nešto pođe po zlu

Pronađite poruku koju ste vidjeli u nastavku. Svaki dio jednostavnim riječima objašnjava što ona znači i što možete učiniti.

## Brzi pregled grešaka

Kad poziv ne uspije, vaša se skripta zaustavlja s greškom koja ima kratak kod. Python i Node prikazuju `CoveError`, a terminal ispisuje `cove: <code>: <message>`.

| Kod | Što znači | Što učiniti |
| --- | --- | --- |
| `permission-denied` | Vi (ili osoba koja koristi skriptu) odbili ste dopuštenje. | Uključite ga u Postavke › Aplikacije › Cove. [Više](#permission-denied) |
| `needs-foreground` | Metoda prikazuje nešto na zaslonu, ali Cove nije otvoren. | Otvorite Cove i pokrenite je tamo. [Više](#needs-foreground) |
| `capability-unavailable` | Ovaj uređaj ili verzija sustava iOS to ne može učiniti. | Provjerite pomoću `cove methods`. [Više](#capability-unavailable) |
| `timeout` | Trajalo je predugo, pa je Cove zaustavio poziv. | Pokušajte ponovno ili mu dajte više vremena. [Više](#timeout) |
| `invalid-input` | Vrijednost koju ste naveli nedostaje, pogrešno je napisana ili je pogrešne vrste. | Usporedite sa stranicom metode u referenci. [Više](#invalid-input) |
| `busy` | Nešto drugo to trenutačno koristi. | Pričekajte trenutak i pokušajte ponovno. |
| `cancelled` | Program je zaustavio poziv: Ctrl+C ili je završio prvi. | U okruženju Node upotrijebite `await` za svaki poziv. |
| `unknown-method` | Ova verzija aplikacije Cove nema tu metodu. | Provjerite pravopis ili ažurirajte Cove. |
| `native-error` | iOS je prijavio problem. | Pročitajte poruku: u njoj piše što je iOS rekao. |
| `needs-app` | Skripta se izvodi izvan aplikacije Cove. | Pokrenite je u aplikaciji Cove. [Više](#needs-app) |

Dodir na Odustani u dijaloškom okviru ili alatu za odabir nije greška. Poziv vraća `None` u jeziku Python i `null` u okruženju Node, pa provjerite tu vrijednost.

<a id="permission-denied"></a>

## `permission-denied`: rekli ste ne

iOS pita jednom prije nego što Cove smije koristiti privatne podatke: vaše kalendare, podsjetnike, kontakte, fotografije, lokaciju, kameru, mikrofon i slično. Ako ste dodirnuli Nemoj dopustiti, svaki sljedeći poziv ne uspijeva uz `permission-denied` i iOS više ne pita.

Da biste to popravili, otvorite aplikaciju Postavke, idite na **Aplikacije › Cove** i uključite dopuštenje. Zatim ponovno pokrenite skriptu.

> Dopuštenje se traži samo dok je Cove otvoren na zaslonu. Pokrenite novu skriptu jednom u aplikaciji Cove i odgovorite na pitanja prije nego što je pokrenete iz widgeta ili prečaca.

<a id="terminal-approval"></a>

## Terminal pita "Allow terminal programs to use …?"

U terminalu aplikacije Cove može se izvoditi bilo koji Linux program, uključujući programe koje ste sami instalirali. Zato vas prvi put kad neki program u terminalu pročita jednu vrstu privatnih podataka pomoću `cove call`, primjerice vaš kalendar, Cove pita jednom. Vaš se odgovor pamti za tu vrstu podataka.

- Skripte za Python i Node u aplikaciji Cove (`python3`, `node`, gumb Pokreni) ne pitaju. Pitaju samo drugi programi u terminalu.
- Pogledajte svoje odgovore: `cove call app.terminalAccess.list`.
- Predomislili ste se: `cove call app.terminalAccess.reset` zaboravlja sve odgovore, pa će vas sljedeći put ponovno pitati. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` zaboravlja samo jedan.

Ako ste rekli ne, poziv ne uspijeva uz `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove nije na zaslonu

Neke metode nešto prikazuju: upozorenja, popise, alate za odabir, kameru, list za dijeljenje. Nekima je Cove potreban na zaslonu iz drugih razloga, poput vaše trenutačne lokacije ili čitanja međuspremnika. One rade samo dok je Cove otvoren.

Skripte pokrenute s gumba widgeta, skripte za osvježavanje widgeta ili radnje u aplikaciji Prečaci koja ne otvara Cove izvode se bez prozora. Ondje te metode ne uspijevaju uz `needs-foreground`.

- Umjesto toga pokrenite skriptu u aplikaciji Cove, pomoću ▶ ili u terminalu.
- U aplikaciji Prečaci upotrijebite **Run Command in Cove**: ona prvo otvara Cove.
- Ili prvo provjerite i učinite nešto tiše, poput obavijesti. `app.capabilities.get` govori vam što trenutačno radi. Pogledajte [Prednji i pozadinski rad](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: ovaj uređaj to ne može učiniti

Metoda postoji, ali ovaj uređaj ili ova verzija sustava iOS ne mogu je izvršiti. Uobičajeni razlozi:

- Uređaju nedostaje hardver: iPad ne može čitati NFC oznake niti reproducirati haptičke uzorke, a simulator nema kameru.
- iOS je prestar: AI na uređaju (`ai.local`), prevođenje (`ai.translate`) i alarmi (`pim.alarm`) zahtijevaju iOS 26 ili noviji.
- Postavka je isključena: za AI na uređaju u Postavkama mora biti uključena značajka Apple Intelligence.
- Nema interneta: vrijeme i karte ga trebaju.

Upišite `cove methods` u terminal da biste vidjeli svaku metodu i radi li trenutačno na ovom uređaju. U skripti `app.capabilities.get` daje isti popis s razlogom. [Primjeri](examples.md) preskaču značajku koja nedostaje uz kratku poruku, pa možete kopirati način na koji to rade.

<a id="timeout"></a>

## `timeout`: trajalo je predugo

Svaka metoda ima vremensko ograničenje kako skripta nikad ne bi čekala zauvijek. Upozorenja i alati za odabir čekaju vas do deset minuta; većina ostalih poziva 30 sekundi. Stranica svake metode u referenci navodi njezino ograničenje.

- Pokušajte ponovno: spor internet ili zauzet uređaj čest su razlog.
- Web stranice (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` i preuzimanja s iCloud Drivea primaju parametar `timeout`: dajte im više sekundi.

<a id="invalid-input"></a>

## `invalid-input`: vrijednost je pogrešna

Parametar nedostaje, pogrešno je napisan ili je pogrešne vrste (tekst tamo gdje pripada broj). Prvo provjerite sljedeće:

- Nazivi: Python koristi podvlake (`start_date`), Node koristi camelCase u jednom objektu (`{ startDate }`), a terminal koristi iste nazive kao Node, u formatu JSON.
- Datumi su tekst poput `2026-12-15` ili `2026-12-15T09:30`.
- U terminalu stavite JSON u jednostruke navodnike: `cove call ui.toast '{"text":"Hi"}'`.

Poruka o grešci navodi naziv parametra. Stranica svake metode u [referenci](reference/index.md) navodi njezine parametre.

## Obavijesti se ne prikazuju

- Obavijesti su možda isključene za Cove. Provjerite Postavke › Aplikacije › Cove › Obavijesti ili pokrenite `cove call extension.notification.getStatus`.
- Fokus, poput Ne ometaj ili Spavanje, može ih sakriti.
- Obavijest s parametrom `delay` ili `date` stiže kasnije. `extension.notification.getPending` navodi one koje još čekaju.
- Ponovno slanje s istim `id` zamjenjuje prethodnu obavijest umjesto dodavanja nove.

<a id="files"></a>

## Gdje su moje datoteke?

Datoteke koje SDK stvara za vas, poput odabranih fotografija, skenova, snimki i snimki zaslona web stranica, spremaju se u mapu pod nazivom `Cove SDK` u početnoj mapi terminala: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` i tako dalje. Metode vraćaju punu stazu svake datoteke, a ta staza radi u jeziku Python, okruženju Node i terminalu.

Aplikacija Datoteke ne prikazuje ovu mapu. Da biste zadržali datoteku, premjestite je u mapu aplikacije Cove ili u projekt, ili dopustite korisniku da je spremi pomoću `data.fileExport.save`. Izbrišite datoteke koje vam više ne trebaju.

Kad metodi dajete stazu datoteke, puna staza je najsigurnija. Relativne staze objašnjene su u [Datoteke i staze](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app` ili "No module named cove"

Modul `cove` radi samo unutar aplikacije Cove na uređajima iPhone i iPad.

- Na računalu ne može raditi: nema uređaja s kojim bi razgovarao. Napišite skriptu na računalu, a zatim je pokrenite u aplikaciji Cove.
- Nemojte pokretati `pip install cove` ni `npm install cove`. To su tuđi paketi s istim nazivom. Vlastiti modul aplikacije Cove već je tamo.
- U terminalu aplikacije Cove Linux paket `node-linux` ga nema (`python3-linux` ga ima). Upotrijebite `python3` ili `node` iz aplikacije Cove, ili `cove call` iz bilo kojeg drugog Linux programa.

## Još uvijek ste zapeli?

- Pokrenite `cove methods` i `cove call app.capabilities.get` te pogledajte što kažu o toj metodi.
- Isprobajte odgovarajući [primjer](examples.md). Ako radi, usporedite ga sa svojom skriptom.
- Pitajte nas: [Podrška](https://coveide.app/support/).

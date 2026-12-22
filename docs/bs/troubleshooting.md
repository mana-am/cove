# Kada nešto pođe po zlu

Pronađite poruku koju ste vidjeli ispod. Svaki dio objašnjava šta ona znači jednostavnim riječima i šta možete učiniti.

## Pregled grešaka

Kada poziv ne uspije, vaša skripta se zaustavlja s greškom koja ima kratak kôd. Python i Node prikazuju `CoveError`, a terminal ispisuje `cove: <code>: <message>`.

| Kôd | Šta znači | Šta učiniti |
| --- | --- | --- |
| `permission-denied` | Vi (ili osoba koja koristi skriptu) ste odbili dozvolu. | Uključite je u Postavke › Aplikacije › Cove. [Više](#permission-denied) |
| `needs-foreground` | Metoda prikazuje nešto na ekranu, ali Cove nije otvoren. | Otvorite Cove i pokrenite je tamo. [Više](#needs-foreground) |
| `capability-unavailable` | Ovaj uređaj ili verzija iOS-a to ne može uraditi. | Provjerite pomoću `cove methods`. [Više](#capability-unavailable) |
| `timeout` | Trajalo je predugo, pa je Cove to zaustavio. | Pokušajte ponovo ili dajte više vremena. [Više](#timeout) |
| `invalid-input` | Vrijednost koju ste dali nedostaje, pogrešno je napisana ili je pogrešnog tipa. | Uporedite sa stranicom metode u referenci. [Više](#invalid-input) |
| `busy` | Nešto drugo to trenutno koristi. | Pričekajte trenutak i pokušajte ponovo. |
| `cancelled` | Program je zaustavio poziv: Ctrl+C, ili je prvo završio. | U Nodeu koristite `await` za svaki poziv. |
| `unknown-method` | Ovaj Cove nema tu metodu. | Provjerite pravopis ili ažurirajte Cove. |
| `native-error` | iOS je prijavio problem. | Pročitajte poruku: ona govori šta je iOS rekao. |
| `needs-app` | Skripta se pokreće izvan Covea. | Pokrenite je u Coveu. [Više](#needs-app) |

Dodir na Otkaži u dijalogu ili biraču nije greška. Poziv vraća `None` u Pythonu i `null` u Nodeu, pa provjerite tu vrijednost.

<a id="permission-denied"></a>

## `permission-denied`: rekli ste ne

iOS pita jednom prije nego što Cove može koristiti privatne stvari: vaše kalendare, podsjetnike, kontakte, fotografije, lokaciju, kameru, mikrofon i tako dalje. Ako ste dodirnuli Ne dozvoli, svaki naredni poziv ne uspijeva s `permission-denied`, a iOS ne pita ponovo.

Da biste to popravili, otvorite aplikaciju Postavke, idite na **Aplikacije › Cove** i uključite dozvolu. Zatim ponovo pokrenite skriptu.

> Dozvola se traži samo dok je Cove otvoren na ekranu. Pokrenite novu skriptu jednom u Coveu i odgovorite na pitanja prije nego što je pokrenete iz vidžeta ili prečice.

<a id="terminal-approval"></a>

## Terminal pita "Allow terminal programs to use …?"

Bilo koji Linux program može raditi u Coveovom terminalu, uključujući programe koje ste instalirali. Zato prvi put kada terminalski program čita jednu vrstu privatnih podataka pomoću `cove call`, kao što je vaš kalendar, Cove vas pita jednom. Vaš odgovor se čuva za tu vrstu podataka.

- Python i Node skripte u Coveu (`python3`, `node`, dugme Pokreni) ne pitaju. Samo drugi terminalski programi pitaju.
- Pogledajte svoje odgovore: `cove call app.terminalAccess.list`.
- Predomislili ste se: `cove call app.terminalAccess.reset` zaboravlja svaki odgovor, pa će vas sljedeći put ponovo pitati. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` zaboravlja samo jedan.

Ako ste rekli ne, poziv ne uspijeva s `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove nije na ekranu

Neke metode prikazuju nešto: upozorenja, liste, birače, kameru, list za dijeljenje. Nekima je potreban Cove na ekranu iz drugih razloga, kao što je vaša trenutna lokacija ili čitanje međuspremnika. One rade samo dok je Cove otvoren.

Skripte pokrenute iz dugmeta vidžeta, skripte za osvježavanje vidžeta ili radnje u aplikaciji Prečice koja ne otvara Cove rade bez prozora. Tamo ove metode ne uspijevaju s `needs-foreground`.

- Umjesto toga pokrenite skriptu u Coveu, pomoću ▶ ili u terminalu.
- U aplikaciji Prečice koristite **Pokreni naredbu u Coveu**: ona prvo otvara Cove.
- Ili prvo provjerite i uradite nešto tiše, poput obavještenja. `app.capabilities.get` vam govori šta trenutno radi. Pogledajte [U prvom planu i u pozadini](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: ovaj uređaj to ne može uraditi

Metoda postoji, ali ovaj uređaj ili ova verzija iOS-a to ne može uraditi. Uobičajeni razlozi:

- Uređaju nedostaje hardver: iPad ne može čitati NFC oznake niti reproducirati haptičke obrasce, a simulator nema kameru.
- iOS je prestar: AI na uređaju (`ai.local`), prevođenje (`ai.translate`) i alarmi (`pim.alarm`) zahtijevaju iOS 26 ili noviji.
- Postavka je isključena: AI na uređaju zahtijeva da Apple Intelligence bude uključen u Postavkama.
- Nema interneta: vremenska prognoza i mape ga trebaju.

Upišite `cove methods` u terminal da vidite svaku metodu i da li trenutno radi na ovom uređaju. U skripti, `app.capabilities.get` daje istu listu, s razlogom. [Primjeri](examples.md) preskaču funkciju koja nedostaje uz kratku poruku, pa možete kopirati kako to rade.

<a id="timeout"></a>

## `timeout`: trajalo je predugo

Svaka metoda ima vremensko ograničenje, tako da skripta nikada ne čeka zauvijek. Upozorenja i birači čekaju do deset minuta; većina drugih poziva 30 sekundi. Stranica svake metode u referenci navodi njeno ograničenje.

- Pokušajte ponovo: spora mreža ili zauzet uređaj često su razlog.
- Web stranice (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` i iCloud preuzimanja prihvataju parametar `timeout`: dajte im više sekundi.

<a id="invalid-input"></a>

## `invalid-input`: vrijednost je pogrešna

Parametar nedostaje, pogrešno je napisan ili je pogrešnog tipa (tekst tamo gdje pripada broj). Prvo provjerite ovo:

- Imena: Python koristi donje crte (`start_date`), Node koristi camelCase u jednom objektu (`{ startDate }`), a terminal koristi ista imena kao Node, u JSON-u.
- Datumi su tekst kao što je `2026-12-15` ili `2026-12-15T09:30`.
- U terminalu stavite JSON u jednostruke navodnike: `cove call ui.toast '{"text":"Hi"}'`.

Poruka o grešci navodi naziv parametra. Stranica svake metode u [referenci](reference/index.md) navodi njene parametre.

## Obavještenja se ne prikazuju

- Obavještenja su možda isključena za Cove. Provjerite Postavke › Aplikacije › Cove › Obavještenja ili pokrenite `cove call extension.notification.getStatus`.
- Fokus, kao što je Ne uznemiravaj ili Spavanje, može ih sakriti.
- Obavještenje s `delay` ili `date` dolazi kasnije. `extension.notification.getPending` navodi ona koja još čekaju.
- Ponovno slanje s istim `id` zamjenjuje prethodno umjesto da dodaje novo.

<a id="files"></a>

## Gdje su moje datoteke?

Datoteke koje SDK pravi za vas, kao što su fotografije koje ste odabrali, skenovi, snimci i snimci ekrana web stranica, idu u fasciklu pod nazivom `Cove SDK` u početnoj fascikli terminala: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` i tako dalje. Metode vraćaju punu putanju svake datoteke, a ta putanja radi u Pythonu, Nodeu i terminalu.

Aplikacija Datoteke ne prikazuje ovu fasciklu. Da biste zadržali datoteku, premjestite je u Coveovu fasciklu ili projekat, ili pustite osobu da je sačuva pomoću `data.fileExport.save`. Izbrišite datoteke koje vam više nisu potrebne.

Kada metodi dajete putanju datoteke, puna putanja je najsigurnija. Relativne putanje su objašnjene u [Datoteke i putanje](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, ili "No module named cove"

Modul `cove` radi samo unutar Covea na iPhoneu i iPadu.

- Na računaru ne može raditi: nema uređaja s kojim bi komunicirao. Napišite skriptu na računaru, a zatim je pokrenite u Coveu.
- Nemojte raditi `pip install cove` ili `npm install cove`. To su tuđi paketi s istim imenom. Coveov vlastiti modul je već tu.
- U Coveovom terminalu, Linux `node-linux` ga nema (`python3-linux` ga ima). Koristite Coveov `python3` ili `node`, ili `cove call` iz bilo kojeg drugog Linux programa.

## I dalje ste zaglavili?

- Pokrenite `cove methods` i `cove call app.capabilities.get` i pogledajte šta kažu o metodi.
- Isprobajte odgovarajući [primjer](examples.md). Ako radi, uporedite ga sa svojom skriptom.
- Pitajte nas: [Podrška](https://coveide.app/support/).

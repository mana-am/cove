# Ko gre kaj narobe

Poiščite sporočilo, ki ste ga videli spodaj. Vsak del pojasni, kaj pomeni v preprostih besedah in kaj lahko storite glede tega.

## Hiter pregled napak

Ko klic ne deluje, se vaš skript ustavi z napako, ki ima kratko kodo. Python in Node prikažeta `CoveError`, terminal pa izpiše `cove: <code>: <message>`.

| Koda | Kaj pomeni | Kaj storiti |
| --- | --- | --- |
| `permission-denied` | Vi (ali oseba, ki uporablja skript) ste zavrnili dovoljenje. | Vklopite ga v Nastavitve › Aplikacije › Cove. [Več](#permission-denied) |
| `needs-foreground` | Metoda prikaže nekaj na zaslonu, vendar Cove ni odprt. | Odprite Cove in jo zaženite tam. [Več](#needs-foreground) |
| `capability-unavailable` | Ta naprava ali različica iOS tega ne zmore. | Preverite z `cove methods`. [Več](#capability-unavailable) |
| `timeout` | Trajalo je predolgo, zato je Cove klic ustavil. | Poskusite znova ali mu dajte več časa. [Več](#timeout) |
| `invalid-input` | Vrednost, ki ste jo podali, manjka, je napačno črkovana ali napačne vrste. | Primerjajte s stranjo metode v referenci. [Več](#invalid-input) |
| `busy` | Nekaj drugega jo trenutno uporablja. | Počakajte trenutek in poskusite znova. |
| `cancelled` | Program je ustavil klic: Ctrl+C ali pa se je najprej končal. | V Node uporabite `await` za vsak klic. |
| `unknown-method` | Ta različica Cove nima te metode. | Preverite črkovanje ali posodobite Cove. |
| `native-error` | iOS je sporočil težavo. | Preberite sporočilo: pove, kaj je sporočil iOS. |
| `needs-app` | Skript se izvaja zunaj Cove. | Zaženite ga v Cove. [Več](#needs-app) |

Dotik gumba Prekliči v pogovornem oknu ali izbirniku ni napaka. Klic vrne `None` v Pythonu in `null` v Node, zato to preverite.

<a id="permission-denied"></a>

## `permission-denied`: rekli ste ne

iOS vpraša enkrat, preden sme Cove uporabljati zasebne stvari: vaše koledarje, opomnike, stike, fotografije, lokacijo, kamero, mikrofon in podobno. Če ste se dotaknili Ne dovoli, vsak naslednji klic spodleti z napako `permission-denied` in iOS ne vpraša več.

Če želite to odpraviti, odprite aplikacijo Nastavitve, pojdite v **Aplikacije › Cove** in vklopite dovoljenje. Nato znova zaženite skript.

> Dovoljenje se zahteva le, ko je Cove odprt na zaslonu. Nov skript enkrat zaženite v Cove in odgovorite na vprašanja, preden ga zaženete iz gradnika ali bližnjice.

<a id="terminal-approval"></a>

## Terminal vpraša »Allow terminal programs to use …?«

V terminalu aplikacije Cove se lahko izvaja kateri koli program Linux, vključno s programi, ki ste jih namestili sami. Zato vas Cove prvič, ko terminalski program s `cove call` prebere eno vrsto zasebnih podatkov, na primer vaš koledar, enkrat vpraša za dovoljenje. Vaš odgovor se shrani za to vrsto podatkov.

- Skripti Python in Node v Cove (`python3`, `node`, gumb Zaženi) ne sprašujejo. To počnejo le drugi terminalski programi.
- Oglejte si svoje odgovore: `cove call app.terminalAccess.list`.
- Premislite si: `cove call app.terminalAccess.reset` pozabi vse odgovore, tako da vas naslednjič znova vpraša. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` pozabi samo enega.

Če ste rekli ne, klic spodleti z napako `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove ni na zaslonu

Nekatere metode nekaj prikažejo: opozorila, sezname, izbirnike, kamero, list za deljenje. Nekatere potrebujejo Cove na zaslonu iz drugih razlogov, na primer za vašo trenutno lokacijo ali branje odložišča. Delujejo le, ko je Cove odprt.

Skripti, zagnani z gumbom gradnika, skriptom za osvežitev gradnika ali dejanjem v Bližnjicah, ki ne odpre Cove, tečejo brez okna. Tam te metode spodletijo z napako `needs-foreground`.

- Namesto tega zaženite skript v Cove, s ▶ ali v terminalu.
- V Bližnjicah uporabite **Run Command in Cove**: ta najprej odpre Cove.
- Ali pa najprej preverite in naredite nekaj tišjega, na primer obvestilo. `app.capabilities.get` vam pove, kaj trenutno deluje. Glejte [Ospredje in ozadje](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: ta naprava tega ne zmore

Metoda obstaja, vendar je ta naprava ali ta različica iOS ne zmore izvesti. Pogosti razlogi:

- Naprava nima strojne opreme: iPad ne more brati oznak NFC ali predvajati haptičnih vzorcev, simulator pa nima kamere.
- iOS je prestar: umetna inteligenca v napravi (`ai.local`), prevajanje (`ai.translate`) in alarmi (`pim.alarm`) potrebujejo iOS 26 ali novejši.
- Nastavitev je izklopljena: umetna inteligenca v napravi potrebuje vklopljeno Apple Intelligence v Nastavitvah.
- Ni internetne povezave: vreme in zemljevidi jo potrebujejo.

V terminalu vnesite `cove methods`, da vidite vsako metodo in ali na tej napravi trenutno deluje. V skriptu `app.capabilities.get` vrne isti seznam z razlogom. [Primeri](examples.md) preskočijo manjkajočo funkcijo s kratkim sporočilom, tako da lahko posnemate njihov način.

<a id="timeout"></a>

## `timeout`: trajalo je predolgo

Vsaka metoda ima časovno omejitev, da skript nikoli ne čaka v nedogled. Opozorila in izbirniki vas čakajo do deset minut; večina drugih klicev 30 sekund. Stran posamezne metode v referenci navaja njeno omejitev.

- Poskusite znova: pogost razlog je počasno omrežje ali zasedena naprava.
- Spletne strani (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` in prenosi iCloud sprejmejo parameter `timeout`: dajte jim več sekund.

<a id="invalid-input"></a>

## `invalid-input`: vrednost je napačna

Parameter manjka, je napačno črkovan ali napačne vrste (besedilo tam, kjer mora biti število). Najprej preverite tole:

- Imena: Python uporablja podčrtaje (`start_date`), Node uporablja camelCase v enem objektu (`{ startDate }`), terminal pa uporablja enaka imena kot Node, v zapisu JSON.
- Datumi so besedilo, kot je `2026-12-15` ali `2026-12-15T09:30`.
- V terminalu dajte JSON v enojne narekovaje: `cove call ui.toast '{"text":"Hi"}'`.

Sporočilo o napaki imenuje parameter. Stran posamezne metode v [referenci](reference/index.md) navaja njene parametre.

## Obvestila se ne prikažejo

- Obvestila so za Cove morda izklopljena. Preverite Nastavitve › Aplikacije › Cove › Obvestila ali zaženite `cove call extension.notification.getStatus`.
- Skrije jih lahko Fokus, na primer Ne moti ali Spanje.
- Obvestilo z `delay` ali `date` pride pozneje. `extension.notification.getPending` navede tista, ki še čakajo.
- Ponovno pošiljanje z istim `id` zamenja prejšnje obvestilo, namesto da bi dodalo novo.

<a id="files"></a>

## Kje so moje datoteke?

Datoteke, ki jih SDK ustvari za vas, kot so izbrane fotografije, skeni, posnetki in posnetki zaslona spletnih strani, gredo v mapo z imenom `Cove SDK` v domači mapi terminala: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` in tako naprej. Metode vrnejo polno pot vsake datoteke in ta pot deluje v Pythonu, Node in terminalu.

Aplikacija Datoteke te mape ne prikaže. Če želite datoteko obdržati, jo premaknite v mapo aplikacije Cove ali v projekt, ali pa dovolite osebi, da jo shrani z `data.fileExport.save`. Izbrišite datoteke, ki jih ne potrebujete več.

Ko metodi podate pot do datoteke, je najbolj varna polna pot. Relativne poti so pojasnjene v [Datoteke in poti](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app` ali »No module named cove«

Modul `cove` deluje samo znotraj aplikacije Cove na iPhonu in iPadu.

- Na računalniku ne more delovati: ni naprave, s katero bi se pogovarjal. Skript napišite na računalniku, nato pa ga zaženite v Cove.
- Ne izvajajte `pip install cove` ali `npm install cove`. To so paketi drugih ljudi z istim imenom. Lastni modul aplikacije Cove je že tam.
- V terminalu aplikacije Cove ga Linuxov `node-linux` nima (`python3-linux` pa ga ima). Uporabite `python3` ali `node` iz Cove, ali pa `cove call` iz katerega koli drugega programa Linux.

## Ste še vedno obtičali?

- Zaženite `cove methods` in `cove call app.capabilities.get` ter poglejte, kaj pravita o metodi.
- Preizkusite ujemajoči se [primer](examples.md). Če deluje, ga primerjajte s svojim skriptom.
- Vprašajte nas: [Podpora](https://coveide.app/support/).

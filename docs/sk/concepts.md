# Koncepty

Táto stránka vysvetľuje, ako funguje Cove SDK: ako prebieha volanie, čo sa môže pokaziť, aké povolenia potrebuje, čo funguje na pozadí a kam sa ukladajú súbory. Prečítajte si ju raz; návody a referenčná príručka na nej stavajú.

## Ako funguje volanie

Každá metóda má jeden celý názov, napríklad `pim.calendar.getEvents`. Cove udržiava jednu tabuľku týchto metód. Python, Node aj terminál pristupujú k tej istej tabuľke, takže rovnaká metóda sa správa všade rovnako.

- **Python** (Cove Python: `python3` v termináli Cove, tlačidlo Spustiť, notebooky, akcie v Skratkách): `import cove`. Volanie počká na dokončenie a vráti výsledok. Názvy používajú podčiarkovníky (`cove.pim.calendar.get_events`) a každý parameter je pomenovaný (`start_date="2026-12-15"`). Kým volanie čaká, ostatné vlákna Pythonu bežia ďalej.
- **Node** (Cove Node: `node` v termináli Cove a tlačidlo Spustiť): `import { pim } from 'cove'` alebo `const { pim } = require('cove')`. Volanie vracia Promise. Názvy používajú camelCase a parametre sú jeden objekt (`{ startDate: '2026-12-15' }`).
- **Terminál**: `cove call <method> '<json>'` vypíše výsledok ako JSON, pripravený pre `jq`; keď je výsledok null (zrušenie, nič sa nenašlo), nevypíše nič, takže `[ -z "$answer" ]` vám to prezradí. Funguje z akéhokoľvek jazyka a akéhokoľvek linuxového programu. Skončí s kódom 0, keď volanie prebehlo úspešne, 1 keď zlyhalo, 2 keď je názov metódy alebo parametre nesprávne, a 130 po Ctrl+C. Dva krátke príkazy: `cove notify "Title" "Text"` a `cove methods`.

Parametre a výsledky sú JSON, jednoduchý spôsob zápisu dát ako textu: text, čísla, true a false, zoznamy a objekty. Dátumy sú text vo formáte ISO 8601, napríklad `2026-12-15` alebo `2026-12-15T09:30` (miestny čas bez časového pásma).

Najčastejšie používané metódy majú v Pythone a Node krátke názvy: `cove.notify`, `cove.speak`, `cove.copy` a `cove.paste`.

Modul `cove` je súčasťou aplikácie Cove a vždy zodpovedá jej verzii. Neinštalujte balík s názvom `cove` cez `pip install` ani `npm install`; vlastný modul Cove sa aj tak nájde ako prvý. Ak je váš Cove novší ako metóda, ktorú v module potrebujete, zavolajte ju podľa názvu: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` v Pythone, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` v Node.

Modul funguje iba vnútri Cove na iPhone a iPade (`python3`, `python3-linux` a Cove `node`). Na počítači alebo v linuxovom `node-linux` vyvolá chybu `needs-app`. Ostatné linuxové programy môžu použiť `cove call`.

<a id="errors"></a>

## Chyby

Volanie, ktoré nefunguje, vyvolá v Pythone `cove.CoveError` a v Node `CoveError`. V termináli `cove call` vypíše `cove: <code>: <message>`. Chyba má `code`, správu a `retryable`, čo určuje, či má zmysel skúsiť to neskôr znova.

| Kód | Čo sa stalo | Opakovateľné |
| --- | --- | --- |
| `permission-denied` | Používateľ to nepovolil (systémové povolenie alebo prístup z terminálu). | nie |
| `needs-foreground` | Vyžaduje si to otvorené Cove na obrazovke a Cove nie je (tlačidlo widgetu, Skratka spustená na pozadí). | áno |
| `capability-unavailable` | Toto zariadenie alebo systém to nedokáže: chýba fotoaparát, starší iOS, vypnutá Apple Intelligence, žiadna sieť. | nie |
| `invalid-input` | Parameter chýba, má nesprávny typ alebo hodnotu, ktorú nemôže prijať. | nie |
| `busy` | Práve to používa niečo iné. | áno |
| `timeout` | Trvalo to dlhšie, než metóda povoľuje. Cove to zastavilo. | áno |
| `cancelled` | Program to zastavil: Ctrl+C, alebo program skončil skôr. | nie |
| `unknown-method` | Takáto metóda v tomto Cove neexistuje. Aktualizujte Cove alebo skontrolujte názov. | nie |
| `native-error` | iOS nahlásil chybu. Správa hovorí, o čo išlo. | nie |
| `needs-app` | Modul beží mimo Cove. | nie |

Čo robiť s každou z nich, jednoducho povedané: [Keď sa niečo pokazí](troubleshooting.md).

Používateľ, ktorý akciu zruší, nie je chyba. Keď niekto klepne na Zrušiť v dialógu, zavrie výber alebo hárok zdieľania, volanie vráti `None` v Pythone a `null` v Node. Vždy to skontrolujte.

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

## Zrušenie pomocou Ctrl+C

Stlačte Ctrl+C v termináli, kým volanie čaká, a zruší sa aj samotné volanie: otvorený dialóg sa zavrie, reč sa zastaví, webová stránka sa prestane načítavať. V Pythone dostanete obvyklú výnimku `KeyboardInterrupt`. `cove call` skončí s kódom 130. Keď program v Node skončí, jeho nedokončené volania sa zrušia.

Každá metóda má aj časový limit. Keď vyprší, Cove volanie zruší a to zlyhá s chybou `timeout`. Dialógy a výbery čakajú až desať minút; väčšina ostatných volaní 30 sekúnd. Referenčná príručka uvádza limit každej metódy.

## Povolenia

Metódy, ktoré čítajú osobné údaje alebo používajú hardvér, potrebujú pri prvom použití systémové povolenie: Kalendáre, Pripomienky, Kontakty, Poloha, Fotky, Fotoaparát, Mikrofón, Rozpoznávanie reči, Hlásenia, Pohyb a kondícia, Bluetooth, Zdravie a Budíky. Referenčná príručka uvádza, aké povolenie každá metóda potrebuje.

- Prvé volanie zobrazí systémovú výzvu. Toto prvé volanie urobte s otvoreným Cove na obrazovke, napríklad jednorazovým spustením skriptu z editora.
- Ak používateľ povolenie zamietne, volania zlyhajú s chybou `permission-denied`. Používateľ to môže zmeniť v Nastaveniach › Aplikácie › Cove.
- Niektoré oblasti majú metódu, ktorá sa len pýta, napríklad `pim.calendar.requestAccess`. Nepotrebujete ju: akékoľvek volanie sa opýta, keď je to potrebné.

Skripty v Cove sú vaše, takže Cove sa nepýta znova pre každý skript. iOS rozhodne raz pre celé Cove.

### Jednorazové schválenie v termináli

V termináli Cove môže bežať akýkoľvek linuxový program vrátane balíkov, ktoré ste si nainštalovali. Preto keď terminálový program (`cove call` alebo program, ktorý ho spúšťa) prvýkrát číta určitý druh osobných údajov, napríklad váš kalendár alebo polohu, Cove sa vás opýta: „Allow terminal programs to use calendar?“. Vaša odpoveď sa uloží pre daný typ údajov.

- Programy v Cove Python a Cove Node (`python3`, `node`, tlačidlo Spustiť) toto nepotrebujú; potrebujú to iba ostatné terminálové programy.
- Svoje odpovede si pozriete príkazom `cove call app.terminalAccess.list`. Zabudnete ich príkazom `cove call app.terminalAccess.reset`, aby sa vás systém opýtal znova.
- Ak ste povedali nie, volanie zlyhá s `permission-denied`. Otázka vyžaduje Cove na obrazovke; bez neho volanie zlyhá s `needs-foreground`.

<a id="foreground-and-background"></a>

## Popredie a pozadie

Niektoré metódy zobrazujú niečo na obrazovke: dialógy, zoznamy, výbery, hárok zdieľania, fotoaparát, náhľady súborov. Niektoré potrebujú Cove na obrazovke z iných dôvodov, napríklad pre aktuálnu polohu. Fungujú len vtedy, keď je Cove otvorené na obrazovke.

Skripty môžu bežať aj bez okna: z akcie v Skratkách, ktorá neotvára Cove, z tlačidla na widgete na ploche alebo z obnovovacieho skriptu widgetu. Tam tieto metódy zlyhajú s chybou `needs-foreground`. Všetko ostatné funguje: hlásenia, kalendár (po povolení), zápis do schránky, Kľúčenka, súbory, webové stránky mimo obrazovky, widgety.

Pred volaním to skontrolujte. `app.capabilities.get` vráti pre každú metódu, či ju možno použiť tu a teraz, a ak nie, prečo:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Dôvodom je `device` (toto zariadenie to nemá), `os` (vyžaduje novší iOS), `needs-foreground` (Cove nie je na obrazovke) alebo `entry` (tento spôsob spustenia to nemôže použiť). Z terminálu zobrazí rovnaký zoznam príkaz `cove methods`.

<a id="files-and-paths"></a>

## Súbory a cesty

Súbory, ktoré pre vás SDK vytvorí, idú do `~/Cove SDK/<kind>`: priečinka Cove SDK v domovskom priečinku terminálu (`~`), ktorý má Linux vždy, bez ohľadu na to, aký priečinok má otvorený editor. Nachádza sa vnútri aplikácie, takže aplikácia Súbory ho nezobrazuje: ak si chcete súbor ponechať, presuňte ho do priečinka Cove alebo do projektu, alebo ho nechajte používateľa uložiť pomocou `data.fileExport.save`. Napríklad:

- `Photos`: fotky, ktoré ste vybrali, alebo tie najnovšie z vašej knižnice.
- `Camera`: fotky a videá, ktoré ste nasnímali.
- `Scans`: naskenované strany dokumentov.
- `Imports`: súbory, ktoré ste vybrali pomocou systémového výberu súborov.
- `Clipboard`: obrázky zo schránky.
- `Recordings`: zvuk, ktorý ste nahrali.

Svoj priečinok tam dostanú aj snímky webových stránok (`web.screenshot`). Metódy vracajú celú cestu ku každému súboru. Rovnaká cesta funguje v Cove Python, Cove Node aj v termináli, bez ohľadu na otvorený priečinok. Keď tieto súbory už nepotrebujete, presuňte ich alebo vymažte.

Keď metóde odovzdávate cestu k súboru:

- Najbezpečnejšie sú celé cesty: `os.path.abspath("notes.txt")` v Pythone, `path.resolve('notes.txt')` v Node.
- Parametre, ktorých typ je v referenčnej príručke `path`, berú relatívnu cestu ako relatívnu k aktuálnemu priečinku programu (pre `cove call` je to aktuálny priečinok terminálu).
- Ostatné súborové parametre čítajú relatívnu cestu ako relatívnu k priečinku Cove (Documents), napríklad `Scripts/water.py`. Rovnako fungujú aj skripty spustené tlačidlom widgetu, hlásením alebo odkazom `cove://run`.
- Z terminálu musí byť súbor v priečinku, ktorý Cove otvorilo (napríklad vlastný priečinok Cove alebo projekt, ktorý ste otvorili), nielen vnútri Linuxu (napríklad `/tmp`). Funguje aj domovský priečinok `~`, kde sú uložené vyššie uvedené súbory.

## Odkiaľ prišlo spustenie

Vaše skripty sa môžu spustiť aj mimo editora: z odkazu, tlačidla widgetu na ploche, klepnutím na hlásenie alebo zo Skratiek. Skript zistí, ako sa spustil, v `cove.context` (Python) alebo `context` (Node). Číta sa z premennej prostredia `COVE_CONTEXT`, takže ho môžu čítať aj programy v iných jazykoch. Keď skript spustíte ručne, je prázdny.

| `source` | Spustené cez | Ďalšie polia |
| --- | --- | --- |
| `link` | odkaz `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | odkaz `cove://x-callback-url/run?script=...` z inej aplikácie | `url`, `input` |
| `notification` | klepnutie na hlásenie odoslané s `run` | `notification`: `{ id, action }` |
| `widget` | tlačidlo widgetu alebo jeho obnovovací skript | `widget`, `action` (`button` alebo `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Odkazy:

- `cove://run?script=Scripts/report.py&arg=today` spustí skript v novom termináli, takže uvidíte jeho výstup. Pre viac argumentov zopakujte `arg`; prídu ako `sys.argv[1:]` alebo `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` ho spustí bez okna a otvorí `x-success` s `result=<output>` (`x-error` s `errorMessage=`, keď zlyhá). Môžu ho používať aplikácie, ktoré rozumejú x-callback-url.
- Keď odkaz prvýkrát označí nejaký skript, Cove sa opýta, či ho má spustiť. Voľba „Always Allow“ si tento skript zapamätá.

Zo Skratiek spustia váš skript bez otvorenia Cove akcie aplikácie Cove Spustiť príkaz shellu, Spustiť kód v Pythone a Spustiť skript v Pythone. Skript prečíta vstup skratky pomocou `shortcuts.getInput` a nastaví výsledok akcie pomocou `shortcuts.setOutput`. Pozrite si [návod pre Skratky](guides/shortcuts.md).

## Kontrola toho, čo funguje

- `cove methods` v termináli vypíše každú metódu a či ju možno teraz použiť.
- `app.capabilities.get` poskytne to isté v skripte, spolu s verziou SDK a verziou systému.
- Každá položka v referenčnej príručke metód uvádza, kde funguje, aké povolenie potrebuje, aký má časový limit a ktorá verzia Cove ju pridala.

Pre ľudí pracujúcich na samotnom Cove: SDK má v zdrojovom kóde Cove v `sdk/tests` vlastný test. Spustí každú metódu, ktorú dokáže, v Pythone, Node a termináli v simulátore a vypíše kontroly, ktoré môže urobiť iba človek.

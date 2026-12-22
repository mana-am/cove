# Keď sa niečo pokazí

Nájdite nižšie správu, ktorú ste videli. Každá časť jednoducho vysvetľuje, čo znamená a čo s tým robiť.

## Prehľad chýb

Keď volanie nefunguje, váš skript sa zastaví s chybou, ktorá má krátky kód. Python a Node zobrazia `CoveError` a terminál vypíše `cove: <code>: <message>`.

| Kód | Čo znamená | Čo robiť |
| --- | --- | --- |
| `permission-denied` | Vy (alebo osoba používajúca skript) ste odmietli povolenie. | Zapnite ho v Nastavenia › Aplikácie › Cove. [Viac](#permission-denied) |
| `needs-foreground` | Metóda zobrazuje niečo na obrazovke, ale Cove nie je otvorená. | Otvorte Cove a spustite to tam. [Viac](#needs-foreground) |
| `capability-unavailable` | Toto zariadenie alebo verzia iOS to nedokáže. | Skontrolujte pomocou `cove methods`. [Viac](#capability-unavailable) |
| `timeout` | Trvalo to príliš dlho, preto to Cove zastavila. | Skúste to znova alebo pridajte viac času. [Viac](#timeout) |
| `invalid-input` | Zadaná hodnota chýba, je nesprávne napísaná alebo má nesprávny typ. | Porovnajte ju so stránkou metódy v referencii. [Viac](#invalid-input) |
| `busy` | Momentálne to používa niečo iné. | Chvíľu počkajte a skúste to znova. |
| `cancelled` | Program zastavil volanie: Ctrl+C, alebo sa skončil skôr. | V Node použite `await` pre každé volanie. |
| `unknown-method` | Táto verzia Cove nemá takúto metódu. | Skontrolujte pravopis alebo aktualizujte Cove. |
| `native-error` | Systém iOS nahlásil problém. | Prečítajte si správu: uvádza, čo povedal iOS. |
| `needs-app` | Skript beží mimo Cove. | Spustite ho v Cove. [Viac](#needs-app) |

Klepnutie na Zrušiť v dialógovom okne alebo vo výbere nie je chyba. Volanie vráti `None` v Pythone a `null` v Node, preto to skontrolujte.

<a id="permission-denied"></a>

## `permission-denied`: povedali ste nie

iOS sa opýta raz predtým, ako bude môcť Cove používať súkromné údaje: vaše kalendáre, pripomienky, kontakty, fotky, polohu, kameru, mikrofón a podobne. Ak ste klepli na Nepovoliť, každé ďalšie volanie zlyhá s chybou `permission-denied` a iOS sa už znova neopýta.

Ak to chcete opraviť, otvorte aplikáciu Nastavenia, prejdite do časti **Aplikácie › Cove** a zapnite povolenie. Potom skript spustite znova.

> Povolenie sa pýta iba vtedy, keď je Cove otvorená na obrazovke. Nový skript spustite raz v Cove a odpovedzte na otázky predtým, ako ho spustíte z widgetu alebo skratky.

<a id="terminal-approval"></a>

## Terminál sa pýta „Povoliť programom v termináli používať …?“

V termináli Cove môže bežať akýkoľvek program pre Linux, vrátane programov, ktoré ste nainštalovali. Preto keď program v termináli prvýkrát číta jeden typ súkromných údajov pomocou `cove call`, napríklad váš kalendár, Cove sa vás raz opýta. Vaša odpoveď sa uloží pre daný typ údajov.

- Skripty v Pythone a Node v Cove (`python3`, `node`, tlačidlo Spustiť) sa nepýtajú. Pýtajú sa iba ostatné programy v termináli.
- Zobrazenie vašich odpovedí: `cove call app.terminalAccess.list`.
- Zmena názoru: `cove call app.terminalAccess.reset` zabudne všetky odpovede, takže sa vás nabudúce opýta znova. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` zabudne iba jednu.

Ak ste povedali nie, volanie zlyhá s chybou `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove nie je na obrazovke

Niektoré metódy niečo zobrazujú: upozornenia, zoznamy, výbery, kameru, hárok zdieľania. Iné potrebujú Cove na obrazovke z iných dôvodov, napríklad pre vašu aktuálnu polohu alebo čítanie schránky. Fungujú iba vtedy, keď je Cove otvorená.

Skripty spustené z tlačidla widgetu, obnovovacieho skriptu widgetu alebo akcie v Skratkách, ktorá neotvára Cove, bežia bez okna. Tam tieto metódy zlyhajú s chybou `needs-foreground`.

- Spustite skript radšej v Cove, pomocou ▶ alebo v termináli.
- V Skratkách použite **Spustiť príkaz v Cove**: najprv otvorí Cove.
- Alebo najprv skontrolujte stav a urobte niečo tichšie, napríklad hlásenie. `app.capabilities.get` vám povie, čo momentálne funguje. Pozrite si [Popredie a pozadie](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: toto zariadenie to nedokáže

Metóda existuje, ale toto zariadenie alebo táto verzia iOS to nedokáže. Bežné dôvody:

- Zariadeniu chýba hardvér: iPad nedokáže čítať NFC tagy ani prehrávať haptické vzory a simulátor nemá kameru.
- iOS je príliš starý: AI na zariadení (`ai.local`), preklad (`ai.translate`) a budíky (`pim.alarm`) vyžadujú iOS 26 alebo novší.
- Nastavenie je vypnuté: AI na zariadení vyžaduje zapnutú funkciu Apple Intelligence v Nastaveniach.
- Nie je internet: počasie a mapy ho potrebujú.

Napíšte `cove methods` v termináli, aby ste videli každú metódu a či na tomto zariadení momentálne funguje. V skripte poskytne rovnaký zoznam spolu s dôvodom `app.capabilities.get`. [Príklady](examples.md) preskočia chýbajúcu funkciu s krátkou správou, takže môžete skopírovať, ako to robia.

<a id="timeout"></a>

## `timeout`: trvalo to príliš dlho

Každá metóda má časový limit, takže skript nikdy nečaká večne. Upozornenia a výbery na vás čakajú až desať minút; väčšina ostatných volaní 30 sekúnd. Stránka každej metódy v referencii uvádza jej limit.

- Skúste to znova: častým dôvodom je pomalá sieť alebo zaneprázdnené zariadenie.
- Webové stránky (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` a sťahovanie z iCloudu prijímajú parameter `timeout`: dajte im viac sekúnd.

<a id="invalid-input"></a>

## `invalid-input`: hodnota je nesprávna

Parameter chýba, je nesprávne napísaný alebo má nesprávny typ (text tam, kde patrí číslo). Najprv skontrolujte toto:

- Názvy: Python používa podčiarkovníky (`start_date`), Node používa camelCase v jednom objekte (`{ startDate }`) a terminál používa rovnaké názvy ako Node, v JSON.
- Dátumy sú text, napríklad `2026-12-15` alebo `2026-12-15T09:30`.
- V termináli dajte JSON do jednoduchých úvodzoviek: `cove call ui.toast '{"text":"Hi"}'`.

Chybová správa uvádza názov parametra. Stránka každej metódy v [referencii](reference/index.md) obsahuje zoznam jej parametrov.

## Hlásenia sa nezobrazujú

- Hlásenia môžu byť pre Cove vypnuté. Skontrolujte Nastavenia › Aplikácie › Cove › Hlásenia alebo spustite `cove call extension.notification.getStatus`.
- Môže ich skrývať režim Môj čas, napríklad Nerušiť alebo Spánok.
- Hlásenie s `delay` alebo `date` príde neskôr. `extension.notification.getPending` vypíše tie, ktoré ešte čakajú.
- Opätovné odoslanie s rovnakým `id` nahradí predchádzajúce hlásenie namiesto pridania ďalšieho.

<a id="files"></a>

## Kde sú moje súbory?

Súbory, ktoré pre vás SDK vytvorí, ako sú vybraté fotky, skeny, nahrávky a snímky webových stránok, idú do priečinka s názvom `Cove SDK` v domovskom priečinku terminálu: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` a podobne. Metódy vracajú úplnú cestu každého súboru a táto cesta funguje v Pythone, Node aj v termináli.

Aplikácia Súbory tento priečinok nezobrazuje. Ak si chcete súbor ponechať, presuňte ho do priečinka Cove alebo do projektu, alebo ho nechajte osobu uložiť pomocou `data.fileExport.save`. Súbory, ktoré už nepotrebujete, vymažte.

Keď metóde zadávate cestu k súboru, najbezpečnejšia je úplná cesta. Relatívne cesty sú vysvetlené v časti [Súbory a cesty](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, alebo „No module named cove“

Modul `cove` funguje iba vnútri Cove na iPhone a iPade.

- Na počítači nemôže fungovať: nie je tam žiadne zariadenie, s ktorým by komunikoval. Napíšte skript na počítači a potom ho spustite v Cove.
- Nespúšťajte `pip install cove` ani `npm install cove`. To sú balíky iných ľudí s rovnakým názvom. Vlastný modul Cove tam už je.
- V termináli Cove ho linuxový `node-linux` nemá (`python3-linux` áno). Použite `python3` alebo `node` z Cove, alebo `cove call` z akéhokoľvek iného programu pre Linux.

## Stále si neviete rady?

- Spustite `cove methods` a `cove call app.capabilities.get` a pozrite sa, čo hovoria o danej metóde.
- Vyskúšajte zodpovedajúci [príklad](examples.md). Ak funguje, porovnajte ho so svojím skriptom.
- Opýtajte sa nás: [Podpora](https://coveide.app/support/).

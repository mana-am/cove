# Spúšťanie skriptov cez Skratky a odkazy

Akcie Cove v apke Skratky spúšťajú skripty pre Python, Node aj shell bez otvorenia Cove. Metódy `shortcuts.getInput` a `shortcuts.setOutput` odovzdávajú text na vstupe a výstupe, `shortcuts.run` spustí skratku zo skriptu a odkazy `cove://run` umožňujú spustiť skript odkiaľkoľvek.

## Akcie Cove v apke Skratky

| Akcia | Čo robí |
| --- | --- |
| **Spustiť kód v jazyku Python** | Spustí zadaný kód v Cove Python bez otvorenia Cove. Argumenty sú dostupné v `sys.argv[1:]`. Vráti výpis kódu. |
| **Spustiť skript v jazyku Python** | Spustí súbor `.py` z priečinka Cove, napríklad `Scripts/report.py`, bez otvorenia Cove. Argumenty sú dostupné v `sys.argv[1:]`. |
| **Spustiť príkaz shellu** | Spustí príkaz v prostredí Linux v priečinku Cove bez otvorenia apky. Zadaný vstup sa odovzdá na štandardný vstup. Akciu použite pre Node (`node Scripts/tool.mjs`), Bash aj ďalšie jazyky. |
| **Spustiť príkaz v Cove** | Otvorí Cove a spustí príkaz v novom termináli, kde uvidíte jeho výstup. |

Všetky akcie fungujú v osobných automatizáciách aj so Siri. Pri prvých troch môžete zapnúť možnosť Zastaviť pri zlyhaní. Skratka sa potom zastaví, ak sa skript skončí chybou.

## Vstup a výstup

Metóda `shortcuts.getInput()` vráti text, ktorý skratka odovzdala do poľa Vstup akcie **Spustiť príkaz shellu**. Ak spustenie neprišlo z apky Skratky, vráti `None` (v prostredí Node `null`). Pri akciách pre Python odovzdajte text v poli Argumenty a načítajte ho cez `sys.argv`.

Metóda `shortcuts.setOutput` nastaví vlastný výsledok akcie namiesto celého výpisu skriptu. Text sa vráti v pôvodnej podobe, zoznamy a objekty ako text vo formáte JSON. Ak spustenie neprišlo z apky Skratky, vráti false.

Vyskúšajte skript v jazyku Python s akciou **Spustiť príkaz shellu**. Zadajte príkaz `python3 Scripts/words.py` a do poľa Vstup vložte text.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Skratka dostane `{"words": 12, "characters": 64}`. Hodnoty načítate akciou Získať slovník zo vstupu.

Rovnaký príklad v prostredí Node spustíte príkazom `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

V prostredí Bash použite nasledujúce príkazy terminálu.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Čo funguje bez okna

Akcie vyššie, tlačidlá widgetov a odkazy s x-callback-url spúšťajú skript bez otvorenia Cove. Pri takomto spustení platí:

- Fungujú metódy pre hlásenia, kalendár, pripomienky, kontakty, súbory, Kľúčenku, iCloud, `web.evaluate`, model v zariadení a widgety.
- Metódy, ktoré niečo zobrazujú alebo vyžadujú Cove na obrazovke, vrátia chybu `needs-foreground`. Patria sem `ui.*`, okná na výber, kamera, hárok zdieľania, čítanie schránky, zisťovanie aktuálnej polohy, haptika a `shortcuts.run`.
- Žiadosť o oprávnenie sa zobrazí iba v otvorenom Cove. Najprv skript raz spustite v Cove, odpovedzte na žiadosti a potom ho automatizujte.
- Apky na pozadí majú menej pamäte. Systém môže zastaviť náročné skripty (napríklad s veľkými poliami NumPy alebo tabuľkami Pandas). Pre ne použite **Spustiť príkaz v Cove**.

Dostupnosť si môžete overiť vopred. Bez okna vráti `cove.app.capabilities.get()["methods"]["ui.alert"]` hodnotu `{"available": false, "reason": "needs-foreground"}`.

## Spustenie skratky zo skriptu

Metóda `shortcuts.run` otvorí apku Skratky, spustí vašu skratku podľa presného názvu, vráti sa do Cove a odovzdá výstup skratky ako text. Cove musí byť otvorené na obrazovke.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Ak skratka nemá výstup alebo ju zastavíte, metóda vráti `None` (`null`). Ak sa apka Skratky nevráti do Cove, po `timeout` sekundách (predvolene 300) vráti chybu `timeout`. Metóda `shortcuts.open(name="Log Water")` skratku iba zobrazí.

## Spustenie skriptu odkazom

Skript v priečinku Cove môže spustiť ľubovoľná apka, webová stránka alebo skratka pomocou akcie Otvoriť URL adresy.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` je absolútna cesta alebo cesta relatívna k priečinku Cove. Fungujú skripty pre Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby a shell.
- Každé `arg` sa odovzdá ako samostatný argument (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` pridá text, ktorý skript nájde v `cove.context["input"]`.
- Cove sa otvorí a spustí skript v novom termináli. Pri prvom spustení ponúkne možnosti Spustiť, Vždy povoliť alebo Zrušiť. Takýto odkaz môže otvoriť každá webová stránka, preto povoľte iba skripty, ktorým dôverujete.

Ak chcete spustiť skript bez otvorenia terminálu a dostať späť jeho výstup, použite formát x-callback-url.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Ak skript skončí so stavom 0, Cove otvorí `x-success` s parametrom `result=<what it printed>`. Pri inom stave otvorí `x-error` s parametrami `errorMessage` a `errorCode`.

## Odkiaľ bol skript spustený

Hodnoty `cove.context` (Python) a `context` (Node) skriptu prezradia, ako sa spustil. Pri ručnom spustení aj pri akciách v apke Skratky majú hodnotu `{}`. V akciách Skratiek použite `shortcuts.getInput()`.

| `source` | Spúšťač | Ďalšie údaje v kontexte |
| --- | --- | --- |
| `link` | odkaz `cove://run` | `url`, `input` |
| `x-callback-url` | odkaz `cove://x-callback-url/run` | `url`, `input` |
| `notification` | klepnutie na hlásenie odoslané s `run` | `notification`: `{id, action}` (`open` alebo ID tlačidla) |
| `widget` | tlačidlo widgetu alebo jeho obnovovací skript | `widget` (ID widgetu), `action` (`button` alebo `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

Kontext je vo formáte JSON v premennej prostredia `COVE_CONTEXT`, takže ho môžu čítať aj skripty shellu a iné jazyky.

## Čo sa môže pokaziť

- Ak akcia nič nevráti, skript nič nevypísal a nezavolal `setOutput`. Pozrite si Posledné spustenia v Cove, ktoré sú dostupné aj ako widget.
- `needs-foreground` znamená, že skript použil metódu, ktorá potrebuje Cove na obrazovke. Pozrite si zoznam vyššie.
- `permission-denied` znamená, že oprávnenie bolo zamietnuté. Zapnite ho v Nastavenia › Apky › Cove.
- Ak odkaz nič neurobí, cesta `script` v priečinku Cove neexistuje alebo ste klepli na Zrušiť.

## Ďalšie kroky

- V príkladoch Cove v priečinku `cove-sdk` nájdete `shortcuts_io.sh` (vstup a výstup akcie Spustiť príkaz shellu) a `run_from_link.py` (spustenie cez odkaz `cove://run` alebo položku v Spotlighte a zobrazenie hodnoty `cove.context`).
- [Váš deň v jednom rannom hlásení](morning-agenda.md) sa spúšťa každé ráno pomocou automatizácie.
- Návod [Uložte webovú stránku ako Markdown](save-web-page.md) ukazuje spustenie skratky z menu zdieľania v Safari.
- Podrobnosti o oprávneniach, behu na pozadí a chybách nájdete v časti [Základné pojmy](../concepts.md).

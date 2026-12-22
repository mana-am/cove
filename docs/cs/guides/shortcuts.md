# Spouštění skriptů ze Zkratek a odkazů

Akce Cove ve Zkratkách spustí skripty pro Python, Node nebo shell bez otevření Cove. Metody `shortcuts.getInput` a `shortcuts.setOutput` předávají text na vstupu a výstupu, `shortcuts.run` spustí zkratku ze skriptu a odkazy `cove://run` spouštějí skripty odkudkoli.

## Akce Cove ve Zkratkách

| Akce | Co dělá |
| --- | --- |
| **Run Python Code** | Spustí zadaný kód v Cove Python bez otevření Cove. Argumenty předá jako `sys.argv[1:]` a vrátí výpis kódu. |
| **Run Python Script** | Spustí soubor `.py` ze složky Cove, třeba `Scripts/report.py`, bez otevření Cove. Argumenty předá jako `sys.argv[1:]`. |
| **Run Shell Command** | Spustí příkaz v prostředí Linux ve složce Cove bez otevření aplikace. Vstup předá na standardní vstup příkazu. Hodí se pro Node (`node Scripts/tool.mjs`), Bash a další jazyky. |
| **Run Command in Cove** | Otevře Cove a spustí příkaz v novém terminálu, kde uvidíte jeho výstup. |

Všechny akce fungují v osobních automatizacích i přes Siri. U prvních tří můžete zapnout volbu Stop if It Fails, aby se zkratka zastavila, když skript skončí chybou.

## Vstup a výstup

Metoda `shortcuts.getInput()` vrátí text předaný zkratkou při tomto spuštění, tedy hodnotu pole Input v akci **Run Shell Command**. Pokud skript nespustila zkratka, vrátí `None` (v Node `null`). U akcí pro Python předejte text v poli Arguments a načtěte ho přes `sys.argv`.

Metoda `shortcuts.setOutput` určuje hodnotu, kterou akce vrátí místo celého výpisu skriptu. Text vrátí beze změny a seznamy a objekty převede na text ve formátu JSON. Pokud skript nespustila zkratka, vrátí false.

Ukázka v jazyce Python používá akci **Run Shell Command** s příkazem `python3 Scripts/words.py` a libovolným textem v poli Input:

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Zkratka dostane `{"words": 12, "characters": 64}`. K přečtení hodnot použijte akci Získat slovník ze vstupu.

Stejná ukázka v Node s příkazem `node Scripts/words.mjs`:

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

A v Bash pomocí terminálového příkazu:

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Co funguje bez okna

Uvedené akce, tlačítka widgetů a odkazy ve formátu x-callback-url spouštějí skript, i když je Cove zavřená. V takovém případě platí následující:

- Fungují metody, které nepotřebují okno, například oznámení, kalendář, připomínky, kontakty, soubory, Klíčenka, iCloud, `web.evaluate`, model v zařízení a widgety.
- Metody, které něco zobrazují nebo potřebují Cove na obrazovce, skončí chybou `needs-foreground`. Patří sem `ui.*`, dialogy pro výběr, fotoaparát, list sdílení, čtení schránky, aktuální poloha, hmatová odezva a `shortcuts.run`.
- Cove žádá o oprávnění jen při otevřené aplikaci. Než nastavíte automatizaci, spusťte skript jednou přímo v Cove a odpovězte na žádosti o přístup.
- Aplikace na pozadí mají méně paměti. Náročné skripty s velkými poli NumPy nebo tabulkami Pandas může systém zastavit. Použijte pro ně **Run Command in Cove**.

Dostupnost můžete ověřit předem. Pokud není otevřené okno, `cove.app.capabilities.get()["methods"]["ui.alert"]` vrátí `{"available": false, "reason": "needs-foreground"}`.

## Spuštění zkratky ze skriptu

Metoda `shortcuts.run` otevře aplikaci Zkratky, spustí zkratku podle přesného názvu, vrátí se do Cove a předá výstup zkratky jako text. Cove musí být otevřená na obrazovce.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Pokud zkratka nevrátí výstup nebo ji zastavíte, metoda vrátí `None` (`null`). Pokud se Zkratky nevrátí do Cove, po `timeout` sekundách (výchozích 300) volání skončí chybou `timeout`. Volání `shortcuts.open(name="Log Water")` zkratku pouze zobrazí.

## Spuštění skriptu odkazem

Skript ve složce Cove můžete spustit z libovolné aplikace, webové stránky nebo zkratky (pomocí akce Otevřít URL):

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- Parametr `script` obsahuje absolutní cestu nebo cestu relativní ke složce Cove. Fungují skripty pro Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby a shell.
- Každý parametr `arg` se předá jako samostatný argument (`sys.argv[1:]`, `process.argv.slice(2)`).
- Parametr `input=` předá text, který skript najde v `cove.context["input"]`.
- Cove se otevře a spustí skript v novém terminálu. Při prvním spuštění nabídne možnosti Spustit, Vždy povolit a Zrušit. Takový odkaz může otevřít kterákoliv webová stránka, proto takto povolujte jen skripty, kterým důvěřujete.

Pokud chcete skript spustit bez otevření terminálu a získat jeho výstup, použijte formát x-callback-url:

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Pokud skript skončí se stavem 0, Cove otevře `x-success` s parametrem `result=<what it printed>`. Jinak otevře `x-error` s parametry `errorMessage` a `errorCode`.

## Odkud se skript spustil

Hodnoty `cove.context` (Python) a `context` (Node) říkají skriptu, jak byl spuštěn. Při ručním spuštění i při spuštění akcí ve Zkratkách obsahují `{}`. Pro vstup ze Zkratek použijte `shortcuts.getInput()`.

| `source` | Co skript spustilo | Další údaje v kontextu |
| --- | --- | --- |
| `link` | odkaz `cove://run` | `url`, `input` |
| `x-callback-url` | odkaz `cove://x-callback-url/run` | `url`, `input` |
| `notification` | klepnutí na oznámení odeslané s parametrem `run` | `notification` obsahuje `{id, action}` (`open` nebo ID tlačítka) |
| `widget` | tlačítko nebo aktualizační skript widgetu | `widget` (ID widgetu), `action` (`button` nebo `refresh`) |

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

Kontext je dostupný ve formátu JSON v proměnné prostředí `COVE_CONTEXT`, takže ho mohou číst i skripty v shellu a dalších jazycích.

## Co se může pokazit

- Pokud akce nic nevrátí, skript nic nevypsal ani nezavolal `setOutput`. Podívejte se v Cove do přehledu posledních spuštění. Je dostupný i jako widget.
- `needs-foreground` znamená, že skript použil metodu, která potřebuje Cove na obrazovce. Viz seznam výše.
- `permission-denied` znamená, že oprávnění bylo zamítnuto. Povolte ho v Nastavení › Aplikace › Cove.
- Pokud odkaz nic neudělá, cesta v `script` ve složce Cove neexistuje nebo jste klepli na Zrušit.

## Co dál

- Mezi ukázkami Cove ve složce `cove-sdk` najdete `shortcuts_io.sh` (vstup a výstup akce Run Shell Command) a `run_from_link.py` (spuštění přes odkaz `cove://run` či položku Spotlightu a obsah `cove.context`).
- Návod [Váš den v jednom ranním oznámení](morning-agenda.md) využívá automatizaci, která každý den spustí skript.
- Návod [Uložení webové stránky jako Markdown](save-web-page.md) využívá zkratku z nabídky sdílení v Safari.
- Oprávnění, běh na pozadí a chyby podrobně popisují [Základní principy](../concepts.md).

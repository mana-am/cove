# Koncepty

Tato stránka vysvětluje, jak Cove SDK funguje: jak probíhá volání, co se může pokazit, jaká oprávnění potřebuje, co funguje na pozadí a kam se ukládají soubory. Přečtěte si ji jednou; příručky a referenční dokumentace na ní staví.

## Jak volání funguje

Každá metoda má jeden celý název, například `pim.calendar.getEvents`. Cove udržuje jednu tabulku těchto metod. Python, Node i terminál přistupují ke stejné tabulce, takže každá metoda se chová všude stejně.

- **Python** (Cove Python: `python3` v terminálu Cove, tlačítko Spustit, notebooky, akce aplikace Zkratky): `import cove`. Volání počká na dokončení a vrátí výsledek. Názvy používají podtržítka (`cove.pim.calendar.get_events`) a každý parametr je pojmenovaný (`start_date="2026-12-15"`). Zatímco volání čeká, ostatní vlákna Pythonu běží dál.
- **Node** (Cove Node: `node` v terminálu Cove a tlačítko Spustit): `import { pim } from 'cove'` nebo `const { pim } = require('cove')`. Volání vrací Promise. Názvy používají camelCase a parametry jsou jeden objekt (`{ startDate: '2026-12-15' }`).
- **Terminál**: `cove call <method> '<json>'` vypíše výsledek jako JSON připravený pro `jq`; když je výsledek null (zrušení, nic nenalezeno), nevypíše nic, takže `[ -z "$answer" ]` vám dá vědět. Funguje z jakéhokoli jazyka i jakéhokoli linuxového programu. Skončí s kódem 0, když volání uspělo, 1, když selhalo, 2, když je název metody nebo parametrů chybný, a 130 po stisknutí Ctrl+C. Dva krátké příkazy: `cove notify "Title" "Text"` a `cove methods`.

Parametry a výsledky jsou JSON, jednoduchý způsob zápisu dat jako textu: text, čísla, true a false, seznamy a objekty. Data jsou text ve formátu ISO 8601, například `2026-12-15` nebo `2026-12-15T09:30` (místní čas bez časové zóny).

Nejpoužívanější metody mají v Pythonu a Node krátké názvy: `cove.notify`, `cove.speak`, `cove.copy` a `cove.paste`.

Modul `cove` je součástí Cove a vždy odpovídá verzi aplikace. Neinstalujte balíček `cove` pomocí `pip install` ani `npm install`; vlastní modul Cove se stejně najde jako první. Pokud je vaše Cove novější než metoda, kterou v modulu potřebujete, zavolejte ji podle názvu: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` v Pythonu, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` v Node.

Modul funguje pouze uvnitř Cove na iPhonu a iPadu (`python3`, `python3-linux` a Cove `node`). Na počítači nebo v linuxovém `node-linux` vyvolá chybu `needs-app`. Ostatní linuxové programy mohou používat `cove call`.

<a id="errors"></a>

## Chyby

Volání, které se nezdaří, vyvolá v Pythonu `cove.CoveError` a v Node `CoveError`. V terminálu `cove call` vypíše `cove: <code>: <message>`. Chyba má `code`, zprávu a `retryable`, což říká, zda může mít smysl zkusit to později znovu.

| Kód | Co se stalo | Lze opakovat |
| --- | --- | --- |
| `permission-denied` | Uživatel to nepovolil (systémové oprávnění nebo přístup z terminálu). | ne |
| `needs-foreground` | Vyžaduje otevřené Cove na obrazovce, ale Cove není otevřené (tlačítko widgetu, spuštění Zkratek na pozadí). | ano |
| `capability-unavailable` | Toto zařízení nebo systém to neumí: chybí fotoaparát, starší iOS, vypnutá Apple Intelligence, žádné připojení k síti. | ne |
| `invalid-input` | Chybí parametr, má nesprávný typ nebo hodnotu, kterou nemůže přijmout. | ne |
| `busy` | Právě to používá něco jiného. | ano |
| `timeout` | Trvalo to déle, než metoda dovoluje. Cove to zastavilo. | ano |
| `cancelled` | Program to zastavil: Ctrl+C nebo program skončil dříve. | ne |
| `unknown-method` | Taková metoda v tomto Cove neexistuje. Aktualizujte Cove nebo zkontrolujte název. | ne |
| `native-error` | iOS nahlásil chybu. Zpráva říká, co se stalo. | ne |
| `needs-app` | Modul běží mimo Cove. | ne |

Co dělat u jednotlivých chyb jednoduše: [Když se něco pokazí](troubleshooting.md).

Zrušení ze strany uživatele není chyba. Když někdo klepne na Zrušit v dialogu nebo zavře výběr či list sdílení, volání vrátí `None` v Pythonu a `null` v Node. Vždy to zkontrolujte.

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

## Zrušení pomocí Ctrl+C

Stiskněte Ctrl+C v terminálu, zatímco volání čeká, a volání se také zruší: otevřený dialog se zavře, řeč se zastaví, načítání webové stránky se přeruší. V Pythonu dostanete obvyklou výjimku `KeyboardInterrupt`. `cove call` skončí s kódem 130. Když skončí program v Node, jeho nedokončená volání se zruší.

Každá metoda má také časový limit. Když vyprší, Cove volání zruší a to selže s chybou `timeout`. Dialogy a výběry čekají až deset minut; většina ostatních volání 30 sekund. Referenční dokumentace uvádí limit pro každou metodu.

## Oprávnění

Metody, které čtou osobní data nebo používají hardware, potřebují při prvním použití systémové oprávnění: Kalendáře, Připomínky, Kontakty, Poloha, Fotky, Fotoaparát, Mikrofon, Rozpoznávání řeči, Oznámení, Pohyb a kondice, Bluetooth, Zdraví a Budíky. Referenční dokumentace uvádí, jaké oprávnění každá metoda potřebuje.

- První volání zobrazí systémovou výzvu. Proveďte toto první volání s otevřeným Cove na obrazovce, například spuštěním skriptu jednou z editoru.
- Pokud uživatel odmítne, volání selžou s chybou `permission-denied`. Uživatel to může změnit v Nastavení › Aplikace › Cove.
- Některé oblasti mají metodu, která se pouze zeptá, například `pim.calendar.requestAccess`. Nepotřebujete ji: jakékoli volání se zeptá, když je to potřeba.

Skripty v Cove jsou vaše, takže se Cove neptá znovu u každého skriptu. iOS rozhoduje jednou pro celé Cove.

### Jednorázové schválení v terminálu

V terminálu Cove může běžet jakýkoli linuxový program, včetně balíčků, které jste nainstalovali. Proto když terminálový program (`cove call` nebo program, který ho spouští) poprvé čte určitý druh osobních dat, například váš kalendář nebo polohu, Cove se vás zeptá: „Povolit terminálovým programům používat kalendář?“. Vaše odpověď se uloží pro daný druh dat.

- Programy v Cove Python a Cove Node (`python3`, `node`, tlačítko Spustit) toto nepotřebují; potřebují to jen ostatní terminálové programy.
- Své odpovědi zobrazíte příkazem `cove call app.terminalAccess.list`. Zapomenete je příkazem `cove call app.terminalAccess.reset`, takže se vás zeptá znovu.
- Pokud jste odmítli, volání selže s chybou `permission-denied`. Otázka vyžaduje Cove na obrazovce; bez něj volání selže s chybou `needs-foreground`.

<a id="foreground-and-background"></a>

## Popředí a pozadí

Některé metody něco zobrazují na obrazovce: dialogy, seznamy, výběry, list sdílení, fotoaparát, náhledy souborů. Některé potřebují Cove na obrazovce z jiných důvodů, například pro aktuální polohu. Fungují pouze tehdy, když je Cove otevřené na obrazovce.

Skripty mohou běžet i bez okna: z akce Zkratek, která neotevírá Cove, z tlačítka na widgetu na ploše nebo z obnovovacího skriptu widgetu. Tam tyto metody selžou s chybou `needs-foreground`. Vše ostatní funguje: oznámení, kalendář (jakmile je povolen), zápisy do schránky, Klíčenka, soubory, webové stránky mimo obrazovku, widgety.

Zkontrolujte to před voláním. `app.capabilities.get` vrátí pro každou metodu, zda ji lze použít zde a teď, a pokud ne, proč:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Důvodem je `device` (toto zařízení to nemá), `os` (vyžaduje novější iOS), `needs-foreground` (Cove není na obrazovce) nebo `entry` (tento způsob spuštění to nemůže použít). Z terminálu zobrazí stejný seznam příkaz `cove methods`.

<a id="files-and-paths"></a>

## Soubory a cesty

Soubory, které pro vás SDK vytvoří, jdou do `~/Cove SDK/<kind>`: složky Cove SDK v domovské složce terminálu (`~`), kterou Linux vždy má, bez ohledu na to, jakou složku má editor otevřenou. Je uvnitř aplikace, takže aplikace Soubory ji nezobrazuje: chcete-li soubor zachovat, přesuňte ho do složky Cove nebo do projektu, nebo ho nechte uživatele uložit pomocí `data.fileExport.save`. Například:

- `Photos`: fotky, které jste vybrali, nebo nejnovější z vaší knihovny.
- `Camera`: fotky a videa, které jste pořídili.
- `Scans`: naskenované stránky dokumentů.
- `Imports`: soubory vybrané pomocí systémového výběru souborů.
- `Clipboard`: obrázky ze schránky.
- `Recordings`: nahraný zvuk.

Snímky webových stránek (`web.screenshot`) tam také dostanou svou složku. Metody vrací úplnou cestu ke každému souboru. Stejná cesta funguje v Cove Python, Cove Node i terminálu, bez ohledu na otevřenou složku. Přesuňte nebo smažte tyto soubory, když je už nepotřebujete.

Když metodě předáváte cestu k souboru:

- Úplné cesty jsou nejbezpečnější: `os.path.abspath("notes.txt")` v Pythonu, `path.resolve('notes.txt')` v Node.
- Parametry, jejichž typ je v referenční dokumentaci `path`, berou relativní cestu jako relativní k aktuální složce programu (aktuální složce terminálu pro `cove call`).
- Ostatní souborové parametry čtou relativní cestu jako relativní ke složce Cove (Documents), například `Scripts/water.py`. Skripty určené tlačítkem widgetu, oznámením nebo odkazem `cove://run` fungují stejně.
- Z terminálu musí být soubor ve složce, kterou Cove otevřelo (například vlastní složka Cove nebo projekt, který jste otevřeli), ne jen uvnitř Linuxu (například `/tmp`). Domovská složka `~` funguje také, což je místo, kde jsou výše uvedené soubory.

## Odkud bylo spuštění vyvoláno

Vaše skripty mohou začít i mimo editor: z odkazu, tlačítka widgetu na ploše, klepnutí na oznámení nebo ze Zkratek. Skript zjistí, jak byl spuštěn, v `cove.context` (Python) nebo `context` (Node). Čte se z proměnné prostředí `COVE_CONTEXT`, takže ji mohou číst i programy v jiných jazycích. Když skript spustíte ručně, je prázdná.

| `source` | Spuštěno čím | Další pole |
| --- | --- | --- |
| `link` | odkazem `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | odkazem `cove://x-callback-url/run?script=...` z jiné aplikace | `url`, `input` |
| `notification` | klepnutím na oznámení odeslané s `run` | `notification`: `{ id, action }` |
| `widget` | tlačítkem widgetu nebo jeho obnovovacím skriptem | `widget`, `action` (`button` nebo `refresh`) |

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

- `cove://run?script=Scripts/report.py&arg=today` spustí skript v novém terminálu, takže uvidíte jeho výstup. Opakujte `arg` pro další argumenty; dorazí jako `sys.argv[1:]` nebo `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` spustí ho bez okna a otevře `x-success` s `result=<output>` (`x-error` s `errorMessage=`, když selže). Mohou ho používat aplikace, které podporují x-callback-url.
- Poprvé, když odkaz uvede skript, Cove se zeptá, zda ho spustit. „Vždy povolit“ si daný skript zapamatuje.

Ze Zkratek spouštějí akce Cove Run Shell Command, Run Python Code a Run Python Script váš skript bez otevření Cove. Skript přečte vstup zkratky pomocí `shortcuts.getInput` a nastaví výsledek akce pomocí `shortcuts.setOutput`. Viz [průvodce Zkratkami](guides/shortcuts.md).

## Kontrola, co funguje

- `cove methods` v terminálu vypíše každou metodu a zda ji lze nyní použít.
- `app.capabilities.get` vrátí totéž ve skriptu, spolu s verzí SDK a verzí systému.
- Každá položka v referenční dokumentaci metody uvádí, kde funguje, jaké oprávnění potřebuje, jaký má časový limit a která verze Cove ji přidala.

Pro ty, kteří pracují na samotném Cove: SDK má vlastní test v `sdk/tests` zdrojového kódu Cove. Spustí každou metodu, kterou může, v Pythonu, Node a terminálu v simulátoru a vypíše kontroly, které může provést jen člověk.

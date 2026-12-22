# Cove SDK

Nechte svůj iPhone nebo iPad dělat věci pomocí pár řádků kódu: připomínku každé ráno, widget s tlačítkem nebo text z fotky. Cove SDK je přímo součástí Cove. Nemusíte nic instalovat, funguje offline a je stejné v Pythonu, Node i terminálu.

## Co můžete vytvořit

Každá z těchto položek je krátký recept s celým skriptem, připravený ke zkopírování.

- **[Widget s tlačítkem](guides/water-widget.md)**: Počítejte sklenice vody přímo z plochy, aniž byste museli otevírat Cove.
- **[Váš den v jednom oznámení](guides/morning-agenda.md)**: Dnešní události z kalendáře, každé ráno.
- **[Text z fotografie](guides/photo-ocr.md)**: Vyberte fotku a zkopírujte text, který na ní je.
- **[Shrnutí zkopírovaného textu](guides/summarize-clipboard.md)**: Apple AI přímo v zařízení, zdarma a v soukromí.
- **[Uložení webové stránky](guides/save-web-page.md)**: Uložte si jakýkoli článek jako čistý Markdown.
- **[Safari a nabídka sdílení](guides/safari-and-share.md)**: Spouštějte uživatelské skripty v Safari a posílejte stránky, text nebo fotky do Cove.
- **[Spouštění ze Zkratek nebo přes Siri](guides/shortcuts.md)**: Předejte vstup a získejte výsledek zpět.
- **[Kde jsem a jaké je počasí](guides/location-weather.md)**: Vaše adresa, předpověď a nejbližší kavárna.
- **[Hotové příklady](examples.md)**: Už je máte v zařízení. Stačí jeden otevřít a klepnout na Spustit.

## Váš první skript

Zabere to méně než minutu. Otevřete Cove, vytvořte nový soubor s názvem `hello.py` (nebo `hello.mjs` pro Node) a vložte toto:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
```

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
```

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
```

Klepněte na ▶ (Spustit) v pravém horním rohu editoru. Napoprvé se iOS zeptá, zda může Cove posílat oznámení: klepněte na Povolit. Zobrazí se oznámení a vaše zařízení vás pozdraví.

Přesně tak vypadá volání SDK: název, například `notify`, a několik hodnot, třeba titulek. Článek [Začínáme](getting-started.md) jde o krok dál, s otázkou a odpovědí.

## Co všechno umí

- Oznámení, widgety na ploše, Živé aktivity a vyhledávání Spotlight.
- Vaše kalendáře, připomínky a kontakty, poloha, mapy, budíky a minutky, počasí a Zdraví.
- Fotky a fotoaparát, čtení textu a QR kódů, předčítání a rozpoznávání řeči, přehrávání a nahrávání zvuku.
- Schránka, Klíčenka pro hesla a klíče, výběr souborů a iCloud Drive.
- Upozornění, seznamy, výběry data, náhledy souborů a webové stránky na obrazovce.
- Zkratky a Siri, odkazy spouštějící vaše skripty a Apple AI i překlad přímo v zařízení.

Vše běží přímo na vašem zařízení. Cove nemá žádný prostřední server: váš kalendář, fotky ani poloha nikdy neopustí iPhone nebo iPad, pokud je váš vlastní skript někam neodešle.

## Pojmy, se kterými se setkáte

- **Metoda**: jedna konkrétní věc, kterou SDK umí, například `pim.calendar.getEvents` (čtení událostí kalendáře). Část před poslední tečkou označuje skupinu: `pim` pro osobní data, `media` pro fotky a zvuk a tak dále.
- **Parametr**: hodnota, kterou metodě předáte, například `title` u oznámení.
- **Oprávnění**: iOS se vás jednou zeptá, než bude moci Cove použít váš kalendář, fotky, polohu a další soukromé údaje. Svou volbu můžete kdykoli změnit v Nastavení › Aplikace › Cove.
- **JSON**: jednoduchý způsob zápisu dat jako textu, například `{"title": "Hi"}`. Terminál jej používá pro parametry i výsledky.
- **Promise a await**: v Node vrací volání objekt Promise, což znamená „odpověď dorazí za chvilku“. Napište před volání `await`, abyste na ni počkali.

## Kam pokračovat dál

- [Začínáme](getting-started.md): vaše první skripty v Pythonu, Node a terminálu, krok za krokem.
- [Příklady](examples.md): hotové skripty, co každý z nich dělá a jak ho otevřít.
- [Když se něco pokazí](troubleshooting.md): každá chyba srozumitelně vysvětlená a co s ní dělat.
- [Použití s AI asistenty](ai-assistants.md): nechte ChatGPT, Claude, Codex nebo Cursor psát skripty pro Cove za vás.
- [Koncepty](concepts.md): jak fungují volání, oprávnění, běh na pozadí a soubory.
- [Přechod ze Scriptable](from-scriptable.md): každé API ze Scriptable a co místo něj použít v Cove.
- [Přechod z Pythonisty](from-pythonista.md): moduly z Pythonisty v Cove, co funguje a co ne.
- [Balíček Apple pro Python (apple_fm_sdk)](apple-foundation-models.md): oficiální balíček Apple pro jeho model přímo v zařízení, integrovaný v Cove: konverzace, streamování a nástroje se stejným kódem jako na Macu.
- [Reference](reference/index.md): každá metoda s použitím v Pythonu, Node i terminálu a příkladem.

Tuto dokumentaci otevřete přímo z Cove spuštěním příkazu **Cove SDK: Open Documentation** z nabídky Nápověda nebo z palety příkazů (prohledávatelný seznam všech příkazů Cove; ⇧⌘P na klávesnici). Otevře se na tomto webu ve vašem jazyce. Anglická kopie je vestavěná přímo v Cove pro případ, že jste offline.

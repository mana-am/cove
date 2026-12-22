# Když se něco pokazí

Najděte níže zprávu, kterou jste viděli. Každá část vysvětluje, co znamená běžnými slovy a co s tím dělat.

## Přehled chyb

Když volání nefunguje, váš skript se zastaví s chybou, která má krátký kód. Python a Node zobrazí `CoveError` a terminál vypíše `cove: <code>: <message>`.

| Kód | Co to znamená | Co dělat |
| --- | --- | --- |
| `permission-denied` | Vy (nebo osoba používající skript) jste odmítli oprávnění. | Zapněte ho v Nastavení › Aplikace › Cove. [Více](#permission-denied) |
| `needs-foreground` | Metoda něco zobrazuje na obrazovce, ale Cove není otevřené. | Otevřete Cove a spusťte ji tam. [Více](#needs-foreground) |
| `capability-unavailable` | Toto zařízení nebo verze iOS to neumí. | Ověřte pomocí `cove methods`. [Více](#capability-unavailable) |
| `timeout` | Trvalo to příliš dlouho, takže to Cove zastavilo. | Zkuste to znovu nebo dejte metodě více času. [Více](#timeout) |
| `invalid-input` | Zadaná hodnota chybí, má překlep nebo je nesprávného typu. | Porovnejte se stránkou metody v referenci. [Více](#invalid-input) |
| `busy` | Něco jiného to právě používá. | Chvíli počkejte a zkuste to znovu. |
| `cancelled` | Program volání zastavil: Ctrl+C, nebo skončil dříve. | V Node použijte `await` u každého volání. |
| `unknown-method` | Tato verze Cove tuto metodu nemá. | Zkontrolujte pravopis nebo aktualizujte Cove. |
| `native-error` | iOS nahlásilo problém. | Přečtěte si zprávu: říká, co nahlásilo iOS. |
| `needs-app` | Skript běží mimo Cove. | Spusťte ho v Cove. [Více](#needs-app) |

Klepnutí na Zrušit v dialogu nebo výběru není chyba. Volání vrátí `None` v Pythonu a `null` v Node, takže s tím počítejte.

<a id="permission-denied"></a>

## `permission-denied`: odmítli jste oprávnění

iOS se jednou zeptá, než může Cove použít soukromé údaje: vaše kalendáře, připomínky, kontakty, fotky, polohu, fotoaparát, mikrofon a podobně. Pokud jste klepli na Nepovolovat, každé další volání selže s chybou `permission-denied` a iOS se už znovu nezeptá.

Chcete-li to opravit, otevřete aplikaci Nastavení, přejděte do **Aplikace › Cove** a oprávnění zapněte. Poté skript spusťte znovu.

> Oprávnění se vyžaduje pouze tehdy, když je Cove otevřené na obrazovce. Nový skript spusťte nejprve jednou v Cove a odpovězte na dotazy, než ho spustíte z widgetu nebo ze Zkratek.

<a id="terminal-approval"></a>

## Terminál se ptá „Allow terminal programs to use …?“

V terminálu Cove může běžet jakýkoli linuxový program, včetně programů, které jste si nainstalovali. Když tedy terminálový program poprvé čte jeden druh soukromých dat pomocí `cove call`, například váš kalendář, Cove se vás jednou zeptá. Vaše odpověď se uloží pro daný druh dat.

- Skripty v Pythonu a Node v Cove (`python3`, `node`, tlačítko Spustit) se neptají. Ptají se jen ostatní terminálové programy.
- Zobrazení vašich odpovědí: `cove call app.terminalAccess.list`.
- Změna rozhodnutí: `cove call app.terminalAccess.reset` zapomene všechny odpovědi, takže se vás příště zeptá znovu. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` zapomene jen jednu.

Pokud jste odpověděli ne, volání selže s chybou `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove není na obrazovce

Některé metody něco zobrazují: upozornění, seznamy, výběry, fotoaparát, list sdílení. Některé potřebují Cove na obrazovce z jiných důvodů, například kvůli vaší aktuální poloze nebo čtení schránky. Fungují pouze tehdy, když je Cove otevřené.

Skripty spuštěné z tlačítka widgetu, obnovovacího skriptu widgetu nebo akce ve Zkratkách, která neotevírá Cove, běží bez okna. Tam tyto metody selžou s chybou `needs-foreground`.

- Spusťte skript raději v Cove, pomocí ▶ nebo v terminálu.
- Ve Zkratkách použijte **Run Command in Cove**: nejprve otevře Cove.
- Nebo to nejprve zkontrolujte a udělejte něco tiššího, například oznámení. `app.capabilities.get` vám řekne, co právě funguje. Viz [Popředí a pozadí](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: toto zařízení to neumí

Metoda existuje, ale toto zařízení nebo tato verze iOS ji neumí použít. Běžné důvody:

- Zařízení postrádá hardware: iPad neumí číst štítky NFC ani přehrávat haptické vzory a simulátor nemá fotoaparát.
- iOS je příliš staré: lokální AI (`ai.local`), překlad (`ai.translate`) a budíky (`pim.alarm`) vyžadují iOS 26 nebo novější.
- Nastavení je vypnuté: lokální AI vyžaduje zapnutou funkci Apple Intelligence v Nastavení.
- Není připojení k internetu: počasí a mapy ho potřebují.

Napište `cove methods` do terminálu, abyste viděli všechny metody a zda na tomto zařízení právě fungují. Ve skriptu vrátí `app.capabilities.get` stejný seznam včetně důvodu. [Příklady](examples.md) přeskočí chybějící funkci s krátkou zprávou, takže můžete zkopírovat, jak to dělají.

<a id="timeout"></a>

## `timeout`: trvalo to příliš dlouho

Každá metoda má časový limit, aby skript nikdy nečekal věčně. Upozornění a výběry na vás čekají až deset minut; většina ostatních volání 30 sekund. Stránka každé metody v referenci uvádí její limit.

- Zkuste to znovu: důvodem bývá pomalá síť nebo zaneprázdněné zařízení.
- Webové stránky (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` a stahování z iCloudu přijímají parametr `timeout`: dejte jim více sekund.

<a id="invalid-input"></a>

## `invalid-input`: hodnota je nesprávná

Parametr chybí, má překlep nebo je nesprávného typu (text tam, kde má být číslo). Nejprve zkontrolujte toto:

- Názvy: Python používá podtržítka (`start_date`), Node používá camelCase v jednom objektu (`{ startDate }`) a terminál používá stejné názvy jako Node, v JSONu.
- Data jsou text, například `2026-12-15` nebo `2026-12-15T09:30`.
- V terminálu dejte JSON do jednoduchých uvozovek: `cove call ui.toast '{"text":"Hi"}'`.

Chybová zpráva uvádí název parametru. Stránka každé metody v [referenci](reference/index.md) uvádí její parametry.

## Oznámení se nezobrazují

- Oznámení mohou být pro Cove vypnutá. Zkontrolujte Nastavení › Aplikace › Cove › Oznámení, nebo spusťte `cove call extension.notification.getStatus`.
- Soustředění, například Nerušit nebo Spánek, je může skrývat.
- Oznámení s parametrem `delay` nebo `date` přijde později. `extension.notification.getPending` vypíše ta, která stále čekají.
- Opětovné odeslání se stejným `id` nahradí předchozí oznámení místo přidání dalšího.

<a id="files"></a>

## Kde jsou moje soubory?

Soubory, které pro vás SDK vytvoří, například vybrané fotky, skeny, nahrávky a snímky webových stránek, se ukládají do složky nazvané `Cove SDK` v domovské složce terminálu: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` a tak dále. Metody vracejí úplnou cestu ke každému souboru a tato cesta funguje v Pythonu, Node i v terminálu.

Aplikace Soubory tuto složku nezobrazuje. Chcete-li soubor zachovat, přesuňte ho do složky Cove nebo do projektu, nebo ho nechte uživatele uložit pomocí `data.fileExport.save`. Soubory, které už nepotřebujete, smažte.

Když metodě předáváte cestu k souboru, nejbezpečnější je úplná cesta. Relativní cesty jsou vysvětleny v [Soubory a cesty](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app` nebo „No module named cove“

Modul `cove` funguje pouze uvnitř aplikace Cove na iPhonu a iPadu.

- Na počítači fungovat nemůže: není tam žádné zařízení, se kterým by komunikoval. Napište skript na počítači a pak ho spusťte v Cove.
- Nepoužívejte `pip install cove` ani `npm install cove`. To jsou balíčky jiných lidí se stejným názvem. Vlastní modul Cove už v aplikaci je.
- V terminálu Cove ho linuxový `node-linux` nemá (`python3-linux` ano). Použijte `python3` nebo `node` z Cove, případně `cove call` z jakéhokoli jiného linuxového programu.

## Stále si nevíte rady?

- Spusťte `cove methods` a `cove call app.capabilities.get` a podívejte se, co o metodě říkají.
- Vyzkoušejte odpovídající [příklad](examples.md). Pokud funguje, porovnejte ho se svým skriptem.
- Zeptejte se nás: [Podpora](https://coveide.app/support/).

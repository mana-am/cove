# Začínáme

Váš první skript pro Cove SDK zabere jen pár minut: pošle oznámení a nahlas vás pozdraví. Potřebujete jen Cove a nic víc: modul `cove` (část Cove, se kterou vaše skripty komunikují) je vestavěný, takže není třeba nic instalovat.

## Python

Vytvořte soubor `hello.py` v libovolné složce, kterou máte v Cove otevřenou:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Stiskněte ▶ (Spustit) vpravo nahoře v editoru nebo napište `python3 hello.py` do terminálu v Cove. Poprvé se vás iOS zeptá, zda smí Cove posílat oznámení: klepněte na Povolit. Pak se zobrazí oznámení a vaše zařízení řekne „Hello from Cove“.

V Pythonu každé volání počká na dokončení a vrátí výsledek. Názvy používají podtržítka a každý parametr (hodnota, kterou volání předáváte) je pojmenovaný: `title="..."`.

### Cove Python a Linux Python

Cove obsahuje dvě prostředí Pythonu a modul `cove` funguje v obou:

- **Cove Python (`python3`, `pip`, tlačítko ▶ Spustit, notebooky a Zkratky)**: Python 3.14 běžící nativně přímo v aplikaci. Spustí se během milisekund, funguje offline s předinstalovanými knihovnami NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` a `apple_fm_sdk` a umožňuje instalovat čistě pythonové balíčky pomocí `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` nebo `COVE_PYTHON_DISABLE=1`)**: plnohodnotný Linux Python v terminálovém prostředí Cove. Použijte ho, když balíček vyžaduje nativní kompilaci v C/Rustu nebo systémové knihovny Linuxu, případně když pracujete se soubory mimo složky Cove.

## JavaScript a TypeScript

Vytvořte soubor `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Stiskněte ▶ (Spustit) nebo napište `node hello.mjs` do terminálu. V Node každé volání vrací Promise: způsob, jakým JavaScript říká „odpověď přijde za chvilku“. Napište před volání `await`, abyste na ni počkali. Parametry tvoří jeden objekt, `{ title: '...' }`. Přípona `.mjs` vám umožní používat `await` na nejvyšší úrovni souboru. V souboru `.js` použijte `const { notify } = require('cove')` uvnitř `async` funkce. Dáváte přednost TypeScriptu? Pojmenujte soubor `hello.ts`: Cove ho spustí tak, jak je, a editor zná typy všech metod.

## Terminál

Jakýkoli program v terminálu Cove může používat SDK pomocí `cove call`, takže funguje i z Bash, PHP, Ruby a linuxových programů:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` přijme celý název metody a její parametry jako JSON (data zapsaná jako text, například `{"text":"Hi"}`) a vypíše výsledek jako JSON. Když není žádný výsledek (`null`, například po klepnutí na Zrušit), nevypíše nic. `cove methods` vypíše všechny metody a informaci, zda je lze právě teď použít.

## Položte otázku

Dialogová okna fungují stejně. Tento skript se zeptá na vaše jméno a pozdraví vás:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

Když klepnete na Zrušit, volání vrátí `None` v Pythonu a `null` v Node. To není chyba.

## Když se něco pokazí

Volání, které neuspěje, vyvolá chybu s kódem, který říká proč:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

Nejčastější kódy: `permission-denied` (odmítli jste oprávnění; změňte to v Nastavení › Aplikace › Cove) a `needs-foreground` (metoda zobrazuje něco na obrazovce, takže Cove musí být otevřené). Všechny kódy srozumitelně a s návodem, co dělat: [Když se něco pokazí](troubleshooting.md).

## Hotové příklady ke spuštění

Cove obsahuje krátké ukázkové skripty pro každou část SDK. Vyberte **Soubor › Otevřít příklady** v Cove (nebo podržte prst na ikoně Cove a vyberte **Příklady a kurzy**), otevřete složku `cove-sdk`, otevřete soubor a stiskněte ▶. [Příklady](examples.md) obsahují jejich kompletní seznam spolu s tím, co každý z nich dělá a jaké oprávnění může vyžadovat.

- `hello_device.py`: výše uvedené skripty v jednom souboru: informace o zařízení, hmatová odezva a věta přečtená nahlas.
- `dialogs.py`: textová pole, seznamy, data, upozornění a bannery.
- `notifications.py`: oznámení s tlačítky, které po klepnutí skript spustí znovu.
- `device_status.sh`: totéž z bashe pomocí `cove call` a `jq`.

Každý příklad si poradí s funkcí, kterou zařízení nemá (simulátor nemá fotoaparát), krátkou zprávou, takže můžete spustit všechny.

## Další kroky

- Vytvořte si widget na plochu: [Widget pro pitný režim](guides/water-widget.md).
- Získejte každé ráno dnešní události: [Ranní přehled](guides/morning-agenda.md).
- Spusťte skript ze Zkratek nebo přes Siri: [Zkratky](guides/shortcuts.md).
- Komunikujte s modelem Apple přímo na zařízení pomocí oficiálního pythonového balíčku Apple, se stejným kódem jako na Macu: [Pythonový balíček Apple (apple_fm_sdk)](apple-foundation-models.md).
- Nechte si skripty napsat AI asistentem: spusťte **Cove SDK: Add Instructions for AI to This Project** z palety příkazů nebo se podívejte na [Použití s AI asistenty](ai-assistants.md).
- Otevřete tuto dokumentaci přímo z Cove: spusťte **Cove SDK: Open Documentation** z palety příkazů nebo z nabídky Nápověda. Otevře se na webu ve vašem jazyce, nebo jako anglická kopie vestavěná v Cove, když jste offline.
- Prohlédněte si všechny metody: [Reference](reference/index.md).

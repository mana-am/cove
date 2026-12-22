# Začíname

Váš prvý skript v Cove SDK zaberie len pár minút: pošle oznámenie a nahlas pozdraví. Potrebujete iba Cove a nič viac: modul `cove` (časť aplikácie Cove, s ktorou vaše skripty komunikujú) je už zabudovaný, takže nemusíte nič inštalovať.

## Python

Vytvorte súbor s názvom `hello.py` v ľubovoľnom priečinku, ktorý máte otvorený v Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Stlačte ▶ (Spustiť) v pravom hornom rohu editora alebo napíšte `python3 hello.py` v termináli aplikácie Cove. Prvýkrát sa vás iOS opýta, či môže Cove posielať oznámenia: klepnite na Povoliť. Potom sa zobrazí oznámenie a zariadenie povie „Hello from Cove“.

V Pythone každé volanie počká, kým sa dokončí, a vráti výsledok. Názvy používajú podčiarkovníky a každý parameter (hodnota, ktorú volaniu odovzdáte) je pomenovaný: `title="..."`.

### Cove Python a Linux Python

Cove obsahuje dve prostredia Pythonu a modul `cove` funguje v oboch:

- **Cove Python (`python3`, `pip`, tlačidlo ▶ Spustiť, notebooky a Skratky)**: Python 3.14 bežiaci natívne priamo v aplikácii. Spustí sa za milisekundy, funguje offline s už zabudovanými knižnicami NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` a `apple_fm_sdk` a umožňuje inštalovať čisto pythonové balíky pomocou `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` alebo `COVE_PYTHON_DISABLE=1`)**: plnohodnotný Linux Python v terminálovom prostredí aplikácie Cove. Použite ho, keď balík vyžaduje natívnu kompiláciu v C/Ruste alebo linuxové systémové knižnice, prípadne keď pracujete so súbormi mimo priečinkov Cove.

## JavaScript a TypeScript

Vytvorte súbor s názvom `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Stlačte ▶ (Spustiť) alebo napíšte `node hello.mjs` v termináli. V Node každé volanie vracia Promise: spôsob, akým JavaScript hovorí, že „odpoveď príde o chvíľu“. Pred volanie napíšte `await`, aby ste na ňu počkali. Parametre tvoria jeden objekt, `{ title: '...' }`. Prípona `.mjs` vám umožní používať `await` priamo na najvyššej úrovni súboru. V súbore `.js` použite `const { notify } = require('cove')` vnútri funkcie `async`. Dávate prednosť TypeScriptu? Pomenujte súbor `hello.ts`: Cove ho spustí tak, ako je, a editor pozná typy všetkých metód.

## Terminál

Akýkoľvek program v termináli aplikácie Cove môže používať SDK pomocou `cove call`, takže funguje aj z Bashu, PHP, Ruby a linuxových programov:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` prijíma celý názov metódy a jej parametre ako JSON (údaje zapísané ako text, napríklad `{"text":"Hi"}`) a výsledok vypíše ako JSON. Keď výsledok neexistuje (`null`, napríklad po klepnutí na Zrušiť), nevypíše nič. `cove methods` vypíše všetky metódy a to, či ich možno práve teraz použiť.

## Položenie otázky

Dialógové okná fungujú rovnako. Tento skript sa opýta na vaše meno a pozdraví vás:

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

Keď klepnete na Zrušiť, volanie vráti `None` v Pythone a `null` v Node. Nie je to chyba.

## Keď sa niečo pokazí

Volanie, ktoré nefunguje, vyvolá chybu s kódom, ktorý vysvetľuje prečo:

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

Najčastejšie kódy: `permission-denied` (zamietli ste povolenie; zmeňte ho v Nastavenia › Aplikácie › Cove) a `needs-foreground` (metóda niečo zobrazuje na obrazovke, takže Cove musí byť otvorené). Všetky kódy, zrozumiteľne vysvetlené aj s postupom, čo robiť: [Keď sa niečo pokazí](troubleshooting.md).

## Pripravené ukážky

Cove obsahuje krátke ukážkové skripty pre každú časť SDK. V Cove vyberte **Súbor › Otvoriť ukážky** (alebo podržte prst na ikone Cove a vyberte **Ukážky a kurzy**), otvorte priečinok `cove-sdk`, otvorte súbor a stlačte ▶. Stránka [Ukážky](examples.md) obsahuje ich kompletný zoznam spolu s tým, čo ktorá robí a aké povolenie si môže vyžiadať.

- `hello_device.py`: vyššie uvedené skripty v jednom súbore: informácie o zariadení, hmatová odozva a veta nahlas.
- `dialogs.py`: textové polia, zoznamy, dátumy, upozornenia a bannery.
- `notifications.py`: oznámenie s tlačidlami, ktoré po klepnutí znova spustí skript.
- `device_status.sh`: to isté z bashu pomocou `cove call` a `jq`.

Každá ukážka ošetrí funkciu, ktorú zariadenie nemá (napríklad simulátor nemá fotoaparát), krátkou správou, takže ich môžete spustiť všetky.

## Ďalšie kroky

- Vytvorte widget na plochu: [Widget vody](guides/water-widget.md).
- Získajte dnešné udalosti každé ráno: [Ranný program](guides/morning-agenda.md).
- Spustite skript zo Skratiek alebo cez Siri: [Skratky](guides/shortcuts.md).
- Komunikujte s lokálnym modelom Apple pomocou vlastného pythonového balíka od Apple, rovnakým kódom ako na Macu: [Pythonový balík Apple (apple_fm_sdk)](apple-foundation-models.md).
- Nechajte AI asistenta písať skripty za vás: spustite **Cove SDK: Add Instructions for AI to This Project** z palety príkazov alebo si pozrite [Používanie s AI asistentmi](ai-assistants.md).
- Otvorte túto dokumentáciu z Cove: spustite **Cove SDK: Open Documentation** z palety príkazov alebo z ponuky Pomocník. Otvorí ju na webe vo vašom jazyku, alebo anglickú kópiu zabudovanú v Cove, keď ste offline.
- Pozrite si všetky metódy: [Referencia](reference/index.md).

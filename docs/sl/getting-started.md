# Začetek

Vaš prvi skript za Cove SDK vam bo vzel le nekaj minut: pošlje obvestilo in na glas pozdravi. Potrebujete le Cove in ničesar drugega: modul `cove` (del aplikacije Cove, s katerim komunicirajo vaši skripti) je že vgrajen, zato vam ni treba ničesar namestiti.

## Python

Ustvarite datoteko `hello.py` v kateri koli mapi, ki jo imate odprto v aplikaciji Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Pritisnite ▶ (Zaženi) v zgornjem desnem kotu urejevalnika ali v terminalu aplikacije Cove vnesite `python3 hello.py`. Ob prvem zagonu vas bo iOS vprašal, ali lahko Cove pošilja obvestila: tapnite Dovoli. Nato se bo prikazalo obvestilo in vaša naprava bo izgovorila "Hello from Cove".

V Pythonu vsak klic počaka, da se zaključi, in vrne rezultat. Imena uporabljajo podčrtaje, vsak parameter (vrednost, ki jo podate klicu) pa je poimenovan: `title="..."`.

### Cove Python in Linux Python

Cove vključuje dve okolji Python, modul `cove` pa deluje v obeh:

- **Cove Python (`python3`, `pip`, gumb ▶ Zaženi, beležke in Bližnjice)**: Python 3.14, ki teče nativno znotraj aplikacije. Zažene se v nekaj milisekundah, deluje brez povezave z že vgrajenimi paketi NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` in `apple_fm_sdk` ter omogoča namestitev čistih paketov Python z ukazom `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` ali `COVE_PYTHON_DISABLE=1`)**: polni Linux Python znotraj terminalskega okolja aplikacije Cove. Uporabite ga, kadar paket potrebuje nativno prevajanje v C/Rust ali sistemske knjižnice Linux, oziroma pri delu z datotekami zunaj map aplikacije Cove.

## JavaScript in TypeScript

Ustvarite datoteko `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Pritisnite ▶ (Zaženi) ali v terminalu vnesite `node hello.mjs`. V okolju Node vsak klic vrne Promise: to je način, s katerim JavaScript pove, da "odgovor pride malo pozneje". Pred klic napišite `await`, da počakate nanj. Parametri so podani kot en objekt, `{ title: '...' }`. Končnica `.mjs` omogoča uporabo `await` na vrhu datoteke. V datoteki `.js` uporabite `const { notify } = require('cove')` znotraj funkcije `async`. Raje uporabljate TypeScript? Datoteko poimenujte `hello.ts`: Cove jo bo zagnal takšno, kot je, urejevalnik pa pozna tipe vseh metod.

## Terminal

Kateri koli program v terminalu aplikacije Cove lahko uporablja SDK z ukazom `cove call`, zato deluje tudi iz okolij Bash, PHP, Ruby in programov za Linux:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` sprejme polno ime metode in njene parametre kot JSON (podatke, zapisane kot besedilo, na primer `{"text":"Hi"}`) ter izpiše rezultat kot JSON. Kadar rezultata ni (`null`, na primer po kliku Prekliči), ne izpiše ničesar. `cove methods` izpiše seznam vseh metod in podatek, ali jih je trenutno mogoče uporabiti.

## Zastavite vprašanje

Pogovorna okna delujejo na enak način. Ta skript vpraša po vašem imenu in vas pozdravi:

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

Ko tapnete Prekliči, klic vrne `None` v Pythonu in `null` v Node. To ni napaka.

## Ko gre kaj narobe

Klic, ki ne uspe, sproži napako s kodo, ki pove, zakaj:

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

Najpogostejši kodi: `permission-denied` (zavrnili ste dovoljenje; spremenite ga v Nastavitve › Aplikacije › Cove) in `needs-foreground` (metoda nekaj prikaže na zaslonu, zato mora biti Cove odprt). Vse kode, razložene preprosto in z navodili za ukrepanje: [Ko gre kaj narobe](troubleshooting.md).

## Primeri, pripravljeni za zagon

Cove vključuje kratke vzorčne skripte za vsak del SDK-ja. V aplikaciji Cove izberite **Datoteka › Odpri primere** (ali pritisnite in zadržite ikono aplikacije Cove ter izberite **Primeri in tečaji**), odprite mapo `cove-sdk`, odprite datoteko in pritisnite ▶. [Primeri](examples.md) vsebujejo seznam vseh, skupaj z opisom njihovega delovanja in dovoljenji, ki jih lahko zahtevajo.

- `hello_device.py`: zgornji skripti v eni datoteki: podatki o napravi, dotik, ki ga lahko občutite, in stavek na glas.
- `dialogs.py`: besedilna polja, seznami, datumi, opozorila in pasice.
- `notifications.py`: obvestilo z gumbi, ki ob tapu znova zažene skript.
- `device_status.sh`: enako iz lupine bash, z ukazoma `cove call` in `jq`.

Vsak primer s kratkim sporočilom obravnava funkcije, ki jih naprava nima (simulator nima kamere), zato jih lahko zaženete vse.

## Naslednji koraki

- Ustvarite pripomoček za začetni zaslon: [Pripomoček za vodo](guides/water-widget.md).
- Vsako jutro pridobite današnje dogodke: [Jutranji dnevni red](guides/morning-agenda.md).
- Zaženite skript iz aplikacije Bližnjice ali s Siri: [Bližnjice](guides/shortcuts.md).
- Pogovarjajte se z Applovim modelom v napravi z Applovim lastnim paketom Python, z enako kodo kot na Macu: [Applov paket Python (apple_fm_sdk)](apple-foundation-models.md).
- Naj vam AI-pomočnik napiše skripte: v paleti ukazov zaženite **Cove SDK: Add Instructions for AI to This Project** ali si oglejte [Uporaba z AI-pomočniki](ai-assistants.md).
- Odprite to dokumentacijo iz aplikacije Cove: v paleti ukazov ali meniju Pomoč zaženite **Cove SDK: Open Documentation**. Dokumentacija se bo odprla na spletnem mestu v vašem jeziku, če pa nimate povezave, se bo odprla vgrajena angleška različica v aplikaciji Cove.
- Oglejte si vse metode: [Referenca](reference/index.md).

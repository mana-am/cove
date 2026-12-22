# Aan die gang

Jou eerste Cove SDK-skrip neem net 'n paar minute: dit stuur 'n kennisgewing en sê hallo hardop. Jy het net Cove nodig en niks anders nie: die `cove`-module (die deel van Cove waarmee jou skripte praat) is ingebou, so jy hoef niks te installeer nie.

## Python

Skep 'n lêer genaamd `hello.py` in enige gids wat jy in Cove oop het:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Druk ▶ (Run) regs bo in die redigeerder, of tik `python3 hello.py` in Cove se terminaal. Die eerste keer vra iOS of Cove kennisgewings mag stuur: tik Laat toe. Daarna verskyn die kennisgewing en jou toestel sê "Hello from Cove".

In Python wag elke oproep totdat dit klaar is en gee dan die resultaat terug. Name gebruik onderstrepe, en elke parameter ('n waarde wat jy aan die oproep gee) het 'n naam: `title="..."`.

### Cove Python en Linux Python

Cove sluit twee Python-omgewings in, en die `cove`-module werk in albei:

- **Cove Python (`python3`, `pip`, die ▶ Run-knoppie, notaboeke en Kortpaaie)**: Python 3.14 wat direk binne die app loop. Dit begin in millisekondes, werk vanlyn met NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` en `apple_fm_sdk` reeds ingebou, en laat jou suiwer Python-pakkette met `pip install` installeer.
- **Linux Python (`python3-linux`, `pip-linux`, of `COVE_PYTHON_DISABLE=1`)**: die volledige Linux Python binne Cove se terminaalomgewing. Gebruik dit wanneer 'n pakket inheemse C/Rust-kompilering of Linux-stelselbiblioteke benodig, of wanneer jy met lêers buite Cove se gidse werk.

## JavaScript en TypeScript

Skep 'n lêer genaamd `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Druk ▶ (Run), of tik `node hello.mjs` in die terminaal. In Node gee elke oproep 'n Promise terug: JavaScript se manier om te sê "die antwoord kom 'n bietjie later". Skryf `await` voor die oproep om daarvoor te wag. Die parameters is een objek, `{ title: '...' }`. Die `.mjs`-uitgang laat jou `await` bo-aan die lêer gebruik. In 'n `.js`-lêer, gebruik `const { notify } = require('cove')` binne 'n `async`-funksie. Verkies jy TypeScript? Noem die lêer `hello.ts`: Cove laat dit net so loop, en die redigeerder ken elke metode se tipes.

## Die terminaal

Enige program in Cove se terminaal kan die SDK gebruik met `cove call`, so dit werk ook vanuit Bash, PHP, Ruby en Linux-programme:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` neem die metode se volle naam en sy parameters as JSON (data wat as teks geskryf is, soos `{"text":"Hi"}`), en druk die resultaat as JSON. Wanneer daar geen resultaat is nie (`null`, byvoorbeeld ná Kanselleer), druk dit niks nie. `cove methods` lys elke metode en of dit op die oomblik gebruik kan word.

## Vra 'n vraag

Dialoë werk op dieselfde manier. Hierdie skrip vra vir jou naam en groet jou:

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

Wanneer jy Kanselleer tik, gee die oproep `None` in Python en `null` in Node terug. Dit is nie 'n fout nie.

## Wanneer iets verkeerd loop

'n Oproep wat nie werk nie, veroorsaak 'n fout met 'n kode wat sê hoekom:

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

Die algemeenste kodes: `permission-denied` (jy het nee gesê vir 'n toestemming; verander dit in Instellings › Apps › Cove) en `needs-foreground` (die metode wys iets op die skerm, so Cove moet oop wees). Elke kode, in gewone taal en met wat om te doen: [Wanneer iets verkeerd loop](troubleshooting.md).

## Gereed-om-te-loop voorbeelde

Cove kom met kort voorbeeldskripte vir elke deel van die SDK. Kies **File › Open Examples** in Cove (of raak en hou Cove se ikoon en kies **Examples & Courses**), maak die `cove-sdk`-gids oop, maak 'n lêer oop en druk ▶. [Voorbeelde](examples.md) lys almal, met wat elkeen doen en die toestemming waarvoor dit dalk vra.

- `hello_device.py`: die skripte hierbo in een lêer: toestelinligting, 'n tik wat jy kan voel, 'n sin hardop.
- `dialogs.py`: teksvelde, lyste, datums, waarskuwings en baniere.
- `notifications.py`: 'n kennisgewing met knoppies wat die skrip weer laat loop wanneer jy daarop tik.
- `device_status.sh`: dieselfde vanuit bash, met `cove call` en `jq`.

Elke voorbeeld hanteer 'n funksie wat die toestel nie het nie ('n simulator het geen kamera nie) met 'n kort boodskap, sodat jy almal kan laat loop.

## Volgende stappe

- Maak 'n tuisskerm-legstuk: [Water-legstuk](guides/water-widget.md).
- Kry vandag se gebeure elke oggend: [Oggendagenda](guides/morning-agenda.md).
- Laat 'n skrip loop vanuit Kortpaaie of Siri: [Kortpaaie](guides/shortcuts.md).
- Praat met Apple se toestelmodel met Apple se eie Python-pakket, dieselfde kode as op 'n Mac: [Apple se Python-pakket (apple_fm_sdk)](apple-foundation-models.md).
- Laat 'n KI-assistent skripte vir jou skryf: voer **Cove SDK: Add Instructions for AI to This Project** uit die opdragpalet uit, of sien [Gebruik met KI-assistente](ai-assistants.md).
- Maak hierdie dokumentasie vanuit Cove oop: voer **Cove SDK: Open Documentation** uit die opdragpalet of die Help-kieslys uit. Dit maak dit op die webwerf in jou taal oop, of die Engelse kopie wat in Cove ingebou is wanneer jy vanlyn is.
- Sien elke metode: [Verwysing](reference/index.md).

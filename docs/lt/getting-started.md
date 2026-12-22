# Darbo pradžia

Pirmąjį „Cove“ SDK scenarijų parašysite per kelias minutes: jis išsiųs pranešimą ir garsiai pasisveikins. Jums tereikia Cove ir nieko daugiau: modulis `cove` (Cove dalis, su kuria bendrauja jūsų scenarijai) jau yra integruotas, todėl nieko papildomai diegti nereikia.

## Python

Sukurkite failą `hello.py` bet kuriame Cove atidarytame aplanke:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Paspauskite ▶ (Vykdyti) redaktoriaus viršuje dešinėje arba Cove terminale įveskite `python3 hello.py`. Pirmą kartą iOS paklaus, ar Cove gali siųsti pranešimus: bakstelėkite Leisti. Tada pasirodys pranešimas, o jūsų įrenginys ištars „Hello from Cove“.

Naudojant Python, kiekvienas iškvietimas palaukia, kol bus baigtas, ir grąžina rezultatą. Pavadinimuose naudojami apatiniai brūkšniai, o kiekvienas parametras (iškvietimui perduodama reikšmė) turi pavadinimą: `title="..."`.

### Cove Python ir Linux Python

Cove turi dvi Python aplinkas, ir modulis `cove` veikia abiejose:

- **Cove Python (`python3`, `pip`, mygtukas ▶ Vykdyti, užrašinės ir Sparčiosios komandos)**: Python 3.14, veikiantis tiesiogiai programėlėje. Jis pasileidžia per kelias milisekundes, veikia neprisijungus su jau įdiegtais NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` bei `apple_fm_sdk` ir leidžia diegti grynojo Python paketus naudojant `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` arba `COVE_PYTHON_DISABLE=1`)**: visavertis Linux Python Cove terminalo aplinkoje. Naudokite jį, kai paketui reikia natyvaus C/Rust kompiliavimo arba Linux sisteminių bibliotekų, arba kai dirbate su failais už Cove aplankų ribų.

## JavaScript ir TypeScript

Sukurkite failą `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Paspauskite ▶ (Vykdyti) arba terminale įveskite `node hello.mjs`. Naudojant Node, kiekvienas iškvietimas grąžina Promise: taip JavaScript pasako, kad atsakymas bus šiek tiek vėliau. Prieš iškvietimą parašykite `await`, kad jo palauktumėte. Parametrai perduodami kaip vienas objektas `{ title: '...' }`. Galūnė `.mjs` leidžia naudoti `await` failo viršuje. Faile `.js` naudokite `const { notify } = require('cove')` funkcijos `async` viduje. Labiau mėgstate TypeScript? Pavadinkite failą `hello.ts`: Cove jį paleis tiesiogiai, o redaktorius žinos visų metodų tipus.

## Terminalas

Bet kuri programa Cove terminale gali naudoti SDK per `cove call`, todėl tai veikia ir iš Bash, PHP, Ruby bei Linux programų:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` priima pilną metodo pavadinimą ir jo parametrus JSON formatu (kaip tekstą užrašytus duomenis, pavyzdžiui, `{"text":"Hi"}`) ir išveda rezultatą JSON formatu. Kai rezultato nėra (`null`, pavyzdžiui, paspaudus Atšaukti), nieko neišvedama. `cove methods` išvardija visus metodus ir nurodo, ar juos galima naudoti dabar.

## Užduokite klausimą

Dialogai veikia lygiai taip pat. Šis scenarijus paklausia jūsų vardo ir su jumis pasisveikina:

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

Kai bakstelite Atšaukti, iškvietimas Python aplinkoje grąžina `None`, o Node – `null`. Tai nėra klaida.

## Kai kažkas nepavyksta

Nepavykęs iškvietimas sukelia klaidą su kodu, nurodančiu priežastį:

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

Dažniausi kodai: `permission-denied` (nesuteikėte leidimo; pakeiskite tai Nustatymai › Programos › Cove) ir `needs-foreground` (metodas ką nors rodo ekrane, todėl Cove turi būti atidaryta). Visi kodai paprastais žodžiais ir ką daryti: [Kai kažkas nepavyksta](troubleshooting.md).

## Paruošti vykdymui pavyzdžiai

Cove turi trumpus pavyzdinius scenarijus kiekvienai SDK daliai. Cove pasirinkite **Failas › Atidaryti pavyzdžius** (arba palieskite ir palaikykite Cove piktogramą ir pasirinkite **Pavyzdžiai ir kursai**), atidarykite aplanką `cove-sdk`, atidarykite failą ir paspauskite ▶. Puslapyje [Pavyzdžiai](examples.md) jie visi išvardyti kartu su aprašymu, ką kiekvienas daro ir kokio leidimo gali paprašyti.

- `hello_device.py`: aukščiau pateikti scenarijai viename faile: įrenginio informacija, juntamas bakstelėjimas, garsiai ištartas sakinys.
- `dialogs.py`: teksto laukai, sąrašai, datos, įspėjimai ir reklamjuostės.
- `notifications.py`: pranešimas su mygtukais, kuris bakstelėjus vėl paleidžia scenarijų.
- `device_status.sh`: tas pats iš bash, naudojant `cove call` ir `jq`.

Kiekvienas pavyzdys trumpa žinute apdoroja funkciją, kurios įrenginys neturi (simuliatorius neturi kameros), todėl galite paleisti juos visus.

## Kiti žingsniai

- Sukurkite pradžios ekrano valdiklį: [Vandens valdiklis](guides/water-widget.md).
- Gaukite šios dienos įvykius kiekvieną rytą: [Rytinė darbotvarkė](guides/morning-agenda.md).
- Paleiskite scenarijų iš Sparčiųjų komandų arba Siri: [Sparčiosios komandos](guides/shortcuts.md).
- Bendraukite su Apple įrenginyje esančiu modeliu naudodami pačios Apple Python paketą – tą patį kodą kaip ir Mac kompiuteryje: [Apple Python paketas (apple_fm_sdk)](apple-foundation-models.md).
- Leiskite AI asistentui rašyti scenarijus už jus: iš komandų paletės paleiskite **Cove SDK: Add Instructions for AI to This Project** arba žiūrėkite [Naudojimas su AI asistentais](ai-assistants.md).
- Atidarykite šiuos dokumentus iš Cove: iš komandų paletės arba meniu Pagalba paleiskite **Cove SDK: Open Documentation**. Tai atidarys juos svetainėje jūsų kalba arba Cove integruotą kopiją anglų kalba, kai esate neprisijungę.
- Peržiūrėkite visus metodus: [Nuoroda](reference/index.md).

# Fillimi

Skripti juaj i parë me Cove SDK merr vetëm pak minuta: dërgon një njoftim dhe thotë "përshëndetje" me zë të lartë. Ju duhet vetëm Cove dhe asgjë tjetër: moduli `cove` (pjesa e Cove me të cilën flasin skriptet tuaja) është i integruar, kështu që nuk ka asgjë për të instaluar.

## Python

Krijoni një skedar të quajtur `hello.py` në çdo dosje që keni hapur në Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Shtypni ▶ (Run) lart djathtas në editor, ose shkruani `python3 hello.py` në terminalin e Cove. Herën e parë, iOS ju pyet nëse Cove mund të dërgojë njoftime: prekni Allow. Pastaj shfaqet njoftimi dhe pajisja juaj thotë "Hello from Cove".

Në Python, çdo thirrje pret derisa të përfundojë dhe kthen rezultatin. Emrat përdorin nënviza dhe çdo parametër (një vlerë që i jepni thirrjes) është i emërtuar: `title="..."`.

### Cove Python dhe Linux Python

Cove përfshin dy mjedise Python dhe moduli `cove` funksionon në të dyja:

- **Cove Python (`python3`, `pip`, butoni ▶ Run, fletoret dhe Shortcuts)**: Python 3.14 që ekzekutohet në mënyrë native brenda aplikacionit. Nis brenda milisekondave, funksionon jashtë linje me NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` dhe `apple_fm_sdk` tashmë të integruara, dhe ju lejon të instaloni paketa të pastra Python me `pip install`.
- **Linux Python (`python3-linux`, `pip-linux`, ose `COVE_PYTHON_DISABLE=1`)**: Python i plotë Linux brenda mjedisit të terminalit të Cove. Përdoreni kur një paketë ka nevojë për kompilim nativ C/Rust ose biblioteka sistemi Linux, ose kur punoni me skedarë jashtë dosjeve të Cove.

## JavaScript dhe TypeScript

Krijoni një skedar të quajtur `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Shtypni ▶ (Run), ose shkruani `node hello.mjs` në terminal. Në Node, çdo thirrje kthen një Promise: mënyra e JavaScript për të thënë "përgjigjja vjen pak më vonë". Shkruani `await` përpara thirrjes për ta pritur atë. Parametrat janë një objekt i vetëm, `{ title: '...' }`. Prapashtesa `.mjs` ju lejon të përdorni `await` në krye të skedarit. Në një skedar `.js`, përdorni `const { notify } = require('cove')` brenda një funksioni `async`. Preferoni TypeScript? Quajeni skedarin `hello.ts`: Cove e ekzekuton ashtu siç është, dhe editori i njeh tipet e çdo metode.

## Terminali

Çdo program në terminalin e Cove mund të përdorë SDK-në me `cove call`, kështu që funksionon edhe nga programet Bash, PHP, Ruby dhe Linux:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` merr emrin e plotë të metodës dhe parametrat e saj si JSON (të dhëna të shkruara si tekst, si `{"text":"Hi"}`), dhe printon rezultatin si JSON. Kur nuk ka rezultat (`null`, për shembull pas Cancel), nuk printon asgjë. `cove methods` liston çdo metodë dhe nëse mund të përdoret tani.

## Bëni një pyetje

Dialogët funksionojnë në të njëjtën mënyrë. Ky skript ju pyet për emrin tuaj dhe ju përshëndet:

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

Kur prekni Cancel, thirrja kthen `None` në Python dhe `null` në Node. Ky nuk është një gabim.

## Kur diçka shkon keq

Një thirrje që nuk funksionon ngre një gabim me një kod që tregon pse:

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

Kodet më të zakonshme: `permission-denied` (keni refuzuar një leje; ndryshojeni te Settings › Apps › Cove) dhe `needs-foreground` (metoda shfaq diçka në ekran, kështu që Cove duhet të jetë i hapur). Çdo kod, me fjalë të thjeshta dhe me atë që duhet të bëni: [Kur diçka shkon keq](troubleshooting.md).

## Shembuj gati për ekzekutim

Cove vjen me skripte të shkurtra shembull për çdo pjesë të SDK-së. Zgjidhni **File › Open Examples** në Cove (ose prekni dhe mbani shtypur ikonën e Cove dhe zgjidhni **Examples & Courses**), hapni dosjen `cove-sdk`, hapni një skedar dhe shtypni ▶. [Shembujt](examples.md) i liston të gjitha, me atë që bën secili dhe lejen që mund të kërkojë.

- `hello_device.py`: skriptet e mësipërme në një skedar: informacioni i pajisjes, një prekje që mund ta ndieni, një fjali me zë të lartë.
- `dialogs.py`: fusha teksti, lista, data, sinjalizime dhe banderola.
- `notifications.py`: një njoftim me butona që ekzekuton skriptin përsëri kur e prekni.
- `device_status.sh`: e njëjta gjë nga bash, me `cove call` dhe `jq`.

Çdo shembull trajton një veçori që pajisja nuk e ka (një simulator nuk ka kamerë) me një mesazh të shkurtër, kështu që mund t'i ekzekutoni të gjitha.

## Hapat e ardhshëm

- Krijoni një widget për ekranin kryesor: [Widget i ujit](guides/water-widget.md).
- Merrni ngjarjet e sotme çdo mëngjes: [Axhenda e mëngjesit](guides/morning-agenda.md).
- Ekzekutoni një skript nga Shortcuts ose Siri: [Shortcuts](guides/shortcuts.md).
- Flisni me modelin në pajisje të Apple me paketën e vetë Apple në Python, me të njëjtin kod si në Mac: [Paketa Python e Apple (apple_fm_sdk)](apple-foundation-models.md).
- Lëreni një asistent AI të shkruajë skripte për ju: ekzekutoni **Cove SDK: Add Instructions for AI to This Project** nga Command Palette, ose shihni [Përdorimi me asistentë AI](ai-assistants.md).
- Hapni këto dokumente nga Cove: ekzekutoni **Cove SDK: Open Documentation** nga Command Palette ose menyja Help. I hap ato në faqen e internetit në gjuhën tuaj, ose kopjen në anglisht të integruar në Cove kur jeni jashtë linje.
- Shihni çdo metodë: [Referenca](reference/index.md).

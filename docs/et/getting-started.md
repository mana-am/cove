# Alustamine

Sinu esimene Cove SDK skript võtab vaid mõne minuti: see saadab teavituse ja ütleb valjult tere. Sul on vaja ainult Cove'i ja mitte midagi muud: moodul `cove` (see Cove'i osa, millega sinu skriptid suhtlevad) on sisse ehitatud, nii et midagi pole vaja paigaldada.

## Python

Loo fail nimega `hello.py` ükskõik millises kaustas, mille oled Cove'is avanud:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Vajuta redaktori paremas ülanurgas ▶ (Käivita) või tipi Cove'i terminalis `python3 hello.py`. Esimesel korral küsib iOS, kas Cove tohib teavitusi saata: puuduta valikut Luba. Seejärel ilmub teavitus ja sinu seade ütleb „Hello from Cove“.

Pythonis ootab iga kutse, kuni see on lõpetanud, ja tagastab tulemuse. Nimedes kasutatakse allkriipse ja igal parameetril (väärtusel, mille kutsele annad) on nimi: `title="..."`.

### Cove Python ja Linux Python

Cove sisaldab kahte Pythoni keskkonda ja moodul `cove` töötab mõlemas:

- **Cove Python (`python3`, `pip`, nupp ▶ Käivita, märkmikud ja Otseteed)**: Python 3.14, mis töötab otse rakenduse sees. See käivitub millisekunditega, töötab võrguühenduseta koos juba sisseehitatud teekidega NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` ja `apple_fm_sdk`, ning võimaldab käsuga `pip install` paigaldada puhtaid Pythoni pakette.
- **Linux Python (`python3-linux`, `pip-linux` või `COVE_PYTHON_DISABLE=1`)**: täielik Linux Python Cove'i terminalikeskkonnas. Kasuta seda siis, kui pakett vajab natiivset C/Rusti kompileerimist või Linuxi süsteemiteeke või kui töötad failidega väljaspool Cove'i kaustu.

## JavaScript ja TypeScript

Loo fail nimega `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Vajuta ▶ (Käivita) või tipi terminalis `node hello.mjs`. Node'is tagastab iga kutse lubaduse (Promise): see on JavaScripti viis öelda, et vastus tuleb veidi hiljem. Kirjuta kutse ette `await`, et seda oodata. Parameetrid on üks objekt, `{ title: '...' }`. Lõpp `.mjs` võimaldab kasutada `await`-i faili ülaosas. Failis `.js` kasuta `const { notify } = require('cove')` `async`-funktsiooni sees. Eelistad TypeScripti? Anna failile nimi `hello.ts`: Cove käivitab selle sellisena, nagu see on, ja redaktor tunneb iga meetodi tüüpe.

## Terminal

Iga Cove'i terminalis olev programm saab SDK-d kasutada käsuga `cove call`, nii et see töötab ka Bashis, PHP-s, Rubys ja Linuxi programmides:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` võtab meetodi täisnime ja selle parameetrid JSON-ina (tekstina kirjutatud andmed, näiteks `{"text":"Hi"}`) ning prindib tulemuse JSON-ina. Kui tulemust pole (`null`, näiteks pärast Tühista vajutamist), ei prindi see midagi. `cove methods` loetleb kõik meetodid ja näitab, kas neid saab praegu kasutada.

## Küsi küsimus

Dialoogid töötavad samamoodi. See skript küsib sinu nime ja tervitab sind:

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

Kui puudutad valikut Tühista, tagastab kutse Pythonis `None` ja Node'is `null`. See ei ole viga.

## Kui midagi läheb valesti

Kutse, mis ei tööta, tekitab vea koodiga, mis selgitab põhjust:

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

Kõige levinumad koodid: `permission-denied` (keelasid loa; muuda seda jaotises Seaded › Rakendused › Cove) ja `needs-foreground` (meetod kuvab ekraanil midagi, nii et Cove peab olema avatud). Kõik koodid koos lihtsate selgituste ja juhistega: [Kui midagi läheb valesti](troubleshooting.md).

## Käivitamiseks valmis näited

Cove'iga on kaasas lühikesed näidisskriptid SDK iga osa jaoks. Vali Cove'is **File › Open Examples** (või puuduta ja hoia Cove'i ikooni ning vali **Examples & Courses**), ava kaust `cove-sdk`, ava fail ja vajuta ▶. [Näited](examples.md) loetleb need kõik koos selgitusega, mida igaüks teeb ja millist luba see võib küsida.

- `hello_device.py`: ülaltoodud skriptid ühes failis: seadme teave, tuntav puudutus, valjult öeldud lause.
- `dialogs.py`: tekstiväljad, loendid, kuupäevad, hoiatused ja ribareklaamid.
- `notifications.py`: nuppudega teavitus, mis käivitab skripti uuesti, kui seda puudutad.
- `device_status.sh`: sama asi Bashist, kasutades käske `cove call` ja `jq`.

Iga näide käsitleb funktsiooni, mida seadmel pole (näiteks simulaatoril pole kaamerat), lühikese teatega, nii et saad neid kõiki käivitada.

## Järgmised sammud

- Loo avaekraani vidin: [Veevidin](guides/water-widget.md).
- Saa igal hommikul tänased sündmused: [Hommikune päevakava](guides/morning-agenda.md).
- Käivita skript Otseteede või Siri kaudu: [Otseteed](guides/shortcuts.md).
- Suhtle Apple'i seadmesisese mudeliga Apple'i enda Pythoni paketiga, kasutades sama koodi nagu Macis: [Apple'i Pythoni pakett (apple_fm_sdk)](apple-foundation-models.md).
- Lase tehisintellekti assistendil enda eest skripte kirjutada: käivita käsupaletist **Cove SDK: Add Instructions for AI to This Project** või vaata [Kasutamine tehisintellekti assistentidega](ai-assistants.md).
- Ava see dokumentatsioon Cove'ist: käivita käsupaletist või menüüst Help käsk **Cove SDK: Open Documentation**. See avab need veebisaidil sinu keeles või võrguühenduseta olekus Cove'i sisseehitatud ingliskeelse koopia.
- Vaata kõiki meetodeid: [Viide](reference/index.md).

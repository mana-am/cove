# Hastea

Zure lehen Cove SDK scriptak minutu gutxi batzuk behar ditu: jakinarazpen bat bidaltzen du eta ozenki agurtzen du. Cove besterik ez duzu behar: `cove` modulua (zure scriptek komunikatzen duten Cove-ren zatia) integratuta dago, beraz ez dago ezer instalatu beharrik.

## Python

Sortu `hello.py` izeneko fitxategi bat Cove-n irekita duzun edozein karpetatan:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Sakatu ▶ (Exekutatu) editorearen goiko eskuinaldean, edo idatzi `python3 hello.py` Cove-ren terminalean. Lehen aldian, iOS-ek galdetuko dizu ea Cove-k jakinarazpenak bidal ditzakeen: sakatu Baimendu. Ondoren, jakinarazpena agertuko da, eta zure gailuak "Hello from Cove" esango du.

Python-en, dei bakoitzak amaitu arte itxaroten du eta emaitza itzultzen du. Izenek azpimarrak erabiltzen dituzte, eta parametro bakoitza (deiari ematen diozun balio bat) izendatuta dago: `title="..."`.

### Cove Python eta Linux Python

Cove-k bi Python ingurune ditu, eta `cove` moduluak bietan funtzionatzen du:

- **Cove Python (`python3`, `pip`, ▶ Exekutatu botoia, koadernoak eta Lasterbideak)**: Python 3.14 aplikazioaren barruan natiboki exekutatzen da. Milisegundotan abiarazten da, lineaz kanpo funtzionatzen du NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` eta `apple_fm_sdk` dagoeneko integratuta dituela, eta Python hutseko paketeak `pip install` bidez instalatzeko aukera ematen dizu.
- **Linux Python (`python3-linux`, `pip-linux`, edo `COVE_PYTHON_DISABLE=1`)**: Linux-eko Python osoa Cove-ren terminal-ingurunearen barruan. Erabili pakete batek C/Rust konpilazio natiboa edo Linux-eko sistemako liburutegiak behar dituenean, edo Cove-ren karpetetatik kanpoko fitxategiekin lan egiten duzunean.

## JavaScript eta TypeScript

Sortu `hello.mjs` izeneko fitxategi bat:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Sakatu ▶ (Exekutatu), edo idatzi `node hello.mjs` terminalean. Node-n dei bakoitzak Promise bat itzultzen du: JavaScript-en modua "erantzuna geroago dator" esateko. Idatzi `await` deiaren aurrean hari itxaroteko. Parametroak objektu bakarra dira, `{ title: '...' }`. `.mjs` amaierak fitxategiaren goialdean `await` erabiltzeko aukera ematen dizu. `.js` fitxategi batean, erabili `const { notify } = require('cove')` `async` funtzio baten barruan. TypeScript nahiago duzu? Deitu fitxategiari `hello.ts`: Cove-k bere horretan exekutatzen du, eta editoreak metodo guztien motak ezagutzen ditu.

## Terminala

Cove-ren terminaleko edozein programak erabil dezake SDKa `cove call` bidez, beraz Bash, PHP, Ruby eta Linux-eko programetatik ere funtzionatzen du:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call`-ek metodoaren izen osoa eta bere parametroak JSON gisa hartzen ditu (testu gisa idatzitako datuak, hala nola `{"text":"Hi"}`), eta emaitza JSON gisa inprimatzen du. Emaitzarik ez dagoenean (`null`, adibidez Utzi sakatu ondoren), ez du ezer inprimatzen. `cove methods`-ek metodo guztiak zerrendatzen ditu eta oraintxe erabil daitezkeen adierazten du.

## Egin galdera bat

Elkarrizketa-koadroek modu berean funtzionatzen dute. Script honek zure izena galdetzen du eta agurtzen zaitu:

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

Utzi sakatzen duzunean, deiak `None` itzultzen du Python-en eta `null` Node-n. Hori ez da errore bat.

## Zerbait gaizki doanean

Funtzionatzen ez duen dei batek zergatia adierazten duen kode bat duen errorea sortzen du:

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

Kode ohikoenak: `permission-denied` (baimen bati ezetz esan diozu; aldatu Ezarpenak › Aplikazioak › Cove atalean) eta `needs-foreground` (metodoak pantailan zerbait erakusten du, beraz Cove-k irekita egon behar du). Kode guztiak, hitz arruntetan eta zer egin behar den azalduta: [Zerbait gaizki doanean](troubleshooting.md).

## Exekutatzeko prest dauden adibideak

Cove-k SDKaren zati guztietarako adibide-script laburrak dakartza. Aukeratu **File › Open Examples** Cove-n (edo sakatu eta eutsi Cove-ren ikonoari eta aukeratu **Examples & Courses**), ireki `cove-sdk` karpeta, ireki fitxategi bat eta sakatu ▶. [Adibideak](examples.md) orriak guztiak zerrendatzen ditu, bakoitzak zer egiten duen eta eska dezakeen baimena adierazita.

- `hello_device.py`: goiko scriptak fitxategi bakarrean: gailuaren informazioa, senti dezakezun ukitu bat, esaldi bat ozenki.
- `dialogs.py`: testu-eremuak, zerrendak, datak, alertak eta bannerrak.
- `notifications.py`: sakatzen duzunean scripta berriro exekutatzen duen botoiak dituen jakinarazpen bat.
- `device_status.sh`: gauza bera bash-etik, `cove call` eta `jq` erabiliz.

Adibide bakoitzak gailuak ez duen eginbide bat (simulagailu batek ez du kamerarik) mezu labur batekin kudeatzen du, guztiak exekutatu ahal izateko.

## Hurrengo urratsak

- Sortu hasierako pantailako widget bat: [Uraren widgeta](guides/water-widget.md).
- Lortu gaurko gertaerak goizero: [Goizeko agenda](guides/morning-agenda.md).
- Exekutatu script bat Lasterbideak edo Siri bidez: [Lasterbideak](guides/shortcuts.md).
- Hitz egin Apple-ren gailuko modeloarekin Apple-ren beraren Python paketearekin, Mac bateko kode berarekin: [Apple-ren Python paketea (apple_fm_sdk)](apple-foundation-models.md).
- Utzi AI laguntzaile bati scriptak idazten zuretzat: exekutatu **Cove SDK: Add Instructions for AI to This Project** Komando-paletatik, edo ikusi [Erabili AI laguntzaileekin](ai-assistants.md).
- Ireki dokumentazio hau Cove-tik: exekutatu **Cove SDK: Open Documentation** Komando-paletatik edo Laguntza menutik. Webgunean irekitzen ditu zure hizkuntzan, edo Cove-n integratutako ingelesezko kopia lineaz kanpo zaudenean.
- Ikusi metodo guztiak: [Erreferentzia](reference/index.md).

# Darba sākšana

Jūsu pirmais Cove SDK skripts aizņems tikai dažas minūtes: tas nosūtīs paziņojumu un skaļi sasveicināsies. Jums vajag tikai Cove un neko citu — modulis `cove` (tā Cove daļa, ar kuru sazinās jūsu skripti) jau ir iebūvēts, tāpēc nekas nav jāinstalē.

## Python

Izveidojiet failu ar nosaukumu `hello.py` jebkurā mapē, kuru esat atvēris lietotnē Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Nospiediet ▶ (Palaist) redaktora augšējā labajā stūrī vai Cove terminālī ierakstiet `python3 hello.py`. Pirmo reizi iOS pajautās, vai Cove drīkst sūtīt paziņojumus: pieskarieties Atļaut. Pēc tam parādīsies paziņojums, un jūsu ierīce pateiks "Hello from Cove".

Python valodā katrs izsaukums gaida, līdz tas ir pabeigts, un atgriež rezultātu. Nosaukumos tiek izmantotas apakšsvītras, un katrs parametrs (vērtība, ko nododat izsaukumam) ir nosaukts: `title="..."`.

### Cove Python un Linux Python

Cove ietver divas Python vides, un modulis `cove` darbojas abās:

- **Cove Python (`python3`, `pip`, poga ▶ Palaist, piezīmjdatori un Saīsnes)**: Python 3.14, kas darbojas tieši pašā lietotnē. Tas startējas dažu milisekunžu laikā, darbojas bezsaistē ar jau iebūvētiem NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` un `apple_fm_sdk`, kā arī ļauj instalēt tīra Python pakotnes ar `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` vai `COVE_PYTHON_DISABLE=1`)**: pilnvērtīgs Linux Python Cove termināļa vidē. Izmantojiet to, ja pakotnei nepieciešama natīva C/Rust kompilācija vai Linux sistēmas bibliotēkas, vai ja strādājat ar failiem ārpus Cove mapēm.

## JavaScript un TypeScript

Izveidojiet failu ar nosaukumu `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Nospiediet ▶ (Palaist) vai terminālī ierakstiet `node hello.mjs`. Node vidē katrs izsaukums atgriež Promise: tas ir JavaScript veids, kā pateikt "atbilde būs pēc mirkļa". Pirms izsaukuma uzrakstiet `await`, lai to sagaidītu. Parametri ir viens objekts: `{ title: '...' }`. Paplašinājums `.mjs` ļauj izmantot `await` faila augšdaļā. Failā `.js` izmantojiet `const { notify } = require('cove')` iekš `async` funkcijas. Dodat priekšroku TypeScript? Nosauciet failu `hello.ts`: Cove to palaidīs tādu, kāds tas ir, un redaktors zinās visu metožu tipus.

## Terminālis

Jebkura programma Cove terminālī var izmantot SDK ar `cove call`, tāpēc tas darbojas arī no Bash, PHP, Ruby un Linux programmām:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` pieņem pilnu metodes nosaukumu un tās parametrus JSON formātā (kā tekstu pierakstītus datus, piemēram, `{"text":"Hi"}`) un izvada rezultātu JSON formātā. Ja rezultāta nav (`null`, piemēram, pēc Atcelt nospiešanas), tas neizvada neko. `cove methods` parāda sarakstu ar visām metodēm un to, vai tās šobrīd var izmantot.

## Uzdodiet jautājumu

Dialoglodziņi darbojas tāpat. Šis skripts pajautās jūsu vārdu un jūs sveicinās:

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

Kad pieskaraties Atcelt, izsaukums Python atgriež `None`, bet Node — `null`. Tā nav kļūda.

## Kad kaut kas noiet greizi

Izsaukums, kas neizdodas, izmet kļūdu ar kodu, kas izskaidro iemeslu:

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

Visbiežāk sastopamie kodi: `permission-denied` (jūs atteicāt atļauju; mainiet to sadaļā Iestatījumi › Lietotnes › Cove) un `needs-foreground` (metode kaut ko parāda ekrānā, tāpēc Cove ir jābūt atvērtai). Visi kodi vienkāršā valodā un ar norādēm, ko darīt: [Kad kaut kas noiet greizi](troubleshooting.md).

## Palaišanai gatavi piemēri

Cove ir pieejami īsi piemēru skripti katrai SDK daļai. Lietotnē Cove izvēlieties **File › Open Examples** (vai pieskarieties Cove ikonai, turiet to un izvēlieties **Examples & Courses**), atveriet mapi `cove-sdk`, atveriet failu un nospiediet ▶. Sadaļā [Piemēri](examples.md) tie ir uzskaitīti visi, norādot, ko katrs dara un kādas atļaujas tas var pieprasīt.

- `hello_device.py`: iepriekš minētie skripti vienā failā — ierīces informācija, jūtams pieskāriens, skaļi nolasīts teikums.
- `dialogs.py`: teksta lauki, saraksti, datumi, brīdinājumi un baneri.
- `notifications.py`: paziņojums ar pogām, kas, pieskaroties tam, atkārtoti palaiž skriptu.
- `device_status.sh`: tas pats no bash, izmantojot `cove call` un `jq`.

Katrs piemērs apstrādā funkcijas, kuru ierīcei nav (piemēram, simulatoram nav kameras), parādot īsu ziņojumu, tāpēc varat palaist tos visus.

## Nākamie soļi

- Izveidojiet sākuma ekrāna logrīku: [Ūdens logrīks](guides/water-widget.md).
- Saņemiet šodienas notikumus katru rītu: [Rīta dienas kārtība](guides/morning-agenda.md).
- Palaidiet skriptu no lietotnes Saīsnes vai Siri: [Saīsnes](guides/shortcuts.md).
- Sazinieties ar Apple ierīcē iebūvēto modeli, izmantojot paša Apple Python pakotni — ar tādu pašu kodu kā Mac datorā: [Apple Python pakotne (apple_fm_sdk)](apple-foundation-models.md).
- Ļaujiet MI asistentam rakstīt skriptus jūsu vietā: palaidiet **Cove SDK: Add Instructions for AI to This Project** no komandu paletes vai skatiet [Lietošana ar MI asistentiem](ai-assistants.md).
- Atveriet šo dokumentāciju no Cove: palaidiet **Cove SDK: Open Documentation** no komandu paletes vai izvēlnes Help. Tā atvērsies tīmekļa vietnē jūsu valodā vai, ja esat bezsaistē, Cove iebūvētajā angļu valodas versijā.
- Skatiet visas metodes: [Uzziņa](reference/index.md).

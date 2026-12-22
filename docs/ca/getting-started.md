# Primers passos

El teu primer script del Cove SDK es fa en pocs minuts: envia una notificació i saluda en veu alta. Només necessites Cove i res més: el mòdul `cove` (la part de Cove amb què parlen els teus scripts) ja ve integrat, així que no cal instal·lar res.

## Python

Crea un fitxer anomenat `hello.py` a qualsevol carpeta que tinguis oberta a Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Prem ▶ (Executa) a la part superior dreta de l'editor, o escriu `python3 hello.py` al terminal de Cove. La primera vegada, iOS et preguntarà si Cove pot enviar notificacions: toca Permet. Tot seguit apareixerà la notificació i el dispositiu dirà "Hello from Cove".

En Python, cada crida espera fins que acaba i en retorna el resultat. Els noms fan servir guions baixos, i cada paràmetre (un valor que passes a la crida) té nom: `title="..."`.

### Cove Python i Linux Python

Cove inclou dos entorns de Python, i el mòdul `cove` funciona en tots dos:

- **Cove Python (`python3`, `pip`, el botó ▶ Executa, quaderns i Dreceres)**: Python 3.14 executant-se de forma nativa dins de l'app. Arrenca en mil·lisegons, funciona sense connexió amb NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` i `apple_fm_sdk` ja integrats, i et permet instal·lar paquets en Python pur amb `pip install`.
- **Linux Python (`python3-linux`, `pip-linux`, o `COVE_PYTHON_DISABLE=1`)**: el Python complet de Linux dins l'entorn de terminal de Cove. Fes-lo servir quan un paquet necessiti compilació nativa en C/Rust o biblioteques del sistema Linux, o quan treballis amb fitxers fora de les carpetes de Cove.

## JavaScript i TypeScript

Crea un fitxer anomenat `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Prem ▶ (Executa), o escriu `node hello.mjs` al terminal. En Node, cada crida retorna una Promise: la manera que té JavaScript de dir «la resposta arribarà una mica més tard». Escriu `await` davant de la crida per esperar-la. Els paràmetres són un sol objecte, `{ title: '...' }`. L'extensió `.mjs` et permet fer servir `await` al nivell superior del fitxer. En un fitxer `.js`, fes servir `const { notify } = require('cove')` dins d'una funció `async`. Prefereixes TypeScript? Anomena el fitxer `hello.ts`: Cove l'executa tal qual, i l'editor coneix els tipus de cada mètode.

## El terminal

Qualsevol programa al terminal de Cove pot fer servir l'SDK amb `cove call`, de manera que també funciona des de Bash, PHP, Ruby i programes de Linux:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` rep el nom complet del mètode i els seus paràmetres en JSON (dades escrites com a text, com ara `{"text":"Hi"}`), i imprimeix el resultat en JSON. Quan no hi ha resultat (`null`, per exemple després de Cancel·la), no imprimeix res. `cove methods` llista tots els mètodes i indica si es poden fer servir ara mateix.

## Fes una pregunta

Els diàlegs funcionen de la mateixa manera. Aquest script et demana el nom i et saluda:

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

Quan toques Cancel·la, la crida retorna `None` en Python i `null` en Node. Això no és un error.

## Quan alguna cosa va malament

Una crida que no funciona llança un error amb un codi que explica per què:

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

Els codis més habituals: `permission-denied` (has dit que no a un permís; canvia-ho a Configuració › Apps › Cove) i `needs-foreground` (el mètode mostra alguna cosa a la pantalla, així que Cove ha d'estar obert). Tots els codis, explicats de manera clara i amb què cal fer: [Quan alguna cosa va malament](troubleshooting.md).

## Exemples llestos per executar

Cove inclou scripts d'exemple breus per a cada part de l'SDK. Tria **File › Open Examples** a Cove (o mantén premuda la icona de Cove i tria **Examples & Courses**), obre la carpeta `cove-sdk`, obre un fitxer i prem ▶. [Exemples](examples.md) els llista tots, amb què fa cadascun i quin permís pot demanar.

- `hello_device.py`: els scripts anteriors en un sol fitxer: informació del dispositiu, un toc que es nota i una frase en veu alta.
- `dialogs.py`: camps de text, llistes, dates, alertes i bàners.
- `notifications.py`: una notificació amb botons que torna a executar el script quan la toques.
- `device_status.sh`: el mateix des de bash, amb `cove call` i `jq`.

Cada exemple gestiona una funció que el dispositiu no té (un simulador no té càmera) amb un missatge breu, així que els pots executar tots.

## Passos següents

- Crea un giny per a la pantalla d'inici: [Giny d'aigua](guides/water-widget.md).
- Rep els esdeveniments d'avui cada matí: [Agenda del matí](guides/morning-agenda.md).
- Executa un script des de Dreceres o Siri: [Dreceres](guides/shortcuts.md).
- Parla amb el model local d'Apple amb el paquet de Python propi d'Apple, el mateix codi que en un Mac: [Paquet de Python d'Apple (apple_fm_sdk)](apple-foundation-models.md).
- Deixa que un assistent d'IA escrigui scripts per a tu: executa **Cove SDK: Add Instructions for AI to This Project** des de la paleta d'ordres, o consulta [Ús amb assistents d'IA](ai-assistants.md).
- Obre aquesta documentació des de Cove: executa **Cove SDK: Open Documentation** des de la paleta d'ordres o el menú Help. L'obre al lloc web en el teu idioma, o la còpia en anglès integrada a Cove quan estàs sense connexió.
- Consulta tots els mètodes: [Referència](reference/index.md).

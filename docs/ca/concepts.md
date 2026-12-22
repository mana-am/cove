# Conceptes

Aquesta pàgina explica com funciona l'SDK de Cove: com viatja una crida, què pot fallar, quins permisos necessita, què funciona en segon pla i on van a parar els fitxers. Llegeix-la una vegada; les guies i la referència s'hi basen.

## Com funciona una crida

Cada mètode té un nom complet, com ara `pim.calendar.getEvents`. Cove manté una única taula d'aquests mètodes. Python, Node i el terminal accedeixen tots a la mateixa taula, de manera que el mateix mètode es comporta igual a tot arreu.

- **Python** (Cove Python: `python3` al terminal de Cove, el botó Executar, quaderns, les accions de Dreceres): `import cove`. Una crida espera fins que acaba i retorna el resultat. Els noms fan servir guions baixos (`cove.pim.calendar.get_events`) i cada paràmetre té nom (`start_date="2026-12-15"`). Mentre una crida espera, altres fils de Python continuen executant-se.
- **Node** (Cove Node: `node` al terminal de Cove i al botó Executar): `import { pim } from 'cove'` o `const { pim } = require('cove')`. Una crida retorna una Promise. Els noms fan servir camelCase i els paràmetres són un sol objecte (`{ startDate: '2026-12-15' }`).
- **El terminal**: `cove call <method> '<json>'` imprimeix el resultat en JSON, llest per a `jq`; quan el resultat és null (una cancel·lació, no s'ha trobat res) no imprimeix res, així que `[ -z "$answer" ]` t'ho indica. Funciona des de qualsevol llenguatge i qualsevol programa Linux. Surt amb 0 quan la crida ha funcionat, 1 quan ha fallat, 2 quan el nom del mètode o els paràmetres són incorrectes, i 130 després de Ctrl+C. Dues ordres curtes: `cove notify "Title" "Text"` i `cove methods`.

Els paràmetres i els resultats són JSON, una manera senzilla d'escriure dades com a text: text, números, true i false, llistes i objectes. Les dates són text ISO 8601, com ara `2026-12-15` o `2026-12-15T09:30` (hora local sense zona horària).

Els mètodes més utilitzats tenen noms curts a Python i Node: `cove.notify`, `cove.speak`, `cove.copy` i `cove.paste`.

El mòdul `cove` ve amb Cove i sempre coincideix amb l'app. No facis `pip install` ni `npm install` d'un paquet anomenat `cove`; el propi de Cove es troba primer igualment. Si el teu Cove és més recent que un mètode que necessites al mòdul, crida'l pel nom: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` a Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` a Node.

El mòdul només funciona dins de Cove a l'iPhone i l'iPad (`python3`, `python3-linux` i Cove `node`). En un ordinador, o al `node-linux` de Linux, llança l'error `needs-app`. Altres programes Linux poden fer servir `cove call`.

<a id="errors"></a>

## Errors

Una crida que no funciona llança `cove.CoveError` a Python i `CoveError` a Node. Al terminal, `cove call` imprimeix `cove: <code>: <message>`. L'error té un `code`, un missatge i `retryable`, que indica si tornar-ho a provar més tard pot funcionar.

| Codi | Què ha passat | Reintentable |
| --- | --- | --- |
| `permission-denied` | L'usuari no ho ha permès (un permís del sistema o accés al terminal). | no |
| `needs-foreground` | Necessita Cove obert a la pantalla, i no ho està (un botó d'un giny, una execució de Dreceres en segon pla). | sí |
| `capability-unavailable` | Aquest dispositiu o sistema no pot fer-ho: no hi ha càmera, un iOS antic, Apple Intelligence desactivat, sense xarxa. | no |
| `invalid-input` | Falta un paràmetre, té el tipus incorrecte o un valor que no pot prendre. | no |
| `busy` | Alguna altra cosa l'està fent servir ara mateix. | sí |
| `timeout` | Ha trigat més del que permet el mètode. Cove l'ha aturat. | sí |
| `cancelled` | El programa l'ha aturat: Ctrl+C, o el programa ha acabat abans. | no |
| `unknown-method` | Aquest mètode no existeix en aquest Cove. Actualitza Cove o comprova el nom. | no |
| `native-error` | iOS ha informat d'un error. El missatge explica què ha passat. | no |
| `needs-app` | El mòdul s'executa fora de Cove. | no |

Què fer amb cadascun, explicat de manera clara: [Quan alguna cosa va malament](troubleshooting.md).

Un usuari que cancel·la no és un error. Quan algú toca Cancel·la en un diàleg, tanca un selector o un full de compartició, la crida retorna `None` a Python i `null` a Node. Comprova-ho sempre.

```python
import cove

try:
    photo = cove.media.photo_picker.pick_single()
    if photo is None:
        print("No photo chosen.")
except cove.CoveError as error:
    if error.code == "needs-foreground":
        print("Open Cove and run this again.")
    else:
        raise
```

## Cancel·lar amb Ctrl+C

Prem Ctrl+C al terminal mentre una crida espera, i la crida també es cancel·larà: un diàleg obert es tanca, la veu s'atura, una pàgina web deixa de carregar. A Python reps l'habitual `KeyboardInterrupt`. `cove call` surt amb 130. Quan un programa Node acaba, les seves crides inacabades es cancel·len.

Cada mètode també té un límit de temps. Quan s'esgota, Cove cancel·la la crida i falla amb `timeout`. Els diàlegs i selectors esperen fins a deu minuts; la majoria d'altres crides, 30 segons. La referència indica el límit de cada mètode.

## Permisos

Els mètodes que llegeixen dades personals o fan servir maquinari necessiten el permís del sistema la primera vegada: Calendaris, Recordatoris, Contactes, Ubicació, Fotos, Càmera, Micròfon, Reconeixement de veu, Notificacions, Moviment i forma física, Bluetooth, Salut i Alarmes. La referència indica quin permís necessita cada mètode.

- La primera crida mostra el missatge del sistema. Fes aquesta primera crida amb Cove obert a la pantalla, per exemple executant l'script una vegada des de l'editor.
- Si l'usuari diu que no, les crides fallen amb `permission-denied`. L'usuari ho canvia a Configuració › Apps › Cove.
- Algunes àrees tenen un mètode que només pregunta, com ara `pim.calendar.requestAccess`. No el necessites: qualsevol crida pregunta quan cal.

Els scripts a Cove són teus, així que Cove no torna a preguntar per a cada script. iOS decideix una sola vegada per a tot Cove.

### L'aprovació única del terminal

Qualsevol programa Linux es pot executar al terminal de Cove, inclosos els paquets que hagis instal·lat. Així doncs, la primera vegada que un programa de terminal (`cove call` o un programa que l'executa) llegeix un tipus de dada personal, com el teu calendari o la teva ubicació, Cove et pregunta: "Allow terminal programs to use calendar?". La teva resposta es desa per a aquest tipus de dada.

- Els programes a Cove Python i Cove Node (`python3`, `node`, el botó Executar) no necessiten això; només els altres programes de terminal.
- Consulta les teves respostes amb `cove call app.terminalAccess.list`. Oblida-les amb `cove call app.terminalAccess.reset`, perquè et torni a preguntar.
- Si has dit que no, la crida falla amb `permission-denied`. La pregunta necessita Cove a la pantalla; sense això la crida falla amb `needs-foreground`.

<a id="foreground-and-background"></a>

## Primer pla i segon pla

Alguns mètodes mostren alguna cosa a la pantalla: diàlegs, llistes, selectors, el full de compartició, la càmera, previsualitzacions de fitxers. Alguns necessiten Cove a la pantalla per altres motius, com ara la ubicació actual. Només funcionen mentre Cove està obert a la pantalla.

Els scripts també es poden executar sense finestra: des d'una acció de Dreceres que no obre Cove, des d'un botó d'un giny de la pantalla d'inici, des d'un script d'actualització d'un giny. Allà, aquests mètodes fallen amb `needs-foreground`. Tota la resta funciona: notificacions, el calendari (un cop permès), escriptures al porta-retalls, el Clauer, fitxers, pàgines web fora de la vista, ginys.

Comprova-ho abans de cridar. `app.capabilities.get` retorna, per a cada mètode, si es pot fer servir aquí i ara i per què no:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

El motiu és `device` (aquest dispositiu no en té), `os` (necessita un iOS més recent), `needs-foreground` (Cove no és a la pantalla) o `entry` (aquesta manera d'executar-se no ho pot fer servir). Des del terminal, `cove methods` mostra la mateixa llista.

<a id="files-and-paths"></a>

## Fitxers i camins

Els fitxers que l'SDK crea per a tu van a `~/Cove SDK/<kind>`: la carpeta Cove SDK a la carpeta personal del terminal (`~`), que Linux sempre té, independentment de quina carpeta tingui oberta l'editor. És dins de l'app, així que l'app Arxius no la mostra: per conservar un fitxer, mou-lo a la carpeta de Cove o a un projecte, o deixa que l'usuari el desi amb `data.fileExport.save`. Per exemple:

- `Photos`: fotos que hagis triat, o les més recents de la teva fototeca.
- `Camera`: fotos i vídeos que hagis fet.
- `Scans`: pàgines de documents escanejats.
- `Imports`: fitxers que hagis triat amb el selector de fitxers del sistema.
- `Clipboard`: imatges del porta-retalls.
- `Recordings`: so que hagis enregistrat.

Les captures de pantalla de pàgines web (`web.screenshot`) també tenen una carpeta allà. Els mètodes retornen el camí complet de cada fitxer. El mateix camí funciona a Cove Python, Cove Node i el terminal, independentment de la carpeta que tinguis oberta. Mou o elimina aquests fitxers quan ja no els necessitis.

Quan dones a un mètode un camí de fitxer:

- Els camins complets són els més segurs: `os.path.abspath("notes.txt")` a Python, `path.resolve('notes.txt')` a Node.
- Els paràmetres el tipus dels quals és `path` a la referència prenen un camí relatiu respecte a la carpeta actual del programa (la carpeta actual del terminal per a `cove call`).
- Altres paràmetres de fitxer llegeixen un camí relatiu respecte a la carpeta de Cove (Documents), com ara `Scripts/water.py`. Els scripts indicats per un botó de giny, una notificació o un enllaç `cove://run` funcionen de la mateixa manera.
- Des del terminal, el fitxer ha d'estar en una carpeta que Cove hagi obert (com la mateixa carpeta de Cove o un projecte que hagis obert), no només dins de Linux (com `/tmp`). La carpeta personal `~` també funciona, que és on hi ha els fitxers anteriors.

## D'on prové una execució

Els teus scripts poden iniciar-se des de fora de l'editor: un enllaç, el botó d'un giny de la pantalla d'inici, una notificació tocada o Dreceres. L'script descobreix com s'ha iniciat a `cove.context` (Python) o `context` (Node). Es llegeix de la variable d'entorn `COVE_CONTEXT`, de manera que els programes en altres llenguatges també la poden llegir. Quan executes un script manualment, és buit.

| `source` | Iniciat per | Altres camps |
| --- | --- | --- |
| `link` | un enllaç `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | un enllaç `cove://x-callback-url/run?script=...` des d'una altra app | `url`, `input` |
| `notification` | tocar una notificació enviada amb `run` | `notification`: `{ id, action }` |
| `widget` | el botó d'un giny, o el seu script d'actualització | `widget`, `action` (`button` o `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Enllaços:

- `cove://run?script=Scripts/report.py&arg=today` executa l'script en un terminal nou, perquè en vegis la sortida. Repeteix `arg` per a més arguments; arriben com a `sys.argv[1:]` o `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` l'executa sense finestra i obre `x-success` amb `result=<output>` (`x-error` amb `errorMessage=` quan falla). Les apps que entenen x-callback-url el poden fer servir.
- La primera vegada que un enllaç indica un script, Cove pregunta si s'ha d'executar. "Always Allow" recorda aquest script.

Des de Dreceres, les accions de Cove Run Shell Command, Run Python Code i Run Python Script inicien el teu script sense obrir Cove. L'script llegeix l'entrada de la drecera amb `shortcuts.getInput` i estableix el resultat de l'acció amb `shortcuts.setOutput`. Consulta la [guia de Dreceres](guides/shortcuts.md).

## Comprovar què funciona

- `cove methods` al terminal llista cada mètode i si es pot fer servir ara.
- `app.capabilities.get` dona el mateix en un script, amb la versió de l'SDK i la versió del sistema.
- Cada entrada de la referència d'un mètode indica on funciona, quin permís necessita, el seu límit de temps i la versió de Cove que el va afegir.

Per a les persones que treballen en el mateix Cove: l'SDK té una autoprova a `sdk/tests` del codi font de Cove. Executa cada mètode que pot a Python, Node i el terminal, en un simulador, i llista les comprovacions que només una persona pot fer.

# Executa scripts des de Dreceres i amb enllaços

Les accions de Cove a Dreceres executen scripts de Python, Node o de l’intèrpret d’ordres sense obrir Cove. `shortcuts.getInput` i `shortcuts.setOutput` passen text d’entrada i de sortida, `shortcuts.run` executa una drecera des d’un script i els enllaços `cove://run` permeten iniciar un script des de qualsevol lloc.

## Les accions de Cove a Dreceres

| Acció | Què fa |
| --- | --- |
| **Executa codi de Python** | Executa el codi que escrius en Cove Python sense obrir Cove. Els arguments passen a `sys.argv[1:]`. Retorna el text que ha imprès el codi. |
| **Executa un script de Python** | Executa un fitxer `.py` de la carpeta de Cove, com ara `Scripts/report.py`, sense obrir Cove. Els arguments passen a `sys.argv[1:]`. |
| **Executa una ordre de l’intèrpret d’ordres** | Executa una ordre al Linux de Cove, dins la carpeta de Cove, sense obrir l’app. El camp Entrada passa a ser l’entrada estàndard. Fes-la servir amb Node (`node Scripts/tool.mjs`), Bash i altres llenguatges. |
| **Executa una ordre a Cove** | Obre Cove i executa l’ordre en un terminal nou, on en pots veure la sortida. |

Totes funcionen amb Siri i en automatitzacions personals. En les tres primeres pots activar Atura si falla perquè la drecera s’aturi quan l’script acabi amb un error.

## Entrada i sortida

`shortcuts.getInput()` retorna el text que la drecera ha passat en aquesta execució des del camp Entrada d’**Executa una ordre de l’intèrpret d’ordres**. Retorna `None` (en Node, `null`) si l’execució no s’ha iniciat des de Dreceres. Amb les accions de Python, passa el text al camp Arguments i llegeix `sys.argv`.

`shortcuts.setOutput` determina el resultat de l’acció i substitueix el text que ha imprès l’script. El text es retorna tal com és i les llistes i els objectes es retornen com a text JSON. Retorna fals si Dreceres no ha iniciat l’execució.

Un script de Python per a **Executa una ordre de l’intèrpret d’ordres**, amb l’ordre `python3 Scripts/words.py` i una mica de text al camp Entrada:

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

La drecera rep `{"words": 12, "characters": 64}`. Fes servir Obtén el diccionari de l’entrada per llegir-ne els valors.

El mateix en Node, amb l’ordre `node Scripts/words.mjs`:

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

I en Bash, amb aquesta ordre del terminal:

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Què funciona sense finestra

Les accions anteriors, els botons dels ginys i els enllaços amb x-callback-url executen l’script amb Cove tancat. En aquestes condicions:

- Funcionen els mètodes que no requereixen una finestra, com ara les notificacions, el calendari, els recordatoris, els contactes, els fitxers, el clauer, iCloud, `web.evaluate`, el model del dispositiu i els ginys.
- Els mètodes que mostren alguna cosa o necessiten Cove a la pantalla fallen amb `needs-foreground`. Això inclou `ui.*`, els selectors, la càmera, el full de compartir, la lectura del porta-retalls, la ubicació actual, les vibracions i `shortcuts.run`.
- Els permisos només es demanen amb Cove obert. Executa l’script una vegada a Cove, respon a les peticions de permís i després automatitza’l.
- Les apps en segon pla disposen de menys memòria. El sistema pot aturar els scripts que en consumeixen molta (per exemple, amb matrius grans de NumPy o taules grans de Pandas). En aquests casos, fes servir **Executa una ordre a Cove**.

Pots comprovar la disponibilitat abans de fer una crida. `cove.app.capabilities.get()["methods"]["ui.alert"]` retorna `{"available": false, "reason": "needs-foreground"}` si no hi ha cap finestra.

## Executa una drecera des d’un script

`shortcuts.run` obre l’app Dreceres, executa la drecera amb el nom exacte que li passes, torna a Cove i en retorna el resultat com a text. Cove ha d’estar obert a la pantalla.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Retorna `None` (`null`) si la drecera no ha retornat cap resultat o si l’has aturat. Si Dreceres no torna a Cove, la crida falla amb `timeout` al cap de `timeout` segons (300 per defecte). `shortcuts.open(name="Log Water")` només mostra la drecera.

## Inicia un script amb un enllaç

Qualsevol app, pàgina web o drecera (Obre els URL) pot iniciar un script de la carpeta de Cove:

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` és un camí relatiu a la carpeta de Cove o un camí absolut. S’admeten scripts de Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby i de l’intèrpret d’ordres.
- Cada `arg` es converteix en un argument (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` afegeix un text que l’script troba a `cove.context["input"]`.
- Cove s’obre i l’executa en un terminal nou. La primera vegada et dona tres opcions: Executa, Permet sempre o Cancel·la. Qualsevol pàgina web pot obrir un enllaç d’aquest tipus. Permet que s’executin així només els scripts en què confiïs.

Per executar un script sense obrir cap terminal i recuperar-ne el resultat, fes servir la forma x-callback-url:

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Si l’script acaba amb estat 0, Cove obre `x-success` amb `result=<what it printed>`. En cas contrari, obre `x-error` amb `errorMessage` i `errorCode`.

## Origen d’una execució

`cove.context` (Python) i `context` (Node) indiquen a l’script com s’ha iniciat. Valen `{}` si l’has executat tu directament o si s’ha iniciat amb una acció de Dreceres (en aquest cas, fes servir `shortcuts.getInput()`).

| `source` | Què l’ha iniciat | Altres dades del context |
| --- | --- | --- |
| `link` | Un enllaç `cove://run` | `url`, `input` |
| `x-callback-url` | Un enllaç `cove://x-callback-url/run` | `url`, `input` |
| `notification` | Un toc en una notificació enviada amb `run` | `notification`: `{id, action}` (`open` o l’identificador del botó) |
| `widget` | Un botó o l’script d’actualització d’un giny | `widget` (l’identificador), `action` (`button` o `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

El context també és disponible en format JSON a la variable d’entorn `COVE_CONTEXT`. Així el poden llegir els scripts de l’intèrpret d’ordres i els d’altres llenguatges.

## Què pot fallar

- Si l’acció no retorna res, l’script no ha imprès res ni ha cridat `setOutput`. Consulta Execucions recents a Cove (també disponible com a giny) per veure què ha passat.
- `needs-foreground`: l’script ha fet servir un mètode que necessita Cove a la pantalla. Consulta la llista de més amunt.
- `permission-denied`: s’ha denegat un permís. Activa’l a Configuració › Apps › Cove.
- Si un enllaç no fa res, el camí `script` no existeix a la carpeta de Cove o has tocat Cancel·la.

## Passos següents

- A la carpeta `cove-sdk` dels exemples de Cove tens `shortcuts_io.sh` (entrada i sortida amb Executa una ordre de l’intèrpret d’ordres) i `run_from_link.py` (un enllaç `cove://run` i un ítem de Spotlight que l’inicien, amb les dades que indica `cove.context`).
- [El teu dia en una notificació al matí](morning-agenda.md) s’executa cada matí amb una automatització.
- [Desa una pàgina web en Markdown](save-web-page.md) s’executa des del menú de compartir de Safari amb una drecera.
- Consulta en detall els permisos, l’execució en segon pla i els errors a [Conceptes](../concepts.md).

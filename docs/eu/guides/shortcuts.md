# Exekutatu scriptak Shortcuts-etik eta esteketatik

Cove-ren Shortcuts ekintzek Python, Node edo shell scriptak exekutatzen dituzte Cove ireki gabe. `shortcuts.getInput` eta `shortcuts.setOutput` bidez, testua eman eta jaso dezakezu. `shortcuts.run` metodoak lasterbide bati deitzen dio script batetik, eta `cove://run` estekek edozein tokitatik abiaraz dezakete scripta.

## Cove-ren ekintzak Shortcuts-en

| Ekintza | Zer egiten du? |
| --- | --- |
| **Run Python Code** | Cove Pythonen idazten duzun kodea exekutatzen du, Cove ireki gabe. Argumentuak `sys.argv[1:]` bidez eskuratzen dira. Kodeak inprimatutakoa itzultzen du. |
| **Run Python Script** | Cove-ren karpetako `.py` fitxategi bat exekutatzen du, adibidez `Scripts/report.py`, Cove ireki gabe. Argumentuak `sys.argv[1:]` bidez eskuratzen dira. |
| **Run Shell Command** | Komando bat exekutatzen du Cove-ren Linux ingurunean, Cove-ren karpetan, aplikazioa ireki gabe. Input eremukoa sarrera estandarrera bidaltzen du. Erabili Node-rako (`node Scripts/tool.mjs`), Bash-erako eta beste hizkuntza batzuetarako. |
| **Run Command in Cove** | Cove ireki eta komandoa terminal berri batean exekutatzen du. Hor ikus dezakezu irteera. |

Ekintza guztiek automatizazio pertsonaletan eta Sirirekin funtzionatzen dute. Lehen hiruretan, Stop if It Fails aktiba dezakezu, scripta errore batekin amaitzen bada lasterbidea gelditzeko.

## Sarrera eta irteera

`shortcuts.getInput()` metodoak lasterbideak exekuzio honetarako emandako testua itzultzen du, hau da, **Run Shell Command** ekintzaren Input eremua. Exekuzioa Shortcuts-etik abiatu ez bada, `None` (Node-n, `null`) itzultzen du. Python ekintzetan, eman testua Arguments eremuan eta irakurri `sys.argv` bidez.

`shortcuts.setOutput` metodoarekin, ekintzak zer emaitza itzuliko duen ezar dezakezu, scriptak inprimatutako guztia itzuli beharrean. Testua bere horretan itzultzen da, eta zerrendak eta objektuak JSON testu gisa. Exekuzioa Shortcuts-ek abiarazi ez badu, balio faltsua itzultzen du.

Hona hemen **Run Shell Command** ekintzarako Python script bat. Ezarri `python3 Scripts/words.py` komando gisa eta sartu testua Input eremuan:

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Lasterbideak `{"words": 12, "characters": 64}` jasoko du. Erabili Get Dictionary from Input balioak irakurtzeko.

Gauza bera Node-n, `node Scripts/words.mjs` komandoarekin:

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Eta Bash-en, terminaleko komandoaren bidez:

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Zerk funtzionatzen du leihorik gabe?

Goiko ekintzek, widget-botoiek eta x-callback-url estekek scripta Cove ireki gabe exekutatzen dute. Egoera horretan:

- Leihorik behar ez duten metodoak erabil ditzakezu, besteak beste, jakinarazpenak, egutegia, oroigarriak, kontaktuak, fitxategiak, Keychain, iCloud, `web.evaluate`, gailuko modeloa eta widgetak.
- Pantailan zerbait erakusten duten edo Cove pantailan behar duten metodoek `needs-foreground` errorea ematen dute. Hor sartzen dira `ui.*`, hautatzaileak, kamera, partekatzeko orria, arbela irakurtzea, uneko kokapena, erantzun haptikoa eta `shortcuts.run`.
- Cove irekita dagoenean bakarrik eska daitezke baimenak. Exekutatu scripta behin Cove-n, erantzun eskaerei eta automatizatu gero.
- Atzeko planoko aplikazioek memoria gutxiago dute. Sistemak memoria asko erabiltzen duten scriptak geldi ditzake, adibidez, NumPy array handiak edo Pandas taula handiak erabiltzen dituztenak. Erabili **Run Command in Cove** script horietarako.

Exekutatu aurretik egiazta dezakezu. Leihorik ez dagoenean, `cove.app.capabilities.get()["methods"]["ui.alert"]` deiak `{"available": false, "reason": "needs-foreground"}` ematen du.

## Exekutatu lasterbide bat script batetik

`shortcuts.run` metodoak Shortcuts irekitzen du, lasterbidea izen zehatzaren arabera exekutatzen du, Cove-ra itzultzen da eta lasterbidearen emaitza testu gisa itzultzen du. Cove pantailan irekita egon behar da.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Lasterbideak emaitzarik eman ez badu edo gelditu baduzu, `None` (`null`) itzultzen du. Shortcuts-etik Cove-ra itzultzen ez bada, `timeout` errorea sortzen du `timeout` segundo igarotakoan (300 lehenespenez). `shortcuts.open(name="Log Water")` deiak lasterbidea erakutsi besterik ez du egiten.

## Abiarazi script bat esteka batekin

Edozein aplikaziotatik, web-orritatik edo lasterbidetatik (Open URLs), Cove-ren karpetako script bat abiaraz dezakezu:

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` bide absolutua edo Cove-ren karpetarekiko erlatiboa da. Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby eta shell scriptak erabil ditzakezu.
- `arg` bakoitza argumentu bat da (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` bidez emandako testua `cove.context["input"]` eremuan aurkituko du scriptak.
- Cove ireki eta scripta terminal berri batean exekutatzen du. Lehen aldian, Cove-k Run, Always Allow edo Cancel aukeratzeko eskatzen dizu. Edozein web-orrik ireki dezake halako esteka bat. Baimendu bide horretatik exekutatzea soilik konfiantzazko scriptei.

Scripta terminala ireki gabe exekutatzeko eta emaitza jasotzeko, erabili x-callback-url formatua:

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Scripta 0 egoera-kodearekin amaitzen bada, Cove-k `x-success` irekitzen du, `result=<what it printed>` balioarekin. Bestela, `x-error` irekitzen du, `errorMessage` eta `errorCode` balioekin.

## Nondik abiatu da scripta?

`cove.context` (Python) eta `context` (Node) bidez jakin dezake scriptak nola abiatu den. Zuk zuzenean exekutatzen duzunean edo Shortcuts-eko ekintza batetik abiatzen denean, `{}` dute balio. Shortcuts-eko sarrera lortzeko, erabili `shortcuts.getInput()`.

| `source` | Nondik abiatu da? | Testuinguruko beste datuak |
| --- | --- | --- |
| `link` | `cove://run` esteka batetik | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run` esteka batetik | `url`, `input` |
| `notification` | `run` erabiliz bidalitako jakinarazpen bat sakatzean | `notification` eremuak `{id, action}` ditu (`open` edo botoiaren identifikatzailea) |
| `widget` | Widgetaren botoi edo eguneratze-script batetik | `widget` (identifikatzailea), `action` (`button` edo `refresh`) |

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

Testuingurua JSON formatuan dago `COVE_CONTEXT` ingurune-aldagaian. Shell scriptek eta beste hizkuntzetako programek ere irakur dezakete.

## Sor daitezkeen arazoak

- Ekintzak emaitzarik itzultzen ez badu, scriptak ez du ezer inprimatu eta ez dio `setOutput` metodoari deitu. Begiratu Cove-ren Recent Runs atala (widget gisa ere badago), zer gertatu den jakiteko.
- `needs-foreground` jaso duzu scriptak Cove pantailan behar duen metodo bat erabili duelako. Ikusi goiko zerrenda.
- `permission-denied` jaso duzu baimen bat ukatu delako. Aktibatu Settings › Apps › Cove atalean.
- Esteka irekitzean ezer gertatzen ez bada, `script` bidea ez dago Cove-ren karpetan edo Cancel sakatu duzu.

## Hurrengo urratsak

- Probatu Cove-ren adibideetako `cove-sdk` karpetan dauden `shortcuts_io.sh` (Run Shell Command ekintzaren sarrera eta irteera) eta `run_from_link.py` (scripta abiarazten duten `cove://run` esteka eta Spotlight elementua, eta `cove.context`-en edukia).
- Exekutatu script bat goizero automatizazio batekin. [Zure eguna goizeko jakinarazpen bakarrean](morning-agenda.md).
- Exekutatu script bat Safari-ren partekatzeko menutik lasterbide baten bidez. [Gorde web-orri bat Markdown formatuan](save-web-page.md).
- Irakurri baimenei, atzeko planoko exekuzioari eta erroreei buruzko xehetasunak. [Kontzeptuak](../concepts.md).

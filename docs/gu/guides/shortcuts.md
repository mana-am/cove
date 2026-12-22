# Shortcuts અને લિંકથી સ્ક્રિપ્ટ ચલાવો

Shortcutsમાં Coveનાં ઍક્શન Cove ખોલ્યા વિના Python, Node અથવા શેલ સ્ક્રિપ્ટ ચલાવે છે. `shortcuts.getInput` અને `shortcuts.setOutput` વડે ટેક્સ્ટ લઈ અને આપી શકો છો. `shortcuts.run` સ્ક્રિપ્ટમાંથી શૉર્ટકટ ચલાવે છે અને `cove://run` લિંક ગમે ત્યાંથી સ્ક્રિપ્ટ શરૂ કરે છે.

## Shortcutsમાં Coveનાં ઍક્શન

| ઍક્શન | શું કરે છે |
| --- | --- |
| **Run Python Code** | તમે લખેલો કોડ Cove ખોલ્યા વિના Cove Pythonમાં ચલાવે છે. આર્ગ્યુમેન્ટ `sys.argv[1:]`માં મળે છે. કોડે પ્રિન્ટ કરેલું પરિણામ પાછું આપે છે. |
| **Run Python Script** | Coveના ફોલ્ડરમાંથી `Scripts/report.py` જેવી `.py` ફાઇલ Cove ખોલ્યા વિના ચલાવે છે. આર્ગ્યુમેન્ટ `sys.argv[1:]`માં મળે છે. |
| **Run Shell Command** | Cove ખોલ્યા વિના તેના Linuxમાં, Coveના ફોલ્ડરમાંથી કમાન્ડ ચલાવે છે. Input સ્ટાન્ડર્ડ ઇનપુટ બને છે. Node (`node Scripts/tool.mjs`), Bash અને બીજી ભાષાઓ માટે વાપરો. |
| **Run Command in Cove** | Cove ખોલીને નવા ટર્મિનલમાં કમાન્ડ ચલાવે છે. તેનું આઉટપુટ ત્યાં જ દેખાય છે. |

બધાં ઍક્શન વ્યક્તિગત ઑટોમેશન અને Siri સાથે ચાલે છે. પહેલા ત્રણ માટે Stop if It Fails ચાલુ કરી શકો છો, જેથી સ્ક્રિપ્ટ ભૂલ સાથે બંધ થાય તો શૉર્ટકટ પણ અટકી જાય.

## ઇનપુટ અને આઉટપુટ

`shortcuts.getInput()` શૉર્ટકટે આ વખત માટે આપેલું ટેક્સ્ટ એટલે કે **Run Shell Command**નું Input આપે છે. સ્ક્રિપ્ટ Shortcutsમાંથી શરૂ ન થઈ હોય તો `None` (Nodeમાં `null`) મળે છે. Python ઍક્શન માટે Argumentsમાં ટેક્સ્ટ આપો અને `sys.argv` વાંચો.

`shortcuts.setOutput` વડે ઍક્શન કયું પરિણામ આપે તે નક્કી કરો. સામાન્ય રીતે ઍક્શન સ્ક્રિપ્ટે પ્રિન્ટ કરેલું બધું પાછું આપે છે. ટેક્સ્ટ જેમનું તેમ અને યાદીઓ તથા ઑબ્જેક્ટ JSON ટેક્સ્ટ તરીકે મળે છે. સ્ક્રિપ્ટ Shortcutsમાંથી શરૂ ન થઈ હોય તો false મળે છે.

Python સ્ક્રિપ્ટ ચલાવવા **Run Shell Command**માં `python3 Scripts/words.py` કમાન્ડ અને Inputમાં થોડું ટેક્સ્ટ આપો.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

શૉર્ટકટને `{"words": 12, "characters": 64}` મળે છે. મૂલ્યો વાંચવા Get Dictionary from Input વાપરો.

Nodeમાં આ જ કામ માટે `node Scripts/words.mjs` કમાન્ડ આપો.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bashમાં ટર્મિનલ કમાન્ડ વડે આ રીતે કરો.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## વિન્ડો વિના શું કામ કરે છે?

ઉપરનાં ઍક્શન, વિજેટનાં બટન અને x-callback-url લિંક Cove ખોલ્યા વિના સ્ક્રિપ્ટ ચલાવે છે. ત્યારે નીચેની બાબતો લાગુ પડે છે.

- વિન્ડો ન માગતી મેથડ કામ કરે છે, જેમાં સૂચનાઓ, કૅલેન્ડર, રિમાઇન્ડર, સંપર્કો, ફાઇલો, Keychain, iCloud, `web.evaluate`, ઉપકરણ પર ચાલતું મૉડેલ અને વિજેટ સામેલ છે.
- સ્ક્રીન પર કંઈક બતાવતી કે Cove ખુલ્લી હોય ત્યારે જ ચાલતી મેથડ `needs-foreground` ભૂલ આપે છે. તેમાં `ui.*`, પિકર, કૅમેરા, શેર શીટ, ક્લિપબોર્ડ વાંચવું, હાલનું સ્થાન, હૅપ્ટિક્સ અને `shortcuts.run` સામેલ છે.
- Cove ખુલ્લી હોય ત્યારે જ પરવાનગી માગી શકાય છે. ઑટોમેશન બનાવતાં પહેલાં Coveમાં સ્ક્રિપ્ટ એક વાર ચલાવીને પ્રશ્નોના જવાબ આપો.
- બૅકગ્રાઉન્ડ ઍપને ઓછી મેમરી મળે છે. મોટા NumPy ઍરે કે મોટા Pandas ટેબલવાળી સ્ક્રિપ્ટ સિસ્ટમ અટકાવી શકે છે. એ માટે **Run Command in Cove** વાપરો.

અજમાવતાં પહેલાં તપાસો. વિન્ડો ન હોય ત્યારે `cove.app.capabilities.get()["methods"]["ui.alert"]` માંથી `{"available": false, "reason": "needs-foreground"}` મળે છે.

## સ્ક્રિપ્ટમાંથી શૉર્ટકટ ચલાવો

`shortcuts.run` Shortcuts ઍપ ખોલે છે, તમે આપેલા ચોક્કસ નામનો શૉર્ટકટ ચલાવે છે અને Cove પર પાછા આવીને શૉર્ટકટનું પરિણામ ટેક્સ્ટ તરીકે આપે છે. Cove સ્ક્રીન પર ખુલ્લી હોવી જોઈએ.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

શૉર્ટકટ કોઈ પરિણામ ન આપે કે તમે તેને અટકાવો તો `None` (`null`) મળે છે. Shortcutsમાંથી Cove પર પાછા ન ફરો તો `timeout` સેકન્ડ (ડિફૉલ્ટ 300) પછી `timeout` ભૂલ આવે છે. `shortcuts.open(name="Log Water")` શૉર્ટકટ માત્ર બતાવે છે.

## લિંકથી સ્ક્રિપ્ટ શરૂ કરો

કોઈ પણ ઍપ, વેબપેજ કે શૉર્ટકટ (Open URLs) Coveના ફોલ્ડરની સ્ક્રિપ્ટ શરૂ કરી શકે છે.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script`માં Coveના ફોલ્ડરને સાપેક્ષ પાથ કે સંપૂર્ણ પાથ આપો. Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby અને શેલ સ્ક્રિપ્ટ ચાલે છે.
- દરેક `arg` એક આર્ગ્યુમેન્ટ બને છે (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` વડે આપેલું ટેક્સ્ટ સ્ક્રિપ્ટને `cove.context["input"]`માં મળે છે.
- Cove ખૂલે છે અને સ્ક્રિપ્ટ નવા ટર્મિનલમાં ચલાવે છે. પહેલી વાર Cove Run, Always Allow અને Cancel વિકલ્પ આપે છે. કોઈ પણ વેબપેજ આવી લિંક ખોલી શકે છે, તેથી આ રીતે ચલાવવા માટે વિશ્વસનીય સ્ક્રિપ્ટને જ પરવાનગી આપો.

ટર્મિનલ ખોલ્યા વિના સ્ક્રિપ્ટ ચલાવવા અને તેનું આઉટપુટ મેળવવા x-callback-url સ્વરૂપ વાપરો.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

સ્ક્રિપ્ટ સ્ટેટસ 0 સાથે પૂરી થાય તો Cove `result=<what it printed>` સાથે `x-success` ખોલે છે. બીજા સ્ટેટસ માટે તે `errorMessage` અને `errorCode` સાથે `x-error` ખોલે છે.

## સ્ક્રિપ્ટ ક્યાંથી શરૂ થઈ?

`cove.context` (Python) અને `context` (Node) સ્ક્રિપ્ટ કેવી રીતે શરૂ થઈ તે જણાવે છે. જાતે કે Shortcutsના ઍક્શનમાંથી સ્ક્રિપ્ટ ચલાવો તો `{}` મળે છે. Shortcutsના ઍક્શન માટે `shortcuts.getInput()` વાપરો.

| `source` | ક્યાંથી શરૂ થઈ | કૉન્ટેક્સ્ટમાં બીજી વિગતો |
| --- | --- | --- |
| `link` | `cove://run` લિંક | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run` લિંક | `url`, `input` |
| `notification` | `run` વડે મોકલેલી સૂચના પર ટૅપ | `notification`માં `{id, action}` (`open` અથવા બટનનું ID) |
| `widget` | વિજેટનું બટન કે રિફ્રેશ સ્ક્રિપ્ટ | `widget` (તેનું ID), `action` (`button` અથવા `refresh`) |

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

કૉન્ટેક્સ્ટ `COVE_CONTEXT` એન્વાયરમેન્ટ વેરિએબલમાં JSON તરીકે મળે છે, એટલે શેલ સ્ક્રિપ્ટ અને બીજી ભાષાઓ પણ તેને વાંચી શકે છે.

## શક્ય સમસ્યાઓ

- ઍક્શન કોઈ પરિણામ ન આપે તો સ્ક્રિપ્ટે કંઈ પ્રિન્ટ કર્યું નથી અને `setOutput` પણ કૉલ કર્યું નથી. શું થયું તે જાણવા Coveમાં Recent Runs જુઓ. તે વિજેટ તરીકે પણ મળે છે.
- `needs-foreground` એટલે સ્ક્રિપ્ટે એવી મેથડ વાપરી છે જેના માટે Cove સ્ક્રીન પર ખુલ્લી હોવી જોઈએ. ઉપરની યાદી જુઓ.
- `permission-denied` એટલે પરવાનગી નકારી હતી. Settings › Apps › Coveમાં તેને ચાલુ કરો.
- લિંકથી કંઈ ન થાય તો `script`માં આપેલો પાથ Coveના ફોલ્ડરમાં નથી અથવા તમે Cancel પર ટૅપ કર્યું છે.

## આગળ શું?

- તરત ચલાવી શકાય એવાં ઉદાહરણો Coveના Examplesમાં `cove-sdk` ફોલ્ડરમાં છે. `shortcuts_io.sh` Run Shell Command સાથે ઇનપુટ અને આઉટપુટ બતાવે છે. `run_from_link.py` સ્ક્રિપ્ટ શરૂ કરતી `cove://run` લિંક, Spotlight આઇટમ અને `cove.context`ની વિગતો બતાવે છે.
- [સવારની એક સૂચનામાં આખા દિવસનું આયોજન](morning-agenda.md) દર સવારે ઑટોમેશનથી ચાલે છે.
- [વેબપેજ Markdownમાં સાચવો](save-web-page.md) શૉર્ટકટ વડે Safariના શેર મેનૂમાંથી ચાલે છે.
- પરવાનગી, બૅકગ્રાઉન્ડમાં સ્ક્રિપ્ટ ચલાવવા અને ભૂલો વિશે [મૂળભૂત બાબતો](../concepts.md) જુઓ.

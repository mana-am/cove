# Rhedeg sgriptiau o Shortcuts a dolenni

Mae gweithredoedd Cove yn Shortcuts yn rhedeg eich sgriptiau Python, Node neu blisgyn heb agor Cove. Mae `shortcuts.getInput` a `shortcuts.setOutput` yn pasio testun i mewn ac allan, mae `shortcuts.run` yn galw llwybr byr o sgript, ac mae dolenni `cove://run` yn cychwyn sgript o unrhyw le.

## Gweithredoedd Cove yn Shortcuts

| Gweithred | Beth mae'n ei wneud |
| --- | --- |
| **Rhedeg Cod Python** | Yn rhedeg y cod rydych chi'n ei deipio yn Cove Python, heb agor Cove. Daw'r dadleuon yn `sys.argv[1:]`. Mae'n dychwelyd yr hyn a argraffodd y cod. |
| **Rhedeg Sgript Python** | Yn rhedeg ffeil `.py` o ffolder Cove, fel `Scripts/report.py`, heb agor Cove. Daw'r dadleuon yn `sys.argv[1:]`. |
| **Rhedeg Gorchymyn Plisgyn** | Yn rhedeg gorchymyn yn amgylchedd Linux Cove, yn ffolder Cove, heb agor Cove. Daw'r mewnbwn yn fewnbwn safonol. Defnyddiwch ef ar gyfer Node (`node Scripts/tool.mjs`), Bash ac ieithoedd eraill. |
| **Rhedeg Gorchymyn yn Cove** | Yn agor Cove ac yn rhedeg y gorchymyn mewn terfynell newydd lle gallwch weld yr allbwn. |

Mae pob un yn gweithio mewn awtomeiddiadau personol a gyda Siri. Ar gyfer y tri cyntaf, gallwch droi Stopio os Bydd yn Methu ymlaen fel bod y llwybr byr yn stopio os bydd y sgript yn gorffen gyda gwall.

## Mewnbwn ac allbwn

Mae `shortcuts.getInput()` yn dychwelyd y testun a roddodd y llwybr byr i'r rhediad hwn, sef Mewnbwn **Rhedeg Gorchymyn Plisgyn**. Mae'n dychwelyd `None` (Node: `null`) os na chychwynnodd y rhediad o Shortcuts. Ar gyfer gweithredoedd Python, pasiwch y testun fel Dadleuon a darllenwch `sys.argv`.

Mae `shortcuts.setOutput` yn pennu beth mae'r weithred yn ei ddychwelyd yn lle popeth a argraffodd y sgript. Dychwelir testun fel y mae, a rhestrau a gwrthrychau fel testun JSON. Mae'n dychwelyd false os na chychwynnodd Shortcuts y rhediad.

Sgript Python ar gyfer **Rhedeg Gorchymyn Plisgyn**, gyda'r gorchymyn `python3 Scripts/words.py` a rhywfaint o destun yn y maes Mewnbwn:

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Mae'r llwybr byr yn cael `{"words": 12, "characters": 64}`. Defnyddiwch Cael Geiriadur o'r Mewnbwn i ddarllen y gwerthoedd.

Yr un peth yn Node, gyda'r gorchymyn `node Scripts/words.mjs`:

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Ac yn Bash, drwy'r gorchymyn terfynell:

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Beth sy'n gweithio heb ffenestr

Mae'r gweithredoedd uchod, botymau teclynnau a dolenni x-callback-url yn rhedeg eich sgript tra bo Cove ar gau.

- Mae dulliau sy'n gweithio'n dawel ar gael, gan gynnwys hysbysiadau, y calendr, atgoffwyr, cysylltiadau, ffeiliau, Keychain, iCloud, `web.evaluate`, y model ar y ddyfais a theclynnau.
- Mae dulliau sy'n dangos rhywbeth neu sydd angen Cove ar y sgrin yn methu gyda `needs-foreground`. Mae'r rhain yn cynnwys `ui.*`, dewiswyr, y camera, y daflen rhannu, darllen y clipfwrdd, y lleoliad presennol, adborth haptig a `shortcuts.run`.
- Dim ond pan fydd Cove ar agor y gofynnir am ganiatâd. Rhedwch y sgript unwaith yn Cove, atebwch y cwestiynau, ac yna awtomeiddiwch hi.
- Mae apiau yn y cefndir yn cael llai o gof. Gall y system atal sgriptiau trwm, er enghraifft rhai ag araeau NumPy mawr neu dablau Pandas mawr. Defnyddiwch **Rhedeg Gorchymyn yn Cove** ar eu cyfer.

Cyn rhoi cynnig arni, gwiriwch `cove.app.capabilities.get()["methods"]["ui.alert"]`. Mae'n rhoi `{"available": false, "reason": "needs-foreground"}` pan nad oes ffenestr.

## Rhedeg llwybr byr o sgript

Mae `shortcuts.run` yn agor ap Shortcuts, yn rhedeg un o'ch llwybrau byr yn ôl ei union enw, yn dychwelyd i Cove ac yn rhoi allbwn y llwybr byr fel testun. Rhaid i Cove fod ar agor ar y sgrin.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Mae'n dychwelyd `None` (`null`) os na roddodd y llwybr byr allbwn neu os gwnaethoch ei atal. Mae'n methu gyda `timeout` ar ôl `timeout` eiliad (300 yn ddiofyn) os na fydd Shortcuts yn dychwelyd. Mae `shortcuts.open(name="Log Water")` ond yn dangos y llwybr byr.

## Cychwyn sgript gyda dolen

Gall unrhyw ap, tudalen we neu lwybr byr (Agor URLs) gychwyn sgript yn ffolder Cove:

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- Mae `script` yn llwybr cymharol i ffolder Cove neu'n llwybr absoliwt. Mae sgriptiau Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby a phlisgyn yn gweithio.
- Daw pob `arg` yn un ddadl (`sys.argv[1:]`, `process.argv.slice(2)`).
- Mae `input=` yn ychwanegu testun y gall y sgript ddod o hyd iddo yn `cove.context["input"]`.
- Mae Cove yn agor ac yn rhedeg y sgript mewn terfynell newydd. Y tro cyntaf, mae Cove yn cynnig Rhedeg, Caniatáu Bob Tro neu Ganslo. Gall unrhyw dudalen we agor dolen o'r fath, felly dim ond sgriptiau rydych chi'n ymddiried ynddynt y dylech ganiatáu iddynt redeg fel hyn.

I redeg sgript heb agor terfynell a chael ei hallbwn yn ôl, defnyddiwch y ffurf x-callback-url:

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Pan fydd y sgript yn gorffen gyda statws 0, mae Cove yn agor `x-success` gyda `result=<what it printed>`. Fel arall, mae'n agor `x-error` gyda `errorMessage` ac `errorCode`.

## Sut cafodd y sgript ei chychwyn

Mae `cove.context` (Python) a `context` (Node) yn dweud wrth sgript sut y cafodd ei chychwyn. Y gwerth yw `{}` pan fyddwch yn ei rhedeg eich hun ac ar gyfer gweithredoedd Shortcuts hefyd (defnyddiwch `shortcuts.getInput()` yno).

| `source` | Beth a'i cychwynnodd | Hefyd yn y cyd-destun |
| --- | --- | --- |
| `link` | dolen `cove://run` | `url`, `input` |
| `x-callback-url` | dolen `cove://x-callback-url/run` | `url`, `input` |
| `notification` | tap ar hysbysiad a anfonwyd gyda `run` | `notification`: `{id, action}` (`open` neu ID y botwm) |
| `widget` | botwm teclyn neu sgript adnewyddu'r teclyn | `widget` (ei ID), `action` (`button` neu `refresh`) |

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

Mae'r cyd-destun ar ffurf JSON yn y newidyn amgylchedd `COVE_CONTEXT`, felly gall sgriptiau plisgyn ac ieithoedd eraill ei ddarllen hefyd.

## Beth all fynd o'i le

- Mae'r weithred yn dychwelyd dim. Wnaeth y sgript ddim argraffu dim na galw `setOutput`. Edrychwch ar Rhediadau Diweddar yn Cove (sydd ar gael fel teclyn hefyd) i weld beth ddigwyddodd.
- `needs-foreground`: defnyddiodd y sgript ddull sydd angen Cove ar y sgrin. Gweler y rhestr uchod.
- `permission-denied`: gwrthodwyd caniatâd. Trowch ef ymlaen yn Settings › Apps › Cove.
- Does dim yn digwydd wrth dapio dolen. Naill ai nid yw llwybr `script` yn bodoli yn ffolder Cove neu fe wnaethoch dapio Canslo.

## Camau nesaf

- Yn y ffolder `cove-sdk` yn Enghreifftiau Cove mae sgriptiau parod i'w rhedeg, gan gynnwys `shortcuts_io.sh` (mewnbwn ac allbwn gyda Rhedeg Gorchymyn Plisgyn) a `run_from_link.py` (dolen `cove://run` ac eitem Spotlight sy'n ei chychwyn, a beth mae `cove.context` yn ei ddweud).
- Mae [Eich diwrnod mewn un hysbysiad boreol](morning-agenda.md) yn rhedeg bob bore drwy awtomeiddiad.
- Mae [Cadw tudalen we fel Markdown](save-web-page.md) yn rhedeg o ddewislen rhannu Safari drwy lwybr byr.
- Mae [Cysyniadau](../concepts.md) yn esbonio caniatadau, rhedeg yn y cefndir a gwallau'n fanwl.

# Endesha skripti kupitia Shortcuts na viungo

Vitendo vya Cove kwenye Shortcuts huendesha skripti za Python, Node au shell bila kufungua Cove. `shortcuts.getInput` hupokea maandishi na `shortcuts.setOutput` huyarudisha. `shortcuts.run` huendesha njia ya mkato kutoka kwenye skripti, na viungo vya `cove://run` vinaweza kuanzisha skripti kutoka popote.

## Vitendo vya Cove kwenye Shortcuts

| Kitendo | Kazi yake |
| --- | --- |
| **Run Python Code** | Huendesha msimbo unaoandika katika Cove Python bila kufungua Cove. Hoja huingia katika `sys.argv[1:]`. Hurudisha matokeo yaliyochapishwa na msimbo. |
| **Run Python Script** | Huendesha faili la `.py` kutoka kwenye folda ya Cove, kama `Scripts/report.py`, bila kufungua Cove. Hoja huingia katika `sys.argv[1:]`. |
| **Run Shell Command** | Huendesha amri katika Linux ya Cove, kwenye folda ya Cove, bila kufungua Cove. Input hupitishwa kama ingizo la kawaida. Tumia kitendo hiki kwa Node (`node Scripts/tool.mjs`), Bash na lugha nyingine. |
| **Run Command in Cove** | Hufungua Cove na kuendesha amri kwenye terminali mpya, ambako unaweza kuona matokeo. |

Vitendo hivi vyote vinafanya kazi katika otomatiki binafsi na kupitia Siri. Kwa vitendo vitatu vya kwanza unaweza kuwasha Stop if It Fails ili njia ya mkato isimame skripti ikimalizika kwa hitilafu.

## Ingizo na tokeo

`shortcuts.getInput()` hurudisha maandishi yaliyopitishwa na njia ya mkato katika Input ya **Run Shell Command**. Hurudisha `None` (Node: `null`) ikiwa uendeshaji haukuanzishwa na Shortcuts. Kwa vitendo vya Python, pitisha maandishi kupitia Arguments kisha usome `sys.argv`.

`shortcuts.setOutput` huweka tokeo la kitendo badala ya kurudisha kila kitu ambacho skripti imechapisha. Maandishi hurudishwa jinsi yalivyo, na orodha na objekti hurudishwa kama maandishi ya JSON. Hurudisha false ikiwa Shortcuts haikuanzisha skripti.

Skripti hii ya Python hutumia **Run Shell Command** kwa amri `python3 Scripts/words.py` na maandishi fulani katika Input:

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Njia ya mkato hupokea `{"words": 12, "characters": 64}`. Tumia Get Dictionary from Input kusoma thamani hizo.

Mfano huohuo katika Node unatumia amri `node Scripts/words.mjs`:

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Katika Bash unaweza kutumia amri hizi za terminali:

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Kinachofanya kazi bila dirisha

Vitendo vilivyo hapo juu, vitufe vya wijeti na viungo vya x-callback-url huendesha skripti Cove ikiwa imefungwa. Katika hali hiyo:

- Mbinu zisizohitaji dirisha hufanya kazi, zikiwemo arifa, kalenda, vikumbusho, anwani, faili, Keychain, iCloud, `web.evaluate`, modeli iliyo kwenye kifaa na wijeti.
- Mbinu zinazoonyesha kitu au kuhitaji Cove kwenye skrini hushindwa kwa `needs-foreground`. Hii inahusu `ui.*`, viteua, kamera, menyu ya kushiriki, kusoma ubao wa kunakili, eneo la sasa, mitetemo na `shortcuts.run`.
- Ruhusa huombwa Cove ikiwa wazi pekee. Endesha skripti mara moja katika Cove na ujibu maombi ya ruhusa kabla ya kuiendesha kiotomatiki.
- Programu zinazoendeshwa chinichini hupewa kumbukumbu kidogo. Mfumo unaweza kusimamisha skripti nzito, kama zenye safu kubwa za NumPy au majedwali makubwa ya Pandas. Tumia **Run Command in Cove** kwa skripti hizo.

Unaweza kuangalia mapema. `cove.app.capabilities.get()["methods"]["ui.alert"]` hurudisha `{"available": false, "reason": "needs-foreground"}` ikiwa hakuna dirisha.

## Endesha njia ya mkato kutoka kwenye skripti

`shortcuts.run` hufungua programu ya Shortcuts, huendesha njia ya mkato kwa jina lake kamili, hurudi Cove na kurudisha tokeo kama maandishi. Cove lazima iwe wazi kwenye skrini.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Hurudisha `None` (`null`) ikiwa njia ya mkato haikutoa tokeo au uliisimamisha. Shortcuts isiporudi, mwito hushindwa kwa `timeout` baada ya sekunde zilizowekwa katika `timeout` (300 kwa chaguo-msingi). `shortcuts.open(name="Log Water")` huonyesha njia ya mkato pekee.

## Anzisha skripti kwa kiungo

Programu yoyote, ukurasa wa wavuti au njia ya mkato (Open URLs) inaweza kuanzisha skripti iliyo kwenye folda ya Cove:

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` ni njia kamili au njia inayoanzia kwenye folda ya Cove. Unaweza kutumia skripti za Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby na shell.
- Kila `arg` huwa hoja moja (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` huongeza maandishi ambayo skripti hupata katika `cove.context["input"]`.
- Cove hufunguka na kuendesha skripti katika terminali mpya. Mara ya kwanza, Cove hukupa chaguo za Run, Always Allow au Cancel. Ukurasa wowote wa wavuti unaweza kufungua kiungo kama hiki, hivyo ruhusu skripti unazoziamini pekee.

Ili kuendesha skripti bila kufungua terminali na kupokea tokeo lake, tumia umbizo la x-callback-url:

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Skripti ikimalizika kwa hali ya 0, Cove hufungua `x-success` na `result=<what it printed>`. Vinginevyo, hufungua `x-error` na `errorMessage` pamoja na `errorCode`.

## Kilichoanzisha skripti

`cove.context` (Python) na `context` (Node) huieleza skripti jinsi ilivyoanzishwa. Thamani yake ni `{}` unapoiendesha mwenyewe au kupitia vitendo vya Shortcuts (tumia `shortcuts.getInput()` huko).

| `source` | Kilichoianzisha | Data nyingine katika muktadha |
| --- | --- | --- |
| `link` | kiungo cha `cove://run` | `url`, `input` |
| `x-callback-url` | kiungo cha `cove://x-callback-url/run` | `url`, `input` |
| `notification` | kugusa arifa iliyotumwa kwa `run` | `notification`: `{id, action}` (`open` au kitambulisho cha kitufe) |
| `widget` | kitufe cha wijeti au skripti ya kuisasisha | `widget` (kitambulisho chake), `action` (`button` au `refresh`) |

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

Data ya muktadha iko katika umbizo la JSON kwenye kigeu cha mazingira cha `COVE_CONTEXT`. Skripti za shell na lugha nyingine zinaweza kuisoma pia.

## Matatizo yanayoweza kutokea

- Kitendo hakirudishi chochote: Skripti haikuchapisha chochote wala kuita `setOutput`. Angalia Recent Runs katika Cove, ambayo pia inapatikana kama wijeti.
- `needs-foreground`: Skripti ilitumia mbinu inayohitaji Cove iwe wazi kwenye skrini. Angalia orodha hapo juu.
- `permission-denied`: Ruhusa ilikataliwa. Iwashe kwenye Settings › Apps › Cove.
- Kiungo hakifanyi chochote: Njia ya `script` haipo katika folda ya Cove au uligusa Cancel.

## Hatua zinazofuata

- Mifano iliyo tayari kuendeshwa kwenye folda ya `cove-sdk` katika Examples za Cove: `shortcuts_io.sh` huonyesha ingizo na tokeo kwa Run Shell Command, na `run_from_link.py` huonyesha jinsi kiungo cha `cove://run` na kipengee cha Spotlight vinavyoanzisha skripti na taarifa inayotolewa na `cove.context`.
- [Ratiba ya siku yako katika arifa moja ya asubuhi](morning-agenda.md) huendeshwa kila asubuhi kupitia otomatiki.
- [Hifadhi ukurasa wa wavuti kama Markdown](save-web-page.md) huendeshwa kutoka kwenye menyu ya kushiriki ya Safari kupitia njia ya mkato.
- [Dhana za msingi](../concepts.md) zinaeleza ruhusa, uendeshaji chinichini na hitilafu kwa undani.

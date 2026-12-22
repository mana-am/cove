# Qalisa izikripthi nge-Shortcuts nangezixhumanisi

Izenzo ze-Cove ku-Shortcuts ziqalisa izikripthi ze-Python, ze-Node noma ze-shell i-Cove ivaliwe. I-`shortcuts.getInput` yamukela umbhalo kanti i-`shortcuts.setOutput` iwubuyisa. I-`shortcuts.run` iqalisa isinqamuleli eskriptini, kanti izixhumanisi ze-`cove://run` ziqalisa iskripthi noma ukuphi.

## Izenzo ze-Cove ku-Shortcuts

| Isenzo | Esikwenzayo |
| --- | --- |
| **Run Python Code** | Siqalisa ikhodi oyibhala ku-Cove Python, i-Cove ivaliwe. Ama-argument angena ku-`sys.argv[1:]`. Sibuyisa umbhalo okhishwe yikhodi. |
| **Run Python Script** | Siqalisa ifayela le-`.py` elikufolda ye-Cove, njenge-`Scripts/report.py`, i-Cove ivaliwe. Ama-argument angena ku-`sys.argv[1:]`. |
| **Run Shell Command** | Siqalisa umyalo ku-Linux ye-Cove, kufolda ye-Cove, i-Cove ivaliwe. Okufakwayo kudluliselwa ku-standard input. Sisebenzisele i-Node (`node Scripts/tool.mjs`), i-Bash nezinye izilimi. |
| **Run Command in Cove** | Sivula i-Cove bese siqalisa umyalo kutheminali entsha, lapho ubona khona umphumela. |

Zonke zisebenza kuma-automation akho naku-Siri. Kwezintathu zokuqala, ungavula u-Stop if It Fails ukuze isinqamuleli sime uma iskripthi siphetha ngephutha.

## Okufakwayo nomphumela

I-`shortcuts.getInput()` ibuyisa umbhalo isinqamuleli esiwudlulisele kulokhu kuqalisa, okungukuthi i-Input yesenzo esithi **Run Shell Command**. Ibuyisa i-`None` (ku-Node, i-`null`) uma iskripthi singaqaliswanga nge-Shortcuts. Ezenzweni ze-Python, dlulisa umbhalo nge-Arguments bese ufunda i-`sys.argv`.

I-`shortcuts.setOutput` isetha inani isenzo esilibuyisayo esikhundleni sawo wonke umbhalo okhishwe yiskripthi. Umbhalo ubuya unjengoba unjalo. Izinhlu nama-object kubuya kungumbhalo we-JSON. Ibuyisa u-false uma i-Shortcuts ingasiqalisanga iskripthi.

Nasi iskripthi se-Python sesenzo esithi **Run Shell Command**, esisebenzisa umyalo othi `python3 Scripts/words.py` nombhalo ku-Input.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Isinqamuleli sithola i-`{"words": 12, "characters": 64}`. Sebenzisa u-Get Dictionary from Input ukuze ufunde amanani.

Nansi inguqulo ye-Node, enomyalo othi `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Nansi eye-Bash, esebenzisa umyalo wetheminali.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Okusebenza ngaphandle kwewindi

Izenzo ezingenhla, izinkinobho zamawijethi nezixhumanisi ezisebenzisa i-x-callback-url ziqalisa iskripthi i-Cove ivaliwe. Uma kunjalo, kusebenza lokhu.

- Izindlela ezingadingi iwindi ziyasebenza, kuhlanganise izaziso, ikhalenda, izikhumbuzi, oxhumana nabo, amafayela, i-Keychain, i-iCloud, i-`web.evaluate`, imodeli ekudivayisi namawijethi.
- Izindlela ezibonisa okuthile noma ezidinga i-Cove esikrinini zibuyisa i-`needs-foreground`. Kulezo kukhona i-`ui.*`, izikhethi, ikhamera, iwindi lokwabelana, ukufunda ibhodi lokunamathisela, ukuthola indawo okuyo, impendulo yokudlidliza ne-`shortcuts.run`.
- Izimvume zicelwa kuphela uma i-Cove ivuliwe. Qalisa iskripthi kanye ku-Cove, uphendule imibuzo, bese usihlelela ukuthi siziqalise.
- Ama-app asebenza ngemuva athola imemori encane. Isistimu ingamisa izikripthi ezidla imemori eningi (ama-array amakhulu e-NumPy noma amathebula amakhulu e-Pandas). Sebenzisa u-**Run Command in Cove** kuzo.

Ungahlola kuqala nge-`cove.app.capabilities.get()["methods"]["ui.alert"]`. Ibuyisa i-`{"available": false, "reason": "needs-foreground"}` uma lingekho iwindi.

## Qalisa isinqamuleli eskriptini

I-`shortcuts.run` ivula i-Shortcuts, iqalise isinqamuleli sakho ngegama laso eliqondile, ibuyele ku-Cove bese ibuyisa umphumela wesinqamuleli njengombhalo. I-Cove kumelwe ibe ivuliwe esikrinini.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Ibuyisa i-`None` (`null`) uma isinqamuleli singabuyisanga mphumela noma usimisile. Uma i-Shortcuts ingabuyi, yehluleka nge-`timeout` ngemva kwamasekhondi anikezwe ku-`timeout` (angu-300 ngokuzenzakalela). I-`shortcuts.open(name="Log Water")` ibonisa isinqamuleli kuphela.

## Qalisa iskripthi ngesixhumanisi

Noma iyiphi i-app, ikhasi lewebhu noma isinqamuleli (Open URLs) singaqalisa iskripthi esikufolda ye-Cove.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- I-`script` ingumzila oqala kufolda ye-Cove noma umzila ogcwele. Izikripthi ze-Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby ne-shell ziyasebenza.
- I-`arg` ngayinye iba yi-argument eyodwa (`sys.argv[1:]`, `process.argv.slice(2)`).
- I-`input=` yengeza umbhalo iskripthi esiwuthola ku-`cove.context["input"]`.
- I-Cove ivula bese iqalisa iskripthi kutheminali entsha. Okokuqala i-Cove ikunikeza izinketho ezithi Run, Always Allow no-Cancel. Noma yiliphi ikhasi lewebhu lingavula isixhumanisi esinjalo, ngakho vumela kuphela izikripthi ozithembayo.

Ukuze uqalise iskripthi ngaphandle kokuvula itheminali bese uthola umphumela waso, sebenzisa ifomethi ye-x-callback-url.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Uma iskripthi siphetha ngesimo esingu-0, i-Cove ivula i-`x-success` ne-`result=<what it printed>`. Uma siphetha ngesinye isimo, ivula i-`x-error` ne-`errorMessage` kanye ne-`errorCode`.

## Okwenze iskripthi saqala

I-`cove.context` (Python) ne-`context` (Node) zitshela iskripthi ukuthi siqaliswe kanjani. Ziba ngu-`{}` uma usiqalise wena noma siqaliswe ngesenzo se-Shortcuts (lapho sebenzisa i-`shortcuts.getInput()`).

| `source` | Okuqalisile | Okunye okuku-context |
| --- | --- | --- |
| `link` | Isixhumanisi se-`cove://run` | `url`, `input` |
| `x-callback-url` | Isixhumanisi se-`cove://x-callback-url/run` | `url`, `input` |
| `notification` | Ukuthepha isaziso esithunyelwe nge-`run` | `notification` equkethe `{id, action}` (`open` noma i-ID yenkinobho) |
| `widget` | Inkinobho yewijethi noma iskripthi sokuyivuselela | `widget` (i-ID yayo), `action` (`button` noma `refresh`) |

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

I-context igcinwa njenge-JSON ku-variable yendawo yokusebenza ethi `COVE_CONTEXT`, ngakho izikripthi ze-shell nezezinye izilimi nazo zingayifunda.

## Okungase kungahambi kahle

- Uma isenzo singabuyisi lutho, iskripthi asikhiphanga mbhalo futhi asibizanga i-`setOutput`. Hlola u-Recent Runs ku-Cove (ukhona nanjengewijethi).
- `needs-foreground` isho ukuthi iskripthi sisebenzise indlela edinga i-Cove esikrinini. Bheka uhlu olungenhla.
- `permission-denied` isho ukuthi imvume inqatshiwe. Yivule ku-Settings › Apps › Cove.
- Uma isixhumanisi singenzi lutho, kungenzeka umzila we-`script` awukho kufolda ye-Cove noma uthephe u-Cancel.

## Ongakwenza ngokulandelayo

- Zama izibonelo kufolda ethi `cove-sdk` ku-Examples ye-Cove. I-`shortcuts_io.sh` ibonisa okufakwayo nomphumela we-Run Shell Command. I-`run_from_link.py` ibonisa isixhumanisi se-`cove://run` nento eku-Spotlight eziqalisa iskripthi, kanye nalokho okushiwo yi-`cove.context`.
- [Usuku lwakho ngesaziso esisodwa sasekuseni](morning-agenda.md) luqalisa iskripthi ngokuzenzakalela njalo ekuseni.
- [Gcina ikhasi lewebhu njenge-Markdown](save-web-page.md) lusebenzisa isinqamuleli kumenyu yokwabelana ye-Safari.
- Funda kabanzi ngezimvume, ukusebenza ngemuva namaphutha ku-[Imiqondo eyisisekelo](../concepts.md).

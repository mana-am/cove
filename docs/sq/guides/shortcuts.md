# Ekzekuto skripte nga Shortcuts dhe lidhjet

Veprimet e Cove në Shortcuts ekzekutojnë skripte në Python, Node ose shell pa hapur Cove. Me `shortcuts.getInput` dhe `shortcuts.setOutput` merr dhe kthen tekst, me `shortcuts.run` thërret një shkurtore nga skripti, ndërsa lidhjet `cove://run` nisin një skript nga kudo.

## Veprimet e Cove në Shortcuts

| Veprimi | Çfarë bën |
| --- | --- |
| **Run Python Code** | Ekzekuton kodin që shkruan në Cove Python pa hapur Cove. Argumentet kalojnë te `sys.argv[1:]`. Kthen tekstin që afishoi kodi. |
| **Run Python Script** | Ekzekuton një skedar `.py` nga dosja e Cove, si `Scripts/report.py`, pa hapur Cove. Argumentet kalojnë te `sys.argv[1:]`. |
| **Run Shell Command** | Ekzekuton një komandë në Linux, në dosjen e Cove, pa hapur Cove. Të dhënat kalojnë në hyrjen standarde. Përdore për Node (`node Scripts/tool.mjs`), Bash dhe gjuhë të tjera. |
| **Run Command in Cove** | Hap Cove dhe ekzekuton komandën në një terminal të ri, ku mund të shohësh rezultatin. |

Të gjitha funksionojnë me automatizimet personale dhe me Siri. Për tri veprimet e para mund të aktivizosh Stop if It Fails, që shkurtorja të ndalet kur skripti përfundon me gabim.

## Hyrja dhe dalja

`shortcuts.getInput()` kthen tekstin që shkurtorja i dha këtij ekzekutimi në fushën Input të **Run Shell Command**. Kur skripti niset jashtë Shortcuts, kthen `None` (në Node, `null`). Për veprimet në Python, kaloje tekstin te Arguments dhe lexo `sys.argv`.

`shortcuts.setOutput` cakton rezultatin që kthen veprimi në vend të gjithë tekstit që afishoi skripti. Teksti kthehet siç është, ndërsa listat dhe objektet kthehen si tekst JSON. Kthen false kur ekzekutimi niset jashtë Shortcuts.

Ja një skript në Python për **Run Shell Command**, me komandën `python3 Scripts/words.py` dhe pak tekst te Input:

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Shkurtorja merr `{"words": 12, "characters": 64}`. Përdor Get Dictionary from Input për të lexuar vlerat.

I njëjti shembull në Node, me komandën `node Scripts/words.mjs`:

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Dhe në Bash, me komandën e terminalit:

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Çfarë funksionon pa dritare

Veprimet e mësipërme, butonat e miniaplikacioneve dhe lidhjet me x-callback-url e ekzekutojnë skriptin pa hapur Cove. Në atë rast:

- Funksionojnë metodat që punojnë në sfond, si njoftimet, kalendari, kujtuesit, kontaktet, skedarët, Keychain, iCloud, `web.evaluate`, modeli në pajisje dhe miniaplikacionet.
- Metodat që shfaqin diçka ose duan Cove në ekran japin gabimin `needs-foreground`. Këtu hyjnë `ui.*`, përzgjedhësit, kamera, paneli i ndarjes, leximi i kujtesës së përkohshme, vendndodhja aktuale, dridhjet dhe `shortcuts.run`.
- Lejet kërkohen vetëm kur Cove është i hapur. Ekzekutoje skriptin një herë në Cove dhe përgjigju kërkesave përpara se ta automatizosh.
- Aplikacionet në sfond kanë më pak memorie. Sistemi mund të ndalë skripte që përdorin shumë memorie, për shembull me vargje të mëdha NumPy ose tabela të mëdha Pandas. Për to përdor **Run Command in Cove**.

Mund ta kontrollosh paraprakisht. `cove.app.capabilities.get()["methods"]["ui.alert"]` jep `{"available": false, "reason": "needs-foreground"}` kur s’ka dritare.

## Ekzekuto një shkurtore nga një skript

`shortcuts.run` hap aplikacionin Shortcuts, ekzekuton një shkurtore sipas emrit të saj të saktë, rikthehet në Cove dhe kthen rezultatin e shkurtores si tekst. Cove duhet të jetë i hapur në ekran.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Kthen `None` (`null`) kur shkurtorja s’jep rezultat ose kur e ndal. Nëse Shortcuts nuk rikthehet, thirrja jep gabimin `timeout` pas `timeout` sekondash (300 si parazgjedhje). `shortcuts.open(name="Log Water")` vetëm e shfaq shkurtoren.

## Nis një skript me një lidhje

Çdo aplikacion, faqe uebi ose shkurtore (Open URLs) mund të nisë një skript në dosjen e Cove:

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` është një shteg relativ ndaj dosjes së Cove ose një shteg absolut. Funksionojnë skriptet në Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby dhe shell.
- Çdo `arg` kalon si një argument (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` shton tekstin që skripti gjen te `cove.context["input"]`.
- Cove hapet dhe e ekzekuton skriptin në një terminal të ri. Herën e parë të kërkon të zgjedhësh mes Run, Always Allow dhe Cancel. Çdo faqe uebi mund ta hapë një lidhje të tillë, ndaj jep leje vetëm për skriptet që u beson.

Për të ekzekutuar një skript pa hapur terminalin dhe për të marrë rezultatin, përdor formatin x-callback-url:

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Kur skripti përfundon me statusin 0, Cove hap `x-success` me `result=<what it printed>`. Përndryshe, hap `x-error` me `errorMessage` dhe `errorCode`.

## Nga u nis skripti

`cove.context` (Python) dhe `context` (Node) i tregojnë skriptit si u nis. Kur e ekzekuton vetë ose e nis nga një veprim në Shortcuts, vlera është `{}` (për veprimet në Shortcuts përdor `shortcuts.getInput()`).

| `source` | Çfarë e nisi | Të dhëna të tjera në kontekst |
| --- | --- | --- |
| `link` | një lidhje `cove://run` | `url`, `input` |
| `x-callback-url` | një lidhje `cove://x-callback-url/run` | `url`, `input` |
| `notification` | një prekje te një njoftim i dërguar me `run` | `notification`: `{id, action}` (`open` ose ID-ja e butonit) |
| `widget` | butoni ose skripti i rifreskimit të një miniaplikacioni | `widget` (ID-ja), `action` (`button` ose `refresh`) |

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

Konteksti ruhet si JSON te ndryshorja e mjedisit `COVE_CONTEXT`, kështu që mund ta lexojnë edhe skriptet shell dhe programet në gjuhë të tjera.

## Çfarë mund të shkojë keq

- Veprimi s’jep rezultat. Skripti s’afishoi gjë dhe s’thirri `setOutput`. Kontrollo Recent Runs në Cove (ofrohet edhe si miniaplikacion) për të parë çfarë ndodhi.
- `needs-foreground` — Skripti përdori një metodë që kërkon Cove të hapur në ekran. Shih listën më sipër.
- `permission-denied` — Një leje është refuzuar. Aktivizoje te Settings › Apps › Cove.
- Lidhja s’bën gjë. Shtegu `script` nuk ekziston në dosjen e Cove ose ke prekur Cancel.

## Hapat e radhës

- Në dosjen `cove-sdk` te shembujt e Cove gjen `shortcuts_io.sh` (hyrja dhe dalja me Run Shell Command) dhe `run_from_link.py` (nisja nga një lidhje `cove://run` ose një rezultat në Spotlight dhe vlerat e `cove.context`).
- [Dita jote në një njoftim mëngjesi](morning-agenda.md) ekzekutohet çdo mëngjes nga një automatizim.
- [Ruaj një faqe uebi si Markdown](save-web-page.md) ekzekutohet nga menyja e ndarjes në Safari përmes një shkurtoreje.
- [Konceptet](../concepts.md) shpjegojnë lejet, ekzekutimin në sfond dhe gabimet.

# Palaid skriptus ar Saīsnēm un saitēm

Cove darbības lietotnē Saīsnes palaiž Python, Node vai čaulas skriptus, neatverot Cove. `shortcuts.getInput` nodod skriptam tekstu, un `shortcuts.setOutput` atgriež rezultātu. Ar `shortcuts.run` vari izsaukt saīsni no skripta, bet ar `cove://run` saiti vari palaist skriptu no jebkuras lietotnes.

## Cove darbības lietotnē Saīsnes

| Darbība | Ko tā dara |
| --- | --- |
| **Run Python Code** | Izpilda ievadīto kodu Cove Python vidē, neatverot Cove. Argumenti nonāk `sys.argv[1:]`. Atgriež koda izvadi. |
| **Run Python Script** | Palaiž `.py` failu no Cove mapes, piemēram, `Scripts/report.py`, neatverot Cove. Argumenti nonāk `sys.argv[1:]`. |
| **Run Shell Command** | Izpilda komandu Cove Linux vidē, Cove mapē, neatverot Cove. Ievadi nodod standarta ievadei. Piemērota Node (`node Scripts/tool.mjs`), Bash un citām valodām. |
| **Run Command in Cove** | Atver Cove un izpilda komandu jaunā terminālī, kur redzama tās izvade. |

Visas darbības var izmantot personīgajā automatizācijā un ar Siri. Pirmajām trim vari ieslēgt opciju Apturēt kļūdas gadījumā, lai saīsne apstātos, ja skripts beidzas ar kļūdu.

## Ievade un izvade

`shortcuts.getInput()` atgriež tekstu, ko saīsne padod konkrētajā palaišanas reizē, proti, darbības **Run Shell Command** ievadi. Ja skripts nav palaists no lietotnes Saīsnes, metode atgriež `None` (Node vidē `null`). Python darbībās padod tekstu kā argumentus un nolasi tos no `sys.argv`.

`shortcuts.setOutput` nosaka darbības atgriezto vērtību. Pēc noklusējuma darbība atgriež visu skripta izvadi. Tekstu atgriež tādu, kāds tas ir, bet sarakstus un objektus atgriež kā JSON tekstu. Ja skripts nav palaists no lietotnes Saīsnes, metode atgriež false.

Python piemēram darbībā **Run Shell Command** norādi komandu `python3 Scripts/words.py` un ievades laukā ieraksti tekstu.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Saīsne saņem `{"words": 12, "characters": 64}`. Lai nolasītu vērtības, izmanto darbību Iegūt vārdnīcu no ievades.

Tas pats Node vidē ar komandu `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bash vidē to vari izdarīt ar termināļa komandu.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Kas darbojas bez loga

Iepriekš minētās darbības, logrīku pogas un x-callback-url saites palaiž skriptu, kamēr Cove ir aizvērta.

- Darbojas metodes, kam nav vajadzīgs logs, piemēram, paziņojumi, kalendārs, atgādinājumi, kontaktpersonas, faili, atslēgu saišķis, iCloud, `web.evaluate`, ierīcē iebūvētais modelis un logrīki.
- Metodes, kas kaut ko rāda vai kam Cove jābūt ekrānā, atgriež kļūdu `needs-foreground`. Pie tām pieder `ui.*`, atlases logi, kamera, kopīgošanas lapa, starpliktuves lasīšana, pašreizējās atrašanās vietas noteikšana, haptiskā atgriezeniskā saite un `shortcuts.run`.
- Atļaujas tiek prasītas tikai tad, kad Cove ir atvērta. Vienreiz palaid skriptu lietotnē Cove, atbildi uz jautājumiem un tad automatizē palaišanu.
- Lietotnēm fonā pieejams mazāk atmiņas. Sistēma var apturēt skriptus, kas izmanto lielus NumPy masīvus vai apjomīgas Pandas tabulas. Šādiem skriptiem izmanto **Run Command in Cove**.

Pirms palaišanas vari pārbaudīt pieejamību. Ja nav loga, `cove.app.capabilities.get()["methods"]["ui.alert"]` atgriež `{"available": false, "reason": "needs-foreground"}`.

## Palaid saīsni no skripta

`shortcuts.run` atver lietotni Saīsnes, palaiž kādu no tavām saīsnēm pēc precīza nosaukuma, atgriežas Cove un atgriež saīsnes izvadi kā tekstu. Cove jābūt atvērtai ekrānā.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Metode atgriež `None` (`null`), ja saīsne neko neizvada vai tu to apturi. Ja lietotne Saīsnes nenodod vadību atpakaļ Cove, pēc `timeout` sekundēm (pēc noklusējuma 300) rodas kļūda `timeout`. `shortcuts.open(name="Log Water")` tikai parāda saīsni.

## Palaid skriptu ar saiti

No jebkuras lietotnes, tīmekļa lapas vai saīsnes ar darbību Atvērt URL vari palaist skriptu Cove mapē.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` ir absolūts ceļš vai ceļš attiecībā pret Cove mapi. Darbojas Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby un čaulas skripti.
- Katra `arg` vērtība kļūst par vienu argumentu (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` pievieno tekstu, ko skripts atrod laukā `cove.context["input"]`.
- Cove atveras un palaiž skriptu jaunā terminālī. Pirmajā reizē Cove piedāvā izvēlēties Palaist, Vienmēr atļaut vai Atcelt. Šādu saiti var atvērt jebkura tīmekļa lapa, tāpēc šādi ļauj palaist tikai skriptus, kuriem uzticies.

Lai palaistu skriptu bez termināļa un saņemtu tā izvadi, izmanto x-callback-url formu.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Ja skripts beidzas ar statusu 0, Cove atver `x-success` ar `result=<what it printed>`. Citādi tā atver `x-error` ar `errorMessage` un `errorCode`.

## Kas palaida skriptu

`cove.context` (Python) un `context` (Node) norāda skriptam, kā tas palaists. Ja skriptu palaid pats vai to palaiž Saīsnes darbība, konteksts ir `{}`. Saīsnes darbībā izmanto `shortcuts.getInput()`.

| `source` | Kas palaida | Kas vēl ir kontekstā |
| --- | --- | --- |
| `link` | `cove://run` saite | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run` saite | `url`, `input` |
| `notification` | pieskāriens paziņojumam, kas nosūtīts ar `run` | `notification` satur `{id, action}` (`open` vai pogas identifikatoru) |
| `widget` | logrīka poga vai atsvaidzināšanas skripts | `widget` (logrīka identifikators), `action` (`button` vai `refresh`) |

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

Konteksts ir pieejams JSON formātā vides mainīgajā `COVE_CONTEXT`, tāpēc to var lasīt arī čaulas skripti un citās valodās rakstītas programmas.

## Iespējamās problēmas

- Ja darbība neko neatgriež, skripts neko nav izvadījis un nav izsaucis `setOutput`. Lai redzētu, kas notika, skati Cove neseno palaišanas reižu sarakstu (pieejams arī kā logrīks).
- `needs-foreground` nozīmē, ka skripts izmantoja metodi, kurai Cove jābūt ekrānā. Skati sarakstu iepriekš.
- `permission-denied` nozīmē, ka atļauja ir liegta. Ieslēdz to sadaļā Iestatījumi › Lietotnes › Cove.
- Ja saite neko nedara, iespējams, Cove mapē nav faila norādītajā `script` ceļā vai arī pieskāries Atcelt.

## Nākamie soļi

- Cove piemēru mapē `cove-sdk` atradīsi palaišanai gatavus skriptus. `shortcuts_io.sh` rāda ievadi un izvadi ar Run Shell Command, savukārt `run_from_link.py` rāda, kā skriptu palaiž `cove://run` saite un Spotlight vienums un ko norāda `cove.context`.
- [Tava diena vienā rīta paziņojumā](morning-agenda.md) darbojas katru rītu ar automatizāciju.
- [Saglabā tīmekļa lapu Markdown formātā](save-web-page.md) darbojas ar saīsni no Safari kopīgošanas izvēlnes.
- Plašāk par atļaujām, darbību fonā un kļūdām. [Pamatjēdzieni](../concepts.md).

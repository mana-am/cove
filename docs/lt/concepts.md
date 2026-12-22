# Sąvokos

Šiame puslapyje paaiškinama, kaip veikia Cove SDK: kaip keliauja iškvietimas, kas gali nepavykti, kokių leidimų reikia, kas veikia fone ir kur saugomi failai. Perskaitykite jį vieną kartą – vadovai ir žinynas remiasi šiomis žiniomis.

## Kaip veikia iškvietimas

Kiekvienas metodas turi vieną pilną pavadinimą, pavyzdžiui, `pim.calendar.getEvents`. Cove saugo vieną šių metodų lentelę. Python, Node ir terminalas pasiekia tą pačią lentelę, todėl tas pats metodas visur veikia vienodai.

- **Python** (Cove Python: `python3` Cove terminale, mygtukas Run, užrašinės, „Komandos“ veiksmai): `import cove`. Iškvietimas laukia, kol bus baigtas, ir grąžina rezultatą. Pavadinimuose naudojami pabraukimai (`cove.pim.calendar.get_events`), o kiekvienas parametras nurodomas pagal vardą (`start_date="2026-12-15"`). Kol iškvietimas laukia, kitos Python gijos toliau veikia.
- **Node** (Cove Node: `node` Cove terminale ir mygtukas Run): `import { pim } from 'cove'` arba `const { pim } = require('cove')`. Iškvietimas grąžina Promise. Pavadinimai rašomi camelCase stiliumi, o parametrai perduodami kaip vienas objektas (`{ startDate: '2026-12-15' }`).
- **Terminalas**: `cove call <method> '<json>'` išveda rezultatą JSON formatu, paruoštą `jq`; kai rezultatas yra null (atšaukimas, nieko nerasta), nieko neišvedama, todėl `[ -z "$answer" ]` leidžia tai patikrinti. Tai veikia iš bet kurios kalbos ir bet kurios Linux programos. Grąžinamas kodas 0, kai iškvietimas pavyko, 1 – kai nepavyko, 2 – kai neteisingas metodo pavadinimas arba parametrai, ir 130 po Ctrl+C. Dvi trumpos komandos: `cove notify "Title" "Text"` ir `cove methods`.

Parametrai ir rezultatai yra JSON – paprastas būdas užrašyti duomenis tekstu: tekstas, skaičiai, true ir false, sąrašai bei objektai. Datos yra ISO 8601 formato tekstas, pavyzdžiui, `2026-12-15` arba `2026-12-15T09:30` (vietinis laikas be laiko juostos).

Dažniausiai naudojami metodai Python ir Node turi trumpus pavadinimus: `cove.notify`, `cove.speak`, `cove.copy` ir `cove.paste`.

Modulis `cove` pateikiamas kartu su Cove ir visada atitinka programėlę. Nenaudokite `pip install` ar `npm install` paketui `cove` įdiegti; vis tiek pirmiausia randamas pačios Cove modulis. Jei jūsų Cove yra naujesnė už reikiamą metodą modulyje, iškvieskite jį pagal pavadinimą: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` Python kalboje, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` Node kalboje.

Modulis veikia tik Cove viduje iPhone ir iPad įrenginiuose (`python3`, `python3-linux` ir Cove `node`). Kompiuteryje arba Linux `node-linux` jis iškelia klaidą `needs-app`. Kitos Linux programos gali naudoti `cove call`.

<a id="errors"></a>

## Klaidos

Nepavykęs iškvietimas Python kalboje iškelia `cove.CoveError`, o Node kalboje – `CoveError`. Terminale `cove call` išveda `cove: <code>: <message>`. Klaida turi `code`, pranešimą ir `retryable`, kuris nurodo, ar bandymas vėliau gali pavykti.

| Kodas | Kas nutiko | Galima kartoti |
| --- | --- | --- |
| `permission-denied` | Naudotojas neleido (sistemos leidimas arba prieiga iš terminalo). | ne |
| `needs-foreground` | Reikia, kad Cove būtų atidaryta ekrane, o ji nėra (valdiklio mygtukas, „Komandos“ paleidimas fone). | taip |
| `capability-unavailable` | Šis įrenginys ar sistema to negali: nėra kameros, senesnė iOS, išjungtas Apple Intelligence, nėra tinklo. | ne |
| `invalid-input` | Trūksta parametro, neteisingas jo tipas arba nepriimtina reikšmė. | ne |
| `busy` | Kažkas kitas šiuo metu tuo naudojasi. | taip |
| `timeout` | Užtruko ilgiau, nei leidžia metodas. Cove jį sustabdė. | taip |
| `cancelled` | Programa jį sustabdė: Ctrl+C arba programa baigė darbą anksčiau. | ne |
| `unknown-method` | Tokio metodo šioje Cove nėra. Atnaujinkite Cove arba patikrinkite pavadinimą. | ne |
| `native-error` | iOS pranešė apie klaidą. Pranešime nurodyta, kas nutiko. | ne |
| `needs-app` | Modulis veikia ne Cove viduje. | ne |

Ką daryti kiekvienu atveju paprastais žodžiais: [Kai kas nors nepavyksta](troubleshooting.md).

Kai naudotojas atšaukia veiksmą, tai nėra klaida. Kai kas nors dialogo lange paspaudžia Cancel, uždaro parinkiklį ar bendrinimo langą, iškvietimas Python kalboje grąžina `None`, o Node – `null`. Visada tai patikrinkite.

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

## Atšaukimas su Ctrl+C

Terminale paspauskite Ctrl+C, kol iškvietimas laukia, ir iškvietimas taip pat bus atšauktas: atidarytas dialogo langas užsidarys, kalbėjimas sustos, tinklalapio įkėlimas nutrūks. Python kalboje gausite įprastą `KeyboardInterrupt`. `cove call` baigs darbą su kodu 130. Kai Node programa baigia darbą, jos nebaigti iškvietimai atšaukiami.

Kiekvienas metodas taip pat turi laiko limitą. Jam pasibaigus, Cove atšaukia iškvietimą ir jis nepavyksta su klaida `timeout`. Dialogo langai ir parinkikliai laukia iki dešimties minučių; dauguma kitų iškvietimų – 30 sekundžių. Žinyne nurodytas kiekvieno metodo limitas.

## Leidimai

Metodams, kurie skaito asmeninius duomenis arba naudoja aparatinę įrangą, pirmą kartą reikia sistemos leidimo: kalendoriams, priminimams, kontaktams, vietai, nuotraukoms, kamerai, mikrofonui, kalbos atpažinimui, pranešimams, judesiui ir fiziniam aktyvumui, Bluetooth, sveikatai ir žadintuvams. Žinyne nurodyta, kokio leidimo reikia kiekvienam metodui.

- Pirmasis iškvietimas parodo sistemos užklausą. Pirmąjį iškvietimą atlikite, kai Cove atidaryta ekrane, pavyzdžiui, vieną kartą paleisdami scenarijų iš redaktoriaus.
- Jei naudotojas atsisako, iškvietimai nepavyksta su klaida `permission-denied`. Naudotojas tai gali pakeisti Nustatymai › Programos › Cove.
- Kai kuriose srityse yra metodas, kuris tik prašo leidimo, pavyzdžiui, `pim.calendar.requestAccess`. Jums jo nereikia: bet kuris iškvietimas paprašo leidimo, kai to reikia.

Scenarijai Cove yra jūsų, todėl Cove neklausia iš naujo kiekvienam scenarijui. iOS nusprendžia vieną kartą visai Cove programėlei.

### Vienkartinis terminalo patvirtinimas

Cove terminale gali veikti bet kuri Linux programa, įskaitant jūsų įdiegtus paketus. Todėl pirmą kartą, kai terminalo programa (`cove call` arba ją paleidžianti programa) skaito tam tikros rūšies asmeninius duomenis, pavyzdžiui, jūsų kalendorių ar vietą, Cove paklausia: „Allow terminal programs to use calendar?“. Jūsų atsakymas išsaugomas tai duomenų rūšiai.

- Programoms Cove Python ir Cove Node (`python3`, `node`, mygtukas Run) to nereikia; reikia tik kitoms terminalo programoms.
- Peržiūrėkite savo atsakymus su `cove call app.terminalAccess.list`. Pamirškite juos su `cove call app.terminalAccess.reset`, kad būtumėte paklausti iš naujo.
- Jei atsakėte ne, iškvietimas nepavyksta su `permission-denied`. Klausimui reikia, kad Cove būtų ekrane; be jos iškvietimas nepavyksta su `needs-foreground`.

<a id="foreground-and-background"></a>

## Pirmas planas ir fonas

Kai kurie metodai ką nors rodo ekrane: dialogo langus, sąrašus, parinkiklius, bendrinimo langą, kamerą, failų peržiūras. Kitiems Cove ekrane reikia dėl kitų priežasčių, pavyzdžiui, dabartinei vietai nustatyti. Jie veikia tik tada, kai Cove yra atidaryta ekrane.

Scenarijai taip pat gali veikti be lango: iš „Komandos“ veiksmo, kuris neatidaro Cove, iš pradžios ekrano valdiklio mygtuko, iš valdiklio atnaujinimo scenarijaus. Ten šie metodai nepavyksta su klaida `needs-foreground`. Visa kita veikia: pranešimai, kalendorius (kai leista), įrašymas į iškarpinę, „Raktinė“, failai, tinklalapiai fone, valdikliai.

Patikrinkite prieš iškviesdami. `app.capabilities.get` kiekvienam metodui grąžina, ar jį galima naudoti čia ir dabar, ir kodėl ne:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Priežastis yra `device` (šis įrenginys to neturi), `os` (reikia naujesnės iOS), `needs-foreground` (Cove nėra ekrane) arba `entry` (šis paleidimo būdas negali to naudoti). Terminale `cove methods` parodo tą patį sąrašą.

<a id="files-and-paths"></a>

## Failai ir keliai

Failai, kuriuos SDK sukuria jums, patenka į `~/Cove SDK/<kind>`: Cove SDK aplanką terminalo namų aplanke (`~`), kurį Linux visada turi, kad ir koks aplankas būtų atidarytas redaktoriuje. Jis yra programėlės viduje, todėl „Failai“ programėlė jo nerodo: norėdami išsaugoti failą, perkelkite jį į Cove aplanką ar projektą arba leiskite naudotojui jį išsaugoti su `data.fileExport.save`. Pavyzdžiui:

- `Photos`: jūsų pasirinktos nuotraukos arba naujausios iš jūsų bibliotekos.
- `Camera`: jūsų padarytos nuotraukos ir vaizdo įrašai.
- `Scans`: nuskaityti dokumentų puslapiai.
- `Imports`: failai, kuriuos pasirinkote sistemos failų parinkiklyje.
- `Clipboard`: paveikslėliai iš iškarpinės.
- `Recordings`: jūsų įrašytas garsas.

Tinklalapių ekrano kopijos (`web.screenshot`) ten taip pat gauna aplanką. Metodai grąžina pilną kiekvieno failo kelią. Tas pats kelias veikia Cove Python, Cove Node ir terminale, kad ir kokį aplanką būtumėte atidarę. Perkelkite arba ištrinkite šiuos failus, kai jų nebereikės.

Kai metodui perduodate failo kelią:

- Saugiausia naudoti pilnus kelius: `os.path.abspath("notes.txt")` Python kalboje, `path.resolve('notes.txt')` Node kalboje.
- Parametrai, kurių tipas žinyne yra `path`, santykinį kelią supranta kaip santykinį programos dabartinio aplanko atžvilgiu (terminalo dabartinio aplanko atžvilgiu komandai `cove call`).
- Kiti failų parametrai santykinį kelią skaito kaip santykinį Cove aplanko (Documents) atžvilgiu, pavyzdžiui, `Scripts/water.py`. Scenarijai, nurodyti valdiklio mygtuke, pranešime arba `cove://run` nuorodoje, veikia taip pat.
- Iš terminalo failas turi būti aplanke, kurį atidarė Cove (pavyzdžiui, pačios Cove aplanke arba jūsų atidarytame projekte), ne tik Linux viduje (pavyzdžiui, `/tmp`). Namų aplankas `~` taip pat veikia – būtent ten yra aukščiau išvardyti failai.

## Iš kur kilo paleidimas

Jūsų scenarijai gali pasileisti ne iš redaktoriaus: iš nuorodos, pradžios ekrano valdiklio mygtuko, bakstelėto pranešimo arba „Komandos“. Scenarijus sužino, kaip buvo paleistas, per `cove.context` (Python) arba `context` (Node). Tai skaitoma iš aplinkos kintamojo `COVE_CONTEXT`, todėl kitos kalbos taip pat gali tai perskaityti. Kai scenarijų paleidžiate rankiniu būdu, jis yra tuščias.

| `source` | Kas paleido | Kiti laukai |
| --- | --- | --- |
| `link` | `cove://run?script=...` nuoroda | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run?script=...` nuoroda iš kitos programėlės | `url`, `input` |
| `notification` | pranešimo, išsiųsto su `run`, bakstelėjimas | `notification`: `{ id, action }` |
| `widget` | valdiklio mygtukas arba jo atnaujinimo scenarijus | `widget`, `action` (`button` arba `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Nuorodos:

- `cove://run?script=Scripts/report.py&arg=today` paleidžia scenarijų naujame terminale, todėl matote jo išvestį. Pakartokite `arg` norėdami perduoti daugiau argumentų; jie pasiekia scenarijų kaip `sys.argv[1:]` arba `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` paleidžia jį be lango ir atidaro `x-success` su `result=<output>` (`x-error` su `errorMessage=`, kai nepavyksta). Programėlės, palaikančios x-callback-url, gali tuo naudotis.
- Pirmą kartą, kai nuorodoje nurodomas scenarijus, Cove paklausia, ar jį paleisti. „Always Allow“ įsimena tą scenarijų.

Iš „Komandos“ Cove veiksmai Run Shell Command, Run Python Code ir Run Python Script paleidžia jūsų scenarijų neatidarant Cove. Scenarijus nuskaito komandos įvestį su `shortcuts.getInput` ir nustato veiksmo rezultatą su `shortcuts.setOutput`. Žr. [„Komandos“ vadovą](guides/shortcuts.md).

## Patikrinimas, kas veikia

- `cove methods` terminale išvardija kiekvieną metodą ir ar jį galima naudoti dabar.
- `app.capabilities.get` scenarijuje grąžina tą patį, kartu su SDK versija ir sistemos versija.
- Kiekvieno metodo žinyno įraše nurodyta, kur jis veikia, kokio leidimo jam reikia, jo laiko limitas ir Cove versija, kurioje jis pridėtas.

Dirbantiems su pačia Cove: SDK turi savitikros testą Cove išeities kodo `sdk/tests` aplanke. Jis paleidžia kiekvieną įmanomą metodą Python, Node ir terminale, simuliatoriuje, ir išvardija patikrinimus, kuriuos gali atlikti tik žmogus.

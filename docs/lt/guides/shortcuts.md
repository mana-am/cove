# Paleiskite scenarijus per „Komandas“ ir nuorodas

Cove veiksmai programoje „Komandos“ paleidžia Python, Node arba apvalkalo scenarijus neatidarydami Cove. `shortcuts.getInput` ir `shortcuts.setOutput` perduoda įvesties ir išvesties tekstą, `shortcuts.run` paleidžia komandą iš scenarijaus, o `cove://run` nuorodos leidžia paleisti scenarijų iš bet kur.

## Cove veiksmai programoje „Komandos“

| Veiksmas | Ką jis daro |
| --- | --- |
| **Vykdyti Python kodą** | Vykdo įvestą kodą Cove Python aplinkoje neatidarydamas Cove. Argumentai pasiekiami per `sys.argv[1:]`. Grąžina kodo išvestį. |
| **Vykdyti Python scenarijų** | Neatidarydamas Cove paleidžia `.py` failą iš Cove aplanko, pavyzdžiui, `Scripts/report.py`. Argumentai pasiekiami per `sys.argv[1:]`. |
| **Vykdyti apvalkalo komandą** | Vykdo komandą Cove Linux aplinkoje, Cove aplanke, neatidarydamas programos. Įvestis perduodama kaip standartinė įvestis. Tinka Node (`node Scripts/tool.mjs`), Bash ir kitoms kalboms. |
| **Vykdyti komandą Cove programoje** | Atidaro Cove ir vykdo komandą naujame terminale, kuriame matysite jos išvestį. |

Visi veiksmai veikia asmeninėse automatizacijose ir su Siri. Pirmiesiems trims galite įjungti parinktį „Sustabdyti įvykus klaidai“, kad komanda sustotų, jei scenarijus baigiasi su klaida.

## Įvestis ir išvestis

`shortcuts.getInput()` grąžina tekstą, kurį vykdoma komanda perdavė scenarijui veiksmo **Vykdyti apvalkalo komandą** lauke „Įvestis“. Jei scenarijus paleistas kitu būdu, grąžinama `None` (Node aplinkoje – `null`). Python veiksmuose perduokite tekstą lauke „Argumentai“ ir nuskaitykite `sys.argv`.

`shortcuts.setOutput` leidžia nustatyti veiksmo grąžinamą reikšmę ir ja pakeisti visą scenarijaus išvestį. Tekstas grąžinamas toks, koks yra, o sąrašai ir objektai – JSON tekstu. Jei scenarijų paleido kita programa, grąžinama „false“.

Šį Python scenarijų paleiskite veiksmu **Vykdyti apvalkalo komandą**, nurodę `python3 Scripts/words.py` ir į lauką „Įvestis“ įrašę teksto.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Komanda gauna `{"words": 12, "characters": 64}`. Reikšmėms nuskaityti naudokite veiksmą „Gauti žodyną iš įvesties“.

Tą patį su Node atliksite naudodami komandą `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Tą patį su Bash atliksite terminale.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Kas veikia be lango

Anksčiau aprašyti foniniai veiksmai, valdiklių mygtukai ir x-callback-url nuorodos paleidžia scenarijų neatidarydami Cove.

- Fone veikia pranešimai, kalendorius, priminimai, kontaktai, failai, raktinė, iCloud, `web.evaluate`, įrenginyje veikiantis modelis ir valdikliai.
- Metodai, kurie ką nors rodo arba kuriems reikia ekrane atidarytos Cove, grąžina `needs-foreground`. Tai `ui.*`, rinkikliai, kamera, bendrinimo lapas, iškarpinės skaitymas, dabartinė buvimo vieta, juntamasis grįžtamasis ryšys ir `shortcuts.run`.
- Leidimų prašoma tik tada, kai Cove atidaryta. Vieną kartą paleiskite scenarijų Cove programoje, atsakykite į klausimus ir tada automatizuokite.
- Fone veikiančioms programoms skiriama mažiau atminties. Sistema gali sustabdyti daug atminties naudojančius scenarijus (su dideliais NumPy masyvais ar Pandas lentelėmis). Jiems naudokite **Vykdyti komandą Cove programoje**.

Galite patikrinti iš anksto. Kai lango nėra, `cove.app.capabilities.get()["methods"]["ui.alert"]` grąžina `{"available": false, "reason": "needs-foreground"}`.

## Paleiskite komandą iš scenarijaus

`shortcuts.run` atidaro programą „Komandos“, paleidžia jūsų komandą pagal tikslų jos pavadinimą, grįžta į Cove ir grąžina komandos išvestį tekstu. Cove turi būti atidaryta ekrane.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Jei komanda nieko negrąžino arba ją sustabdėte, gausite `None` (`null`). Jei programa „Komandos“ negrąžina į Cove per `timeout` sekundžių (numatytoji reikšmė – 300), pateikiama klaida `timeout`. `shortcuts.open(name="Log Water")` tik parodo komandą.

## Paleiskite scenarijų naudodami nuorodą

Scenarijų iš Cove aplanko galima paleisti iš bet kurios programos, svetainės ar komandos (veiksmu „Atidaryti URL“).

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` yra absoliutusis arba santykinis kelias Cove aplanko atžvilgiu. Tinka Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby ir apvalkalo scenarijai.
- Kiekvienas `arg` tampa vienu argumentu (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` prideda tekstą, kurį scenarijus randa `cove.context["input"]`.
- Cove atsidaro ir paleidžia scenarijų naujame terminale. Pirmą kartą Cove pasiūlo „Vykdyti“, „Visada leisti“ arba „Atšaukti“. Tokią nuorodą gali atidaryti bet kuris tinklalapis, todėl taip leiskite paleisti tik tuos scenarijus, kuriais pasitikite.

Jei norite paleisti scenarijų be terminalo lango ir gauti jo išvestį, naudokite x-callback-url formą.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Jei scenarijus baigiasi kodu 0, Cove atidaro `x-success` su `result=<what it printed>`. Kitu atveju atidaro `x-error` su `errorMessage` ir `errorCode`.

## Kas paleido scenarijų

`cove.context` (Python) ir `context` (Node) nurodo, kaip scenarijus buvo paleistas. Paleidus rankiniu būdu arba programos „Komandos“ veiksmu, reikšmė yra `{}`. Įvestį iš programos „Komandos“ gaukite per `shortcuts.getInput()`.

| `source` | Kas paleido | Papildomi konteksto laukai |
| --- | --- | --- |
| `link` | Nuoroda `cove://run` | `url`, `input` |
| `x-callback-url` | Nuoroda `cove://x-callback-url/run` | `url`, `input` |
| `notification` | Bakstelėtas pranešimas, išsiųstas su `run` | `notification` su `{id, action}` (`open` arba mygtuko identifikatorius) |
| `widget` | Valdiklio mygtukas arba atnaujinimo scenarijus | `widget` (valdiklio identifikatorius), `action` (`button` arba `refresh`) |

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

Kontekstas laikomas JSON formatu aplinkos kintamajame `COVE_CONTEXT`, todėl jį gali perskaityti apvalkalo ir kitomis kalbomis parašyti scenarijai.

## Kas gali nepavykti

- Veiksmas nieko negrąžina. Scenarijus nieko neišvedė ir neiškvietė `setOutput`. Kas įvyko, patikrinkite Cove skiltyje „Naujausi vykdymai“, kuri pasiekiama ir kaip valdiklis.
- `needs-foreground`. Scenarijus panaudojo metodą, kuriam reikia ekrane atidarytos Cove. Žr. sąrašą aukščiau.
- `permission-denied`. Leidimas nesuteiktas. Suteikite jį pasirinkę „Nustatymai“ › „Programos“ › „Cove“.
- Nuoroda nieko nedaro. `script` kelias Cove aplanke neegzistuoja arba bakstelėjote „Atšaukti“.

## Kiti žingsniai

- Cove pavyzdžių aplanke `cove-sdk` rasite paruoštus scenarijus `shortcuts_io.sh` (įvestis ir išvestis vykdant apvalkalo komandą) ir `run_from_link.py` (paleidimas per `cove://run` nuorodą ir Spotlight elementą bei `cove.context` reikšmė).
- Scenarijus iš vadovo [Jūsų dienotvarkė viename rytiniame pranešime](morning-agenda.md) kas rytą paleidžiamas automatiškai.
- Scenarijus iš vadovo [Išsaugokite tinklalapį kaip Markdown](save-web-page.md) paleidžiamas per komandą iš Safari bendrinimo meniu.
- Apie leidimus, vykdymą fone ir klaidas skaitykite puslapyje [Pagrindinės sąvokos](../concepts.md).

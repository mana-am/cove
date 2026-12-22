# Pokrenite skripte iz aplikacije Prečaci i iz linkova

Radnje aplikacije Cove u Prečacima pokreću skripte za Python, Node ili komandnu ljusku bez otvaranja aplikacije Cove. `shortcuts.getInput` i `shortcuts.setOutput` služe za primanje i vraćanje teksta, `shortcuts.run` pokreće prečicu iz skripte, a linkovi `cove://run` pokreću skriptu s bilo kojeg mjesta.

## Radnje aplikacije Cove u Prečacima

| Radnja | Šta radi |
| --- | --- |
| **Pokreni Python kod** | Izvršava uneseni kod u okruženju Cove Python bez otvaranja aplikacije Cove. Argumenti se prosljeđuju kao `sys.argv[1:]`. Vraća ono što kod ispiše. |
| **Pokreni Python skriptu** | Pokreće datoteku `.py` iz mape aplikacije Cove, npr. `Scripts/report.py`, bez otvaranja aplikacije Cove. Argumenti se prosljeđuju kao `sys.argv[1:]`. |
| **Pokreni naredbu ljuske** | Izvršava naredbu u Linux okruženju aplikacije Cove, iz njene mape i bez otvaranja aplikacije. Ulaz se prosljeđuje na standardni ulaz. Koristite za Node (`node Scripts/tool.mjs`), Bash i druge jezike. |
| **Pokreni naredbu u aplikaciji Cove** | Otvara Cove i izvršava naredbu u novom terminalu, gdje vidite njen izlaz. |

Sve radnje rade u ličnim automatizacijama i sa Siri. Za prve tri možete uključiti opciju Zaustavi ako ne uspije kako bi se prečica zaustavila kad skripta završi s greškom.

## Ulaz i izlaz

`shortcuts.getInput()` vraća tekst koji je prečica proslijedila kao ulaz radnji **Pokreni naredbu ljuske**. Ako skripta nije pokrenuta iz aplikacije Prečaci, vraća `None` (u okruženju Node `null`). Za radnje koje koriste Python proslijedite tekst u polju Argumenti i pročitajte `sys.argv`.

`shortcuts.setOutput` određuje šta radnja vraća umjesto cijelog ispisa skripte. Tekst se vraća u izvornom obliku, a liste i objekti kao JSON tekst. Ako skripta nije pokrenuta iz aplikacije Prečaci, metoda vraća false.

Evo skripte za Python koja se pokreće radnjom **Pokreni naredbu ljuske** s naredbom `python3 Scripts/words.py` i tekstom u polju Ulaz.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Prečica dobije `{"words": 12, "characters": 64}`. Za čitanje vrijednosti koristite radnju Dohvati rječnik iz ulaza.

Isto u okruženju Node, uz naredbu `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

I u ljusci Bash, pomoću naredbe u terminalu.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Šta radi bez prozora

Gore navedene radnje, dugmad widgeta i linkovi s x-callback-url pokreću skriptu dok je Cove zatvoren. Tada vrijedi sljedeće.

- Rade metode kojima ne treba prikaz na ekranu, poput obavijesti, kalendara, podsjetnika, kontakata, datoteka, Privjeska ključeva, iClouda, `web.evaluate`, modela na uređaju i widgeta.
- Metode koje nešto prikazuju ili trebaju Cove na ekranu vraćaju grešku `needs-foreground`. To obuhvata `ui.*`, birače, kameru, izbornik za dijeljenje, čitanje međuspremnika, trenutnu lokaciju, dodirne povratne informacije i `shortcuts.run`.
- Upiti za dozvole prikazuju se samo dok je Cove otvoren. Pokrenite skriptu jednom u aplikaciji Cove, odgovorite na upite pa je automatizujte.
- Aplikacije u pozadini imaju manje memorije. Sistem može zaustaviti zahtjevne skripte, npr. one s velikim NumPy nizovima ili velikim Pandas tabelama. Za njih koristite **Pokreni naredbu u aplikaciji Cove**.

Dostupnost možete provjeriti unaprijed. Bez otvorenog prozora, `cove.app.capabilities.get()["methods"]["ui.alert"]` vraća `{"available": false, "reason": "needs-foreground"}`.

## Pokrenite prečicu iz skripte

`shortcuts.run` otvara aplikaciju Prečaci, pokreće prečicu prema njenom tačnom nazivu, vraća se u Cove i vraća izlaz prečice kao tekst. Cove mora biti otvoren na ekranu.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Ako prečica nema izlaz ili ste je zaustavili, metoda vraća `None` (`null`). Ako aplikacija Prečaci ne vrati kontrolu u roku od `timeout` sekundi (zadano 300), poziv završava greškom `timeout`. `shortcuts.open(name="Log Water")` samo prikazuje prečicu.

## Pokrenite skriptu iz linka

Bilo koja aplikacija, web-stranica ili prečica (radnja Otvori URL-ove) može pokrenuti skriptu iz mape aplikacije Cove.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` je putanja relativna u odnosu na mapu aplikacije Cove ili apsolutna putanja. Rade skripte za Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby i komandnu ljusku.
- Svaki `arg` postaje jedan argument (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` dodaje tekst koji skripta može pročitati u `cove.context["input"]`.
- Cove se otvara i pokreće skriptu u novom terminalu. Prvi put nudi opcije Pokreni, Uvijek dozvoli i Otkaži. Takav link može otvoriti bilo koja web-stranica, pa dozvolite pokretanje samo skripti kojima vjerujete.

Da pokrenete skriptu bez otvaranja terminala i dobijete njen izlaz, koristite oblik x-callback-url.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Ako skripta završi sa statusom 0, Cove otvara `x-success` s parametrom `result=<what it printed>`. U suprotnom otvara `x-error` s parametrima `errorMessage` i `errorCode`.

## Kako je skripta pokrenuta

`cove.context` (Python) i `context` (Node) govore skripti kako je pokrenuta. Sadrže `{}` kad je sami pokrenete ili kad je pokrene radnja u aplikaciji Prečaci. Za radnje u Prečacima koristite `shortcuts.getInput()`.

| `source` | Šta je pokrenulo skriptu | Dodatna polja konteksta |
| --- | --- | --- |
| `link` | link `cove://run` | `url`, `input` |
| `x-callback-url` | link `cove://x-callback-url/run` | `url`, `input` |
| `notification` | dodir obavijesti poslane s `run` | `notification` s oblikom `{id, action}` (`open` ili identifikator dugmeta) |
| `widget` | dugme widgeta ili skripta za osvježavanje | `widget` (njegov identifikator), `action` (`button` ili `refresh`) |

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

Kontekst je spremljen kao JSON u varijabli okruženja `COVE_CONTEXT`, pa ga mogu čitati i skripte komandne ljuske i programi u drugim jezicima.

## Šta može poći po zlu

- Ako radnja ništa ne vrati, skripta nije ništa ispisala niti pozvala `setOutput`. Pogledajte Nedavna pokretanja u aplikaciji Cove ili u istoimenom widgetu.
- `needs-foreground` znači da skripta koristi metodu kojoj je potreban Cove na ekranu. Pogledajte gornju listu.
- `permission-denied` znači da je dozvola odbijena. Uključite je u Postavke › Aplikacije › Cove.
- Ako link ne reaguje, provjerite postoji li putanja `script` u mapi aplikacije Cove i jeste li dodirnuli Otkaži.

## Sljedeći koraci

- U mapi `cove-sdk` u primjerima aplikacije Cove možete odmah pokrenuti `shortcuts_io.sh`, koji prikazuje ulaz i izlaz radnje Pokreni naredbu ljuske, i `run_from_link.py`, koji pokazuje kako skriptu pokreću link `cove://run` i stavka u pretrazi Spotlight te šta sadrži `cove.context`.
- Vodič [Vaš dan u jednoj jutarnjoj obavijesti](morning-agenda.md) koristi automatizaciju koja se pokreće svako jutro.
- Vodič [Spremite web-stranicu kao Markdown](save-web-page.md) koristi prečicu iz izbornika za dijeljenje u aplikaciji Safari.
- U [Osnovnim pojmovima](../concepts.md) pročitajte više o dozvolama, radu u pozadini i greškama.

# Pokretanje skripti iz Prečaca i putem poveznica

Radnje aplikacije Cove u Prečacima pokreću skripte za Python, Node ili ljusku bez otvaranja aplikacije Cove. `shortcuts.getInput` prima tekst, `shortcuts.setOutput` ga vraća, `shortcuts.run` pokreće prečac iz skripte, a poveznice `cove://run` pokreću skriptu s bilo kojeg mjesta.

## Radnje aplikacije Cove u Prečacima

| Radnja | Što radi |
| --- | --- |
| **Pokreni Python kod** | Izvršava uneseni kod u okruženju Cove Python bez otvaranja aplikacije Cove. Argumenti su dostupni kao `sys.argv[1:]`. Vraća ono što je kod ispisao. |
| **Pokreni Python skriptu** | Pokreće datoteku `.py` iz mape aplikacije Cove, primjerice `Scripts/report.py`, bez otvaranja aplikacije. Argumenti su dostupni kao `sys.argv[1:]`. |
| **Pokreni naredbu ljuske** | Izvršava naredbu u okruženju Linux u mapi aplikacije Cove, bez otvaranja aplikacije. Ulaz se prosljeđuje na standardni ulaz. Koristite je za Node (`node Scripts/tool.mjs`), Bash i druge jezike. |
| **Pokreni naredbu u aplikaciji Cove** | Otvara Cove i izvršava naredbu u novom terminalu, u kojem možete vidjeti ispis. |

Sve radnje rade u osobnim automatizacijama i putem Siri. U prve tri možete uključiti Zaustavi u slučaju pogreške, pa se prečac zaustavlja ako skripta završi pogreškom.

## Ulaz i izlaz

`shortcuts.getInput()` vraća tekst predan u polju Ulaz radnje **Pokreni naredbu ljuske**. Kad skriptu nisu pokrenuli Prečaci, vraća `None` (u Nodeu `null`). U radnjama za Python predajte tekst u polju Argumenti i pročitajte ga iz `sys.argv`.

`shortcuts.setOutput` postavlja vrijednost koju radnja vraća umjesto cjelokupnog ispisa skripte. Tekst se vraća u izvornom obliku, a popisi i objekti kao JSON tekst. Metoda vraća false ako skriptu nisu pokrenuli Prečaci.

Ovu skriptu u jeziku Python pokrenite radnjom **Pokreni naredbu ljuske**. Kao naredbu unesite `python3 Scripts/words.py`, a kao Ulaz unesite neki tekst.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Prečac prima `{"words": 12, "characters": 64}`. Vrijednosti pročitajte radnjom Dohvati rječnik iz ulaza.

Isto u Nodeu, uz naredbu `node Scripts/words.mjs`:

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

U ljusci Bash koristite naredbu u terminalu.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Što radi bez prozora

Navedene radnje, gumbi widgeta i poveznice s x-callback-url pokreću skriptu dok je Cove zatvoren. Tada vrijedi sljedeće:

- Rade metode za obavijesti, kalendar, podsjetnike, kontakte, datoteke, Privjesak ključeva, iCloud, `web.evaluate`, model na uređaju i widgete.
- Metode koje nešto prikazuju ili iz drugog razloga trebaju Cove na zaslonu javljaju `needs-foreground`. To uključuje `ui.*`, izbornike za odabir, kameru, izbornik za dijeljenje, čitanje međuspremnika, trenutačnu lokaciju, dodirni odziv i `shortcuts.run`.
- Upiti za dozvole prikazuju se samo kad je Cove otvoren. Pokrenite skriptu jednom u aplikaciji Cove, odgovorite na upite pa je automatizirajte.
- Aplikacije u pozadini dobivaju manje memorije. Sustav može zaustaviti zahtjevne skripte s velikim poljima NumPy ili tablicama Pandas. Za njih koristite **Pokreni naredbu u aplikaciji Cove**.

Prije pokretanja provjerite dostupnost. `cove.app.capabilities.get()["methods"]["ui.alert"]` daje `{"available": false, "reason": "needs-foreground"}` kad nema prozora.

## Pokretanje prečaca iz skripte

`shortcuts.run` otvara aplikaciju Prečaci, pokreće prečac prema njegovu točnom nazivu, vraća se u Cove i daje rezultat prečaca kao tekst. Cove mora biti otvoren na zaslonu.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Metoda vraća `None` (`null`) kad prečac nema izlaz ili ga zaustavite. Ako se Prečaci ne vrate u Cove, nakon `timeout` sekundi (zadano 300) javlja se `timeout`. `shortcuts.open(name="Log Water")` samo prikazuje prečac.

## Pokretanje skripte poveznicom

Skriptu u mapi aplikacije Cove možete pokrenuti iz bilo koje aplikacije, web-stranice ili prečaca putem radnje Otvori URL-ove.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` je apsolutna putanja ili putanja relativna u odnosu na mapu aplikacije Cove. Podržane su skripte za Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby i ljusku.
- Svaki `arg` postaje jedan argument (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` dodaje tekst koji skripta nalazi u `cove.context["input"]`.
- Cove se otvara i pokreće skriptu u novom terminalu. Prvi put nudi opcije Pokreni, Uvijek dopusti i Odustani. Svaka web-stranica može otvoriti takvu poveznicu, pa ovaj način pokretanja dopustite samo skriptama kojima vjerujete.

Da biste pokrenuli skriptu bez otvaranja terminala i dobili njezin ispis, upotrijebite oblik x-callback-url.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Kad skripta završi s izlaznim kodom 0, Cove otvara `x-success` uz `result=<what it printed>`. U suprotnom otvara `x-error` uz `errorMessage` i `errorCode`.

## Kako je skripta pokrenuta

`cove.context` (Python) i `context` (Node) daju skripti podatke o pokretanju. Pri ručnom pokretanju i pokretanju iz Prečaca oba daju `{}`. Za radnje u Prečacima koristite `shortcuts.getInput()`.

| `source` | Način pokretanja | Ostali podaci u kontekstu |
| --- | --- | --- |
| `link` | poveznica `cove://run` | `url`, `input` |
| `x-callback-url` | poveznica `cove://x-callback-url/run` | `url`, `input` |
| `notification` | dodir obavijesti poslane s parametrom `run` | `notification` s vrijednošću `{id, action}` (`open` ili identifikator gumba) |
| `widget` | gumb ili skripta za osvježavanje widgeta | `widget` (identifikator widgeta), `action` (`button` ili `refresh`) |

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

Kontekst je JSON u varijabli okruženja `COVE_CONTEXT`, pa ga mogu čitati i skripte ljuske te programi na drugim jezicima.

## Što može poći po zlu

- Ako radnja ništa ne vrati, skripta nije ništa ispisala ni pozvala `setOutput`. U aplikaciji Cove otvorite Nedavna pokretanja, dostupna i kao widget, da biste vidjeli što se dogodilo.
- `needs-foreground` znači da je skripta koristila metodu kojoj treba Cove na zaslonu. Pogledajte gornji popis.
- `permission-denied` znači da je dozvola odbijena. Uključite je u Postavke › Aplikacije › Cove.
- Ako poveznica ništa ne pokrene, putanja `script` ne postoji u mapi aplikacije Cove ili ste dodirnuli Odustani.

## Sljedeći koraci

- U mapi `cove-sdk` među primjerima aplikacije Cove nalaze se `shortcuts_io.sh` (ulaz i izlaz uz radnju Pokreni naredbu ljuske) i `run_from_link.py` (pokretanje poveznicom `cove://run` i stavkom u Spotlightu te pregled podataka u `cove.context`).
- [Vaš dan u jednoj jutarnjoj obavijesti](morning-agenda.md) pokreće se svako jutro iz automatizacije.
- [Spremanje web-stranice u formatu Markdown](save-web-page.md) pokreće se prečacem iz izbornika za dijeljenje u Safariju.
- Doznajte više o dozvolama, radu u pozadini i pogreškama. [Osnovni pojmovi](../concepts.md)

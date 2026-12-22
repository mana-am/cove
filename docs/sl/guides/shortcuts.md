# Zagon skriptov iz Bližnjic in prek povezav

Dejanja Cove v aplikaciji Bližnjice zaženejo skripte v jeziku Python, okolju Node ali lupini brez odpiranja Cove. Metodi `shortcuts.getInput` in `shortcuts.setOutput` posredujeta vhodno in izhodno besedilo, `shortcuts.run` iz skripta zažene bližnjico, povezave `cove://run` pa zaženejo skript od koder koli.

## Dejanja Cove v Bližnjicah

| Dejanje | Kaj naredi |
| --- | --- |
| **Zaženi kodo Python** | Zažene kodo, ki jo vnesete v Cove Python, brez odpiranja Cove. Argumenti so na voljo v `sys.argv[1:]`. Vrne izpis kode. |
| **Zaženi skript v jeziku Python** | Zažene datoteko `.py` iz mape Cove, na primer `Scripts/report.py`, brez odpiranja Cove. Argumenti so na voljo v `sys.argv[1:]`. |
| **Zaženi ukaz lupine** | Zažene ukaz v okolju Linux v mapi Cove brez odpiranja Cove. Vhod posreduje na standardni vhod. Uporabite ga za Node (`node Scripts/tool.mjs`), Bash in druge jezike. |
| **Zaženi ukaz v Cove** | Odpre Cove in zažene ukaz v novem terminalu, kjer vidite njegov izpis. |

Vsa dejanja delujejo v osebnih avtomatizacijah in s Siri. Pri prvih treh lahko vklopite možnost Ustavi ob napaki, da se bližnjica ustavi, ko se skript konča z napako.

## Vhod in izhod

`shortcuts.getInput()` vrne besedilo, ki ga je bližnjica posredovala ob zagonu, torej vrednost polja Vhod dejanja **Zaženi ukaz lupine**. Če zagona niso sprožile Bližnjice, vrne `None` (v okolju Node `null`). Pri dejanjih za Python podajte besedilo v polju Argumenti in ga preberite iz `sys.argv`.

Z `shortcuts.setOutput` nastavite, kaj naj dejanje vrne namesto celotnega izpisa skripta. Besedilo se vrne v izvirni obliki, seznami in objekti pa kot besedilo JSON. Če zagona niso sprožile Bližnjice, metoda vrne false.

V dejanju **Zaženi ukaz lupine** uporabite ta skript v jeziku Python z ukazom `python3 Scripts/words.py` in v polje Vhod vnesite besedilo.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Bližnjica prejme `{"words": 12, "characters": 64}`. Vrednosti preberite z dejanjem Pridobi slovar iz vhoda.

Enako v okolju Node z ukazom `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

V okolju Bash uporabite terminalski ukaz.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Kaj deluje brez okna

Zgornja dejanja, gumbi pripomočkov in povezave x-callback-url zaženejo skript, ko je Cove zaprt. Pri tem veljajo naslednja pravila.

- Delujejo metode za obvestila, koledar, opomnike, stike, datoteke, verigo ključev, iCloud, `web.evaluate`, model v napravi in pripomočke.
- Metode, ki kaj prikažejo ali zahtevajo Cove na zaslonu, vrnejo napako `needs-foreground`. Med njimi so `ui.*`, izbirniki, kamera, meni za deljenje, branje odložišča, trenutna lokacija, haptični odzivi in `shortcuts.run`.
- Cove za dovoljenja vpraša samo, ko je odprt. Pred avtomatizacijo enkrat zaženite skript v Cove in odgovorite na vprašanja.
- Aplikacije v ozadju imajo manj pomnilnika. Sistem lahko ustavi zahtevne skripte (z velikimi polji NumPy ali velikimi tabelami Pandas). Zanje uporabite **Zaženi ukaz v Cove**.

Pred zagonom lahko preverite razpoložljivost. Če ni okna, `cove.app.capabilities.get()["methods"]["ui.alert"]` vrne `{"available": false, "reason": "needs-foreground"}`.

## Zagon bližnjice iz skripta

`shortcuts.run` odpre aplikacijo Bližnjice, zažene bližnjico z natančno navedenim imenom, se vrne v Cove in vrne izhod bližnjice kot besedilo. Cove mora biti odprt na zaslonu.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Če bližnjica nima izhoda ali jo ustavite, metoda vrne `None` (`null`). Če se izvajanje iz Bližnjic ne vrne, metoda po `timeout` sekundah (privzeto 300) vrne napako `timeout`. `shortcuts.open(name="Log Water")` bližnjico samo prikaže.

## Zagon skripta s povezavo

Skript iz mape Cove lahko zaženete iz katere koli aplikacije, spletne strani ali bližnjice (z dejanjem Odpri URL-je).

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` je relativna pot glede na mapo Cove ali absolutna pot. Delujejo skripti v jeziku Python, okolju Node (`.js`, `.mjs`, `.ts`), PHP, Ruby in lupini.
- Vsak `arg` postane en argument (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` doda besedilo, ki ga skript najde v `cove.context["input"]`.
- Cove se odpre in zažene skript v novem terminalu. Prvič ponudi možnosti Zaženi, Vedno dovoli ali Prekliči. Take povezave lahko odpre katera koli spletna stran, zato tak zagon dovolite le skriptom, ki jim zaupate.

Za zagon brez odpiranja terminala in s povratnim izhodom uporabite obliko x-callback-url.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Ko se skript konča s statusom 0, Cove odpre `x-success` z vrednostjo `result=<what it printed>`. Sicer odpre `x-error` z vrednostma `errorMessage` in `errorCode`.

## Kaj je sprožilo zagon

`cove.context` (Python) in `context` (Node) skriptu povesta, kako se je zagnal. Vrednost je `{}`, kadar ga zaženete sami ali ga zažene dejanje v aplikaciji Bližnjice. Pri dejanjih uporabite `shortcuts.getInput()`.

| `source` | Zagon je sprožil | Dodatni podatki v kontekstu |
| --- | --- | --- |
| `link` | povezava `cove://run` | `url`, `input` |
| `x-callback-url` | povezava `cove://x-callback-url/run` | `url`, `input` |
| `notification` | dotik obvestila, poslanega z `run` | `notification` vsebuje `{id, action}` (`open` ali ID gumba) |
| `widget` | gumb pripomočka ali skript za osvežitev | `widget` (ID pripomočka), `action` (`button` ali `refresh`) |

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

Kontekst je zapisan kot JSON v okoljski spremenljivki `COVE_CONTEXT`, zato ga lahko preberejo tudi skripti lupine in drugi jeziki.

## Možne težave

- Če dejanje ne vrne ničesar, skript ni ničesar izpisal in ni poklical `setOutput`. Kaj se je zgodilo, preverite v razdelku Nedavni zagoni v Cove, ki je na voljo tudi kot pripomoček.
- `needs-foreground` pomeni, da je skript uporabil metodo, ki zahteva Cove na zaslonu. Glejte zgornji seznam.
- `permission-denied` pomeni, da je bilo dovoljenje zavrnjeno. Vklopite ga v Nastavitve › Aplikacije › Cove.
- Če povezava ne naredi ničesar, pot `script` ne obstaja v mapi Cove ali pa ste tapnili Prekliči.

## Naslednji koraki

- V mapi `cove-sdk` med primeri v Cove sta pripravljena skripta `shortcuts_io.sh` (vhod in izhod z dejanjem Zaženi ukaz lupine) in `run_from_link.py` (zagon prek povezave `cove://run` in zadetka v Spotlight ter prikaz podatkov iz `cove.context`).
- Primer iz vodnika [Vaš dan v enem jutranjem obvestilu](morning-agenda.md) se zažene vsako jutro z avtomatizacijo.
- Primer iz vodnika [Shranite spletno stran kot Markdown](save-web-page.md) se zažene z bližnjico v meniju za deljenje v Safari.
- Podrobnosti o dovoljenjih, izvajanju v ozadju in napakah najdete v razdelku [Osnovni pojmi](../concepts.md).

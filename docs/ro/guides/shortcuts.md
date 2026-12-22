# Rulează scripturi din Scurtături și din linkuri

Acțiunile Cove din Scurtături rulează scripturi Python, Node sau shell fără să deschidă Cove. `shortcuts.getInput` și `shortcuts.setOutput` primesc și trimit text, `shortcuts.run` apelează o scurtătură dintr-un script, iar linkurile `cove://run` pot porni un script de oriunde.

## Acțiunile Cove din Scurtături

| Acțiune | Ce face |
| --- | --- |
| **Rulează cod Python** | Rulează codul introdus în Cove Python, fără să deschidă Cove. Argumentele ajung în `sys.argv[1:]`. Returnează ce a afișat codul. |
| **Rulează script Python** | Rulează un fișier `.py` din dosarul Cove, de exemplu `Scripts/report.py`, fără să deschidă Cove. Argumentele ajung în `sys.argv[1:]`. |
| **Rulează comandă shell** | Rulează o comandă în mediul Linux din Cove, în dosarul Cove, fără să deschidă aplicația. Datele primite ajung la intrarea standard. Folosește acțiunea pentru Node (`node Scripts/tool.mjs`), Bash și alte limbaje. |
| **Rulează comandă în Cove** | Deschide Cove și rulează comanda într-un terminal nou, unde vezi rezultatul. |

Toate funcționează în automatizări personale și cu Siri. Pentru primele trei poți activa Oprește în caz de eroare, astfel încât scurtătura să se oprească dacă scriptul se încheie cu o eroare.

## Date de intrare și rezultate

`shortcuts.getInput()` returnează textul transmis pentru rularea curentă prin câmpul Intrare al acțiunii **Rulează comandă shell**. Returnează `None` (în Node, `null`) dacă rularea a pornit din afara aplicației Scurtături. Pentru acțiunile Python, transmite textul în câmpul Argumente și citește `sys.argv`.

`shortcuts.setOutput` stabilește ce returnează acțiunea în locul întregului text afișat de script. Textul este returnat ca atare, iar listele și obiectele ca text JSON. Metoda returnează false dacă rularea a pornit din afara aplicației Scurtături.

Iată un script Python pentru **Rulează comandă shell**, cu comanda `python3 Scripts/words.py` și un text în câmpul Intrare:

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Scurtătura primește `{"words": 12, "characters": 64}`. Folosește Obține dicționar din intrare pentru a citi valorile.

Același exemplu în Node, cu comanda `node Scripts/words.mjs`:

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Și în Bash, prin comanda din terminal:

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Ce funcționează fără fereastră

Acțiunile de mai sus, butoanele widgeturilor și linkurile cu x-callback-url îți pot rula scriptul cât timp Cove rămâne închis. În acest caz:

- Funcționează metodele care rulează în fundal, precum notificările, calendarul, mementourile, contactele, fișierele, Portchei, iCloud, `web.evaluate`, modelul de pe dispozitiv și widgeturile.
- Metodele care afișează ceva sau au nevoie de Cove pe ecran dau eroarea `needs-foreground`. Aici intră `ui.*`, selectoarele, camera, foaia de partajare, citirea clipboardului, localizarea curentă, răspunsul haptic și `shortcuts.run`.
- Permisiunile se cer doar când Cove este deschis. Rulează scriptul o dată în Cove și răspunde la solicitări înainte să-l automatizezi.
- Aplicațiile care rulează în fundal primesc mai puțină memorie. Sistemul poate opri scripturile solicitante, de exemplu cele cu tablouri NumPy mari sau tabele Pandas mari. Pentru ele, folosește **Rulează comandă în Cove**.

Poți verifica în prealabil. `cove.app.capabilities.get()["methods"]["ui.alert"]` returnează `{"available": false, "reason": "needs-foreground"}` când nu există o fereastră.

## Rulează o scurtătură dintr-un script

`shortcuts.run` deschide aplicația Scurtături, rulează o scurtătură după numele ei exact, revine în Cove și returnează rezultatul sub formă de text. Cove trebuie să fie deschis pe ecran.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Metoda returnează `None` (`null`) dacă scurtătura nu a produs niciun rezultat sau ai oprit-o. Dacă aplicația Scurtături nu revine în Cove, apelul eșuează cu `timeout` după numărul de secunde specificat în `timeout` (implicit 300). `shortcuts.open(name="Log Water")` doar afișează scurtătura.

## Pornește un script dintr-un link

Orice aplicație, pagină web sau scurtătură (Deschide URL-uri) poate porni un script din dosarul Cove:

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` este o cale relativă la dosarul Cove sau o cale absolută. Sunt acceptate scripturi Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby și shell.
- Fiecare `arg` devine un argument (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` adaugă un text pe care scriptul îl găsește în `cove.context["input"]`.
- Cove se deschide și rulează scriptul într-un terminal nou. Prima dată, Cove îți oferă opțiunile Rulează, Permite întotdeauna sau Anulează. Orice pagină web poate deschide un astfel de link, așa că permite rularea în acest mod doar pentru scripturile în care ai încredere.

Pentru a rula un script fără a deschide un terminal și pentru a primi rezultatul, folosește formatul x-callback-url:

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Când scriptul se încheie cu codul 0, Cove deschide `x-success` cu `result=<what it printed>`. În caz contrar, deschide `x-error` cu `errorMessage` și `errorCode`.

## Cum afli de unde a pornit scriptul

`cove.context` (Python) și `context` (Node) îi spun scriptului cum a fost pornit. Valoarea este `{}` la rularea manuală și pentru acțiunile din Scurtături (acolo folosește `shortcuts.getInput()`).

| `source` | Pornit de | Alte date din context |
| --- | --- | --- |
| `link` | un link `cove://run` | `url`, `input` |
| `x-callback-url` | un link `cove://x-callback-url/run` | `url`, `input` |
| `notification` | atingerea unei notificări trimise cu `run` | `notification`: `{id, action}` (`open` sau ID-ul butonului) |
| `widget` | butonul unui widget sau scriptul lui de actualizare | `widget` (ID-ul său), `action` (`button` sau `refresh`) |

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

Contextul este stocat ca JSON în variabila de mediu `COVE_CONTEXT`, astfel încât să-l poată citi și scripturile shell sau cele scrise în alte limbaje.

## Ce poate merge prost

- Acțiunea nu returnează nimic. Scriptul nu a afișat nimic și nu a apelat `setOutput`. Verifică Rulări recente în Cove, disponibil și ca widget.
- `needs-foreground`: scriptul a folosit o metodă care are nevoie de Cove pe ecran. Vezi lista de mai sus.
- `permission-denied`: o permisiune a fost refuzată. Activeaz-o în Configurări › Aplicații › Cove.
- Linkul nu pornește nimic. Calea `script` nu există în dosarul Cove sau ai atins Anulează.

## Pașii următori

- În dosarul `cove-sdk` din exemplele Cove găsești scripturile gata de rulat `shortcuts_io.sh` (intrare și rezultat cu Rulează comandă shell) și `run_from_link.py` (pornește dintr-un link `cove://run` sau dintr-un rezultat Spotlight și arată ce conține `cove.context`).
- [Agenda zilei într-o notificare de dimineață](morning-agenda.md) rulează în fiecare dimineață printr-o automatizare.
- [Salvează o pagină web ca Markdown](save-web-page.md) rulează din meniul de partajare din Safari printr-o scurtătură.
- [Concepte](../concepts.md) explică în detaliu permisiunile, rularea în fundal și erorile.

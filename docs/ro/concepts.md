# Concepte

Această pagină explică modul în care funcționează Cove SDK: cum circulă un apel, ce poate merge prost, ce permisiuni sunt necesare, ce funcționează în fundal și unde ajung fișierele. Citește-o o dată; ghidurile și referința se bazează pe ea.

## Cum funcționează un apel

Fiecare metodă are un nume complet, cum ar fi `pim.calendar.getEvents`. Cove păstrează un singur tabel cu aceste metode. Python, Node și terminalul accesează același tabel, astfel încât aceeași metodă se comportă la fel peste tot.

- **Python** (Cove Python: `python3` în terminalul Cove, butonul Run, notebook-uri, acțiunile Scurtături): `import cove`. Un apel așteaptă până se finalizează și returnează rezultatul. Numele folosesc underscore (`cove.pim.calendar.get_events`) și fiecare parametru este numit (`start_date="2026-12-15"`). În timp ce un apel așteaptă, celelalte fire de execuție Python continuă să ruleze.
- **Node** (Cove Node: `node` în terminalul Cove și butonul Run): `import { pim } from 'cove'` sau `const { pim } = require('cove')`. Un apel returnează o promisiune (Promise). Numele folosesc camelCase, iar parametrii sunt un singur obiect (`{ startDate: '2026-12-15' }`).
- **Terminalul**: `cove call <method> '<json>'` afișează rezultatul ca JSON, gata pentru `jq`; când rezultatul este null (o anulare, nimic găsit), nu afișează nimic, deci `[ -z "$answer" ]` îți indică acest lucru. Funcționează din orice limbaj și orice program Linux. Se încheie cu 0 când apelul a reușit, 1 când a eșuat, 2 când numele metodei sau parametrii sunt greșiți și 130 după Ctrl+C. Două comenzi scurte: `cove notify "Title" "Text"` și `cove methods`.

Parametrii și rezultatele sunt JSON, un mod simplu de a scrie date ca text: text, numere, true și false, liste și obiecte. Datele calendaristice sunt text ISO 8601, cum ar fi `2026-12-15` sau `2026-12-15T09:30` (ora locală fără fus orar).

Cele mai utilizate metode au nume scurte în Python și Node: `cove.notify`, `cove.speak`, `cove.copy` și `cove.paste`.

Modulul `cove` vine împreună cu Cove și corespunde întotdeauna aplicației. Nu rula `pip install` sau `npm install` pentru un pachet numit `cove`; cel propriu aplicației Cove este găsit oricum primul. Dacă versiunea ta de Cove este mai nouă decât o metodă de care ai nevoie în modul, apeleaz-o după nume: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` în Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` în Node.

Modulul funcționează doar în interiorul Cove pe iPhone și iPad (`python3`, `python3-linux` și Cove `node`). Pe un computer sau în `node-linux` din Linux, ridică eroarea `needs-app`. Alte programe Linux pot folosi `cove call`.

<a id="errors"></a>

## Erori

Un apel care nu funcționează ridică `cove.CoveError` în Python și `CoveError` în Node. În terminal, `cove call` afișează `cove: <code>: <message>`. Eroarea are un `code`, un mesaj și `retryable`, care indică dacă o nouă încercare mai târziu ar putea funcționa.

| Cod | Ce s-a întâmplat | Poate fi reîncercat |
| --- | --- | --- |
| `permission-denied` | Utilizatorul nu a permis acest lucru (o permisiune de sistem sau accesul din terminal). | nu |
| `needs-foreground` | Necesită Cove deschis pe ecran, iar Cove nu este (un buton de widget, o rulare Scurtături în fundal). | da |
| `capability-unavailable` | Acest dispozitiv sau sistem nu poate face acest lucru: fără cameră, un iOS mai vechi, Apple Intelligence dezactivat, fără rețea. | nu |
| `invalid-input` | Un parametru lipsește, are tipul greșit sau o valoare pe care nu o poate accepta. | nu |
| `busy` | Altcineva îl folosește chiar acum. | da |
| `timeout` | A durat mai mult decât permite metoda. Cove a oprit apelul. | da |
| `cancelled` | Programul l-a oprit: Ctrl+C sau programul s-a încheiat primul. | nu |
| `unknown-method` | Nu există o astfel de metodă în această versiune de Cove. Actualizează Cove sau verifică numele. | nu |
| `native-error` | iOS a raportat o eroare. Mesajul spune care a fost aceasta. | nu |
| `needs-app` | Modulul rulează în afara Cove. | nu |

Ce trebuie făcut pentru fiecare în parte, pe scurt: [Când ceva nu merge bine](troubleshooting.md).

Un utilizator care anulează nu reprezintă o eroare. Când cineva atinge Anulează într-o fereastră de dialog, închide un selector sau o foaie de partajare, apelul returnează `None` în Python și `null` în Node. Verifică întotdeauna acest lucru.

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

## Anularea cu Ctrl+C

Apasă Ctrl+C în terminal în timp ce un apel așteaptă și apelul este de asemenea anulat: un dialog deschis se închide, vorbirea se oprește, o pagină web nu se mai încarcă. În Python primești obișnuitul `KeyboardInterrupt`. `cove call` se încheie cu 130. Când un program Node se încheie, apelurile sale neterminate sunt anulate.

Fiecare metodă are, de asemenea, o limită de timp. Când expiră, Cove anulează apelul și acesta eșuează cu `timeout`. Dialogurile și selectoarele așteaptă până la zece minute; majoritatea celorlalte apeluri 30 de secunde. Referința listează limita fiecărei metode.

## Permisiuni

Metodele care citesc date personale sau folosesc hardware-ul au nevoie de permisiunea sistemului la prima utilizare: Calendare, Mementouri, Contacte, Localizare, Poze, Cameră, Microfon, Recunoaștere vocală, Notificări, Mișcare și fitness, Bluetooth, Sănătate și Alarme. Referința indică ce permisiune necesită fiecare metodă.

- Primul apel afișează solicitarea de sistem. Fă acel prim apel cu Cove deschis pe ecran, de exemplu rulând scriptul o dată din editor.
- Dacă utilizatorul refuză, apelurile eșuează cu `permission-denied`. Utilizatorul poate schimba acest lucru în Configurări › Aplicații › Cove.
- Unele zone au o metodă care doar solicită accesul, cum ar fi `pim.calendar.requestAccess`. Nu ai nevoie de ea: orice apel solicită accesul atunci când este necesar.

Scripturile din Cove sunt ale tale, așa că Cove nu întreabă din nou pentru fiecare script. iOS decide o singură dată pentru întreaga aplicație Cove.

### Aprobarea unică a terminalului

Orice program Linux poate rula în terminalul Cove, inclusiv pachetele pe care le-ai instalat. Așadar, prima dată când un program din terminal (`cove call` sau un program care îl rulează) citește un tip de date personale, cum ar fi calendarul sau locația ta, Cove te întreabă: „Permiți programelor din terminal să folosească calendarul?”. Răspunsul tău este păstrat pentru acel tip de date.

- Programele din Cove Python și Cove Node (`python3`, `node`, butonul Run) nu au nevoie de acest lucru; doar alte programe din terminal au nevoie.
- Vezi răspunsurile tale cu `cove call app.terminalAccess.list`. Șterge-le cu `cove call app.terminalAccess.reset`, astfel încât să fii întrebat din nou.
- Dacă ai refuzat, apelul eșuează cu `permission-denied`. Întrebarea necesită ca Cove să fie pe ecran; fără aceasta, apelul eșuează cu `needs-foreground`.

<a id="foreground-and-background"></a>

## Prim-plan și fundal

Unele metode afișează ceva pe ecran: dialoguri, liste, selectoare, foaia de partajare, camera, previzualizări de fișiere. Altele au nevoie de Cove pe ecran din alte motive, cum ar fi locația curentă. Acestea funcționează doar cât timp Cove este deschis pe ecran.

Scripturile pot rula și fără o fereastră: dintr-o acțiune Scurtături care nu deschide Cove, de la un buton de pe un widget de pe ecranul principal, dintr-un script de reîmprospătare a unui widget. Acolo, acele metode eșuează cu `needs-foreground`. Restul funcționează: notificările, calendarul (odată permis), scrierile în clipboard, Portchei, fișierele, paginile web în afara vederii, widgeturile.

Verifică înainte să apelezi. `app.capabilities.get` returnează, pentru fiecare metodă, dacă poate fi folosită aici și acum și de ce nu:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Motivul este `device` (acest dispozitiv nu are funcția), `os` (necesită un iOS mai nou), `needs-foreground` (Cove nu este pe ecran) sau `entry` (acest mod de rulare nu o poate folosi). Din terminal, `cove methods` afișează aceeași listă.

<a id="files-and-paths"></a>

## Fișiere și căi

Fișierele pe care SDK-ul le creează pentru tine merg în `~/Cove SDK/<kind>`: dosarul Cove SDK din dosarul home al terminalului (`~`), pe care Linux îl are întotdeauna, indiferent ce dosar are editorul deschis. Acesta se află în interiorul aplicației, deci aplicația Fișiere nu îl afișează: pentru a păstra un fișier, mută-l în dosarul Cove sau într-un proiect, ori lasă utilizatorul să îl salveze cu `data.fileExport.save`. De exemplu:

- `Photos`: pozele pe care le-ai ales sau cele mai noi din biblioteca ta.
- `Camera`: pozele și videoclipurile pe care le-ai făcut.
- `Scans`: paginile de document scanate.
- `Imports`: fișierele pe care le-ai ales cu selectorul de fișiere al sistemului.
- `Clipboard`: imagini din clipboard.
- `Recordings`: sunetul pe care l-ai înregistrat.

Capturile de ecran ale paginilor web (`web.screenshot`) primesc și ele un dosar acolo. Metodele returnează calea completă a fiecărui fișier. Aceeași cale funcționează în Cove Python, Cove Node și terminal, indiferent ce dosar ai deschis. Mută sau șterge aceste fișiere când nu mai ai nevoie de ele.

Când îi dai unei metode o cale de fișier:

- Căile complete sunt cele mai sigure: `os.path.abspath("notes.txt")` în Python, `path.resolve('notes.txt')` în Node.
- Parametrii al căror tip este `path` în referință iau o cale relativă față de dosarul curent al programului (dosarul curent al terminalului pentru `cove call`).
- Alți parametri de fișier citesc o cale relativă față de dosarul Cove (Documents), cum ar fi `Scripts/water.py`. Scripturile numite de un buton de widget, o notificare sau un link `cove://run` funcționează în același mod.
- Din terminal, fișierul trebuie să fie într-un dosar pe care Cove l-a deschis (cum ar fi propriul dosar al Cove sau un proiect pe care l-ai deschis), nu doar în interiorul Linux (cum ar fi `/tmp`). Dosarul home `~` funcționează și el, fiind locul unde se află fișierele de mai sus.

## De unde a pornit o rulare

Scripturile tale pot porni din afara editorului: un link, butonul unui widget de pe ecranul principal, o notificare atinsă sau Scurtături. Scriptul află cum a pornit din `cove.context` (Python) sau `context` (Node). Acesta este citit din variabila de mediu `COVE_CONTEXT`, astfel încât și programele din alte limbaje îl pot citi. Când rulezi un script manual, acesta este gol.

| `source` | Pornit de | Alte câmpuri |
| --- | --- | --- |
| `link` | un link `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | un link `cove://x-callback-url/run?script=...` dintr-o altă aplicație | `url`, `input` |
| `notification` | atingerea unei notificări trimise cu `run` | `notification`: `{ id, action }` |
| `widget` | butonul unui widget sau scriptul său de reîmprospătare | `widget`, `action` (`button` sau `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Linkuri:

- `cove://run?script=Scripts/report.py&arg=today` rulează scriptul într-un terminal nou, astfel încât îi vezi rezultatul. Repetă `arg` pentru mai multe argumente; acestea ajung ca `sys.argv[1:]` sau `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` îl rulează fără o fereastră și deschide `x-success` cu `result=<output>` (`x-error` cu `errorMessage=` când eșuează). Aplicațiile care suportă x-callback-url îl pot folosi.
- Prima dată când un link numește un script, Cove întreabă dacă să îl ruleze. „Permite întotdeauna” memorează acel script.

Din Scurtături, acțiunile Cove Run Shell Command, Run Python Code și Run Python Script pornesc scriptul fără a deschide Cove. Scriptul citește datele de intrare ale scurtăturii cu `shortcuts.getInput` și setează rezultatul acțiunii cu `shortcuts.setOutput`. Vezi [ghidul Scurtături](guides/shortcuts.md).

## Verificarea a ceea ce funcționează

- `cove methods` în terminal listează fiecare metodă și dacă poate fi folosită acum.
- `app.capabilities.get` oferă același lucru într-un script, împreună cu versiunea SDK și versiunea sistemului.
- Fiecare intrare din referință a unei metode spune unde funcționează, ce permisiune necesită, limita sa de timp și versiunea de Cove care a adăugat-o.

Pentru cei care lucrează la Cove însuși: SDK-ul are un autotest în `sdk/tests` din codul sursă al Cove. Acesta rulează fiecare metodă pe care o poate în Python, Node și terminal, într-un simulator, și listează verificările pe care doar o persoană le poate face.

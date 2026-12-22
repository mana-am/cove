# Concetti

Questa pagina spiega come funziona Cove SDK: come viene eseguita una chiamata, cosa può andare storto, quali permessi richiede, cosa funziona in background e dove finiscono i file. Leggila una volta; le guide e il riferimento si basano su questi concetti.

## Come funziona una chiamata

Ogni metodo ha un nome completo, ad esempio `pim.calendar.getEvents`. Cove mantiene un'unica tabella di questi metodi. Python, Node e il terminale accedono tutti alla stessa tabella, quindi lo stesso metodo si comporta allo stesso modo ovunque.

- **Python** (Cove Python: `python3` nel terminale di Cove, il pulsante Esegui, i notebook, le azioni di Comandi Rapidi): `import cove`. Una chiamata attende il completamento e restituisce il risultato. I nomi usano gli underscore (`cove.pim.calendar.get_events`) e ogni parametro è nominale (`start_date="2026-12-15"`). Mentre una chiamata attende, gli altri thread Python continuano a funzionare.
- **Node** (Cove Node: `node` nel terminale di Cove e il pulsante Esegui): `import { pim } from 'cove'` o `const { pim } = require('cove')`. Una chiamata restituisce una Promise. I nomi usano il camelCase e i parametri sono un unico oggetto (`{ startDate: '2026-12-15' }`).
- **Il terminale**: `cove call <method> '<json>'` stampa il risultato come JSON, pronto per `jq`; quando il risultato è null (un Annulla, nessun risultato trovato) non stampa nulla, quindi `[ -z "$answer" ]` te lo indica. Funziona da qualsiasi linguaggio e qualsiasi programma Linux. Esce con 0 quando la chiamata riesce, 1 quando fallisce, 2 quando il nome del metodo o i parametri sono errati e 130 dopo Ctrl+C. Due comandi brevi: `cove notify "Title" "Text"` e `cove methods`.

Parametri e risultati sono JSON, un modo semplice per scrivere dati come testo: testo, numeri, true e false, liste e oggetti. Le date sono testo ISO 8601, come `2026-12-15` o `2026-12-15T09:30` (ora locale senza fuso orario).

I metodi più usati hanno nomi brevi in Python e Node: `cove.notify`, `cove.speak`, `cove.copy` e `cove.paste`.

Il modulo `cove` è incluso in Cove e corrisponde sempre all'app. Non eseguire `pip install` o `npm install` di un pacchetto chiamato `cove`; quello integrato in Cove viene comunque trovato per primo. Se la tua versione di Cove è più recente di un metodo che ti serve nel modulo, chiamalo per nome: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` in Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` in Node.

Il modulo funziona solo dentro Cove su iPhone e iPad (`python3`, `python3-linux` e `node` di Cove). Su un computer, o nel `node-linux` di Linux, genera l'errore `needs-app`. Altri programmi Linux possono usare `cove call`.

<a id="errors"></a>

## Errori

Una chiamata che non riesce genera `cove.CoveError` in Python e `CoveError` in Node. Nel terminale, `cove call` stampa `cove: <code>: <message>`. L'errore ha un `code`, un messaggio e `retryable`, che indica se riprovare più tardi potrebbe funzionare.

| Codice | Cosa è successo | Riprovabile |
| --- | --- | --- |
| `permission-denied` | L'utente non lo ha consentito (un permesso di sistema o l'accesso al terminale). | no |
| `needs-foreground` | Richiede che Cove sia aperto sullo schermo, ma non lo è (un pulsante widget, un'esecuzione di Comandi Rapidi in background). | sì |
| `capability-unavailable` | Questo dispositivo o sistema non può farlo: nessuna fotocamera, un iOS precedente, Apple Intelligence disattivato, nessuna rete. | no |
| `invalid-input` | Manca un parametro, ha il tipo sbagliato o un valore non valido. | no |
| `busy` | Qualcos'altro lo sta usando in questo momento. | sì |
| `timeout` | Ha impiegato più tempo di quanto consentito dal metodo. Cove lo ha interrotto. | sì |
| `cancelled` | Il programma lo ha interrotto: Ctrl+C, oppure il programma è terminato prima. | no |
| `unknown-method` | Nessun metodo di questo tipo in questa versione di Cove. Aggiorna Cove o controlla il nome. | no |
| `native-error` | iOS ha segnalato un errore. Il messaggio spiega cosa è successo. | no |
| `needs-app` | Il modulo è in esecuzione fuori da Cove. | no |

Cosa fare per ciascuno, in parole semplici: [Quando qualcosa va storto](troubleshooting.md).

Un utente che annulla non è un errore. Quando qualcuno tocca Annulla in una finestra di dialogo, chiude un selettore o un foglio di condivisione, la chiamata restituisce `None` in Python e `null` in Node. Controlla sempre questo caso.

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

## Annullamento con Ctrl+C

Premi Ctrl+C nel terminale mentre una chiamata è in attesa e anche la chiamata viene annullata: una finestra di dialogo aperta si chiude, la sintesi vocale si ferma, una pagina web smette di caricarsi. In Python ottieni il consueto `KeyboardInterrupt`. `cove call` esce con 130. Quando un programma Node termina, le sue chiamate non concluse vengono annullate.

Ogni metodo ha anche un limite di tempo. Quando scade, Cove annulla la chiamata e questa fallisce con `timeout`. Finestre di dialogo e selettori attendono fino a dieci minuti; la maggior parte delle altre chiamate 30 secondi. Il riferimento elenca il limite di ogni metodo.

## Permessi

I metodi che leggono dati personali o usano l'hardware richiedono il permesso di sistema la prima volta: Calendari, Promemoria, Contatti, Posizione, Foto, Fotocamera, Microfono, Riconoscimento vocale, Notifiche, Movimento e fitness, Bluetooth, Salute e Sveglie. Il riferimento indica quale permesso richiede ogni metodo.

- La prima chiamata mostra la richiesta di sistema. Esegui questa prima chiamata con Cove aperto sullo schermo, ad esempio avviando lo script una volta dall'editor.
- Se l'utente rifiuta, le chiamate falliscono con `permission-denied`. L'utente può cambiare l'impostazione in Impostazioni › App › Cove.
- Alcune aree hanno un metodo che chiede solo il permesso, come `pim.calendar.requestAccess`. Non ti serve: qualsiasi chiamata lo richiede quando necessario.

Gli script in Cove sono tuoi, quindi Cove non chiede di nuovo per ogni script. iOS decide una volta per tutto Cove.

### Approvazione una tantum del terminale

Qualsiasi programma Linux può essere eseguito nel terminale di Cove, inclusi i pacchetti che hai installato. Quindi, la prima volta che un programma del terminale (`cove call` o un programma che lo esegue) legge un tipo di dati personali, come il calendario o la posizione, Cove ti chiede: "Consentire ai programmi del terminale di usare il calendario?". La tua risposta viene salvata per quel tipo di dati.

- I programmi in Cove Python e Cove Node (`python3`, `node`, il pulsante Esegui) non ne hanno bisogno; solo altri programmi del terminale lo richiedono.
- Vedi le tue risposte con `cove call app.terminalAccess.list`. Dimenticale con `cove call app.terminalAccess.reset`, così ti verrà chiesto di nuovo.
- Se hai detto no, la chiamata fallisce con `permission-denied`. La domanda richiede Cove sullo schermo; senza, la chiamata fallisce con `needs-foreground`.

<a id="foreground-and-background"></a>

## Primo piano e sfondo

Alcuni metodi mostrano qualcosa sullo schermo: finestre di dialogo, elenchi, selettori, il foglio di condivisione, la fotocamera, anteprime di file. Altri richiedono Cove sullo schermo per altri motivi, come la posizione attuale. Funzionano solo mentre Cove è aperto sullo schermo.

Gli script possono anche essere eseguiti senza finestra: da un'azione di Comandi Rapidi che non apre Cove, da un pulsante su un widget della schermata Home, dallo script di aggiornamento di un widget. Lì, quei metodi falliscono con `needs-foreground`. Tutto il resto funziona: notifiche, calendario (una volta consentito), scritture negli appunti, Portachiavi, file, pagine web fuori dallo schermo, widget.

Controlla prima di chiamare. `app.capabilities.get` restituisce, per ogni metodo, se può essere usato qui e ora e perché no:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Il motivo è `device` (questo dispositivo non ne dispone), `os` (richiede un iOS più recente), `needs-foreground` (Cove non è sullo schermo) o `entry` (questa modalità di esecuzione non può usarlo). Dal terminale, `cove methods` mostra lo stesso elenco.

<a id="files-and-paths"></a>

## File e percorsi

I file che l'SDK crea per te vanno in `~/Cove SDK/<kind>`: la cartella Cove SDK nella cartella home del terminale (`~`), che Linux ha sempre, qualunque cartella sia aperta nell'editor. È all'interno dell'app, quindi l'app File non la mostra: per conservare un file, spostalo nella cartella di Cove o in un progetto, oppure lascia che l'utente lo salvi con `data.fileExport.save`. Ad esempio:

- `Photos`: foto che hai scelto, o le più recenti dalla tua libreria.
- `Camera`: foto e video che hai scattato.
- `Scans`: pagine di documenti scansionati.
- `Imports`: file che hai scelto con il selettore di file di sistema.
- `Clipboard`: immagini dagli appunti.
- `Recordings`: audio che hai registrato.

Anche gli screenshot delle pagine web (`web.screenshot`) hanno una cartella lì. I metodi restituiscono il percorso completo di ciascun file. Lo stesso percorso funziona in Cove Python, Cove Node e nel terminale, qualunque cartella tu abbia aperto. Sposta o elimina questi file quando non ti servono più.

Quando passi un percorso di file a un metodo:

- I percorsi completi sono i più sicuri: `os.path.abspath("notes.txt")` in Python, `path.resolve('notes.txt')` in Node.
- I parametri il cui tipo è `path` nel riferimento interpretano un percorso relativo come relativo alla cartella corrente del programma (la cartella corrente del terminale per `cove call`).
- Gli altri parametri di file leggono un percorso relativo come relativo alla cartella di Cove (Documenti), ad esempio `Scripts/water.py`. Gli script richiamati da un pulsante widget, una notifica o un link `cove://run` funzionano allo stesso modo.
- Dal terminale, il file deve trovarsi in una cartella aperta da Cove (come la cartella di Cove stessa o un progetto che hai aperto), non solo dentro Linux (come `/tmp`). Funziona anche la cartella home `~`, dove si trovano i file sopra indicati.

## Da dove proviene un'esecuzione

I tuoi script possono avviarsi dall'esterno dell'editor: un link, il pulsante di un widget della schermata Home, una notifica toccata o Comandi Rapidi. Lo script scopre come è stato avviato in `cove.context` (Python) o `context` (Node). Viene letto dalla variabile d'ambiente `COVE_CONTEXT`, quindi anche i programmi in altri linguaggi possono leggerlo. Quando avvii uno script manualmente, è vuoto.

| `source` | Avviato da | Altri campi |
| --- | --- | --- |
| `link` | un link `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | un link `cove://x-callback-url/run?script=...` da un'altra app | `url`, `input` |
| `notification` | tocco su una notifica inviata con `run` | `notification`: `{ id, action }` |
| `widget` | il pulsante di un widget, o il suo script di aggiornamento | `widget`, `action` (`button` o `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Link:

- `cove://run?script=Scripts/report.py&arg=today` esegue lo script in un nuovo terminale, così ne vedi l'output. Ripeti `arg` per più argomenti; arrivano come `sys.argv[1:]` o `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` lo esegue senza finestra e apre `x-success` con `result=<output>` (`x-error` con `errorMessage=` quando fallisce). Le app che supportano x-callback-url possono usarlo.
- La prima volta che un link nomina uno script, Cove chiede se eseguirlo. "Consenti sempre" ricorda quello script.

Da Comandi Rapidi, le azioni di Cove Esegui comando shell, Esegui codice Python ed Esegui script Python avviano il tuo script senza aprire Cove. Lo script legge l'input del comando rapido con `shortcuts.getInput` e imposta il risultato dell'azione con `shortcuts.setOutput`. Consulta la [guida a Comandi Rapidi](guides/shortcuts.md).

## Verificare cosa funziona

- `cove methods` nel terminale elenca ogni metodo e indica se può essere usato ora.
- `app.capabilities.get` fornisce lo stesso in uno script, con la versione dell'SDK e la versione del sistema.
- Ogni voce di riferimento del metodo indica dove funziona, quale permesso richiede, il suo limite di tempo e la versione di Cove che lo ha aggiunto.

Per chi lavora su Cove stesso: l'SDK ha un auto-test in `sdk/tests` del codice sorgente di Cove. Esegue ogni metodo possibile in Python, Node e nel terminale, in un simulatore, ed elenca i controlli che solo una persona può fare.

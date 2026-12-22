# Primi passi

Il tuo primo script Cove SDK richiede solo pochi minuti: invia una notifica e pronuncia un saluto ad alta voce. Ti serve solo Cove e nient'altro: il modulo `cove` (la parte di Cove con cui dialogano i tuoi script) è già integrato, quindi non c'è nulla da installare.

## Python

Crea un file chiamato `hello.py` in una qualsiasi cartella aperta in Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Premi ▶ (Esegui) in alto a destra nell'editor, oppure digita `python3 hello.py` nel terminale di Cove. La prima volta, iOS chiede se Cove può inviare notifiche: tocca Consenti. Poi appare la notifica e il dispositivo dice "Hello from Cove".

In Python ogni chiamata attende il completamento e restituisce il risultato. I nomi usano i trattini bassi e ogni parametro (un valore passato alla chiamata) è nominato: `title="..."`.

### Cove Python e Linux Python

Cove include due ambienti Python, e il modulo `cove` funziona in entrambi:

- **Cove Python (`python3`, `pip`, il pulsante ▶ Esegui, i notebook e Comandi Rapidi)**: Python 3.14 eseguito nativamente dentro l'app. Si avvia in millisecondi, funziona offline con NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` e `apple_fm_sdk` già integrati, e ti permette di installare pacchetti pure-Python con `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` o `COVE_PYTHON_DISABLE=1`)**: il Python completo di Linux dentro l'ambiente terminale di Cove. Usalo quando un pacchetto richiede compilazione nativa C/Rust o librerie di sistema Linux, oppure quando lavori con file fuori dalle cartelle di Cove.

## JavaScript e TypeScript

Crea un file chiamato `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Premi ▶ (Esegui), oppure digita `node hello.mjs` nel terminale. In Node ogni chiamata restituisce una Promise: il modo di JavaScript per dire "la risposta arriva tra un attimo". Scrivi `await` davanti alla chiamata per attenderla. I parametri sono un unico oggetto, `{ title: '...' }`. L'estensione `.mjs` ti permette di usare `await` all'inizio del file. In un file `.js`, usa `const { notify } = require('cove')` dentro una funzione `async`. Preferisci TypeScript? Chiama il file `hello.ts`: Cove lo esegue così com'è, e l'editor conosce i tipi di ogni metodo.

## Il terminale

Qualsiasi programma nel terminale di Cove può usare l'SDK con `cove call`, quindi funziona anche da Bash, PHP, Ruby e programmi Linux:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` accetta il nome completo del metodo e i suoi parametri in formato JSON (dati scritti come testo, ad esempio `{"text":"Hi"}`), e stampa il risultato in JSON. Quando non c'è alcun risultato (`null`, ad esempio dopo Annulla), non stampa nulla. `cove methods` elenca ogni metodo e indica se può essere usato in quel momento.

## Fai una domanda

Le finestre di dialogo funzionano allo stesso modo. Questo script ti chiede il nome e ti saluta:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

Quando tocchi Annulla, la chiamata restituisce `None` in Python e `null` in Node. Non è un errore.

## Quando qualcosa va storto

Una chiamata che non riesce genera un errore con un codice che ne spiega il motivo:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

I codici più comuni: `permission-denied` (hai negato un permesso; modificalo in Impostazioni › App › Cove) e `needs-foreground` (il metodo mostra qualcosa sullo schermo, quindi Cove deve essere aperto). Ogni codice, spiegato in parole semplici e con cosa fare: [Quando qualcosa va storto](troubleshooting.md).

## Esempi pronti all'uso

Cove include brevi script di esempio per ogni parte dell'SDK. Scegli **File › Open Examples** in Cove (oppure tieni premuta l'icona di Cove e scegli **Examples & Courses**), apri la cartella `cove-sdk`, apri un file e premi ▶. [Esempi](examples.md) li elenca tutti, indicando cosa fa ciascuno e quale permesso potrebbe richiedere.

- `hello_device.py`: gli script sopra in un unico file: informazioni sul dispositivo, un tocco aptico che puoi sentire, una frase ad alta voce.
- `dialogs.py`: campi di testo, elenchi, date, avvisi e banner.
- `notifications.py`: una notifica con pulsanti che esegue nuovamente lo script quando la tocchi.
- `device_status.sh`: lo stesso da bash, con `cove call` e `jq`.

Ogni esempio gestisce con un breve messaggio le funzioni non disponibili sul dispositivo (un simulatore non ha la fotocamera), così puoi eseguirli tutti.

## Prossimi passi

- Crea un widget per la schermata Home: [Widget acqua](guides/water-widget.md).
- Ottieni gli eventi di oggi ogni mattina: [Agenda del mattino](guides/morning-agenda.md).
- Esegui uno script da Comandi Rapidi o Siri: [Comandi Rapidi](guides/shortcuts.md).
- Dialoga con il modello su dispositivo di Apple usando il pacchetto Python ufficiale di Apple, lo stesso codice che usi su Mac: [Il pacchetto Python di Apple (apple_fm_sdk)](apple-foundation-models.md).
- Lascia che un assistente AI scriva gli script per te: esegui **Cove SDK: Add Instructions for AI to This Project** dalla Command Palette, oppure consulta [Uso con assistenti AI](ai-assistants.md).
- Apri questa documentazione da Cove: esegui **Cove SDK: Open Documentation** dalla Command Palette o dal menu Aiuto. La apre sul sito web nella tua lingua, oppure nella copia in inglese integrata in Cove quando sei offline.
- Consulta tutti i metodi: [Riferimento](reference/index.md).

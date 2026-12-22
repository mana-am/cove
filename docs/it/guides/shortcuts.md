# Esegui script da Comandi Rapidi e da link

Le azioni di Cove in Comandi Rapidi eseguono script Python, Node o di shell senza aprire Cove. Con `shortcuts.getInput` e `shortcuts.setOutput` puoi ricevere e restituire testo, con `shortcuts.run` puoi avviare un comando rapido da uno script e con i link `cove://run` puoi avviare uno script da qualunque app.

## Le azioni di Cove in Comandi Rapidi

| Azione | Cosa fa |
| --- | --- |
| **Esegui codice Python** | Esegue in Cove Python il codice che scrivi senza aprire Cove. Gli argomenti finiscono in `sys.argv[1:]`. Restituisce ciò che il codice ha stampato. |
| **Esegui script Python** | Esegue un file `.py` nella cartella di Cove, ad esempio `Scripts/report.py`, senza aprire Cove. Gli argomenti finiscono in `sys.argv[1:]`. |
| **Esegui comando shell** | Esegue un comando nell’ambiente Linux di Cove, nella cartella di Cove, senza aprire l’app. Il testo in ingresso passa allo standard input. Puoi usarlo con Node (`node Scripts/tool.mjs`), Bash e altri linguaggi. |
| **Esegui comando in Cove** | Apre Cove ed esegue il comando in un nuovo terminale, dove puoi vedere il risultato. |

Tutte le azioni funzionano nelle automazioni personali e con Siri. Nelle prime tre puoi attivare Interrompi in caso di errore per fermare il comando rapido se lo script termina con un errore.

## Input e output

`shortcuts.getInput()` restituisce il testo passato a questa esecuzione dal comando rapido, ovvero il campo Input di **Esegui comando shell**. Restituisce `None` (in Node, `null`) se l’esecuzione non è partita da Comandi Rapidi. Per le azioni Python, passa il testo nel campo Argomenti e leggi `sys.argv`.

`shortcuts.setOutput` imposta ciò che l’azione restituisce al posto di tutto ciò che lo script ha stampato. Il testo viene restituito così com’è, mentre gli elenchi e gli oggetti sono restituiti come testo JSON. Restituisce false se l’esecuzione non è partita da Comandi Rapidi.

Per usare questo script Python con **Esegui comando shell**, inserisci il comando `python3 Scripts/words.py` e un testo nel campo Input.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Il comando rapido riceve `{"words": 12, "characters": 64}`. Usa Ottieni dizionario dall’input per leggere i valori.

Ecco lo stesso esempio in Node, con il comando `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

E in Bash, tramite il terminale.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Cosa funziona senza una finestra

Le azioni in background descritte sopra, i pulsanti dei widget e i link con x-callback-url eseguono lo script mentre Cove resta chiuso.

- Puoi usare notifiche, calendario, promemoria, contatti, file, Portachiavi, iCloud, `web.evaluate`, il modello sul dispositivo e i widget.
- I metodi che mostrano qualcosa o richiedono Cove in primo piano restituiscono `needs-foreground`. Tra questi ci sono `ui.*`, i selettori, la fotocamera, il menu di condivisione, la lettura degli appunti, la posizione attuale, il feedback aptico e `shortcuts.run`.
- Le autorizzazioni vengono richieste solo con Cove aperto. Esegui lo script una volta in Cove, rispondi alle richieste, poi automatizzalo.
- Le app in background hanno meno memoria. Il sistema può interrompere gli script più pesanti, ad esempio quelli con grandi array NumPy o tabelle Pandas di grandi dimensioni. In questi casi usa **Esegui comando in Cove**.

Puoi verificare prima dell’esecuzione. `cove.app.capabilities.get()["methods"]["ui.alert"]` restituisce `{"available": false, "reason": "needs-foreground"}` quando Cove non ha una finestra aperta.

## Avvia un comando rapido da uno script

`shortcuts.run` apre l’app Comandi Rapidi, esegue uno dei tuoi comandi rapidi cercandolo per nome esatto, torna a Cove e restituisce il risultato come testo. Cove deve essere in primo piano.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Restituisce `None` (`null`) se il comando rapido non ha restituito alcun risultato o se l’hai interrotto. Se Comandi Rapidi non torna a Cove entro `timeout` secondi (300 per impostazione predefinita), restituisce l’errore `timeout`. `shortcuts.open(name="Log Water")` si limita a mostrare il comando rapido.

## Avvia uno script con un link

Qualsiasi app, pagina web o comando rapido (con Apri URL) può avviare uno script nella cartella di Cove.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` è un percorso relativo alla cartella di Cove oppure assoluto. Sono supportati gli script Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby e di shell.
- Ogni `arg` diventa un argomento (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` aggiunge un testo che lo script trova in `cove.context["input"]`.
- Cove si apre ed esegue lo script in un nuovo terminale. La prima volta chiede di scegliere tra Esegui, Consenti sempre e Annulla. Qualsiasi pagina web può aprire un link di questo tipo, quindi autorizza solo gli script di cui ti fidi.

Per eseguire lo script senza aprire un terminale e ricevere il risultato, usa il formato x-callback-url.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Se lo script termina con stato 0, Cove apre `x-success` con `result=<what it printed>`. In caso contrario apre `x-error` con `errorMessage` e `errorCode`.

## Da dove è partita l’esecuzione

`cove.context` (Python) e `context` (Node) indicano allo script come è stato avviato. Valgono `{}` se lo hai avviato tu o se parte da un’azione di Comandi Rapidi. In quest’ultimo caso, usa `shortcuts.getInput()`.

| `source` | Avvio da | Altri dati nel contesto |
| --- | --- | --- |
| `link` | un link `cove://run` | `url`, `input` |
| `x-callback-url` | un link `cove://x-callback-url/run` | `url`, `input` |
| `notification` | un tocco su una notifica inviata con `run` | `notification` con `{id, action}` (`open` o l’ID del pulsante) |
| `widget` | il pulsante o lo script di aggiornamento di un widget | `widget` (il suo ID), `action` (`button` o `refresh`) |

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

Il contesto è disponibile come JSON nella variabile d’ambiente `COVE_CONTEXT`, così anche gli script di shell e gli altri linguaggi possono leggerlo.

## Se qualcosa va storto

- Se l’azione non restituisce nulla, lo script non ha stampato nulla né chiamato `setOutput`. Per vedere cos’è successo, controlla Esecuzioni recenti in Cove, disponibile anche come widget.
- `needs-foreground` indica che lo script ha usato un metodo che richiede Cove in primo piano. Consulta l’elenco qui sopra.
- `permission-denied` indica che un’autorizzazione è stata negata. Attivala in Impostazioni › App › Cove.
- Se un link non fa nulla, il percorso `script` non esiste nella cartella di Cove oppure hai toccato Annulla.

## Passi successivi

- Nella cartella `cove-sdk` degli esempi di Cove trovi `shortcuts_io.sh` (input e output con Esegui comando shell) e `run_from_link.py` (mostra un link `cove://run` e un elemento di Spotlight che avviano lo script e il contenuto di `cove.context`).
- [La tua giornata in una notifica al mattino](morning-agenda.md) parte ogni mattina da un’automazione.
- [Salva una pagina web come Markdown](save-web-page.md) parte dal menu di condivisione di Safari tramite un comando rapido.
- In [Concetti](../concepts.md) trovi i dettagli su autorizzazioni, esecuzione in background ed errori.

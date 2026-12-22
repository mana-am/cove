# Quando qualcosa va storto

Trova qui sotto il messaggio che hai visto. Ogni sezione spiega cosa significa in parole semplici e cosa fare per risolvere.

## Errori in breve

Quando una chiamata non funziona, lo script si ferma con un errore che ha un codice breve. Python e Node mostrano un `CoveError`, mentre il terminale stampa `cove: <code>: <message>`.

| Codice | Cosa significa | Cosa fare |
| --- | --- | --- |
| `permission-denied` | Tu (o chi usa lo script) hai negato un permesso. | Attivalo in Impostazioni › App › Cove. [Altro](#permission-denied) |
| `needs-foreground` | Il metodo mostra qualcosa sullo schermo, ma Cove non è aperto. | Apri Cove ed eseguilo lì. [Altro](#needs-foreground) |
| `capability-unavailable` | Questo dispositivo o questa versione di iOS non possono farlo. | Controlla con `cove methods`. [Altro](#capability-unavailable) |
| `timeout` | Ci ha messo troppo tempo, quindi Cove lo ha fermato. | Riprova o dagli più tempo. [Altro](#timeout) |
| `invalid-input` | Un valore che hai inserito manca, è scritto male o è del tipo sbagliato. | Confrontalo con la pagina del metodo nella documentazione. [Altro](#invalid-input) |
| `busy` | Qualcos'altro lo sta usando in questo momento. | Aspetta un attimo e riprova. |
| `cancelled` | Il programma ha interrotto la chiamata: Ctrl+C, oppure è terminato prima. | In Node, usa `await` per ogni chiamata. |
| `unknown-method` | Questa versione di Cove non ha quel metodo. | Controlla come è scritto o aggiorna Cove. |
| `native-error` | iOS ha segnalato un problema. | Leggi il messaggio: riporta ciò che ha detto iOS. |
| `needs-app` | Lo script è in esecuzione fuori da Cove. | Eseguilo in Cove. [Altro](#needs-app) |

Toccare Annulla in una finestra di dialogo o in un selettore non è un errore. La chiamata restituisce `None` in Python e `null` in Node, quindi controlla questo valore.

<a id="permission-denied"></a>

## `permission-denied`: hai detto no

iOS chiede una sola volta prima che Cove possa usare dati privati: calendari, promemoria, contatti, foto, posizione, fotocamera, microfono e così via. Se hai toccato Non consentire, ogni chiamata successiva fallisce con `permission-denied` e iOS non lo chiede più.

Per risolvere, apri l'app Impostazioni, vai su **App › Cove** e attiva il permesso. Poi esegui di nuovo lo script.

> Un permesso viene chiesto solo mentre Cove è aperto sullo schermo. Esegui un nuovo script una volta in Cove e rispondi alle richieste prima di avviarlo da un widget o da un comando rapido.

<a id="terminal-approval"></a>

## Il terminale chiede "Consentire ai programmi del terminale di usare …?"

Qualsiasi programma Linux può essere eseguito nel terminale di Cove, inclusi quelli che hai installato tu. Perciò la prima volta che un programma del terminale legge un tipo di dati privati con `cove call`, come il calendario, Cove te lo chiede una volta. La tua risposta viene salvata per quel tipo di dati.

- Gli script Python e Node in Cove (`python3`, `node`, il pulsante Esegui) non lo chiedono. Solo gli altri programmi del terminale lo fanno.
- Vedi le tue risposte: `cove call app.terminalAccess.list`.
- Cambia idea: `cove call app.terminalAccess.reset` dimentica tutte le risposte, così ti verrà chiesto di nuovo la prossima volta. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` dimentica solo quella.

Se hai detto no, la chiamata fallisce con `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove non è sullo schermo

Alcuni metodi mostrano qualcosa: avvisi, elenchi, selettori, la fotocamera, il foglio di condivisione. Altri hanno bisogno di Cove sullo schermo per altri motivi, come la posizione attuale o la lettura degli appunti. Funzionano solo mentre Cove è aperto.

Gli script avviati dal pulsante di un widget, dallo script di aggiornamento di un widget o da un'azione di Comandi Rapidi che non apre Cove vengono eseguiti senza finestra. In questi casi i metodi falliscono con `needs-foreground`.

- Esegui invece lo script in Cove, con ▶ o nel terminale.
- In Comandi Rapidi, usa **Esegui comando in Cove**: apre prima Cove.
- Oppure controlla prima e fai qualcosa di più discreto, come una notifica. `app.capabilities.get` ti dice cosa funziona in questo momento. Vedi [Primo piano e sfondo](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: questo dispositivo non può farlo

Il metodo esiste, ma questo dispositivo o questa versione di iOS non possono eseguirlo. Motivi comuni:

- Il dispositivo non ha l'hardware: un iPad non può leggere tag NFC o riprodurre pattern aptici, e il simulatore non ha la fotocamera.
- iOS è troppo vecchio: l'AI sul dispositivo (`ai.local`), la traduzione (`ai.translate`) e le sveglie (`pim.alarm`) richiedono iOS 26 o successivo.
- Un'impostazione è disattivata: l'AI sul dispositivo richiede che Apple Intelligence sia attivato in Impostazioni.
- Non c'è internet: meteo e mappe ne hanno bisogno.

Scrivi `cove methods` nel terminale per vedere ogni metodo e se funziona su questo dispositivo in questo momento. In uno script, `app.capabilities.get` restituisce lo stesso elenco, con il motivo. Gli [esempi](examples.md) saltano una funzione mancante con un breve messaggio, così puoi copiare come fanno.

<a id="timeout"></a>

## `timeout`: ci ha messo troppo tempo

Ogni metodo ha un limite di tempo, così uno script non aspetta mai all'infinito. Avvisi e selettori aspettano fino a dieci minuti; la maggior parte delle altre chiamate 30 secondi. La pagina di ogni metodo nella documentazione indica il suo limite.

- Riprova: una rete lenta o un dispositivo occupato sono spesso la causa.
- Le pagine web (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` e i download di iCloud accettano un parametro `timeout`: dagli più secondi.

<a id="invalid-input"></a>

## `invalid-input`: un valore è sbagliato

Manca un parametro, è scritto male o è del tipo sbagliato (testo dove serve un numero). Controlla prima queste cose:

- Nomi: Python usa i trattini bassi (`start_date`), Node usa il camelCase in un unico oggetto (`{ startDate }`) e il terminale usa gli stessi nomi di Node, in JSON.
- Le date sono testi come `2026-12-15` o `2026-12-15T09:30`.
- Nel terminale, metti il JSON tra apici singoli: `cove call ui.toast '{"text":"Hi"}'`.

Il messaggio di errore indica il nome del parametro. La pagina di ogni metodo nella [documentazione](reference/index.md) elenca i suoi parametri.

## Le notifiche non vengono mostrate

- Le notifiche potrebbero essere disattivate per Cove. Controlla Impostazioni › App › Cove › Notifiche, oppure esegui `cove call extension.notification.getStatus`.
- Una Full immersion, come Non disturbare o Sonno, potrebbe nasconderle.
- Una notifica con `delay` o `date` arriva più tardi. `extension.notification.getPending` elenca quelle ancora in attesa.
- Inviare di nuovo con lo stesso `id` sostituisce la precedente invece di aggiungerne un'altra.

<a id="files"></a>

## Dove sono i miei file?

I file che l'SDK crea per te, come le foto scelte, le scansioni, le registrazioni e gli screenshot delle pagine web, finiscono in una cartella chiamata `Cove SDK` nella cartella home del terminale: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` e così via. I metodi restituiscono il percorso completo di ogni file, e quel percorso funziona in Python, Node e nel terminale.

L'app File non mostra questa cartella. Per conservare un file, spostalo nella cartella di Cove o in un progetto, oppure fallo salvare all'utente con `data.fileExport.save`. Elimina i file che non ti servono più.

Quando passi un percorso di file a un metodo, un percorso completo è la scelta più sicura. I percorsi relativi sono spiegati in [File e percorsi](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, oppure "No module named cove"

Il modulo `cove` funziona solo dentro Cove su iPhone e iPad.

- Su un computer non può funzionare: non c'è un dispositivo con cui comunicare. Scrivi lo script sul computer, poi eseguilo in Cove.
- Non eseguire `pip install cove` o `npm install cove`. Sono pacchetti di altre persone con lo stesso nome. Il modulo di Cove è già presente.
- Nel terminale di Cove, `node-linux` di Linux non ce l'ha (`python3-linux` sì). Usa `python3` o `node` di Cove, oppure `cove call` da qualsiasi altro programma Linux.

## Ancora bloccato?

- Esegui `cove methods` e `cove call app.capabilities.get` e guarda cosa dicono riguardo al metodo.
- Prova l'[esempio](examples.md) corrispondente. Se funziona, confrontalo con il tuo script.
- Chiedi a noi: [Supporto](https://coveide.app/support/).

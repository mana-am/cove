# Cove SDK

Fai fare cose al tuo iPhone o iPad con poche righe di codice: un promemoria ogni mattina, un widget con un pulsante, il testo in una foto. Cove SDK è integrato in Cove. Non c'è nulla da installare, funziona offline ed è identico in Python, Node e nel terminale.

## Cosa puoi creare

Ognuno di questi è una breve guida con lo script completo, pronto da copiare.

- **[Un widget con un pulsante](guides/water-widget.md)**: conta i bicchieri d'acqua dalla Schermata Home, senza aprire Cove.
- **[La tua giornata in una notifica](guides/morning-agenda.md)**: gli eventi di oggi dal tuo calendario, ogni mattina.
- **[Testo da una foto](guides/photo-ocr.md)**: scegli una foto e copia il testo al suo interno.
- **[Riassumi ciò che hai copiato](guides/summarize-clipboard.md)**: l'AI su dispositivo di Apple, gratuita e privata.
- **[Salva una pagina web](guides/save-web-page.md)**: conserva qualsiasi articolo come Markdown pulito.
- **[Safari e il Menu di condivisione](guides/safari-and-share.md)**: esegui script utente in Safari e invia pagine, testo o foto a Cove.
- **[Eseguilo da Comandi Rapidi o Siri](guides/shortcuts.md)**: passa un input e ricevi un risultato.
- **[Dove mi trovo e il meteo](guides/location-weather.md)**: il tuo indirizzo, le previsioni e un caffè nelle vicinanze.
- **[Esempi pronti all'uso](examples.md)**: già sul tuo dispositivo. Aprine uno e premi Esegui.

## Il tuo primo script

Ci vuole meno di un minuto. Apri Cove, crea un nuovo file chiamato `hello.py` (o `hello.mjs` per Node) e incolla questo:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
```

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
```

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
```

Premi ▶ (Esegui) in alto a destra nell'editor. La prima volta, iOS chiede se Cove può inviare notifiche: tocca Consenti. Appare una notifica e il dispositivo ti saluta.

Tutto ciò che serve per una chiamata SDK è questo: un nome, come `notify`, e alcuni valori, come il titolo. [Primi passi](getting-started.md) fa un passo avanti, con una domanda e una risposta.

## Cosa può fare

- Notifiche, widget della Schermata Home, Attività in tempo reale e ricerca Spotlight.
- I tuoi calendari, promemoria e contatti, la tua posizione, mappe, sveglie e timer, il meteo e Salute.
- Foto e fotocamera, lettura di testo e codici QR, sintesi vocale e ascolto, riproduzione e registrazione audio.
- Gli appunti, il Portachiavi per password e chiavi, il selettore di file e iCloud Drive.
- Avvisi, elenchi, selettori di data, anteprime di file e pagine web sullo schermo.
- Comandi Rapidi e Siri, link che eseguono i tuoi script e l'AI e la traduzione su dispositivo di Apple.

Tutto viene eseguito sul tuo dispositivo. Cove non ha alcun server intermedio: il tuo calendario, le foto e la posizione non lasciano mai il tuo iPhone o iPad, a meno che il tuo stesso script non li invii da qualche parte.

## Termini che incontrerai

- **Metodo**: una cosa che l'SDK può fare, come `pim.calendar.getEvents` (leggere gli eventi del calendario). La parte prima dell'ultimo punto è il gruppo: `pim` per i dati personali, `media` per foto e audio, e così via.
- **Parametro**: un valore che passi a un metodo, come il `title` di una notifica.
- **Permesso**: iOS te lo chiede una volta prima che Cove possa usare calendario, foto, posizione e altri dati privati. Puoi cambiare la tua risposta in seguito in Impostazioni › App › Cove.
- **JSON**: un modo semplice per scrivere dati come testo, ad esempio `{"title": "Hi"}`. Il terminale lo usa per i parametri e i risultati.
- **Promise e await**: in Node, una chiamata restituisce una Promise, che significa "la risposta arriva tra poco". Scrivi `await` davanti alla chiamata per attenderla.

## Dove andare adesso

- [Primi passi](getting-started.md): i tuoi primi script in Python, Node e nel terminale, passo dopo passo.
- [Esempi](examples.md): gli script pronti all'uso, cosa fa ciascuno e come aprirlo.
- [Quando qualcosa va storto](troubleshooting.md): ogni errore spiegato in parole semplici e cosa fare.
- [Uso con assistenti AI](ai-assistants.md): lascia che ChatGPT, Claude, Codex o Cursor scrivano script Cove per te.
- [Concetti](concepts.md): come funzionano chiamate, permessi, esecuzione in background e file.
- [Provenienza da Scriptable](from-scriptable.md): ogni API di Scriptable e cosa usare invece in Cove.
- [Provenienza da Pythonista](from-pythonista.md): i moduli di Pythonista in Cove, cosa funziona e cosa no.
- [Pacchetto Python di Apple (apple_fm_sdk)](apple-foundation-models.md): il pacchetto ufficiale di Apple per il suo modello su dispositivo, integrato in Cove: conversazioni, streaming e strumenti, con lo stesso codice di un Mac.
- [Riferimento](reference/index.md): ogni metodo, con l'uso in Python, Node e nel terminale e un esempio.

Per aprire questa documentazione da Cove, esegui **Cove SDK: Open Documentation** dal menu Aiuto o dalla Palette dei comandi (l'elenco ricercabile di tutti i comandi di Cove; ⇧⌘P su tastiera). Si aprirà su questo sito web nella tua lingua. Una copia in inglese è integrata in Cove per quando sei offline.

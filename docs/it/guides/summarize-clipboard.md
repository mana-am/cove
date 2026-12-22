# Riassumi gli appunti con il modello sul dispositivo

`ai.local.generate` risponde a un prompt con il modello Apple sul dispositivo. Uno script può così leggere il testo copiato, riassumerlo e rimettere il riassunto negli appunti, tutto sul dispositivo e offline.

## Cosa realizzerai

Copia un articolo o un messaggio lungo e avvia lo script. Un avviso mostra un riassunto di tre frasi. Tocca Copia per sostituire il contenuto degli appunti con il riassunto.

## Cosa ti serve

- iOS o iPadOS 26 o versioni successive, un dispositivo compatibile con Apple Intelligence e Apple Intelligence attiva in Impostazioni.
- Cove in primo piano per leggere gli appunti e mostrare l’avviso.
- Puoi lavorare senza connessione né chiave API. Tutto resta sul dispositivo.

Il modello è piccolo. È adatto a riassumere, riscrivere ed estrarre dettagli da un testo. È poco adatto alle domande che richiedono conoscenze fattuali.

## Verifica che il modello sia disponibile

```python
import cove

print(cove.ai.local.get_status())
```

`available` vale true quando puoi usare il modello. Altrimenti `reason` indica il motivo, `os` (il sistema è precedente alla versione 26) oppure `device`. `detail` aggiunge un dettaglio come `appleIntelligenceNotEnabled` o `modelNotReady` (download ancora in corso). `message` contiene una frase da mostrare all’utente.

<a id="in-python"></a>

## Lo script in Python

Salvalo come `Scripts/summarize.py`.

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()` e `cove.copy()` sono i nomi brevi di `cove.data.clipboard.read()` e `cove.data.clipboard.write()`.
- `ui.alert` restituisce l’indice del pulsante toccato. Copy corrisponde a 0. Se chiudi l’avviso senza scegliere, restituisce `None`.
- Il testo è limitato a 12.000 caratteri. Il modello può leggere solo una certa quantità di testo alla volta. I testi troppo lunghi causano un errore.

<a id="in-node"></a>

## Lo script in Node

Salvalo come `Scripts/summarize.mjs`.

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## Esegui lo script

Copia un testo, passa a Cove e tocca Esegui, oppure digita nel terminale il comando seguente.

```sh
python3 Scripts/summarize.py
```

Il sistema potrebbe chiederti se Cove può incollare da un’altra app. Tocca Consenti di incollare.

## Risposte strutturate

`ai.local.generate_object` (in Node, `ai.local.generateObject`) restituisce dati strutturati secondo un JSON Schema. Puoi usarlo, ad esempio, per estrarre da un messaggio le cose da fare.

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

La risposta rispetta sempre quella struttura. La `description` di ogni proprietà orienta il modello.

## Se qualcosa va storto

- `capability-unavailable` indica che il modello non è disponibile. `ai.local.getStatus()` spiega perché.
- `needs-foreground` indica che appunti e avvisi richiedono Cove in primo piano, quindi lo script non può partire dal pulsante di un widget o da un comando rapido in background. Passa il testo come input del comando rapido e invia il riassunto come notifica.
- `invalid-input` indica che il prompt e la risposta sono troppo lunghi per il modello o che la lingua del testo non è supportata. `status["languages"]` elenca le lingue supportate.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Passi successivi

- Nella cartella `cove-sdk` degli esempi di Cove trovi `web_summary.mjs` (riassume una pagina web o spiega perché il modello non è disponibile) e `clipboard.mjs` (sistema il testo copiato).
- Traduci il riassunto offline con [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Per leggerlo ad alta voce, usa `cove.speak(text=summary)`.
- Per riassumere le pagine web, vedi [Salva una pagina web come Markdown](save-web-page.md).

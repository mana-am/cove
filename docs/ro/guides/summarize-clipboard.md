# Rezumă textul din clipboard cu modelul de pe dispozitiv

`ai.local.generate` răspunde la o solicitare folosind modelul Apple de pe dispozitiv. Un script poate astfel să citească textul copiat, să-l rezume și să pună rezumatul în clipboard, totul direct pe dispozitiv și fără internet.

## Ce vei construi

Copiază un articol sau un mesaj lung și rulează scriptul. O alertă afișează un rezumat în trei propoziții. Atinge Copiază pentru a înlocui conținutul clipboardului cu rezumatul.

## De ce ai nevoie

- iOS sau iPadOS 26 ori o versiune ulterioară, pe un dispozitiv compatibil cu Apple Intelligence, cu funcția activată în Configurări.
- Cove deschis pe ecran, atât pentru citirea clipboardului, cât și pentru afișarea alertei.
- Totul rămâne pe dispozitiv. Nu ai nevoie de acces la rețea sau de o cheie API.

Modelul este mic și se descurcă bine când rezumă, reformulează sau extrage detalii din text. Are cunoștințe generale limitate.

## Verifică dacă modelul este disponibil

```python
import cove

print(cove.ai.local.get_status())
```

`available` este adevărat când modelul poate fi folosit. În caz contrar, `reason` indică motivul, `os` (sistemul este anterior versiunii 26) sau `device`. Câmpul `detail` oferă mai multe informații, de exemplu `appleIntelligenceNotEnabled` sau `modelNotReady` (modelul încă se descarcă). `message` conține un mesaj pe care îl poți afișa.

<a id="in-python"></a>

## Scriptul în Python

Salvează-l ca `Scripts/summarize.py`.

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

- `cove.paste()` și `cove.copy()` sunt formele scurte pentru `cove.data.clipboard.read()` și `cove.data.clipboard.write()`.
- `ui.alert` returnează indicele butonului atins, așa că 0 corespunde butonului Copy. Returnează `None` dacă alerta se închide fără să alegi un buton.
- Scriptul păstrează primele 12.000 de caractere. Modelul poate citi doar o cantitate limitată de text odată, așa că textele foarte lungi provoacă erori.

<a id="in-node"></a>

## Scriptul în Node

Salvează-l ca `Scripts/summarize.mjs`.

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

## Rulează scriptul

Copiază un text, treci în Cove și atinge Rulează sau tastează în terminal:

```sh
python3 Scripts/summarize.py
```

Sistemul te poate întreba dacă permiți ca Cove să lipească text din altă aplicație. Atinge Permite lipirea.

## Răspunsuri structurate

`ai.local.generate_object` (în Node, `ai.local.generateObject`) returnează date structurate conform unei scheme JSON Schema. De exemplu, poți extrage sarcinile dintr-un mesaj:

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

Răspunsul respectă întotdeauna această structură. Câmpul `description` al fiecărei proprietăți îi spune modelului ce să genereze.

## Ce poate merge prost

- `capability-unavailable`: modelul nu poate fi folosit aici. Află motivul cu `ai.local.getStatus()`.
- `needs-foreground`: clipboardul și alertele au nevoie de Cove pe ecran, așa că scriptul nu poate rula dintr-un buton de widget sau dintr-o scurtătură în fundal. Poți transmite textul ca intrare a scurtăturii și trimite rezumatul ca notificare.
- `invalid-input`: solicitarea și răspunsul sunt prea lungi pentru model sau textul este într-o limbă neacceptată. `status["languages"]` listează limbile acceptate.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Pașii următori

- În dosarul `cove-sdk` din exemplele Cove găsești două scripturi gata de rulat, `web_summary.mjs` (rezumă o pagină web sau explică de ce modelul e indisponibil) și `clipboard.mjs` (curăță textul copiat).
- Tradu rezumatul fără internet cu [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Citește rezumatul cu voce tare folosind `cove.speak(text=summary)`.
- Pentru a rezuma pagini web, vezi [Salvează o pagină web ca Markdown](save-web-page.md).

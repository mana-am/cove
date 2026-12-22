# Resumeix el porta-retalls amb el model del dispositiu

`ai.local.generate` respon a una petició amb el model d’Apple que s’executa al dispositiu. Així, un script pot llegir el text que has copiat, resumir-lo i posar el resum al porta-retalls, tot al dispositiu i sense connexió.

## Què faràs

Copia un article o un missatge llarg i executa l’script. Un avís et mostra un resum de tres frases. Toca Copia perquè el resum substitueixi el contingut del porta-retalls.

## Què necessites

- iOS o iPadOS 26 o posterior, un dispositiu compatible amb Apple Intelligence i Apple Intelligence activat a Configuració.
- Cove obert a la pantalla per poder llegir el porta-retalls i mostrar l’avís.
- Funciona sense connexió i sense clau d’API. Totes les dades es queden al dispositiu.

És un model petit, adequat per resumir, reescriure i extreure detalls del text. Té més dificultats quan la resposta depèn de dades que el text no inclou.

## Comprova si el model està disponible

```python
import cove

print(cove.ai.local.get_status())
```

`available` és cert quan pots fer servir el model. Si no està disponible, `reason` n’indica el motiu, que pot ser `os` (la versió del sistema és anterior a la 26) o `device`. `detail` dona més informació, com ara `appleIntelligenceNotEnabled` o `modelNotReady` (el model encara s’està baixant). `message` és una frase que pots mostrar.

<a id="in-python"></a>

## L’script en Python

Desa’l com a `Scripts/summarize.py`.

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

- `cove.paste()` i `cove.copy()` són formes abreujades de `cove.data.clipboard.read()` i `cove.data.clipboard.write()`.
- `ui.alert` retorna l’índex del botó que has tocat. El 0 correspon a Copia. Retorna `None` si tanques l’avís sense triar cap opció.
- L’script limita el text a 12.000 caràcters. El model només pot llegir una quantitat limitada de text alhora i falla si el text és massa llarg.

<a id="in-node"></a>

## L’script en Node

Desa’l com a `Scripts/summarize.mjs`.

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

## Executa’l

Copia un text, torna a Cove i toca Executa o escriu al terminal:

```sh
python3 Scripts/summarize.py
```

El sistema et pot demanar si Cove pot enganxar contingut d’una altra app. Toca Permet enganxar.

## Respostes estructurades

`ai.local.generate_object` (en Node, `ai.local.generateObject`) retorna dades amb l’estructura que defineix un JSON Schema. Per exemple, pot extreure les tasques pendents d’un missatge:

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

La resposta sempre té l’estructura indicada. El camp `description` de cada propietat orienta el model.

## Què pot fallar

- `capability-unavailable`: el model no està disponible. `ai.local.getStatus()` n’indica el motiu.
- `needs-foreground`: el porta-retalls i els avisos necessiten Cove a la pantalla. Per resumir un text des d’una drecera en segon pla, passa’l com a entrada de la drecera i envia el resum en una notificació. Aquest script també requereix Cove obert si l’inicies amb el botó d’un giny.
- `invalid-input`: la petició i la resposta són massa llargues per al model o el text és en un idioma que el model no admet (`status["languages"]` enumera els idiomes compatibles).

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Passos següents

- A la carpeta `cove-sdk` dels exemples de Cove tens `web_summary.mjs` (resumeix una pàgina web o explica per què el model no està disponible) i `clipboard.mjs` (neteja el text copiat).
- Tradueix el resum sense connexió amb [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Llegeix el resum en veu alta amb `cove.speak(text=summary)`.
- Resumeix pàgines web. [Desa una pàgina web en Markdown](save-web-page.md).

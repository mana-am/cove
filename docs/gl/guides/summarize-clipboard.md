# Resume o portapapeis co modelo do dispositivo

`ai.local.generate` responde a unha petición co modelo de Apple no dispositivo. Así, un script pode ler o que copiaches, resumilo e poñer o resumo no portapapeis, todo no dispositivo e sen conexión.

## Que vas crear

Copia un artigo ou unha mensaxe longa e executa o script. Un aviso amosarache un resumo de tres frases. Toca Copy para substituír o contido do portapapeis polo resumo.

## Que precisas

- iOS ou iPadOS 26 ou posterior, un dispositivo compatible con Apple Intelligence e Apple Intelligence activado en Axustes.
- Cove aberto en pantalla para ler o portapapeis e amosar o aviso.
- Podes prescindir da conexión e da clave de API. Os datos quedan no dispositivo.

O modelo é pequeno. Vai ben para resumir, reescribir e extraer detalles, e ten limitacións para responder preguntas de coñecemento xeral.

## Comproba se o modelo está dispoñible

```python
import cove

print(cove.ai.local.get_status())
```

`available` ten o valor true cando se pode usar o modelo. Se non, `reason` indica o motivo (`os` se a versión do sistema é anterior á 26, ou `device`). `detail` dá máis información, por exemplo, `appleIntelligenceNotEnabled` ou `modelNotReady` se o modelo aínda se está descargando. `message` é unha frase que podes amosar.

<a id="in-python"></a>

## O script en Python

Gárdao como `Scripts/summarize.py`.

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

- `cove.paste()` e `cove.copy()` son os nomes curtos de `cove.data.clipboard.read()` e `cove.data.clipboard.write()`.
- `ui.alert` devolve o índice do botón que toques, polo que 0 corresponde a Copy. Devolve `None` se pechas o aviso sen escoller.
- O script recorta o texto a 12.000 caracteres. O modelo só pode ler unha cantidade limitada de texto dunha vez e dá un erro con textos moi longos.

<a id="in-node"></a>

## O script en Node

Gárdao como `Scripts/summarize.mjs`.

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

## Executa o script

Copia un texto, abre Cove e toca Executar ou escribe no terminal:

```sh
python3 Scripts/summarize.py
```

O sistema pode preguntar se Cove pode pegar contido doutra app. Toca Permitir pegar.

## Respostas estruturadas

`ai.local.generate_object` (en Node, `ai.local.generateObject`) devolve datos coa estrutura dun JSON Schema. Podes usalo, por exemplo, para extraer as tarefas dunha mensaxe:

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

A resposta segue sempre esa estrutura. O campo `description` de cada propiedade serve de guía para o modelo.

## Posibles problemas

- `capability-unavailable`: o modelo non se pode usar neste contexto. `ai.local.getStatus()` indica o motivo.
- `needs-foreground`: o portapapeis e os avisos precisan que Cove estea aberto en pantalla. Por iso, este script non pode executarse desde un botón dun widget nin desde un atallo en segundo plano. Pásalle o texto ao atallo como entrada e envía o resumo nunha notificación.
- `invalid-input`: a petición e a resposta superan o límite do modelo ou o texto está nun idioma que o modelo non admite. `status["languages"]` enumera os idiomas admitidos.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Seguintes pasos

- No cartafol `cove-sdk` dos exemplos de Cove hai scripts listos para executar. `web_summary.mjs` resume unha páxina web ou explica por que o modelo non está dispoñible. `clipboard.mjs` limpa o texto que copiaches.
- Traduce o resumo sen conexión con [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Le o resumo en voz alta con `cove.speak(text=summary)`.
- Resume páxinas web. Consulta [Garda unha páxina web en Markdown](save-web-page.md).

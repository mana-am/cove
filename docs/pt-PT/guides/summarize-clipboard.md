# Resumir a área de transferência com o modelo no dispositivo

`ai.local.generate` responde a um pedido com o modelo da Apple no dispositivo. Assim, um script pode ler o texto que copiou, resumi-lo e voltar a colocá-lo na área de transferência, tudo no dispositivo e sem ligação à internet.

## O que vai criar

Copie um artigo ou uma mensagem longa e execute o script. Um aviso mostra um resumo em três frases. Toque em Copiar para substituir o conteúdo da área de transferência pelo resumo.

## O que precisa

- iOS ou iPadOS 26 ou posterior, um dispositivo compatível com Apple Intelligence e a funcionalidade ativada nas Definições.
- O Cove aberto no ecrã para ler a área de transferência e mostrar o aviso.
- O script funciona sem ligação à rede ou chave de API. Todo o processamento fica no dispositivo.

O modelo é pequeno. Funciona bem para resumir, reescrever e extrair detalhes de um texto, mas tem conhecimentos factuais limitados.

## Verificar se o modelo está disponível

```python
import cove

print(cove.ai.local.get_status())
```

`available` é true quando o modelo pode ser usado. Caso contrário, `reason` indica o motivo, `os` (o sistema é anterior à versão 26) ou `device`. `detail` dá mais informações, como `appleIntelligenceNotEnabled` ou `modelNotReady` (a descarga ainda está em curso). `message` contém uma frase que pode mostrar.

<a id="in-python"></a>

## O script em Python

Guarde-o como `Scripts/summarize.py`.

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

- `cove.paste()` e `cove.copy()` são nomes abreviados de `cove.data.clipboard.read()` e `cove.data.clipboard.write()`.
- `ui.alert` devolve o índice do botão em que tocou, pelo que 0 corresponde a Copiar. Se fechar o aviso sem escolher, devolve `None`.
- O texto é limitado a 12 000 caracteres. O modelo só consegue ler uma quantidade limitada de texto de cada vez e devolve um erro se o texto for demasiado longo.

<a id="in-node"></a>

## O script em Node

Guarde-o como `Scripts/summarize.mjs`.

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

## Executar o script

Copie algum texto, mude para o Cove e toque em Executar ou escreva no terminal:

```sh
python3 Scripts/summarize.py
```

O sistema pode perguntar se o Cove pode colar conteúdo de outra aplicação. Toque em Permitir colar.

## Respostas estruturadas

`ai.local.generate_object` (em Node, `ai.local.generateObject`) devolve dados com a estrutura de um JSON Schema. Por exemplo, pode extrair de uma mensagem as tarefas a realizar:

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

A resposta segue sempre essa estrutura. A `description` de cada propriedade orienta o modelo.

## O que pode correr mal

- `capability-unavailable` — O modelo não está disponível neste contexto. `ai.local.getStatus()` indica o motivo.
- `needs-foreground` — A área de transferência e os avisos precisam do Cove aberto no ecrã. Este script não pode ser executado através do botão de um widget ou de um atalho em segundo plano. Passe o texto como entrada do atalho e envie o resumo por notificação.
- `invalid-input` — O pedido e a resposta excedem o limite do modelo ou o texto está num idioma que o modelo não suporta (`status["languages"]` enumera os idiomas suportados).

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Próximos passos

- Na pasta `cove-sdk` dos exemplos do Cove, encontra `web_summary.mjs` (resume uma página web ou indica por que motivo o modelo não está disponível) e `clipboard.mjs` (limpa o texto copiado), ambos prontos a executar.
- Traduza o resumo offline com [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Leia o resumo em voz alta com `cove.speak(text=summary)`.
- Para resumir páginas web, consulte [Guardar uma página web em Markdown](save-web-page.md).

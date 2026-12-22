# Resuma o texto da área de transferência com o modelo local

`ai.local.generate` responde a um prompt com o modelo local da Apple. Assim, um script pode ler o texto que você copiou, resumi-lo e colocar o resumo na área de transferência, tudo no dispositivo e sem internet.

## O que você vai criar

Copie um artigo ou uma mensagem longa e execute o script. Um alerta mostra um resumo de três frases. Toque em Copiar para colocar o resumo na área de transferência, no lugar do texto original.

## O que você precisa

- iOS ou iPadOS 26 ou posterior e um dispositivo compatível com a Apple Intelligence, ativada em Ajustes.
- Cove aberto na tela para ler a área de transferência e mostrar o alerta.
- Tudo fica no dispositivo, sem conexão com a internet e sem chave de API.

O modelo é pequeno. Ele funciona bem para resumir, reescrever e extrair detalhes de um texto. Tem limitações ao responder a perguntas que exigem conhecimento factual.

## Confira se o modelo está disponível

```python
import cove

print(cove.ai.local.get_status())
```

`available` é verdadeiro quando o modelo está disponível. Caso contrário, `reason` indica o motivo, `os` (a versão do sistema é anterior à 26) ou `device`. `detail` traz mais detalhes, como `appleIntelligenceNotEnabled` ou `modelNotReady` (o download ainda está em andamento). `message` contém uma mensagem que você pode exibir.

<a id="in-python"></a>

## O script em Python

Salve como `Scripts/summarize.py`.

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

- `cove.paste()` e `cove.copy()` são nomes curtos para `cove.data.clipboard.read()` e `cove.data.clipboard.write()`.
- `ui.alert` retorna o índice do botão tocado. O índice 0 corresponde a Copiar. Se o alerta for fechado sem escolher um botão, retorna `None`.
- O script limita o texto a 12.000 caracteres. O modelo só consegue ler uma quantidade limitada por vez, e textos muito longos causam erros.

<a id="in-node"></a>

## O script em Node

Salve como `Scripts/summarize.mjs`.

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

## Execute o script

Copie um texto, volte para o Cove e toque em Executar ou digite o comando abaixo no terminal.

```sh
python3 Scripts/summarize.py
```

O sistema pode perguntar se o Cove pode colar conteúdo de outro app. Toque em Permitir Colar.

## Respostas estruturadas

`ai.local.generate_object` (no Node, `ai.local.generateObject`) retorna dados no formato definido por um JSON Schema. Você pode usá-lo, por exemplo, para extrair as tarefas mencionadas em uma mensagem.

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

A resposta sempre segue o formato do esquema. O campo `description` de cada propriedade orienta o modelo.

## O que pode dar errado

- `capability-unavailable` indica que o modelo está indisponível. `ai.local.getStatus()` informa o motivo.
- `needs-foreground` indica que a área de transferência e os alertas precisam do Cove na tela. Se quiser usar um atalho em segundo plano, passe o texto como entrada do atalho e envie o resumo em uma notificação. O script também não funciona pelo botão de um widget.
- `invalid-input` indica que o prompt e a resposta excedem o limite do modelo ou que o texto está em um idioma incompatível. `status["languages"]` lista os idiomas aceitos.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Próximos passos

- Na pasta `cove-sdk` dos Exemplos do Cove, `web_summary.mjs` resume uma página da web ou explica por que o modelo está indisponível, e `clipboard.mjs` organiza o texto copiado. Os dois estão prontos para executar.
- Traduza o resumo offline com [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Leia o resumo em voz alta com `cove.speak(text=summary)`.
- Resuma páginas da web. Veja [Salve uma página da web como Markdown](save-web-page.md).

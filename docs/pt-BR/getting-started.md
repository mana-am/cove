# Primeiros passos

Seu primeiro script do SDK do Cove leva poucos minutos: ele envia uma notificação e diz olá em voz alta. Você só precisa do Cove e nada mais: o módulo `cove` (a parte do Cove com a qual seus scripts conversam) já vem integrado, então não há nada para instalar.

## Python

Crie um arquivo chamado `hello.py` em qualquer pasta aberta no Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Toque em ▶ (Executar) no canto superior direito do editor ou digite `python3 hello.py` no terminal do Cove. Na primeira vez, o iOS pergunta se o Cove pode enviar notificações: toque em Permitir. Em seguida, a notificação aparece e seu dispositivo diz "Hello from Cove".

Em Python, cada chamada aguarda até ser concluída e retorna o resultado. Os nomes usam sublinhados, e cada parâmetro (um valor que você passa para a chamada) é nomeado: `title="..."`.

### Cove Python e Linux Python

O Cove inclui dois ambientes Python, e o módulo `cove` funciona em ambos:

- **Cove Python (`python3`, `pip`, o botão ▶ Executar, notebooks e Atalhos)**: Python 3.14 rodando nativamente dentro do app. Inicia em milissegundos, funciona offline com NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` e `apple_fm_sdk` já integrados, e permite instalar pacotes Python puros com `pip install`.
- **Linux Python (`python3-linux`, `pip-linux`, ou `COVE_PYTHON_DISABLE=1`)**: o Python completo do Linux dentro do ambiente de terminal do Cove. Use-o quando um pacote precisar de compilação nativa em C/Rust ou bibliotecas de sistema Linux, ou ao trabalhar com arquivos fora das pastas do Cove.

## JavaScript e TypeScript

Crie um arquivo chamado `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Toque em ▶ (Executar) ou digite `node hello.mjs` no terminal. Em Node, cada chamada retorna uma Promise: a forma do JavaScript dizer "a resposta chega já já". Escreva `await` na frente da chamada para aguardá-la. Os parâmetros formam um único objeto, `{ title: '...' }`. A extensão `.mjs` permite usar `await` no nível superior do arquivo. Em um arquivo `.js`, use `const { notify } = require('cove')` dentro de uma função `async`. Prefere TypeScript? Chame o arquivo de `hello.ts`: o Cove o executa diretamente, e o editor conhece os tipos de cada método.

## O terminal

Qualquer programa no terminal do Cove pode usar o SDK com `cove call`, então ele também funciona em Bash, PHP, Ruby e programas Linux:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` recebe o nome completo do método e seus parâmetros em JSON (dados escritos como texto, como `{"text":"Hi"}`) e imprime o resultado em JSON. Quando não há resultado (`null`, por exemplo após Cancelar), ele não imprime nada. `cove methods` lista todos os métodos e informa se podem ser usados no momento.

## Faça uma pergunta

Os diálogos funcionam da mesma forma. Este script pergunta seu nome e cumprimenta você:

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

Quando você toca em Cancelar, a chamada retorna `None` em Python e `null` em Node. Isso não é um erro.

## Quando algo dá errado

Uma chamada que não funciona gera um erro com um código que explica o motivo:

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

Os códigos mais comuns: `permission-denied` (você negou uma permissão; altere em Ajustes › Apps › Cove) e `needs-foreground` (o método mostra algo na tela, então o Cove precisa estar aberto). Todos os códigos, em linguagem simples e com o que fazer: [Quando algo dá errado](troubleshooting.md).

## Exemplos prontos para executar

O Cove vem com pequenos scripts de exemplo para cada parte do SDK. Escolha **Arquivo › Abrir Exemplos** no Cove (ou mantenha o ícone do Cove pressionado e escolha **Exemplos e Cursos**), abra a pasta `cove-sdk`, abra um arquivo e toque em ▶. [Exemplos](examples.md) lista todos eles, com o que cada um faz e a permissão que pode solicitar.

- `hello_device.py`: os scripts acima em um único arquivo: informações do dispositivo, um toque tátil que você sente, uma frase em voz alta.
- `dialogs.py`: campos de texto, listas, datas, alertas e banners.
- `notifications.py`: uma notificação com botões que executa o script novamente quando você toca nela.
- `device_status.sh`: o mesmo em bash, com `cove call` e `jq`.

Cada exemplo lida com um recurso que o dispositivo não possui (um simulador não tem câmera) exibindo uma mensagem curta, para que você possa executar todos eles.

## Próximos passos

- Crie um widget na tela de início: [Widget de água](guides/water-widget.md).
- Receba os eventos de hoje toda manhã: [Agenda da manhã](guides/morning-agenda.md).
- Execute um script pelos Atalhos ou pela Siri: [Atalhos](guides/shortcuts.md).
- Converse com o modelo no dispositivo da Apple usando o próprio pacote Python da Apple, o mesmo código que no Mac: [Pacote Python da Apple (apple_fm_sdk)](apple-foundation-models.md).
- Deixe um assistente de IA escrever scripts para você: execute **Cove SDK: Add Instructions for AI to This Project** na Paleta de Comandos, ou veja [Uso com assistentes de IA](ai-assistants.md).
- Abra esta documentação pelo Cove: execute **Cove SDK: Open Documentation** na Paleta de Comandos ou no menu Ajuda. Ela abre no site no seu idioma, ou na cópia em inglês integrada ao Cove quando você estiver offline.
- Veja todos os métodos: [Referência](reference/index.md).
